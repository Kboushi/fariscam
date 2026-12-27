from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field

from PySide6.QtCore import QObject, QTimer, Signal


@dataclass
class MachineStatus:
    state: str = "unknown"
    mpos: tuple[float, float, float] | None = None
    wpos: tuple[float, float, float] | None = None
    feed: float = 0.0
    spindle: float = 0.0

    def pos(self) -> tuple[float, float, float] | None:
        return self.wpos if self.wpos is not None else self.mpos


@dataclass
class ControllerInfo:
    version: str = ""
    options: str = ""
    settings: dict[str, float] = field(default_factory=dict)

    def travel(self) -> tuple[float, float, float] | None:
        keys = ("$130", "$131", "$132")
        if all(k in self.settings for k in keys):
            vals = (self.settings["$130"], self.settings["$131"], self.settings["$132"])
            if all(v > 0 for v in vals):
                return vals
        return None


def list_serial_ports() -> list[str]:
    try:
        from serial.tools import list_ports
    except Exception:
        return []
    devices = [p.device for p in list_ports.comports()]
    cu = [d for d in devices if "/cu." in d]
    return cu or devices


def parse_status(line: str) -> MachineStatus:
    st = MachineStatus()
    body = line.strip()
    if body.startswith("<"):
        body = body[1:]
    if body.endswith(">"):
        body = body[:-1]
    parts = body.split("|")
    st.state = parts[0].strip() or "unknown"
    for part in parts[1:]:
        if ":" not in part:
            continue
        key, val = part.split(":", 1)
        try:
            if key in ("MPos", "WPos"):
                nums = tuple(float(v) for v in val.split(",")[:3])
                if len(nums) == 3:
                    if key == "MPos":
                        st.mpos = nums
                    else:
                        st.wpos = nums
            elif key == "FS":
                a, b = val.split(",")[:2]
                st.feed, st.spindle = float(a), float(b)
            elif key == "F":
                st.feed = float(val)
            elif key == "S":
                st.spindle = float(val)
        except (ValueError, IndexError):
            continue
    return st


class SerialTransport:
    def __init__(self, ser) -> None:
        self._ser = ser

    def write(self, data: bytes) -> None:
        self._ser.write(data)

    def read(self) -> bytes:
        try:
            n = self._ser.in_waiting
        except Exception:
            n = 0
        return self._ser.read(n) if n else b""

    def close(self) -> None:
        try:
            self._ser.close()
        except Exception:
            pass


