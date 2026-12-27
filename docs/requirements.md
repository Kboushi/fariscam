# FarisCAM 需求文档（分阶段）

## 1. 产品定位

面向做无人机、机器人、设备板件（碳纤维板 / 铝板 / 亚克力）的创客与小团队。
macOS 桌面 app（PySide6），核心目标：

> **DXF 输入 → 可靠的二维切割 G-code → 仿真验证 → 直连机床加工**

主流程：导入 DXF → 检查分类 → 设工艺参数 → 刀路预览 → 导出 G-code → 仿真验证 → 联机加工

## 2. 分阶段需求

### Phase 1 几何导入与画布（已完成）

- P1-1 导入 DXF：LINE / CIRCLE / ARC / SPLINE / ELLIPSE / LWPOLYLINE / POLYLINE
- P1-2 单位自动换算为 mm（$INSUNITS）
- P1-3 曲线按容差离散为折线（0.05 mm）
- P1-4 自动分类：外轮廓 outer / 孔 hole / 岛 island / 开放线 open（包含关系）
- P1-5 CAD 风格画布：缩放、平移、适配视图、坐标网格与坐标轴
- P1-6 状态栏：尺寸、各类轮廓数量、鼠标实时坐标
- 验收：demo 板与测试 DXF 分类正确、显示正确

### Phase 2 刀路引擎与 G-code（已完成）

- P2-1 刀具半径补偿（外轮廓/岛外偏 r，孔内偏 r，shapely buffer）
- P2-2 顺铣方向：外轮廓逆时针、孔顺时针
- P2-3 分层下刀（step-down）与安全 Z 抬刀
- P2-4 桥位（Tab）：可设数量 / 宽度 / 留厚，末层切削自动抬刀让料
- P2-5 加工顺序：孔 → 岛/开放线 → 外轮廓，组内就近贪心，起点选最近点
- P2-6 太小无法进刀的孔跳过并给出警告
- P2-7 GRBL 兼容 G-code 输出：G21/G90/G17/G94、M3 S、G0/G1、模态省略
- P2-8 参数面板 + 实时刀路预览（绿切削 / 灰虚线空程）+ 导出 .nc
- 验收：demo 板 G-code 逐行语法校验通过；Z 层、桥位抬刀、外轮廓边界精确

### Phase 3 G-code 仿真器（已完成）

- P3-1 回读外部 .nc / .gcode 文件：支持 G0/G1/G2/G3、G21/G90/G20/G91、M3/M5/S/F
- P3-2 加工回放：按时间轴模拟刀位与材料去除，逐层查看切割效果
- P3-3 碰撞与越界检查：软限位（行程）、Z 越界、空程是否穿过工件、空切/过切提示
- P3-4 播放控制：播放/暂停、倍速、单步、进度条
- P3-5 加工统计：总时间、切削里程、空程里程（按 F/S 估算）
- 验收：能完整回放 Phase 2 输出文件；人为改坏的越界/撞刀文件能报警定位到行号

### Phase 4 联机加工（GRBL / FluidNC）（已完成）

- P4-1 串口选择与连接（自动识别/指定波特率）
- P4-2 程序流式发送（字符计数流控），带进度显示
- P4-3 实时状态：位置、进给、主轴转速、运行状态
- P4-4 急停（软复位）、暂停与恢复
- P4-5 回零、设置工作零点
- P4-6 连接时读取 `$I` / `$$`，显示固件版本与真实行程（`$130`/`$131`/`$132`），仿真软限位检查使用真实行程
- 验收：对接 GRBL 模拟器或真机完成一次完整切割

### Phase 5 排版与工艺库（已完成）

- P5-1 多零件自动排版（nesting）到给定板料尺寸，显示利用率
- P5-2 同板多零件共享桥位安排（每个零件外轮廓各自保留桥位，多零件同板时逐零件生效）
- P5-3 刀具/材料预设库（如：碳纤维 3 mm + ⌀3 刀 + 12000 rpm）
- 验收：3 个零件排版后出一份 G-code，利用率数字正确

