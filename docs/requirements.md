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

### Phase 7 刀路策略升级（已完成）

目标：从“直插 + 单圈轮廓”升级到接近专业 CAM 的 2.5D 策略

- P7-1 下刀方式：直插 plunge / 斜插 ramp（沿轮廓按 `ramp_angle` 渐降，短轮廓在一圈内降到层深）；不再从安全高度全程慢速扎下
- P7-2 引刀 / 切出：闭合轮廓从最长直线段中点切入，沿切线加 `lead_length` 引刀、切出线（长度限制在相邻直线段 45% 内，保证不碰壁）
- P7-3 挖槽 pocket：DXF 图层 `POCKET*` 的闭合轮廓做型腔清除——向内偏置刀半径后按 `pocket_stepover × 刀具直径` 生成同心环，由内向外、逐层清到 `pocket_depth`；型腔内其他图层的闭合轮廓当作孤岛保留
- P7-4 钻孔 drill：DXF 图层 `DRILL*` 的闭合轮廓按孔心啄钻（每啄 `drill_peck`，全抬式；GRBL 不支持 G81/G83，展开为 G0/G1，孔深 = `cut_depth`）
- P7-5 圆弧输出 G2/G3：按弦差 `arc_tolerance` 对同一 Z、同一进给的连续直线段拟合圆弧，输出 I/J 增量圆弧（超过 180° 自动拆弧；0 = 关闭，退回纯直线）
- P7-6 进给修正：切削移动显式带切削进给 F（此前轮廓移动沿用扎刀进给 F，是缺陷）；垂直扎刀/啄钻用 `plunge_rate`，斜插与轮廓用 `feed_rate`
- P7-7 预设与界面：工艺面板增加 下刀方式 / 斜坡角度 / 引刀长度 / 弧公差 / 挖槽深度 / 挖槽步距 / 啄钻深度，并入预设保存
- 验收：ramp 模式无长距离垂直慢速扎刀；小孔、挖槽、钻孔、圆弧程序通过 sim 解析与检查（无错误级问题）；G2/G3 回读圆弧半径误差 ≤ 弧公差；弧公差=0 时为纯 G0/G1

### Phase 8 DXF 导入健壮性（已完成）

- P8-1 块（INSERT/BLOCK）递归展开（应用平移 / 旋转 / 缩放 / 阵列）
- P8-2 按图层识别角色：`POCKET*` 挖槽、`DRILL*` 钻孔、`DEFPOINTS` / `CONSTRUCTION*` 默认忽略、其余切割
- P8-3 导入报告：按图层列出闭合 / 开放 / 自相交数量与角色，可勾选要导入的图层；TEXT / MTEXT / HATCH / 三维实体给出“已忽略 N 个”提示
- P8-4 轮廓修复：自相交用 buffer(0) 修复并计数；端点间距小于 `close_gap`（默认 0.05 mm）的开放线自动闭合（可选）并提示
- P8-5 单位提示：`$INSUNITS` 缺失 / 非毫米时在报告中明示采用的换算
- 验收：带块、多图层、带缺口/自相交的测试 DXF 导入后分类与角色正确，报告数字与实际一致

### Phase 9 碰撞与工艺校验（已完成）

- P9-1 夹具 / 压板：可添加矩形禁区（X0 Y0 X1 Y1 高度），刀具在低于该高度时进入禁区 → 错误并定位行号
- P9-2 刀具伸出长度 `stickout`：刀尖到夹头底部的长度；切深超过伸出 − 安全量，或夹头低于工件上表面 → 错误 / 告警
- P9-3 切屑负载：每刃进给 = 进给 / (转速 × 刃数)，对照材料预设的推荐区间，偏离给出建议进给 / 转速（hint）
- P9-4 GRBL 指令 lint：对 GRBL 1.1 不支持的指令（G81/G83、G41/G42、T/M6、G18/G19 等）给出明确告警与行号
- 实现说明：`sim.Fixture` + `check_program(..., fixtures, tool_radius)`（按刀半径外扩、每个夹具只报首次碰撞、计算低于夹具高度的线段部分）；`check_process(params)` 检查伸出与切屑负载（材料组 carbon / aluminium / acrylic / wood / pcb / generic，`CHIP_LOAD` 推荐每刃进给区间并给出边界进给）；`parse_gcode` 增加 GRBL lint（支持 G40 / G43.1 / G49 / G54–G59 / G61 / G80 / G91.1 / G94，告警 G41/G42、G43/G44、G73/G81/G82/G83/G98/G99、M6/T、G18/G19 及其他未识别 G 代码）；CAM 面板新增材料下拉、刃数、刀具伸出（mm）、夹具按钮（`FixtureDialog`）与实时工艺提示条
- 验收：越界 / 撞夹具 / 伸出不足 / 切屑负载异常的测试程序都能被定位到行号并给出正确级别

