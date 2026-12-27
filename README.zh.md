# FarisCAM

[English](README.md) | **简体中文** | [العربية](README.ar.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md)

<img src="src/fariscam/assets/icon.png" width="120" alt="FarisCAM 图标">

FarisCAM 是一款 macOS 桌面 2D CAM 应用，用于 CNC 板材切割，使用 Python、PySide6、ezdxf、shapely 和 pyserial 构建。它把 DXF 图纸（例如碳纤维无人机机架板）变成干净、兼容 GRBL 的 G 代码：导入并预览图纸、识别轮廓、生成刀路、在板材上排版、仿真程序，并通过 USB 串口把程序发送给 GRBL / FluidNC 控制器。界面支持六种语言。

![FarisCAM 主窗口](https://github.com/user-attachments/assets/ce3b2cd6-e5ed-47d3-a762-1fec2a5d0c45)

**操作文档：** [kboushi.github.io/fariscam](https://kboushi.github.io/fariscam/) 是带截图的分步教程，支持六种语言。

## 功能

- **DXF 导入与轮廓识别：** LINE、CIRCLE、ARC、SPLINE 和 LWPOLYLINE 实体自动离散为折线（单位自动换算为毫米），并分类为外轮廓、孔、岛和开放线条。内置一块 90 × 70 mm 四轴机架板示例。
- **刀路引擎：** 用 shapely 偏移实现刀具半径补偿，顺铣，按每层下刀分层切割，外轮廓保留连接桥（tabs），先加工孔再加工外轮廓，加工特征之间按最近邻移动。比刀具还小的孔会被跳过并给出警告。
- **G 代码导出：** 兼容 GRBL 的输出（G21、G90、G17、G94、M3/M5/M30），采用模态进给速度，每行只输出发生变化的字。
- **板材排版：** 在任意尺寸板材上做货架式排版，支持边距、间距、90° 旋转、份数和利用率显示；放不下的零件会明确提示。
- **工艺预设：** 内置 3 mm / 2 mm 碳纤维、3 mm 铝板、5 mm 亚克力预设；也可以保存自己的自定义预设。
- **仿真与检查：** 支持播放、暂停、单步、拖动进度、1×–300× 速度和实时刀具标记。检查项包括超出软限位、快速移动穿过工件、切到板材底面以下、空走，以及主轴未启动就切割。
- **GRBL / FluidNC 联机控制：** 通过 USB 串口连接，按 GRBL 1.1 字符计数流控发送程序，实时显示机床状态、位置、进给和进度；支持暂停 / 继续、回零（$H）、XY 与 Z 清零、急停软复位和解锁（$X）。连接时会自动读取控制器信息（$I、$$），在机床页显示固件版本和真实行程（$130/$131/$132）；联机状态下仿真器的软限位检查会使用这个真实行程。
- **macOS 风格界面：** 浅色 / 深色外观跟随系统，采用奶油色、酒红色与金色的精致配色，并提供原生菜单栏。
- **六种界面语言：** 简体中文、English（英语）、العربية（阿拉伯语，从右到左排版）、Deutsch（德语）、Français（法语）、Español（西班牙语）。默认跟随 macOS 系统语言，不在支持的六种语言内时使用英语；可随时在「视图 → 语言」中手动切换，选择会被记住。

## 下载与安装

下载最新版本：[FarisCAM 0.1.0（Apple Silicon / arm64）](https://github.com/Kboushi/fariscam/releases/latest)。

安装包只有一个 DMG，安装窗口中的提示文字为英文。软件界面会自动跟随系统语言，也可以在「视图 → 语言」中切换。

1. 双击打开 `FarisCAM-0.1.0-arm64.dmg`。
2. 把 **FarisCAM** 拖进 **Applications** 文件夹，然后推出磁盘映像。
3. 从「启动台」或「应用程序」打开 FarisCAM。界面默认跟随系统语言（不支持的系统语言使用英语），可随时在「视图 → 语言」中更改。

如果 macOS 弹出「Apple 无法验证“FarisCAM”是否包含恶意软件…」之类的提示，请点 **Done**，不要点 **Move to Trash**。这是因为应用只做了临时签名、未经过 Apple 公证，并不是检测到病毒。把 FarisCAM 放进「应用程序」后，在终端执行下面的命令去掉隔离标记，再重新打开应用即可：

```bash
xattr -dr com.apple.quarantine /Applications/FarisCAM.app
```

需要 Apple 芯片（M1/M2/M3/M4，arm64）的 Mac。

## 从源码构建

```bash
uv sync
uv run fariscam
./packaging/build_dmg.sh
```

`uv` 会按照 `.python-version` 自动使用 Python 3.15。构建脚本会生成 `dist/FarisCAM-<version>-arm64.dmg`。重新生成应用图标：

```bash
QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py
```

## 示例

- `examples/quad_plate.dxf` —— 90 × 70 mm 四轴机架板（1 个外轮廓、7 个孔）。
- `examples/quad_plate_cf3.nc` —— 用「Carbon fibre 3 mm · ⌀3」预设从该 DXF 生成的 G 代码。
- `examples/honeycomb.dxf` —— 160 × 100 mm 蜂窝减重板（90 个六边形减重孔）。
- `examples/gear.dxf` —— 14 齿直齿轮，带中心孔和 5 个减重孔。
- `examples/robot_arm.dxf` —— 180 × 44 mm 机械臂连杆，两端大孔 + 螺栓孔圈。
- `examples/truss.dxf` —— 147 × 170 mm 六角桁架支架，6 个圆角三角减重孔。
- `examples/wrench.dxf` —— 187 × 46 mm 开口扳手。

工具栏的「示例零件 ▾」按钮可以直接在内置的 6 个示例之间切换（四轴机架板、蜂窝减重板、齿轮、机械臂连杆、六角桁架支架、开口扳手），不用自己找文件。

发送到真实机床前，请先预览刀路并运行仿真。

## 项目结构

```text
src/fariscam/app.py        主窗口、对话框、菜单、语言切换
src/fariscam/geometry.py   DXF 读取、轮廓分类、示例零件
src/fariscam/examples.py   内置示例零件（6 个零件，可导出 DXF）
src/fariscam/cam.py        刀路引擎与 G 代码生成
src/fariscam/nest.py       板材排版
src/fariscam/presets.py    内置与自定义工艺预设
src/fariscam/sim.py        G 代码解析、回放数据与程序检查
src/fariscam/machine.py    GRBL 串口控制器
src/fariscam/canvas.py     CAD 风格画布
src/fariscam/theme.py      macOS 风格浅色 / 深色主题
src/fariscam/i18n.py       六种语言翻译
src/fariscam/assets/       应用图标
packaging/                 DMG 构建脚本与安装说明
examples/                  示例 DXF 与 G 代码
docs/                      操作文档网站（GitHub Pages；英文首页为 docs/index.html）
docs/requirements.md       分阶段需求文档
tools/export_examples.py   把内置示例导出为 examples/*.dxf
tools/docs_site/           操作文档网站生成脚本
```

## 隐私

FarisCAM 完全在本地运行。只有在你点击「连接」时才会打开串口，不会向任何地方上传数据。自定义预设保存在 `~/Library/Application Support/FarisCAM/presets.json`；界面设置保存在 `~/Library/Preferences/com.fariscam.FarisCAM.plist`。

## 许可证

Copyright © 2026 Kboushi。

基于 [Apache License 2.0](LICENSE) 授权。
