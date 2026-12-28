# FarisCAM

[English](README.md) | **简体中文** | [العربية](README.ar.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md)

<img src="https://kboushi.github.io/fariscam/images/icon.png" width="120" alt="FarisCAM 图标">

FarisCAM 是一款 macOS 桌面 2D/3D CAD & CAM 应用，用于 CNC 板材切割与三维加工，使用 Python、PySide6、ezdxf、shapely 和 pyserial 构建。它把 DXF 图纸（例如碳纤维无人机机架板）变成干净、兼容 GRBL 的 G 代码：导入并预览图纸、识别轮廓、生成刀路、在板材上排版、仿真程序，并通过 USB 串口把程序发送给 GRBL / FluidNC 控制器。界面支持六种语言。

![FarisCAM 主窗口](https://kboushi.github.io/fariscam/screenshot.png)

**操作文档：** [kboushi.github.io/fariscam](https://kboushi.github.io/fariscam/) 是带截图的分步教程，支持六种语言。

## 功能

- **DXF 导入与轮廓识别：** LINE、CIRCLE、ARC、SPLINE 和 LWPOLYLINE 实体自动离散为折线（单位自动换算为毫米），并分类为外轮廓、孔、岛和开放线条。支持块（INSERT）展开，按图层识别角色（`POCKET*` 挖槽、`DRILL*` 钻孔、`DEFPOINTS` 与构造层忽略）；导入报告按图层列出闭合 / 开放 / 自相交数量，可勾选要导入的图层。自相交自动修复，小缺口自动闭合，单位缺失时明确提示换算。内置一块 90 × 70 mm 四轴机架板示例。
- **刀路引擎：** 用 shapely 偏移实现刀具半径补偿，顺铣，按每层下刀分层切割，直插或斜插（ramp）下刀，切线引刀 / 切出，外轮廓保留连接桥（tabs），型腔挖槽并保留孤岛，啄钻，先加工孔再加工外轮廓，加工特征之间按最近邻移动。连续直线段在弧公差内拟合为 G2/G3 圆弧输出。比刀具还小的孔会被跳过并给出警告。
- **G 代码导出与后处理：** 支持 GRBL 1.1 / FluidNC、LinuxCNC 和 Fanuc 子集（O 程序号、`%` 起止、G40 G49 G80、G28 回零），采用模态进给速度，每行只输出发生变化的字。多刀程序按刀具分组，段间用 `M0` 暂停提示手动换刀（或为带宏的固件输出 `Tn M6`），每次导出都会自动 lint。
- **多刀与工程文件：** 刀具表（T1 在 CAM 标签页设置，T2 起在刀具表中添加：直径、刃数、平底 / 球刀 / 钻头、刃长、伸出长度、刀柄直径，以及 ER11 / ER16 / ER20 / ER25 夹头或不用夹头），通切、挖槽、钻孔可分别选刀；`.fariscam` 工程文件保存 DXF 或示例、参数、刀具表、夹具与后处理，并提供最近工程菜单。
- **板材排版：** 在任意尺寸板材上做货架式排版，支持边距、间距、90° 旋转、份数和利用率显示；放不下的零件会明确提示。
- **工艺预设：** 内置 3 mm / 2 mm 碳纤维、3 mm 铝板、5 mm 亚克力预设；也可以保存自己的自定义预设。
- **仿真与检查：** 支持播放、暂停、单步、拖动进度、1×–300× 速度和实时刀具标记。检查项包括超出软限位、快速移动穿过工件、切到板材底面以下、空走、主轴未启动就切割，以及撞上矩形夹具 / 压板禁区。工艺提示会检查刀具伸出长度和切屑负载（对照所选材料给出建议进给），GRBL lint 会对不支持的指令给出带行号的告警。
- **3D CAD 建模：** 独立的 3D 工作区（视图 → 3D 工作区，⌘2），基于 0.5 mm 高度场内核的特征栈建模：拉伸、型腔（盲槽 / 通槽）、按草图裁剪、旋转（穹顶、圆锥、圆柱、锥台）、线性与圆周阵列、倒角、圆角、抽壳，草图支持矩形、圆、腰形槽、正多边形，可启用 / 排序 / 撤销 / 重做；内置 12 个 3D 示例零件，可导入 STL / OBJ 网格。可导出 STL、STEP AP214、OBJ 和截面 DXF；3D 视图支持旋转、平移、缩放、任意 Z 剖切、两点测距，以及着色、线框、半透明显示。
- **3D CAM：** 六种策略（2.5D 分层、开粗等高、开粗平行、精光平行、精光等高、精光投影），支持平底刀、球头刀、牛鼻刀，按残余高度自动步距、精加工余量，可选毛坯顶面。材料去除仿真实时显示已去除 / 残余 / 过切体积；3D 检查在 2D 检查之外新增快速移动穿毛坯、切到底面以下、过切模型表面，以及整支刀具装配的碰撞检查：刀刃、刀柄和所选 ER 夹头轮廓（ER11 / ER16 / ER20 / ER25）都会对照零件检查，报错时会给出不碰所需的最小伸出长度；3D 仿真中会画出夹头。3D 模型与 CAM 参数一并保存到 `.fariscam` 工程。
- **GRBL / FluidNC 联机控制：** 通过 USB 串口连接，按 GRBL 1.1 字符计数流控发送程序，实时显示机床状态、位置、进给和进度；支持暂停 / 继续、回零（$H）、XY 与 Z 清零、急停软复位和解锁（$X）。连接时会自动读取控制器信息（$I、$$），在机床页显示固件版本和真实行程（$130/$131/$132）；联机状态下仿真器的软限位检查会使用这个真实行程。
- **2D / 3D 界面分开：** 窗口顶部两个大标签（2D 板材切割 / 3D 建模与加工）切换工作区，每个工作区有自己的工具栏、检查器标签、强调色和状态栏徽章，板材切割和 3D 加工不会混在一起。
- **macOS 风格界面：** 浅色 / 深色外观跟随系统，采用奶油色、酒红色与金色的精致配色，并提供原生菜单栏。
- **六种界面语言：** 简体中文、English（英语）、العربية（阿拉伯语，从右到左排版）、Deutsch（德语）、Français（法语）、Español（西班牙语）。默认跟随 macOS 系统语言，不在支持的六种语言内时使用英语；可随时在「视图 → 语言」中手动切换，选择会被记住。

## 下载与安装

下载最新版本：[FarisCAM 0.4.0（Apple Silicon / arm64）](https://github.com/Kboushi/fariscam/releases/latest)。

安装包只有一个 DMG，安装窗口中的提示文字为英文。软件界面会自动跟随系统语言，也可以在「视图 → 语言」中切换。

1. 双击打开 `FarisCAM-0.4.0-arm64.dmg`。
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

工具栏的「示例零件 ▾」按钮可以直接在内置的 6 个示例之间切换（四轴机架板、蜂窝减重板、齿轮、机械臂连杆、六角桁架支架、开口扳手），不用自己找文件。在 3D 工作区里同一个按钮变成「3D 示例 ▾」，列出 12 个内置 3D 模型（示例板、阶梯台、法兰盘、塔台、六角螺母、L 形支架、圆碗、线轴、散热片、腰形槽连接板、星形旋钮、带法兰圆盖）；选 3D 示例会留在 3D 工作区，不会切回 2D，2D 示例也只在 2D 工作区出现。

发送到真实机床前，请先预览刀路并运行仿真。

## 项目结构

```text
src/fariscam/app.py        主窗口、对话框、菜单、语言切换
src/fariscam/geometry.py   DXF 读取、轮廓分类、示例零件
src/fariscam/examples.py   内置示例零件（6 个零件，可导出 DXF）
src/fariscam/examples3d.py   内置 3D 示例模型（12 个）
src/fariscam/cam.py        刀路引擎与 G 代码生成
src/fariscam/tools.py      刀具表与工序刀具分配
src/fariscam/post.py       后处理（GRBL、LinuxCNC、Fanuc）与导出检查
src/fariscam/project.py    .fariscam 工程文件与最近工程
src/fariscam/nest.py       板材排版
src/fariscam/presets.py    内置与自定义工艺预设
src/fariscam/sim.py        G 代码解析、回放数据与程序检查
src/fariscam/machine.py    GRBL 串口控制器
src/fariscam/solid.py     3D 特征内核、高度场、STL / OBJ / STEP / 截面导出
src/fariscam/cam3d.py     3D 刀路策略、3D 检查、材料去除仿真
src/fariscam/view3d.py    3D 视图（旋转、平移、缩放、剖切、测距）
src/fariscam/panel3d.py   3D 建模与 3D CAM 检查器面板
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