### Phase 10 多刀与后处理（已完成）

- P10-1 刀具表：名称、直径、刃数、类型（平底 / 球刀 / 钻头），增删改，随预设 / 工程保存
- P10-2 工序分配：通切 / 挖槽 / 钻孔各自选刀具；一次导出按刀具分组。GRBL 用 `M0` + 注释提示手动换刀；可选 `M6 Tn` 给支持换刀的控制器
- P10-3 后处理：GRBL 1.1 / FluidNC、LinuxCNC、Fanuc 子集（程序号 Oxxxx、% 起止、G40 G49 G80、G28 回零、换刀格式），导出前自动 lint
- P10-4 工程文件：`.fariscam` JSON 保存 / 打开（DXF 路径或示例 id、CamParams、后处理、夹具、刀具表），最近文件
- 验收：两把刀（通切 + 钻孔 / 挖槽）程序能被 sim 回放，换刀段有 M0 提示且无越界；三种后处理头尾符合各自语法
- 实现说明：`tools.py`（`Tool`、`normalize_tools`、`primary_tool`、`resolve_tools`；主面板刀具隐式 T1，刀具表编号从 T2 起）；`cam.ToolSection` 与 `generate_toolpath` 按刀具分组输出（组内顺序 钻孔 → 挖槽 → 通切，分段间共享 Z 状态，非主刀自动替换直径 / 刃数）；`post.py` 提供 GRBL / LinuxCNC / Fanuc 三种后处理与 `lint_export`（GRBL lint + 各后处理语法不变量：%、O 程序号、G40 G49 G80、G28、T n M6、M2/M30），单刀 GRBL 输出与原格式逐字一致；`project.py` 读写 `.fariscam` JSON 并维护最近工程列表（最多 8 个）；CAM 面板新增 Cut / Pocket / Drill 刀具选择、`Tools…`（`ToolDialog`）、`Fixtures…`、后处理下拉、Fanuc 程序号、GRBL `Tn M6` 选项；菜单栏新增 Open Project / Save Project / Recent

### Phase 11 3D CAD 建模基础（已完成）

定位：在 FarisCAM 内做“能直接出 2.5D / 3D 刀路的中等复杂度零件建模”，而不是替代 SolidWorks / Fusion