实现说明：
- `nest.py`：按最外层轮廓拆分多零件 DXF；货架式（shelf）首次适配排布，支持边距/间距/90° 旋转；利用率 = 零件总面积 / 板料面积；对话框设置板料尺寸、边距、间距、份数、旋转，放不下的零件计数提示
- `presets.py`：内置 4 套预设（碳纤维 3 mm · ⌀3、碳纤维 2 mm · ⌀2、铝 3 mm · ⌀3、亚克力 5 mm · ⌀3），用户预设存 `~/Library/Application Support/FarisCAM/presets.json`；CAM 面板下拉切换、Save… 保存当前参数、✕ 删除自定义预设
- 排版结果直接进入刀路 → G-code → 仿真/联机链路，导出的文件名默认 `nested.nc`

### Phase 6 发布（已完成）

- P6-1 macOS 打包 DMG（PyInstaller，沿用 FarisPDF/FarisMC 方案）与应用图标
- P6-2 多语言界面（沿用既有 i18n 方案：默认英文 + zh/ar/de/fr/es）
- P6-3 README、示例 DXF、示例 G-code、文档
- P6-4 GitHub 开源发布 v0.1.0

实现说明：
- 应用图标：`packaging/make_icon.py` 用 QPainter 矢量绘制 1024×1024 `src/fariscam/assets/icon.png`（深蓝渐变圆角底、白色龙门机床、金色字母 A、薄荷绿刀具），`QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py` 可重新生成
- 多语言：`i18n.py` 六语言 104 个键（zh/en/ar/de/fr/es，与 FarisPDF 同一 `LANGUAGE_ORDER` 方案），`_STRINGS` 中每键对应六元组；阿拉伯语自动 RTL（应用与窗口布局方向）；默认跟随 macOS 系统语言（`system_language()`，不在六种语言内回退英语、不弹窗），在「视图 → 语言」手动选择后保存到 QSettings `FarisCAM/FarisCAM` 的 `ui/language` 并优先于系统语言；原生菜单栏 文件 / 视图（适应视图、语言子菜单）/ 帮助（关于）；所有界面文案、对话框、仿真问题提示（`Issue.key` + 参数，英文原文保留作回退）均随语言切换即时刷新
- 打包：`packaging/build_dmg.sh`（PyInstaller --windowed + iconutil + Gucci 风格 DMG 背景 + Finder 布局 + UDZO），产物 `dist/FarisCAM-0.1.0-arm64.dmg`（约 50 MB）；`packaging/安装说明.txt` 中文安装说明；已实测打包后的 app 首次启动弹出语言选择窗口
- 文档：`README.md` 英文 + zh/ar/de/fr/es 五种翻译（带语言切换栏与 `docs/screenshot.png` 真机截图）；`LICENSE` Apache-2.0；`examples/quad_plate.dxf`（90×70 mm 四轴机架板）与 `examples/quad_plate_cf3.nc`（碳纤维 3 mm 预设生成）
- 发布：GitHub 公开仓库 `Kboushi/fariscam`，tag `v0.1.0`，Release 附带 `FarisCAM-0.1.0-arm64.dmg`

## 3. 全局非功能需求

- **无硬件可验证**：仿真链路是底线，没有机床也能验证到完整流程
- **安全**：导出的 G-code 必须开头给安全 Z、结尾停主轴；仿真必须能拦越界与撞工件
- **性能**：参数调整后刀路重算 + 预览刷新 < 200 ms（demo 规模）
- **兼容**：GRBL 1.1 / FluidNC；文件 UTF-8、LF 换行
- **可测**：核心逻辑（geometry / cam / 仿真解析）与界面解耦，可无头脚本测试

## 4. 明确不做（边界）

- 三轴曲面 / 五轴等三维 CAM
- 自动工艺参数推荐（材料学问题，靠预设库解决）
- Windows / Linux 首发（代码不锁死即可）

## 5. 里程碑总览

| 阶段 | 内容 | 状态 |
|---|---|---|
| Phase 1 | 几何导入与画布 | 已完成 |
| Phase 2 | 刀路引擎与 G-code | 已完成 |
| Phase 3 | G-code 仿真器 | 已完成 |
| Phase 4 | 联机加工（GRBL/FluidNC） | 已完成 |
| Phase 5 | 排版与工艺库 | 已完成 |
| Phase 6 | 打包发布 | 已完成 |