class GrblController(QObject):
    connectedChanged = Signal(bool)
    statusChanged = Signal(object)  # MachineStatus
    infoChanged = Signal(object)  # ControllerInfo
    logLine = Signal(str)
    errorOccurred = Signal(str)
    progress = Signal(int, int)  # acked lines, total lines
    jobState = Signal(str)  # "running" | "done" | "error" | "reset"

    RX_BUFFER = 127

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self._transport = None
        self._rxbuf = ""
        self.status = MachineStatus()
        self.info = ControllerInfo()
        self._cmd_queue: deque = deque()
        self._job_lines: list[str] = []
        self._job_total = 0
        self._job_idx = 0
        self._acked = 0
        self._sent_lens: deque[int] = deque()
        self._outstanding = 0
        self._in_job = False
        self._read_timer = QTimer(self)
        self._read_timer.setInterval(15)
        self._read_timer.timeout.connect(self._pump_rx)
        self._status_timer = QTimer(self)
        self._status_timer.setInterval(250)
        self._status_timer.timeout.connect(self._request_status)

    @property
    def is_connected(self) -> bool:
        return self._transport is not None

    @property
    def in_job(self) -> bool:
        return self._in_job

    def connect_port(self, port: str, baud: int) -> None:
        import serial

        ser = serial.Serial(port, baud, timeout=0, write_timeout=1)
        self.attach(SerialTransport(ser), f"{port} @ {baud}")

    def attach(self, transport, describe: str = "") -> None:
        self._transport = transport
        self._rxbuf = ""
        self.info = ControllerInfo()
        self._read_timer.start()
        self._status_timer.start()
        self.infoChanged.emit(self.info)
        self.logLine.emit(f"Connected {describe}".strip())
        self.connectedChanged.emit(True)
        self.query_info()

    def query_info(self) -> None:
        self.send_command("$I")
        self.send_command("$$")

    def disconnect(self) -> None:
        if self._transport is None:
            return
        self._read_timer.stop()
        self._status_timer.stop()
        was_job = self._in_job
        self._abort_local_job()
        self._transport.close()
        self._transport = None
        self.info = ControllerInfo()
        self.infoChanged.emit(self.info)
        self.connectedChanged.emit(False)
        if was_job:
            self.jobState.emit("reset")
        self.logLine.emit("Disconnected")

    def _abort_local_job(self) -> None:
        self._in_job = False
        self._job_lines = []
        self._job_idx = 0
        self._acked = 0
        self._sent_lens.clear()
        self._outstanding = 0

    def _write(self, data: bytes) -> None:
        if self._transport is None:
            return
        try:
            self._transport.write(data)
        except Exception as exc:
            self.logLine.emit(f"Write error: {exc}")

    def send_command(self, line: str, callback=None) -> bool:
        if self._transport is None or self._in_job:
            self.logLine.emit(f"Command ignored: {line}")
            return False
        self._cmd_queue.append((line, callback))
        self._write((line + "\n").encode())
        return True

    def feed_hold(self) -> None:
        self._write(b"!")

    def cycle_start(self) -> None:
        self._write(b"~")

    def soft_reset(self) -> None:
        self._write(b"\x18")
        was_job = self._in_job
        self._abort_local_job()
        if was_job:
            self.jobState.emit("reset")

    def _request_status(self) -> None:
        if self._transport is not None:
            self._write(b"?")

    def start_job(self, lines: list[str]) -> bool:
        if self._transport is None or self._in_job or self._cmd_queue:
            return False
        clean = []
        for raw in lines:
            s = raw.strip()
            if not s or s == "%":
                continue
            clean.append(s)
        if not clean:
            return False
        self._job_lines = clean
        self._job_total = len(clean)
        self._job_idx = 0
        self._acked = 0
        self._sent_lens.clear()
        self._outstanding = 0
        self._in_job = True
        self.progress.emit(0, self._job_total)
        self.jobState.emit("running")
        self._pump_job()
        return True

    def _pump_rx(self) -> None:
        if self._transport is None:
            return
        try:
            data = self._transport.read()
        except Exception as exc:
            self.logLine.emit(f"Read error: {exc}")
            return
        if not data:
            return
        text = data.decode("utf-8", errors="replace")
        self._rxbuf = (self._rxbuf + text).replace("\r\n", "\n").replace("\r", "\n")
        parts = self._rxbuf.split("\n")
        self._rxbuf = parts.pop()
        for line in parts:
            self._handle_line(line.strip())

    def _handle_line(self, line: str) -> None:
        if not line:
            return
        if line.startswith("<") and line.endswith(">"):
            self.status = parse_status(line)
            self.statusChanged.emit(self.status)
            return
        if line == "ok":
            self._on_ok()
            return
        if line.startswith("error:"):
            self._on_error(line)
            return
        if line.startswith("ALARM:"):
            self.errorOccurred.emit(line)
            return
        if self._parse_info_line(line):
            return
        self.logLine.emit(line)

    def _parse_info_line(self, line: str) -> bool:
        if line.startswith("[VER:"):
            self.info.version = line[5:].rstrip("]").rstrip(":").strip()
        elif line.startswith("[OPT:"):
            self.info.options = line[5:].rstrip("]").strip()
        elif line.startswith("$") and "=" in line:
            key, _, value = line.partition("=")
            try:
                self.info.settings[key.strip()] = float(value.strip())
            except ValueError:
                return False
        else:
            return False
        self.infoChanged.emit(self.info)
        return True

    def _on_ok(self) -> None:
        if self._cmd_queue:
            _, cb = self._cmd_queue.popleft()
            if cb is not None:
                cb("ok")
            return
        if not self._in_job:
            return
        if self._sent_lens:
            self._outstanding -= self._sent_lens.popleft()
            if self._outstanding < 0:
                self._outstanding = 0
        self._acked += 1
        self.progress.emit(self._acked, self._job_total)
        if self._acked >= self._job_total:
            self._abort_local_job()
            self.jobState.emit("done")
        else:
            self._pump_job()

    def _on_error(self, line: str) -> None:
        if self._cmd_queue:
            _, cb = self._cmd_queue.popleft()
            if cb is not None:
                cb(line)
            return
        if self._in_job:
            at_line = self._acked + 1
            self._abort_local_job()
            self.errorOccurred.emit(f"{line} at program line {at_line}")
            self.jobState.emit("error")
            return
        self.errorOccurred.emit(line)

    def _pump_job(self) -> None:
        if not self._in_job:
            return
        while self._job_idx < len(self._job_lines):
            line = self._job_lines[self._job_idx]
            n = len(line.encode()) + 1
            if self._outstanding + n > self.RX_BUFFER:
                break
            self._write(line.encode() + b"\n")
            self._sent_lens.append(n)
            self._outstanding += n
            self._job_idx += 1