- P11-1 草图：矩形、圆、槽、多边形内置图元，偏移（`Sketch.offset`）；DXF 轮廓直接作为草图未做（DXF 截面导出可作反向参考）；约束（可选）未做
- P11-2 特征：拉伸 extrude、切除 pocket（盲孔 / 通孔 / 超深自动贯通）、旋转 revolve（dome / cone / cylinder / taper 轮廓或自定义 (r, z) 母线）、阵列（线性 / 环形）、倒角 chamfer、圆角 fillet
- P11-3 布尔：并（拉伸 / 旋转叠加）、交（Trim to sketch，只保留草图范围内的实体）、差（pocket / 超深切除）；壳体 shell 薄壁
- P11-4 文件：导出 STL / OBJ / STEP (AP214，FACETED_BREP + CLOSED_SHELL) / DXF 截面（SECTION 图层闭合 LWPOLYLINE）；导入 STL / OBJ 网格作为 mesh 特征
- P11-5 三维视图：面 / 边 / 半透明三种显示、任意高度剖切并显示截面线、点击两点测距（ΔX / ΔY / ΔZ / 直线距离）、特征列表增删改排序启用 / 停用、撤销 / 重做栈
- 实现说明：`solid.py` 为内核——参数化特征栈（`Model3D(features, cell)`）求值为高度场 `ZMap(top, bot)` + 三角网格 `Mesh`（贪婪合并网格，`mesh_from_zmap`）；特征按类型作用于高度场：矩形 / 圆 / 槽 / 多边形草图遮罩，extrude 并集取高，pocket 盲孔下压、深度超过材料或 through 则置空（nan），intersect 只保留草图遮罩内单元，revolve 以 (r, z) 母线绕中心轴求最高点，chamfer / fillet 用边界距离场 `_boundary_distance` 修形，shell 把内部列顶降到 `bot + thickness`、薄于壁厚处穿透，pattern 用 `_transform_feature` 复制 child（嵌套 pattern 取其子级），mesh 用 `_raster_mesh` 由三角网格栅格化；`ModelHistory` 维护撤销 / 重做栈；`demo_model(cell=0.5)` 内置示例件 demo_plate（60×40 底板、挖槽、通孔、旋转圆顶，高约 9 mm）；`section_loops` 提取截面闭环，`write_stl` / `write_obj` / `write_step_ap214` / `read_stl` / `read_obj` / `read_mesh` 负责文件；`view3d.py` 为软件渲染三维视图（`View3D`：轨道旋转 / 平移 / 缩放、Z 缓冲面渲染 + 边线、半透明、剖切、拖拽测距、刀路 / 仿真毛坯叠加绘制）；`panel3d.py` 为 Inspector 的 3D 面板（模型特征列表、添加特征表单随操作类型切换可见行、导出按钮、视图控制、3D CAM 参数）；`app.py` 用 `QStackedWidget` 切换 2D / 3D 工作区（View → 2D Workspace ⌘1 / 3D Workspace ⌘2），3D 视图作为新的中心控件；`project.py` 支持 `.fariscam` 保存模型 / 3D CAM 参数 / 当前工作区（mesh 特征按 `mesh_path` 原路径恢复）；`theme.py` 增加列表控件样式；`pyproject.toml` 增加 numpy 依赖
- 验收：`/tmp/fariscam_phase11_test.py` 全绿——草图面积 / 偏移、拉伸 12000 mm³、盲孔 11600、通孔镂空、四种旋转轮廓（圆柱体积与 πr²h 偏差 < 6%）、交集 6000 且 X 不超过草图范围、倒角 / 圆角 / 壳体（壳体 3184 = 12000 − 58×38×4 且底面壁厚 1）、线性阵列 160 / 环形阵列 191；撤销重做；STL / OBJ 往返三角数一致、STEP 含 ISO-10303-21 / FACETED_BREP / CLOSED_SHELL、截面 DXF 图层 SECTION 且闭合；mesh 特征与 dict 往返；View3D 三种显示模式渲染结果互不相同、剖切环、点选命中、测距文本格式；MainWindow 3D 面板逐项添加 8 种特征、无选择时提示、排序 / 删除 / 切换启用、撤销重做、显示 / 测距 / 剖切控件、六语言切换；3D 工程、2D+3D 混合工程、mesh 特征工程保存打开往返

### Phase 12 3D CAM（已完成）

- P12-1 2.5D 策略：`layers` 按高度场分层，逐层生成 2D 挖槽 / 轮廓式路径（平底刀）；支持 `stock_top` 高于模型顶面时的分层起点
- P12-2 3D 粗加工：`rough_waterline` 分层等高粗切、`rough_parallel` 平行粗切，按 `allowance` 预留精加工余量
- P12-3 3D 精加工：`finish_parallel` 平行精加工、`finish_waterline` 等高精加工、`finish_project` 投影精加工；刀具 `flat` 平底 / `ball` 球刀 / `bull` 圆鼻刀（`corner_radius`，0 = 半半径自动）；`stepover > 0` 直接指定，`stepover = 0` 时由残高 `scallop` 自动计算步距（球刀 / 圆鼻刀按弦长公式 `2·√(2·rc·s − s²)`，平底刀取 0.6 倍直径）
- P12-4 三维碰撞：`check_3d` 在 `check_program`（越界、夹具、工艺提示）基础上扩展——快速移动低于毛坯顶面且穿过工件（rapid_stock）、切削低于模型底面（below_bottom 告警）、刀尖切入零件表面（overcut，容差 max(0.05, 0.3·cell)）、夹头 / 刀杆（`stickout` + `holder_radius`）碰撞（holder）、夹具（按刀半径外扩）碰撞（fixture），均带 G-code 行号
- P12-5 3D 仿真：`StockSim` 按程序时间增量去除毛坯（离散采样 + 刀具轮廓高度 `cutter_height`，可前进 / 回退 / 随机拖动且结果确定一致），`View3D` 叠加显示剩余毛坯网格与当前刀位，实时输出已去除体积 / 残料体积 / 过切体积指标
- P12-6 输出：STL / OBJ（Phase 11 导出）已具备；3D 打印切片（可选）未做
- 实现说明：`cam3d.py` 为核心——`Cam3DParams(mode, tool_kind, corner_radius, z_step, stepover, scallop, allowance, path_step, direction, stock_top)`、`Cutter`（`from_params` 兼容 2D 参数里的刀具直径）、`cutter_height(d, radius, corner_radius)` 刀具轮廓高度、`auto_stepover`、`offset_surface`（按刀具轮廓对高度场做避让偏置）、`generate_toolpath_3d(zmap, params, p3, cutter)` 输出 `Toolpath`（G-code Z = 模型 Z − 毛坯高度 H，H 默认取模型最高点，`stock_top` 更大时取 `stock_top`）；粗加工与 `layers` 复用 Phase 7 的 `_emit_clearing` / `_emit_raster`，精加工用 `_densify_run` 自适应加密；`check_3d(prog, zmap, cutter, stock_top, fixtures, stickout, holder_radius, travel, overcut_tol)`；`StockSim(prog, zmap, cutter, stock_top)` 提供 `total_time` / `set_time` / `reset` / `current_zmap` / `metrics`；面板 3D CAM 区含模式、刀具、圆角半径、Z 步距、步距、残高、余量、路径步长、走刀方向、毛坯顶面、生成 / 仿真 / 导出按钮与信息行；`app.py` 中 `generate_3d` / `simulate_3d` / `_export_gcode_3d` 走 3D 程序链路：`_height3d` 记录当前刀路使用的毛坯高度并统一传给生成器、检查、仿真与视图，模型一改即清空 3D 程序并在面板提示；3D 仿真指标显示在面板信息行（用时 / 已去除 / 残留 / 过切）
- 验收：`/tmp/fariscam_phase12_test.py` 全绿——刀具轮廓高度与自动步距公式；6 种策略 × 3 种刀具（18 组合）均生成非空刀路、Z 在 [−H, safe_z] 内、X/Y 不超出毛坯范围、转 G-code 后 `check_3d` 无 error；球刀 / 圆鼻刀 / 平底刀走刀长度不同；`stock_top` 抬高起始层且检查 / 仿真一致；负向用例覆盖过切、快速穿件、夹头碰撞（短伸出报、长伸出不报）、夹具碰撞（近报、远不报）、软限位、切到底面以下；`StockSim` 回退重放一致、最终毛坯与重新仿真一致、去除量单调增、残料递减、过切体积 ≤ 体积 2%、reset 复原；UI 全流程（逐模式生成、仿真无 error 且指标随拖动刷新、改模型清程序、STL / STEP / OBJ / 截面 DXF / G-code 导出、工作区切换保持状态、工程保存打开往返重新生成仿真、六语言）；`/tmp/fc_cam3d_t.py`、`/tmp/fc_cam3d_m.py`、`/tmp/fc_cam3d_neg.py`、`/tmp/fc_view3d.py` 及 Phase 5–11 全部回归通过；发布：版本升至 `0.2.0`，tag `v0.2.0`，Release 附带 `FarisCAM-0.2.0-arm64.dmg`

## 3. 全局非功能需求

- **无硬件可验证**：仿真链路是底线，没有机床也能验证到完整流程
- **安全**：导出的 G-code 必须开头给安全 Z、结尾停主轴；仿真必须能拦越界与撞工件
- **性能**：参数调整后刀路重算 + 预览刷新 < 200 ms（demo 规模）
- **兼容**：GRBL 1.1 / FluidNC；文件 UTF-8、LF 换行
- **可测**：核心逻辑（geometry / cam / 仿真解析）与界面解耦，可无头脚本测试

## 4. 明确不做（边界）

- 五轴 / 车铣复合
- 自动工艺参数推荐（材料学问题，靠预设库解决）
- Windows / Linux 首发（代码不锁死即可）
- NURBS / 自由曲面的 B-rep 实体内核（3D 建模与 CAM 基于高度场 + 特征栈：不支持悬垂、倒扣和内部空腔，适合凸台 / 型腔 / 孔 / 旋转体类零件）
- 3D 打印切片（可选）

## 5. 里程碑总览

| 阶段 | 内容 | 状态 |
|---|---|---|
| Phase 1 | 几何导入与画布 | 已完成 |
| Phase 2 | 刀路引擎与 G-code | 已完成 |
| Phase 3 | G-code 仿真器 | 已完成 |
| Phase 4 | 联机加工（GRBL/FluidNC） | 已完成 |
| Phase 5 | 排版与工艺库 | 已完成 |
| Phase 6 | 打包发布 | 已完成 |
| Phase 7 | 刀路策略升级 | 已完成 |
| Phase 8 | DXF 导入健壮性 | 已完成 |
| Phase 9 | 碰撞与工艺校验 | 已完成 |
| Phase 10 | 多刀与后处理 | 已完成 |
| Phase 11 | 3D CAD 建模基础 | 已完成 |
| Phase 12 | 3D CAM | 已完成 |
