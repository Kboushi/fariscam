UI = {
    "meta_description": "FarisCAM macOS 桌面 2D/3D CAD & CAM 应用操作文档：按功能分章的图文教程，使用英文界面截图和分步操作说明。",
    "brand_sub": "操作文档",
    "nav_aria": "切换目录",
    "quick": "快速开始",
    "groups": {
        "start": "开始",
        "workflow": "核心流程",
        "run": "检查与加工",
        "threed": "3D CAD 与 CAM",
        "reference": "设置与参考",
    },
    "footer": "FarisCAM 操作文档 · 适用于 FarisCAM v0.4.0 · 截图使用英文界面",
    "back": "← 返回",
    "next": "下一章 →",
    "home": "文档首页",
    "hero_eyebrow": "FARISCAM v0.4.0 · 操作文档",
    "hero_title": "FarisCAM 操作文档",
    "hero_p": "FarisCAM 是一款 macOS 桌面 2D/3D CAD & CAM 应用，用于 CNC 板材切割与三维加工。本手册分为 11 章，每章独立成页、逐节讲解，配合界面截图，带你从一张 DXF 图纸一步步走到经过验证的 G 代码文件——如果你有 GRBL / FluidNC 雕刻机，还能直接联机加工：先做什么、下一步做什么，一目了然。",
    "hero_tags": [
        "DXF 导入与轮廓识别",
        "刀路与工艺预设",
        "板材排版",
        "兼容 GRBL 的 G 代码导出",
        "仿真与程序检查",
        "GRBL / FluidNC 联机控制",
        "3D 建模与 3D CAM",
        "六种界面语言",
    ],
    "hero_img_alt": "FarisCAM 主界面总览，带 7 处编号标注",
    "hero_caption": "<b>主界面总览</b>：图中 7 个编号依次对应工具栏、画布、检查器标签页、预设与参数面板、刀路预览开关与导出按钮、仿真面板和状态栏（详见「界面总览与快速开始」）。",
    "meta_note": "<b>关于截图与名称</b>：本指南以中文编写，所有截图使用 FarisCAM 的<b>英文界面</b>（View → Language → English）。正文中的界面名称按应用里的英文原样书写，例如 \"Open DXF…\"，方便你对照截图操作。点击任意截图可以放大查看。",
    "start_heading": "从这里开始",
    "start_steps": [
        "<strong>打开图纸或使用示例零件</strong>：FarisCAM 启动后会自动载入内置的 90 × 70 mm 四轴机架板并立即生成刀路。点击「Open DXF…」（<kbd>⌘O</kbd>）载入你自己的图纸，或用「Demo part」回到示例零件。",
        "<strong>选择工艺预设</strong>：在右侧检查器的 <strong>CAM</strong> 标签页里选择内置预设（例如「Carbon fibre 3 mm · ⌀3」），或手动调整刀具直径、切深、分层下刀、进给和桥位。刀路预览会随修改实时刷新。",
        "<strong>导出 G 代码</strong>：点击「Export G-code…」（<kbd>⌘S</kbd>）保存为 <code>.nc</code> 文件。这个文件就是机器实际读取的程序。",
        "<strong>仿真并检查</strong>：点击「Simulate G-code…」打开刚导出的文件，按播放键回放，并查看自动检查结果。上真机前先解决所有 ✖ 错误。",
        "<strong>可选：排版与上机加工</strong>：「Nest…」可以把零件复制排满一张板；<strong>Machine</strong> 标签页通过 USB 连接 GRBL / FluidNC 控制器并发送任务。",
    ],
    "browse_heading": "按功能浏览",
    "appendix_num": "附录",
    "appendix_title": "菜单栏一览",
    "appendix_desc": "File / View / Help 三个菜单的全部条目，以及工具栏按钮和快捷键。",
    "site_title_suffix": "FarisCAM 操作文档",
}

CHAPTERS = {}

CHAPTERS["overview"] = {
    "title": "界面总览与快速开始",
    "summary": "认识主窗口的 7 个主要区域、工具栏和三个菜单，并用五分钟完成第一份 G 代码文件。",
    "lead": "本章先带你认识 FarisCAM 的主界面：7 个编号区域分别做什么、三个菜单和工具栏里有什么，以及如何用几分钟完成「打开图纸 → 检查刀路 → 导出 G 代码 → 仿真」的完整流程。",
    "body": """
    <h2 id="what">1. FarisCAM 能做什么、不能做什么</h2>
    <p>FarisCAM 是一款面向平板切割（碳纤维、铝板、亚克力等）的 <strong>2D CAM</strong> 工具：它读取 DXF 格式的图纸，算出刀具沿每条轮廓行走的路径，并输出 CNC 雕刻机可运行的 <strong>GRBL 兼容 G 代码</strong>。完整流程如下：</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>步骤</th><th>发生了什么</th><th>在 FarisCAM 里的位置</th></tr></thead>
        <tbody>
          <tr><td>1. 读入图纸</td><td>读取 DXF 文件，把每条闭合环分类为外轮廓、孔或岛</td><td><code>Open DXF…</code>（<kbd>⌘O</kbd>）或内置 <code>Demo part</code></td></tr>
          <tr><td>2. 生成刀路</td><td>对每条轮廓计算刀具半径补偿、分层下刀和桥位</td><td>右侧 <strong>Inspector → CAM</strong>，画布实时预览</td></tr>
          <tr><td>3. 输出 G 代码</td><td>把刀路写成 GRBL 方言的 <code>.nc</code> 文件</td><td><code>Export G-code…</code>（<kbd>⌘S</kbd>）</td></tr>
          <tr><td>4. 验证</td><td>回放任意 <code>.nc</code> 文件，检查碰撞、越界和空切</td><td><code>Simulate G-code…</code> 与底部仿真面板</td></tr>
          <tr><td>5. 上机加工</td><td>通过 USB 串口把任务发送给 GRBL / FluidNC 控制器</td><td>右侧 <strong>Inspector → Machine</strong>（可选，没有机器也能完成前四步）</td></tr>
        </tbody>
      </table>
    </div>
    <div class="note">
      <span class="tag">说明</span>FarisCAM 不是 CAD 绘图软件，它不负责画图。请在常用 CAD 软件（Fusion 360、FreeCAD、AutoCAD、LightBurn 等）里画好零件，导出 DXF，再在这里打开。第 1–4 步完全不需要连接雕刻机，只有第 5 步需要硬件。
    </div>

    <h2 id="layout">2. 主界面一览</h2>
    <p>FarisCAM 只有一个主窗口，分为四个区域：顶部是工作区标签栏和工具栏，左侧是画布，右侧是检查器（Inspector），底部是仿真面板（Simulation）。左上角两个大标签——<strong>2D 板材切割</strong> 和 <strong>3D 建模与加工</strong>——用于在 2D 工作区和 3D 工作区之间切换，每个工作区都有各自的工具栏和检查器标签。截图中的编号与下表一一对应。</p>

    <figure class="shot">
      <img src="{{P}}images/interface-overview.png" alt="FarisCAM 主界面总览，带 7 处编号标注">
      <figcaption><b>图 1-1</b>　主界面总览：编号 1–7 依次对应下表中的区域（英文界面，已载入示例零件）</figcaption>
    </figure>

    <div class="table-wrap">
      <table>
        <thead><tr><th>编号</th><th>区域</th><th>英文界面名称</th><th>作用</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>工作区标签与工具栏</td><td>2D 板材切割 / 3D 建模与加工，以及 Open DXF… / Demo part / Fit view / Nest… / Export G-code… / Simulate G-code…</td><td>两个大标签切换工作区。2D 工具栏包含下表的六个操作；3D 工作区显示更短的工具栏（3D 示例、适应视图、导出 G 代码、仿真 G 代码），并隐藏仅 2D 使用的「打开 DXF」「排版」。</td></tr>
          <tr><td>2</td><td>画布</td><td>—</td><td>CAD 风格的深色画布：显示零件轮廓和薄荷绿色的刀路。滚轮缩放、按住拖动平移、按 <kbd>F</kbd> 适应窗口。外轮廓为金色、孔为珊瑚色、岛为绿色、开放线为琥珀色；灰色虚线是快速空程。</td></tr>
          <tr><td>3</td><td>检查器标签</td><td>Inspector → CAM / Machine（2D）· Machine / 3D（3D）</td><td>右侧停靠面板。在 2D 工作区有两个标签：<strong>CAM</strong> 管理工艺参数和预设，<strong>Machine</strong> 负责连接控制器；切到 3D 工作区后 CAM 标签隐藏，<strong>3D</strong> 标签与 <strong>Machine</strong> 并列显示。</td></tr>
          <tr><td>4</td><td>预设与参数面板</td><td>Preset 下拉框 / Save… / ✕ / 参数输入框</td><td><strong>CAM</strong> 标签页：先选内置或自定义预设，再微调刀具直径、切深、分层下刀、进给、主轴转速、安全 Z 和桥位。刀路会立即重算。</td></tr>
          <tr><td>5</td><td>预览开关与导出</td><td>Show toolpath preview / Export G-code…</td><td>复选框开关画布上的实时刀路叠加层；酒红色的 <strong>Export G-code…</strong> 按钮把当前零件和参数保存为 <code>.nc</code> 文件。</td></tr>
          <tr><td>6</td><td>仿真面板</td><td>Simulation</td><td>底部回放栏，用于已载入的 G 代码程序：Restart、Play / Pause、Next move、进度条、已用/总时间、Z 读数、倍速（1×–300×）以及自动检查结果。</td></tr>
          <tr><td>7</td><td>状态栏</td><td>—</td><td>最左侧是工作区色块（酒红色「2D 板材切割」或金色「3D 建模与加工」）。旁边显示当前零件或排版结果的摘要（尺寸、轮廓数量、切削总长），或短暂的操作提示，例如 \"Saved …\"。右侧实时显示鼠标坐标（毫米）。</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="toolbar">3. 工具栏按钮</h2>
    <p>下表是 <strong>2D</strong> 工作区的工具栏按钮；<strong>3D</strong> 工作区有自己更短的工具栏：<code>3D 示例 ▾</code>、<code>适应视图</code>、<code>导出 G 代码…</code> 和 <code>仿真 G 代码…</code>（「打开 DXF」和「排版」只在 2D 工作区出现）。</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>按钮</th><th>快捷键</th><th>作用</th></tr></thead>
        <tbody>
          <tr><td>Open DXF…</td><td><kbd>⌘O</kbd></td><td>打开文件对话框载入 <code>.dxf</code> 图纸，自动换算为毫米并识别每条轮廓。成功后状态栏显示尺寸和各类轮廓数量。</td></tr>
          <tr><td>Demo part</td><td>—</td><td>重新载入内置的 90 × 70 mm 四轴机架板（1 条外轮廓、7 个孔），随时可以回到这个已知正常的示例。</td></tr>
          <tr><td>Fit view</td><td><kbd>F</kbd></td><td>缩放或平移后，把整个零件（或载入的 G 代码程序）重新适配到画布中。</td></tr>
          <tr><td>Nest…</td><td>—</td><td>打开排版对话框，把当前零件的多份拷贝排到指定尺寸的板材上，见<a href="nest.html">板材排版</a>。</td></tr>
          <tr><td>Export G-code…</td><td><kbd>⌘S</kbd></td><td>按当前参数生成刀路并保存为 GRBL 兼容的 <code>.nc</code> 文件，见<a href="export.html">导出 G 代码</a>。</td></tr>
          <tr><td>Simulate G-code…</td><td>—</td><td>在仿真器中打开 <code>.nc</code> / <code>.gcode</code> 文件：回放、刀具标记和自动检查，见<a href="simulate.html">仿真与检查</a>。</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="menus">4. 菜单栏一览</h2>
    <p>FarisCAM 使用 macOS 屏幕顶部的原生菜单栏（不在窗口内部）：</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>菜单</th><th>条目</th><th>说明</th></tr></thead>
        <tbody>
          <tr><td>File</td><td>Open DXF…（<kbd>⌘O</kbd>）· Open project…（<kbd>⌘⇧O</kbd>）· Recent projects · Save project…（<kbd>⌘⇧S</kbd>）· Export G-code…（<kbd>⌘S</kbd>）· Simulate G-code… · Run G-code on machine… · Quit FarisCAM（<kbd>⌘Q</kbd>）</td><td>所有与文件和任务有关的操作；「Run G-code on machine…」需要先在 Machine 标签页连接机器。</td></tr>
          <tr><td>View</td><td>2D 工作区（<kbd>⌘1</kbd>）· 3D 工作区（<kbd>⌘2</kbd>）· Fit view（<kbd>F</kbd>）· Language → 简体中文 / English / العربية / Deutsch / Français / Español</td><td>切换语言后整个界面立即刷新（阿拉伯语自动切换为从右到左排版），并记住选择，下次启动继续使用。两个工作区菜单项与窗口顶部的大标签等效。</td></tr>
          <tr><td>Help</td><td>About FarisCAM</td><td>显示应用名称和版本号。</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="quickstart">5. 五分钟完成第一个零件</h2>
    <p>下面只用内置示例零件和示例 G 代码文件走一遍完整流程，不需要连接机器：</p>
    <ol class="steps">
      <li><strong>启动 FarisCAM</strong>：示例板已经载入，金色外轮廓、珊瑚色孔和薄荷绿刀路一目了然。首次启动时界面自动跟随 macOS 系统语言（不在支持的六种语言内则用英文）；随时可以在 <strong>View → Language</strong> 中切换。</li>
      <li><strong>熟悉画布</strong>：滚轮缩放，按住鼠标左键拖动平移，按 <kbd>F</kbd>（或「Fit view」）适应窗口。右下角显示光标坐标。</li>
      <li><strong>试试预设</strong>：在右侧 <strong>CAM</strong> 标签页把预设下拉框从「Carbon fibre 3 mm · ⌀3」换成「Aluminium 3 mm · ⌀3」——进给和每层下刀量随之改变，预览立即重算。再换回「Carbon fibre 3 mm · ⌀3」，或直接修改任意数值框观察效果。</li>
      <li><strong>打开图纸（可选）</strong>：点击 <code>Open DXF…</code>（<kbd>⌘O</kbd>），选择仓库里的 <code>examples/quad_plate.dxf</code>——它和示例零件是同一个零件，只是来自真实的 DXF 文件。</li>
      <li><strong>导出 G 代码</strong>：点击 <code>Export G-code…</code>（<kbd>⌘S</kbd>），保留默认文件名 <code>quad_plate.nc</code> 并保存。状态栏提示 \"Saved …\"，这个文件就是最终成品。</li>
      <li><strong>仿真</strong>：点击 <code>Simulate G-code…</code>，选择刚保存的文件（或仓库自带的 <code>examples/quad_plate_cf3.nc</code>）。在底部 Simulation 面板以 25× 速度按 ▶，看刀具标记沿每一条刀路走完；下方应提示「✓ No issues」。</li>
      <li><strong>上机（有机器才做）</strong>：用 USB 接上 GRBL / FluidNC 控制器，打开 <strong>Inspector → Machine</strong>，选择端口并点击 <strong>Connect</strong>，然后点 <strong>Run G-code on machine…</strong> 选择导出的 <code>.nc</code> 文件，见<a href="machine.html">GRBL / FluidNC 联机控制</a>。</li>
    </ol>
    <div class="tip">
      <span class="tag">提示</span>记住按钮顺序：<strong>打开 DXF → 调参数 → 导出 G 代码 → 仿真 →（有机器）运行</strong>。本手册后面各章会逐步详细讲解每一步。
    </div>

    <h2 id="next">6. 下一步</h2>
    <ul class="checks">
      <li>还没安装，或者首次打开 macOS 弹出警告？见<a href="install.html">安装、启动与文件</a>。</li>
      <li>想导入自己的图纸？见<a href="dxf.html">导入 DXF 与轮廓识别</a>。</li>
      <li>想调整刀具、切深、速度和桥位？见<a href="toolpath.html">刀路参数与工艺预设</a>。</li>
      <li>想在一张板上切多份零件？见<a href="nest.html">板材排版</a>。</li>
      <li>准备写出 <code>.nc</code> 文件？见<a href="export.html">导出 G 代码</a>。</li>
      <li>下刀前想检查程序？见<a href="simulate.html">仿真与检查</a>。</li>
      <li>要连接真实机器？见<a href="machine.html">GRBL / FluidNC 联机控制</a>。</li>
      <li>遇到问题？见<a href="faq.html">常见问题与排查</a>。</li>
    </ul>
    """,
}

CHAPTERS["install"] = {
    "title": "安装、启动与文件",
    "summary": "从 DMG 安装、处理 macOS Gatekeeper 警告、从源码运行，以及设置、预设和示例文件分别存放在哪里。",
    "lead": "本章介绍如何把 FarisCAM 装到 Mac 上、第一次打开时需要做什么，以及它读取、写入和保存的文件都在哪里——方便你彻底卸载或从源码运行。",
    "body": """
    <h2 id="download">1. 从 DMG 安装</h2>
    <p>到 <a href="https://github.com/Kboushi/fariscam/releases/latest" target="_blank" rel="noopener">github.com/Kboushi/fariscam/releases</a> 下载最新版本。安装包只有一个 DMG：<code>FarisCAM-0.4.0-arm64.dmg</code>，安装窗口中的提示文字为英文。需要 <strong>Apple Silicon</strong>（M1 / M2 / M3 / M4，arm64）的 Mac。</p>
    <ol class="steps">
      <li>双击打开 <code>FarisCAM-0.4.0-arm64.dmg</code>，出现安装窗口。</li>
      <li>把 <strong>FarisCAM</strong> 拖到右边的 <strong>Applications</strong> 文件夹图标上，系统会自动把应用复制到 <code>/Applications/FarisCAM.app</code>。</li>
      <li>按 ⌘E 推出磁盘映像，然后从「启动台」或「应用程序」打开 FarisCAM。</li>
    </ol>
    <p>应用所需的全部依赖（Python 运行时、PySide6、ezdxf、shapely、pyserial 等）都打包在 <code>FarisCAM.app</code> 内部，不需要另外安装 Python 或其他软件。</p>

    <h2 id="gatekeeper">2. 首次打开与 macOS 警告</h2>
    <p>FarisCAM 使用临时签名（ad-hoc），未经 Apple 公证，所以首次打开时 macOS 可能提示 <strong>“Apple could not verify ‘FarisCAM’ is free of malware…”</strong>。这不是病毒警告——请点 <strong>Done</strong>（不要点「Move to Trash」），然后在「终端」执行下面这条命令去掉隔离标记，再重新打开应用：</p>
    <pre><code>xattr -dr com.apple.quarantine /Applications/FarisCAM.app</code></pre>
    <div class="note">
      <span class="tag">说明</span>不需要任何首次设置：启动后界面自动跟随 macOS 系统语言，系统语言不在支持的六种（简体中文、English、العربية、Deutsch、Français、Español）内时使用英语。随时可以在 <strong>View → Language</strong> 中切换，手动选择会被记住。
    </div>

    <h2 id="source">3. 从源码运行或构建</h2>
    <p>开发时需要先安装 <a href="https://docs.astral.sh/uv/" target="_blank" rel="noopener">uv</a>。在仓库根目录执行：</p>
    <pre><code>uv sync
uv run fariscam
./packaging/build_dmg.sh</code></pre>
    <p><code>uv sync</code> 会按 <code>.python-version</code> 锁定的 Python 版本（3.15）安装依赖；<code>uv run fariscam</code> 直接启动应用；<code>./packaging/build_dmg.sh</code> 用 PyInstaller 构建 <code>dist/FarisCAM-0.4.0-arm64.dmg</code>。重新生成应用图标：</p>
    <pre><code>QT_QPA_PLATFORM=offscreen uv run python packaging/make_icon.py</code></pre>

    <h2 id="files">4. 文件都在哪里</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>项目</th><th>位置</th><th>说明</th></tr></thead>
        <tbody>
          <tr><td>应用本体</td><td><code>/Applications/FarisCAM.app</code></td><td>单个自包含的应用包；把它拖进废纸篓即可卸载。</td></tr>
          <tr><td>界面偏好设置</td><td><code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code></td><td>通过 View → Language 手动选择语言后，记录在这里（<code>ui/language</code>）。</td></tr>
          <tr><td>自定义预设</td><td><code>~/Library/Application Support/FarisCAM/presets.json</code></td><td>在 CAM 面板点击 <strong>Save…</strong> 时创建；删除该文件即恢复出厂预设。</td></tr>
          <tr><td>示例文件</td><td><code>examples/quad_plate.dxf</code>、<code>examples/quad_plate_cf3.nc</code>、<code>honeycomb.dxf</code>、<code>gear.dxf</code>、<code>robot_arm.dxf</code>、<code>truss.dxf</code>、<code>wrench.dxf</code></td><td>位于代码仓库：四轴机架板及对应的 G 代码，以及另外 5 个示例零件（蜂窝减重板、齿轮、机械臂连杆、六角桁架支架、开口扳手）。工具栏的「示例零件 ▾」按钮可以直接载入全部 6 个内置示例，无需打开文件。</td></tr>
          <tr><td>导出的 G 代码</td><td>保存对话框中你选择的任意位置</td><td>默认文件名：<code>quad_plate.nc</code>（取自 DXF 文件名）、<code>demo_plate.nc</code> 或 <code>nested.nc</code>。</td></tr>
        </tbody>
      </table>
    </div>
    <p>卸载方法：退出 FarisCAM，把 <code>/Applications/FarisCAM.app</code> 拖进废纸篓。如果想彻底清除，再删除上面的偏好设置和预设文件。</p>

    <h2 id="formats">5. FarisCAM 读取和写入的文件</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>方向</th><th>格式</th><th>用途</th></tr></thead>
        <tbody>
          <tr><td>读取</td><td>DXF（<code>.dxf</code>）</td><td>CAM 所需的零件几何：LINE、CIRCLE、ARC、ELLIPSE、SPLINE、LWPOLYLINE、POLYLINE 实体，自动换算为毫米。</td></tr>
          <tr><td>读取</td><td>G 代码（<code>.nc</code>、<code>.gcode</code>）</td><td>仿真回放与自动检查；也是发送给机器的文件。</td></tr>
          <tr><td>写入</td><td>G 代码（<code>.nc</code>）</td><td>GRBL 兼容的加工程序，文件头注释包含刀具和工艺参数。</td></tr>
          <tr><td>写入</td><td>JSON（<code>presets.json</code>）</td><td>自定义工艺预设。</td></tr>
          <tr><td>写入</td><td>工程（<code>.fariscam</code>）</td><td>通过 File → Save project… 保存：图纸来源、CAM 参数、刀具表、夹具与后处理设置。</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">6. 下一步</h2>
    <ul class="checks">
      <li>刚接触这个软件？先看<a href="overview.html">界面总览与快速开始</a>。</li>
      <li>准备载入图纸？见<a href="dxf.html">导入 DXF 与轮廓识别</a>。</li>
      <li>安装或启动遇到问题？见<a href="faq.html">常见问题与排查</a>。</li>
    </ul>
    """,
}

CHAPTERS["dxf"] = {
    "title": "导入 DXF 与轮廓识别",
    "summary": "支持哪些 DXF 实体和单位、如何打开图纸、轮廓如何分为外轮廓 / 孔 / 岛 / 开放线，以及导入后要检查什么。",
    "lead": "垃圾进，垃圾出：刀路质量取决于一张干净、闭合的 2D 图纸。本章解释 FarisCAM 会从 DXF 中读取什么、如何给每条环分类，以及导入后需要立刻核对哪些内容。",
    "body": """
    <h2 id="formats">1. 可以导入什么</h2>
    <p>FarisCAM 读取 DXF 的<strong>模型空间（Model Space）</strong>，并以 0.05 mm 的容差把每条 2D 曲线离散成折线。支持的实体类型：</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>实体</th><th>说明</th></tr></thead>
        <tbody>
          <tr><td>LINE</td><td>直线段。必须首尾相连组成闭合环才能成为可加工的轮廓。</td></tr>
          <tr><td>LWPOLYLINE / POLYLINE</td><td>最适合画轮廓；在 CAD 里把多段线设为<em>闭合</em>。</td></tr>
          <tr><td>CIRCLE</td><td>天然闭合——通常就是安装孔。</td></tr>
          <tr><td>ARC</td><td>只有与其他实体拼成闭合环时才算闭合轮廓。</td></tr>
          <tr><td>ELLIPSE</td><td>离散为闭合折线。</td></tr>
          <tr><td>SPLINE</td><td>离散为折线；如果它是外轮廓或孔，请在 CAD 中闭合它。</td></tr>
        </tbody>
      </table>
    </div>
    <p><strong>单位</strong>取自 DXF 文件头（<code>$INSUNITS</code>），并换算为毫米：英寸 ×25.4、英尺 ×304.8、毫米 ×1、厘米 ×10、米 ×1000。如果文件头未设置单位（或使用了不常见的单位），FarisCAM 按毫米处理。文字、标注、填充、三维实体等非路径实体会被忽略。</p>
    <div class="tip">
      <span class="tag">提示</span>从 CAD 导出之前：保持全部图形在 XY 平面内，把几何体放在模型空间（分解块 / INSERT），闭合每一条外轮廓和孔，并导出为 ASCII DXF（R2010 或更新版本都可以）。
    </div>

    <h2 id="import">2. 打开 DXF</h2>
    <p>点击工具栏的 <strong>Open DXF…</strong>（或 <strong>File → Open DXF…</strong>，或按 <kbd>⌘O</kbd>），选择 <code>.dxf</code> 文件。载入后，状态栏会给出摘要，例如：</p>
    <pre><code>examples/quad_plate.dxf  ·  90.0 × 70.0 mm  ·  1 outer / 7 holes / 0 islands / 0 open  ·  cut 1358 mm</code></pre>
    <figure class="shot">
      <img src="{{P}}images/dxf-loaded.png" alt="FarisCAM 载入 examples/quad_plate.dxf 后的界面">
      <figcaption><b>图 3-1</b>　导入后的 DXF 图纸：状态栏显示文件名、包围盒尺寸、各类轮廓数量和切削总长；刀路已经同步预览</figcaption>
    </figure>
    <p>文件无法解析时会弹出警告对话框并给出错误信息；能打开但没有任何可用路径时会提示没有几何。任何时候都可以点 <strong>Demo part</strong> 回到内置示例。</p>

    <h2 id="classification">3. 轮廓如何分类</h2>
    <p>每条闭合环都会与其它环比较包含关系：不在任何环内的是一条 <strong>outer</strong>（外轮廓）；外轮廓之内的是 <strong>hole</strong>（孔）；孔之内的是 <strong>island</strong>（岛，即留下来的实体材料）。没有闭合的线、弧或折线是 <strong>open</strong>（开放线）。画布用颜色区分：</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>类型</th><th>画布颜色</th><th>含义</th><th>加工方式</th></tr></thead>
        <tbody>
          <tr><td>outer</td><td>金色</td><td>零件最外层闭合边界</td><td>刀具向外偏置；最后加工，并在最后一层留桥位（Tabs）</td></tr>
          <tr><td>hole</td><td>珊瑚色</td><td>外轮廓内部的闭合环</td><td>刀具向内偏置；最先加工，保证零件仍有支撑</td></tr>
          <tr><td>island</td><td>绿色</td><td>孔内部的闭合环（需要保留的材料）</td><td>刀具向外偏置；在孔之后、外轮廓之前加工</td></tr>
          <tr><td>open</td><td>琥珀色</td><td>没有闭合的线、弧或折线</td><td>不当作孔挖，而是沿开放线走一刀；如果你本意是孔，请检查图纸</td></tr>
        </tbody>
      </table>
    </div>
    <p>叠加在轮廓上的薄荷绿线是刀具中心路径（按刀具半径偏置的结果）；灰色虚线是特征之间在 Safe Z 高度的快速空程。</p>

    <h2 id="check">4. 导入后检查什么</h2>
    <ul class="checks">
      <li><strong>尺寸：</strong>把状态栏里的 <code>W × H</code> 和你图纸的实际尺寸对比。相差 25.4 倍（或 1/25.4）说明单位不对——在 CAD 里改好单位再导出。</li>
      <li><strong>数量：</strong>示例板在状态栏显示 <code>1 outer / 7 holes / 0 islands / 0 open</code>。如果本应全是闭合轮廓的零件 <code>open</code> 不为 0，说明有环断开。</li>
      <li><strong>孔：</strong>你画的每个孔都应显示为珊瑚色。比刀具直径还小的孔会被自动跳过，并在切削长度后面给出警告（例如 <code>⚠ hole loop skipped: too small for ⌀6 mm tool</code>）。</li>
      <li><strong>刀路：</strong>绿色路径应以均匀的偏移贴合每条轮廓。用 CAM 标签页的 <strong>Show toolpath preview</strong> 开关显示/隐藏；滚轮缩放，拖动平移，按 <kbd>F</kbd> 适应窗口。</li>
    </ul>

    <h2 id="report">5. 导入报告、块与图层角色</h2>
    <p>载入图纸前，FarisCAM 会递归展开块（INSERT），并弹出 <strong>DXF 导入报告</strong>。报告按图层列出角色以及闭合轮廓、开放线条和自相交的数量：</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>图层角色</th><th>图层名</th><th>加工方式</th></tr></thead>
        <tbody>
          <tr><td>切穿（Cut through）</td><td>其他任意图层</td><td>普通的轮廓 / 孔切割</td></tr>
          <tr><td>挖槽（Pocket）</td><td><code>POCKET*</code></td><td>按挖槽深度清除型腔，型腔内其他图层的轮廓作为孤岛保留</td></tr>
          <tr><td>钻孔（Drill）</td><td><code>DRILL*</code></td><td>在圆心处按 Cut depth 啄钻</td></tr>
          <tr><td>忽略（Ignored）</td><td><code>DEFPOINTS</code>、<code>CONSTRUCTION*</code></td><td>不导入（勾选该行仍可导入）</td></tr>
        </tbody>
      </table>
    </div>
    <ul class="checks">
      <li><strong>选择图层：</strong>取消勾选不想加工的图层，然后点击 <strong>Import selected layers</strong>。</li>
      <li><strong>修复：</strong>自相交轮廓会自动修复；端点间距小于 0.05 mm 的开放线条在勾选自动闭合选项时会被闭合，报告分别统计这两类修复。</li>
      <li><strong>单位：</strong>当文件头没有单位或单位不是毫米时，报告会说明实际采用的换算。</li>
      <li><strong>被忽略的实体：</strong>TEXT、MTEXT、HATCH 和三维实体按「已忽略 N 个」提示，不会悄悄丢失。</li>
    </ul>

    <h2 id="troubleshooting">6. 常见导入问题</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>现象</th><th>可能原因</th><th>解决办法</th></tr></thead>
        <tbody>
          <tr><td>零件大/小了 25.4 倍</td><td>DXF 单位是英寸或单位设置不对</td><td>在 CAD 里设置正确单位后重新导出；或把几何缩放 25.4 倍 / 除以 25.4。</td></tr>
          <tr><td>画布空白 / 提示没有几何</td><td>图形在图纸空间、块内，或不是 2D 路径</td><td>把几何移到模型空间，分解块（INSERT）和三维对象为 2D 曲线，再导出。</td></tr>
          <tr><td>数量显示为 <code>open</code> 而不是孔</td><td>多段线或圆弧之间有缺口</td><td>在 CAD 里闭合环（端点吸附，或用 JOIN / CLOSE），重新导出。</td></tr>
          <tr><td>警告 \"loop skipped: too small for ⌀… mm tool\"</td><td>孔比刀具还小</td><td>在 CAM 标签页换更小直径的刀具，或忽略 / 删除这个孔。</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">7. 下一步</h2>
    <ul class="checks">
      <li>设置刀具、切深、进给和桥位：见<a href="toolpath.html">刀路参数与工艺预设</a>。</li>
      <li>把多份零件排到一张板上：见<a href="nest.html">板材排版</a>。</li>
      <li>保存程序：见<a href="export.html">导出 G 代码</a>。</li>
    </ul>
    """,
}

CHAPTERS["toolpath"] = {
    "title": "刀路参数与工艺预设",
    "summary": "CAM 面板每个字段的含义、四套内置预设、如何保存自己的预设，以及刀路是如何计算的（偏置、分层、桥位、顺序）。",
    "lead": "检查器的 CAM 标签页是 FarisCAM 的核心：它把轮廓变成加工策略。本章解释每个参数、内置预设及如何新增自定义预设，以及绿色刀路预览到底做了什么。",
    "body": """
    <h2 id="params">1. CAM 面板</h2>
    <p>在右侧检查器中选择 <strong>CAM</strong> 标签页。从上到下依次是预设行、参数表单、预览复选框和 <strong>Export G-code…</strong> 按钮。修改任意数值都会立即重算刀路，画布始终反映当前参数的结果。</p>
    <figure class="shot">
      <img src="{{P}}images/cam-preset.png" alt="FarisCAM CAM 标签页，选中 Carbon fibre 2 mm 预设">
      <figcaption><b>图 4-1</b>　选择另一个预设后的 CAM 标签页：选择预设会填入全部字段，刀路预览立即更新</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>字段（英文界面）</th><th>范围 / 默认值</th><th>含义</th></tr></thead>
        <tbody>
          <tr><td>Tool ⌀ (mm)</td><td>0.5 – 12.0，默认 3.00</td><td>所装刀具的直径。刀具中心路径按这个值的一半进行偏置：外轮廓和岛向外偏，孔向内偏。</td></tr>
          <tr><td>Cut depth (mm)</td><td>0.5 – 50.0，默认 3.00</td><td>总切深，从 Z0（板材上表面）算起。切穿板材时设为板材厚度。仿真会用这个值判断是否切到板底以下。</td></tr>
          <tr><td>Step-down (mm)</td><td>0.1 – 20.0，默认 1.00</td><td>每层最大下刀量。切深 3 mm、每层 1 mm 时，刀具走三层：−1、−2、−3 mm。</td></tr>
          <tr><td>Feed (mm/min)</td><td>50 – 5000，默认 800</td><td>沿轮廓水平切削时的进给速度（带 F 的 G1）。</td></tr>
          <tr><td>Plunge (mm/min)</td><td>20 – 2000，默认 300</td><td>垂直扎入材料时的下刀速度。</td></tr>
          <tr><td>Spindle (rpm)</td><td>1000 – 30000，默认 12000</td><td>主轴转速，写入 <code>M3 S…</code>。请保持在你的雕刻机和刀具允许范围内。</td></tr>
          <tr><td>Safe Z (mm)</td><td>1.0 – 50.0，默认 5.0</td><td>特征之间快速移动（G0）时抬刀的高度。必须高于材料和任何夹具。</td></tr>
          <tr><td>Tabs</td><td>0 – 12，默认 4</td><td>外轮廓上均匀分布的连接桥（Tabs，留一小段不切穿让料）数量，防止零件在最后断开。0 表示不留桥。</td></tr>
          <tr><td>Tab width (mm)</td><td>1.0 – 30.0，默认 6.0</td><td>每个桥沿轮廓方向的宽度。</td></tr>
          <tr><td>Tab thickness (mm)</td><td>0.0 – 5.0，默认 0.80</td><td>最后一层在每个桥下方保留的材料厚度，必须小于 Cut depth；设为 0 则不生成桥。切完后用手或修边刀去掉桥。</td></tr>
          <tr><td>Show toolpath preview</td><td>默认开启</td><td>开关画布上的薄荷绿刀路叠加层，不改变任何参数。</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="extra">2. 新增工艺参数</h2>
    <p>在原有数值字段下方，CAM 面板还有一组用于 2.5D 策略和刀具检查的字段：</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>字段（英文界面名称）</th><th>范围 / 默认值</th><th>含义</th></tr></thead>
        <tbody>
          <tr><td>Material</td><td>Carbon fibre（默认）、Aluminium、Acrylic、Wood、PCB、Generic</td><td>用于切屑负载提示：每种材料都有推荐的每刃进给区间。</td></tr>
          <tr><td>Flutes</td><td>1 – 6，默认 2</td><td>刃数。每刃进给 = 进给 ÷（转速 × 刃数）。</td></tr>
          <tr><td>Stick-out (mm)</td><td>3.0 – 100.0，默认 15.0</td><td>刀具伸出长度（刀尖到夹头端面的距离）；切深超过伸出 − 2 mm 会给出错误 / 告警；3D 中夹头轮廓从这个高度开始检查碰撞。</td></tr>
          <tr><td>Flute length (mm)</td><td>1.0 – 100.0，默认 12.0</td><td>刃长（切削刃长度）。超过伸出会报错（夹头会夹到刀刃）；刃长以上是刀柄。</td></tr>
          <tr><td>Shank ⌀ (0 = cutter)</td><td>0.0 – 50.0，默认 0.00</td><td>刀柄直径；0 表示与刃径相同。大于刃径时 3D 检查会判断刀柄是否蹭到工件。</td></tr>
          <tr><td>Holder</td><td>ER11（默认）/ ER16 / ER20 / ER25 / None</td><td>夹头型号（螺母 + 本体两段轮廓）。3D 碰撞检查按该轮廓判断；None 只检查刀具本身。</td></tr>
          <tr><td>Entry</td><td>Ramp（默认）/ Plunge</td><td>每层的下刀方式：Ramp 按 Ramp angle 沿轮廓斜降；Plunge 以 Plunge 进给垂直扎下。</td></tr>
          <tr><td>Ramp angle (°)</td><td>0.5 – 30.0，默认 5.0</td><td>斜插角度，角度越小下刀越缓和。</td></tr>
          <tr><td>Lead-in (mm)</td><td>0.0 – 10.0，默认 1.0</td><td>每个闭合轮廓切入 / 切出的切线长度（最长不超过相邻直线段的 45%，避免碰壁）。</td></tr>
          <tr><td>Arc tolerance (mm)</td><td>0.0 – 0.5，默认 0.02</td><td>同一 Z、同一进给的连续直线段按此弦差拟合为 G2/G3 圆弧；0 表示关闭圆弧。</td></tr>
          <tr><td>Pocket depth (mm)</td><td>0.1 – 50.0，默认 2.0</td><td><code>POCKET*</code> 图层型腔的最终深度。</td></tr>
          <tr><td>Pocket stepover (%)</td><td>5 – 95，默认 45</td><td>型腔相邻两圈之间的距离，占刀具直径的百分比。</td></tr>
          <tr><td>Peck depth (mm)</td><td>0.1 – 20.0，默认 1.0</td><td>钻 <code>DRILL*</code> 孔时每次啄钻的深度，两次啄钻之间完全抬刀。</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="presets">3. 内置工艺预设</h2>
    <p>CAM 标签页顶部的预设下拉框提供四套经过验证的起点，选择后立即填入全部参数：</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>预设名称</th><th>刀具 ⌀</th><th>切深</th><th>分层</th><th>进给</th><th>下刀</th><th>主轴</th><th>桥位（数量 × 宽度 × 厚度）</th></tr></thead>
        <tbody>
          <tr><td>Carbon fibre 3 mm · ⌀3</td><td>3 mm</td><td>3 mm</td><td>1.0 mm</td><td>800</td><td>300</td><td>12000</td><td>4 × 6.0 × 0.8 mm</td></tr>
          <tr><td>Carbon fibre 2 mm · ⌀2</td><td>2 mm</td><td>2 mm</td><td>0.7 mm</td><td>500</td><td>200</td><td>14000</td><td>4 × 5.0 × 0.6 mm</td></tr>
          <tr><td>Aluminium 3 mm · ⌀3</td><td>3 mm</td><td>3 mm</td><td>0.5 mm</td><td>400</td><td>120</td><td>14000</td><td>4 × 6.0 × 0.8 mm</td></tr>
          <tr><td>Acrylic 5 mm · ⌀3</td><td>3 mm</td><td>5 mm</td><td>1.5 mm</td><td>600</td><td>200</td><td>12000</td><td>4 × 8.0 × 1.0 mm</td></tr>
        </tbody>
      </table>
    </div>
    <div class="warn">
      <span class="tag">注意</span>这些数值只是常见桌面雕刻机和小刀具的起始参考。每台机器、主轴和板材都不同：先用保守的进给，空跑一遍，观察实际切削后再逐步提速。
    </div>

    <h2 id="custom">4. 保存自己的预设</h2>
    <ol class="steps">
      <li>调整参数（或从内置预设出发），直到刀路适合你的材料和刀具。</li>
      <li>点击下拉框旁的 <strong>Save…</strong>，在「Save preset」对话框里输入名称并确认。</li>
      <li>新预设会出现在下拉框中，并保存到 <code>~/Library/Application Support/FarisCAM/presets.json</code>，下次启动仍然可用。</li>
      <li>删除自定义预设：选中它，点击旁边的小 <strong>✕</strong> 按钮。内置预设不能删除；新预设也不能与内置预设重名（会提示换一个名字）。</li>
    </ol>

    <h2 id="calculation">5. 刀路是怎么计算的</h2>
    <ul class="checks">
      <li><strong>半径补偿：</strong>每条闭合轮廓都用几何缓冲按刀具半径偏置——外轮廓和岛向外偏，孔向内偏——这样加工出来的零件尺寸才和图纸一致。</li>
      <li><strong>顺铣：</strong>外轮廓和岛按逆时针方向切，孔按顺时针方向切；配合标准右旋立铣刀即为顺铣。</li>
      <li><strong>分层下刀：</strong>按 −step-down 逐层递增，直到达到 <code>−cut_depth</code>（最后一层只切到目标深度）。每条轮廓切完后抬刀到 Safe Z。</li>
      <li><strong>桥位：</strong>外轮廓的最后一层在 Tabs 个位置、每处 Tab width 宽度内把刀抬到 <code>−(cut_depth − tab_thickness)</code>，越过桥位后恢复全深。</li>
      <li><strong>加工顺序：</strong>按 孔 → 岛 → 开放线 → 外轮廓 的优先级加工；每组内部贪心选择离当前刀位最近的特征，并从句环上最近的点开始，减少空程。</li>
      <li><strong>小特征：</strong>比刀具还小的孔无法加工，会被跳过，并在状态栏和 CAM 刀路警告中提示。</li>
    </ul>

    <h2 id="strategies">6. 下刀、引刀、圆弧、挖槽与钻孔</h2>
    <ul class="checks">
      <li><strong>斜插下刀：</strong>刀具不再垂直扎下，而是一边沿轮廓移动一边逐渐下降，按 Ramp angle 在设定距离内到达层深。较短的轮廓在一圈内降到层深；斜插使用 Plunge 进给，轮廓使用 Feed 进给。</li>
      <li><strong>引刀 / 切出：</strong>闭合轮廓从最长直线段的中点切入，带一小段切线引刀，结束时以对应的切出线离开，避免下刀点在侧壁上留下痕迹。</li>
      <li><strong>挖槽：</strong><code>POCKET*</code> 图层上每个闭合轮廓向内偏置一个刀半径，按 Pocket stepover × 刀具直径生成同心环，由内向外、逐层清到 Pocket depth；型腔内其他图层的闭合轮廓保留为孤岛。</li>
      <li><strong>啄钻：</strong><code>DRILL*</code> 图层上的每个圆在圆心处按 Peck depth 啄钻到 Cut depth。GRBL 不支持 G81/G83，因此啄钻展开为 G0/G1 运动，每次啄钻之间完全抬刀。</li>
      <li><strong>圆弧：</strong>当刀路沿曲线走时，FarisCAM 将连续直线段转换为带 I/J 圆心增量的 <code>G2</code>/<code>G3</code> 指令，超过 180° 的圆弧自动拆分。将 Arc tolerance 设为 0 可退回纯 G0/G1 输出。</li>
      <li><strong>顺序：</strong>同一把刀内先钻孔，再挖槽，最后切割；多把刀之间按刀具编号（T1、T2、…）分组输出。</li>
    </ul>

    <h2 id="tools">7. 刀具、夹具与工艺提示</h2>
    <p><strong>刀具分配。</strong>CAM 面板顶部编辑的刀具始终是 T1（主刀）。在数值字段下方有三个下拉框——<strong>Cut tool</strong>、<strong>Pocket tool</strong>、<strong>Drill tool</strong>——分别为每道工序选择刀具；选择「T1 primary」时使用主刀字段。点击 <strong>Tools…</strong> 打开刀具表，可添加 T2、T3… 并设置名称、直径、刃数和类型（Flat、Ball、Drill）。T1 不列在刀具表中，它的直径和刃数用主字段修改。分配了不同刀具后，刀路会按刀具分段重新生成， 每把刀具（主面板的 T1 和刀具表里的 T2+）都有独立的 Stick-out、Flute length、Shank ⌀ 和 Holder。导出时按刀具分组。</p>
    <p><strong>夹具 / 压板。</strong>点击 <strong>Fixtures…</strong> 添加矩形禁区（X0、Y0、X1、Y1、Height）。任何低于夹具高度、且进入矩形（按刀半径外扩）的切削移动，或低于夹具高度穿过该矩形的快速移动，都会按行号报告碰撞错误。板上方没有障碍物时保持列表为空即可。</p>
    <p><strong>工艺提示。</strong>字段下方的提示条会随输入实时更新：</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>图标</th><th>含义</th><th>怎么处理</th></tr></thead>
        <tbody>
          <tr><td>✖ 错误</td><td>刀具伸出不大于切深——夹头会碰到材料</td><td>增大 Stick-out，或减小 Cut depth / step-down。</td></tr>
          <tr><td>✖ 错误</td><td>刃长大于伸出——夹头会夹到刀刃</td><td>把 Flute length 调到不超过 Stick-out，或加大 Stick-out。</td></tr>
          <tr><td>⚠ 告警</td><td>切深距伸出长度不足 2 mm</td><td>多留一些伸出长度，便于排屑。</td></tr>
          <tr><td>ℹ 提示</td><td>每刃进给 = 进给 ÷（转速 × 刃数）超出所选材料的推荐区间</td><td>提示会写明材料、当前每刃进给以及建议的边界进给，把该值填入 Feed 即可。</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">8. 下一步</h2>
    <ul class="checks">
      <li>把多份零件排到一张板上：见<a href="nest.html">板材排版</a>。</li>
      <li>把刀路变成 <code>.nc</code> 文件：见<a href="export.html">导出 G 代码</a>。</li>
      <li>回放并验证程序：见<a href="simulate.html">仿真与检查</a>。</li>
    </ul>
    """,
}

CHAPTERS["nest"] = {
    "title": "板材排版",
    "summary": "用 Nest 对话框把多份零件排到一张板上，支持边距、间距和 90° 旋转，并读懂利用率结果。",
    "lead": "排版（Nesting）把同一个零件复制排满一张板，一次任务就能切出多份。本章介绍 Nest 对话框、FarisCAM 如何排布这些拷贝，以及排版后状态栏告诉你的信息。",
    "body": """
    <h2 id="dialog">1. 打开排版对话框</h2>
    <p>载入要复制的零件，然后点击工具栏的 <strong>Nest…</strong>（位于「Fit view」和「Export G-code…」之间）。对话框会询问板材尺寸和拷贝设置：</p>
    <figure class="shot">
      <img src="{{P}}images/nest-dialog.png" alt="FarisCAM 板材排版对话框">
      <figcaption><b>图 5-1</b>　Nest 对话框：板材尺寸、边距、零件间距、拷贝份数和 90° 旋转</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>字段（英文界面）</th><th>范围 / 默认值</th><th>含义</th></tr></thead>
        <tbody>
          <tr><td>Sheet width</td><td>10 – 3000 mm，默认 300.0 mm</td><td>板材沿 X 方向的宽度。</td></tr>
          <tr><td>Sheet height</td><td>10 – 3000 mm，默认 200.0 mm</td><td>板材沿 Y 方向的高度。</td></tr>
          <tr><td>Margin</td><td>0 – 100 mm，默认 5.0 mm</td><td>板材四周留出的安全边距。注意刀路会在外轮廓之外再偏出刀具半径，所以边距至少应大于刀具半径（再加一点余量）。</td></tr>
          <tr><td>Gap between parts</td><td>0 – 100 mm，默认 5.0 mm</td><td>相邻零件之间的间距。至少要有刀具直径那么宽，刀具才能从中间通过（还要考虑零件四周凸出的桥位）。</td></tr>
          <tr><td>Copies</td><td>1 – 100，默认 1</td><td>放置当前零件的份数。</td></tr>
          <tr><td>Allow 90° rotation</td><td>默认勾选</td><td>允许排版时把拷贝旋转 90°，以便在板上放下更多份。</td></tr>
        </tbody>
      </table>
    </div>
    <p>点击 <strong>OK</strong> 计算排布，或 <strong>Cancel</strong> 保持原来的零件不变。</p>

    <h2 id="result">2. 排版结果</h2>
    <p>FarisCAM 使用货架式（shelf）首次适配算法：按行从左到右把零件放进第一个装得下的货架，必要时旋转 90°。结果会替换画布上的零件：</p>
    <figure class="shot">
      <img src="{{P}}images/nesting.png" alt="FarisCAM 在 300 × 200 mm 板上排版 3 个零件后的界面">
      <figcaption><b>图 5-2</b>　300 × 200 mm 板上排了 3 份零件：每份都有自己的刀路和桥位，状态栏显示利用率</figcaption>
    </figure>
    <ul class="checks">
      <li><strong>画布：</strong>每份拷贝都有自己的轮廓、刀路和桥位。按 <kbd>F</kbd> 适应整张板。</li>
      <li><strong>状态栏：</strong>以排版摘要开头，例如 <code>Nested: 3 parts on 300 × 200 mm · utilization 27.4%</code>，后面是整体尺寸和各类轮廓数量。利用率 = 零件总面积 / 板材面积。</li>
      <li><strong>没放下的拷贝：</strong>如果有些拷贝排不下，会弹出提示说明有多少个未放置；可以增大板材、减小 Margin / Gap、开启旋转或减少 Copies。</li>
      <li><strong>一个都放不下：</strong>连一份都排不下时会给出提示，原来的零件保持不变。</li>
      <li><strong>导出：</strong>排版后的布局会合并成一份刀路和 G 代码任务。「Export G-code…」默认文件名为 <code>nested.nc</code>；「Simulate G-code…」或「Run G-code on machine…」照常使用这个文件。</li>
    </ul>

    <h2 id="tips">3. 排好板的几个要点</h2>
    <ul class="checks">
      <li><strong>考虑刀具：</strong>偏置后的刀路位于每条外轮廓<em>外侧</em>半个刀径处，桥位还会再凸出一点；Margin 和 Gap 没算上这些时，刀路可能跑出板边或碰到相邻零件。</li>
      <li><strong>优先旋转：</strong>保持「Allow 90° rotation」勾选对细长零件几乎总是更省料。</li>
      <li><strong>一次一种零件：</strong>排版复制的是当前载入的零件。要混合不同零件，请分开排版 / 导出，或者先用一个包含全部零件的 DXF。</li>
      <li><strong>看利用率：</strong>小批量利用率低一点没关系；批量生产时可以换板材尺寸提高利用率。</li>
    </ul>

    <h2 id="workflow">4. 四步完成排版加工</h2>
    <ol class="steps">
      <li>打开或载入零件，在 <strong>Inspector → CAM</strong> 中选好工艺预设。</li>
      <li>点击 <strong>Nest…</strong>，填好板材尺寸、边距、间距和份数，点 <strong>OK</strong>。</li>
      <li>点击 <strong>Export G-code…</strong>，保存 <code>nested.nc</code>。</li>
      <li>点击 <strong>Simulate G-code…</strong>，打开 <code>nested.nc</code> 回放并检查结果后再下刀。</li>
    </ol>

    <h2 id="next">5. 下一步</h2>
    <ul class="checks">
      <li>了解 <code>.nc</code> 文件的内容：见<a href="export.html">导出 G 代码</a>。</li>
      <li>验证排版后的程序：见<a href="simulate.html">仿真与检查</a>。</li>
    </ul>
    """,
}

CHAPTERS["export"] = {
    "title": "导出 G 代码",
    "summary": "把当前零件或排版结果导出为 GRBL 兼容的 .nc 文件，了解文件里有什么，以及下刀前必须做哪些检查。",
    "lead": "导出是把图纸变成机器程序的时刻。本章说明如何保存 .nc 文件、生成的 G 代码包含什么，以及发给雕刻机之前一定要做的检查。",
    "body": """
    <h2 id="export">1. 导出步骤</h2>
    <ol class="steps">
      <li>确认零件、排版布局和 CAM 参数都是你想要的——导出时总是按当前数值重新生成刀路。</li>
      <li>点击 <strong>Export G-code…</strong>，三个位置任意一个都可以：工具栏、CAM 标签页底部的酒红色按钮，或 <strong>File → Export G-code…</strong>（<kbd>⌘S</kbd>）。</li>
      <li>在保存对话框中选择文件夹和文件名。默认名称来自图纸：<code>quad_plate.dxf</code> 建议 <code>quad_plate.nc</code>；示例零件建议 <code>demo_plate.nc</code>；排版结果建议 <code>nested.nc</code>。</li>
      <li>点击保存。状态栏显示 <code>Saved /路径/文件名.nc</code>；如果取消对话框则不会写入任何文件。</li>
    </ol>

    <h2 id="format">2. 文件里有什么</h2>
    <p>输出是 GRBL 方言的纯文本 G 代码，用任何文本编辑器都能打开。开头是记录工艺信息的注释，随后是程序本体：</p>
    <pre><code>%
( FarisCAM )
( quad_plate_cf3.nc )
( tool dia 3 mm, depth 3 mm, stepdown 1 mm )
( feed 800 mm/min, plunge 300 mm/min, tabs 4 x 6 x 0.8 mm )
G21
G90
G17
G94
M3 S12000
G0 Z5.000
G0 X8.132 Y2.467 Z5.000
G1 Z-1.000 F300
G1 X8.335 Y1.658
...
G0 Z5.000
M5
M30
%</code></pre>
    <div class="table-wrap">
      <table>
        <thead><tr><th>代码</th><th>在 FarisCAM 文件中的含义</th></tr></thead>
        <tbody>
          <tr><td><code>%</code></td><td>程序开始 / 结束标记（GRBL 接受并忽略它）。</td></tr>
          <tr><td><code>( … )</code></td><td>注释：应用名、文件名、刀具直径、深度、进给和桥位参数，方便快速核对。</td></tr>
          <tr><td><code>G21</code> / <code>G90</code> / <code>G17</code> / <code>G94</code></td><td>毫米、绝对坐标、XY 平面、每分钟进给。</td></tr>
          <tr><td><code>M3 S12000</code></td><td>主轴正转，转速为设定的 RPM。</td></tr>
          <tr><td><code>G0 Z5.000</code> / <code>G0 X… Y… Z…</code></td><td>在 Safe Z 高度的快速移动：轮廓之间以及到下一特征起点。</td></tr>
          <tr><td><code>G1 Z… F…</code></td><td>以 Plunge 速度垂直扎入材料。</td></tr>
          <tr><td><code>G1 X… Y…</code></td><td>以 Feed 速度直线切削（F 值没变时省略不写）。</td></tr>
          <tr><td><code>M5</code> / <code>M30</code></td><td>关闭主轴，程序结束。</td></tr>
        </tbody>
      </table>
    </div>
    <p>FarisCAM 输出直线 <code>G0</code>/<code>G1</code> 运动以及拟合出的 <code>G2</code>/<code>G3</code> 圆弧，模态指令刻意省略以保持文件紧凑，坐标保留到 0.001 mm。使用多把刀时，每把刀各成一段，段间用 M0 暂停（或 Tn M6）。仓库自带的 <code>examples/quad_plate_cf3.nc</code> 就是用「Carbon fibre 3 mm · ⌀3」预设从 <code>examples/quad_plate.dxf</code> 这样生成的。</p>

    <h2 id="safety">3. 下刀之前</h2>
    <div class="warn">
      <span class="tag">注意</span>把文件发给机器之前，一定要预览刀路，并对导出的文件运行 <strong>Simulate G-code…</strong>。确认刀具直径、切深和桥位与真实的板材和刀具一致。绝不能因为文件导出没报错就跳过检查——导出成功只说明 G 代码写得出来，并不代表刀具能扛得住。
    </div>
    <ul class="checks">
      <li><strong>刀具和深度：</strong>文件头注释里的数值必须和主轴上的刀具、板材厚度一致。</li>
      <li><strong>原点：</strong>G 代码坐标是相对于机器工作零点的（X0 Y0 Z0 = 板材上表面）。运行前先在 Machine 标签页设好零点。</li>
      <li><strong>桥位：</strong>切穿板材时留几个桥，防止零件在最后一层弹开。</li>
      <li><strong>仿真：</strong>确认「✓ No issues」，并回放查看有没有意外的快速移动或空切。</li>
    </ul>

    <h2 id="posts">4. 后处理与导出检查</h2>
    <p>CAM 面板底部的 <strong>Post-processor</strong> 用于选择 G 代码方言：</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>后处理</th><th>头 / 尾</th><th>换刀</th></tr></thead>
        <tbody>
          <tr><td>GRBL 1.1 / FluidNC（默认）</td><td><code>%</code>、G21 G90 G17 G94、M5 M30、<code>%</code></td><td>M5、注释、<code>M0</code> 暂停手动换刀——或勾选 <strong>Emit Tn M6 tool change</strong> 改为输出 <code>Tn M6</code></td></tr>
          <tr><td>LinuxCNC</td><td><code>%</code>、G21 G90 G17 G94 G40 G49 G80 G54、M2、<code>%</code></td><td>每段刀具前输出 <code>Tn M6</code></td></tr>
          <tr><td>Fanuc</td><td><code>%</code>、<code>O1234 (FARISCAM)</code>、G21 G17 G40 G49 G80 G90 G94、G91 G28 Z0. / G90、M30、<code>%</code></td><td>每段刀具前输出 <code>Tn M6</code> + <code>G43 Hn</code></td></tr>
        </tbody>
      </table>
    </div>
    <p>选择 <strong>Fanuc</strong> 时会显示 <strong>Program number (O)</strong> 字段（1 – 9999，默认 1000）。多于一把刀时，程序按刀具编号从小到大分成多段；单刀程序没有任何换刀行。</p>
    <p>每次导出都会自动 lint：没有问题状态栏显示 <code>Saved …</code>，否则显示 <code>Exported file.nc with N check issue(s): …</code> 并给出第一条问题。检查覆盖 GRBL 不支持的指令（G41/G42、G43/G44、G81/G83、M6、单独的 T 字、G18/G19、未识别 G 代码）以及每种方言的语法不变量（% 起止、O 程序号、G40 G49 G80、G28、Tn M6、M2/M30）。</p>

    <h2 id="projects">5. 工程文件</h2>
    <p>用 <strong>File → Save project…</strong>（<kbd>⌘⇧S</kbd>）把当前设置保存为一个 <code>.fariscam</code> JSON 文件，之后用 <strong>File → Open project…</strong>（<kbd>⌘⇧O</kbd>）重新打开。<strong>File → Recent projects</strong> 列出最近保存或打开的八个工程文件。</p>
    <ul class="checks">
      <li><strong>保存内容：</strong>图纸来源（DXF 文件路径或内置示例零件）、全部 CAM 参数、刀具表与工序刀具分配、夹具以及后处理选项。</li>
      <li><strong>DXF 工程：</strong>DXF 路径以绝对路径保存；打开工程时如果原 DXF 已移动或被删除，FarisCAM 会给出提示，而不会载入错误的图纸。</li>
      <li><strong>仿真状态：</strong>已载入的 G 代码程序不属于工程；打开工程后会回到实时刀路预览。</li>
    </ul>

    <h2 id="regen">6. 之后又改了东西怎么办</h2>
    <p>如果仿真器里载入了程序，画布上的实时刀路预览会自动关闭。更换零件、选择预设或修改任何 CAM 参数时，仿真程序会被清除并回到绿色实时刀路预览。任何修改后重新导出即可，也可以把整套设置保存为工程文件（见上方「工程文件」），下次直接打开。</p>

    <h2 id="next">7. 下一步</h2>
    <ul class="checks">
      <li>详细检查导出的程序：见<a href="simulate.html">仿真与检查</a>。</li>
      <li>发送给控制器：见<a href="machine.html">GRBL / FluidNC 联机控制</a>。</li>
      <li>示例文件位于仓库的 <code>examples/</code> 目录。</li>
    </ul>
    """,
}

CHAPTERS["simulate"] = {
    "title": "仿真与检查",
    "summary": "载入 .nc 文件，用仿真面板回放，并读懂针对软限位、快速碰撞、深度和空切的自动检查。",
    "lead": "仿真器是你的安全网：它先于机器回放任何 G 代码文件。本章说明如何载入程序、回放控件怎么用，以及每条自动检查的含义。",
    "body": """
    <h2 id="open">1. 载入程序</h2>
    <p>点击工具栏的 <strong>Simulate G-code…</strong> 或 <strong>File → Simulate G-code…</strong>，选择一个 <code>.nc</code> 或 <code>.gcode</code> 文件——第一次可以试仓库自带的 <code>examples/quad_plate_cf3.nc</code>，或你刚导出的文件。载入后：</p>
    <ul class="checks">
      <li>状态栏提示 <code>Loaded quad_plate_cf3.nc: 1645 moves, 0 issue(s)</code>。</li>
      <li>画布切换为程序路径，刀具标记停在起点；实时刀路预览复选框会自动关闭。</li>
      <li>底部 <strong>Simulation</strong> 面板被激活：之前灰显的按钮、进度条和倍速选择现在可用。</li>
      <li>检查结果显示在回放栏下方。</li>
    </ul>

    <h2 id="controls">2. 回放控件</h2>
    <figure class="shot">
      <img src="{{P}}images/simulation.png" alt="FarisCAM 仿真面板以 42% 进度回放 quad_plate_cf3.nc">
      <figcaption><b>图 7-1</b>　仿真回放到 42%：已执行的路径变亮，未执行的变暗，象牙色十字跟随刀具，检查行提示没有问题</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>控件</th><th>作用</th></tr></thead>
        <tbody>
          <tr><td>⏮ Restart</td><td>回到程序开头，刀具标记和时间归零。</td></tr>
          <tr><td>▶ Play / Pause</td><td>开始 / 暂停回放，按钮相应显示 ▶ 或 ⏸。播放到结尾时刀具停在最后一条运动上。</td></tr>
          <tr><td>⏭ Next move</td><td>每次精确前进一条 G 代码运动（快速移动或切削），用于仔细检查。</td></tr>
          <tr><td>进度条</td><td>拖动或点击可跳到程序任意时刻，画布同步显示该时刻的刀具位置。</td></tr>
          <tr><td>时间读数</td><td>已用时间 / 预计总时间（<code>m:ss</code>），例如 <code>2:10 / 5:11</code>。</td></tr>
          <tr><td>Z 读数</td><td>当前刀具高度，例如 <code>Z: -1.00</code>；便于核对分层。</td></tr>
          <tr><td>倍速选择</td><td>回放速度：1×、5×、10×、25×（默认）、100× 或 300×。回放时间按文件里的进给和下刀速度估算。</td></tr>
        </tbody>
      </table>
    </div>
    <p>画布上已执行的切削路径为薄荷绿，未执行的路径变暗，快速移动为灰色虚线；象牙色十字表示当前回放时刻的刀具位置。</p>

    <h2 id="checks">3. 自动检查</h2>
    <p>每次载入文件时，FarisCAM 会用当前画布上的零件和当前 CAM 切深检查程序。检查结果按图标和 G 代码行号列在面板中：</p>
    <figure class="shot">
      <img src="{{P}}images/simulation-issues.png" alt="FarisCAM 仿真报告了 3 个问题">
      <figcaption><b>图 7-2</b>　一个故意改坏的测试程序：面板按行号列出错误（✖）和提示（ℹ）</figcaption>
    </figure>
    <div class="table-wrap">
      <table>
        <thead><tr><th>图标 / 级别</th><th>提示文字（英文界面）</th><th>含义与处理</th></tr></thead>
        <tbody>
          <tr><td>✖ error</td><td>exceeds soft limits</td><td>有运动超出仿真器的安全行程范围（X 或 Y 超过 ±300 mm，Z 超出 −50 … 100 mm）。检查程序原点和排版板材尺寸；必要时修改程序。</td></tr>
          <tr><td>✖ error</td><td>rapid move below material top crosses the workpiece</td><td>一条 Z 为负的 G0 空程穿过了当前载入的零件——刀具会撞进材料。修正刀路 / 提高 Safe Z / 检查程序。</td></tr>
          <tr><td>✖ error</td><td>rapid XY move below Z0</td><td>没有载入零件时，Z 为负的 G0 空程会报这一条；载入零件时报的是上一条。</td></tr>
          <tr><td>⚠ warning</td><td>cuts below plate bottom (Z &lt; −3)</td><td>切削深度超过了当前 CAM 的 <strong>Cut depth</strong>（这里为 3 mm）。通常是程序用另一个预设生成的：载入文件前先选回对应的预设。</td></tr>
          <tr><td>ℹ hint</td><td>N cutting move(s) above the plate top (Z ≥ 0) cut air</td><td>有一处或多处 G1 切削在 Z0 或以上，切不到材料。无害但浪费时间——检查刀路或程序。</td></tr>
          <tr><td>⚠ warning</td><td>解析器警告（不支持的 M 代码已忽略、不支持的 G 代码已忽略、平面选择、G93、无效圆弧、未设置进给、未设置主轴转速）</td><td>仿真器无法完全按预期解释的行；请对照提示的行号检查程序。</td></tr>
        </tbody>
      </table>
    </div>
    <p>面板最多同时显示 4 条，更多时会追加一行 <code>… and N more</code>。程序完全正常时显示类似 <code>✓ No issues · 1645 moves · cut 1358 mm / travel 155 mm</code>，其中 <em>cut</em> 是切削总长、<em>travel</em> 是空程总长，可用于估算加工时间与刀具磨损。</p>

    <h2 id="extra">4. 夹具、工艺提示与 GRBL lint</h2>
    <ul class="checks">
      <li><strong>撞夹具：</strong>当 CAM 面板中定义了夹具时，任何低于夹具高度并进入其矩形（按刀半径外扩）的切削移动，都会在首次出问题的行号处报告错误「collides with fixture #N (height H mm)」。</li>
      <li><strong>工艺问题：</strong>CAM 面板中的伸出长度和切屑负载问题会与程序检查一起列出；它们没有行号，因为针对的是工艺设置而不是某一行 G 代码。</li>
      <li><strong>GRBL lint：</strong>GRBL 1.1 无法执行的指令——G41/G42 刀具半径补偿、G43/G44 刀长补偿、G73/G81/G82/G83/G98/G99 固定循环、M6 / T 换刀、G18/G19 平面选择、G93 反比时间以及任何未识别的 G 代码——都会按行号列为告警，而 G40、G43.1、G49、G54–G59、G61、G80、G91.1 和 G94 则正常接受。</li>
    </ul>

    <h2 id="issues">5. 看懂并处理检查结果</h2>
    <ol class="steps">
      <li><strong>上下文要一致。</strong>检查是用当前画布上的零件和当前 CAM 切深和文件对比的。仿真前先载入导出时用的同一张 DXF（或 Demo part）和同一个预设。</li>
      <li><strong>先看 ✖ 错误。</strong>任何错误都意味着机器会越界或撞刀；用更稳妥的参数重新生成，或检查提示的那一行。</li>
      <li><strong>再看 ⚠ 警告。</strong>「cuts below plate bottom」通常选对预设后就消失；解析器警告说明文件被手工改过或来自其他软件。</li>
      <li><strong>利用提示和统计。</strong>空切提示和切削 / 空程长度能帮你判断任务是否高效、有没有漏切。</li>
      <li><strong>回放一遍。</strong>以 25× 或 100× 播放，观察刀具顺序：先孔、再外轮廓和桥位——和真机执行顺序一致。</li>
    </ol>

    <h2 id="next">6. 下一步</h2>
    <ul class="checks">
      <li>把验证过的文件发到机器：见<a href="machine.html">GRBL / FluidNC 联机控制</a>。</li>
      <li>需要修改刀路或导出设置？见<a href="toolpath.html">刀路参数与工艺预设</a>和<a href="export.html">导出 G 代码</a>。</li>
      <li>某条检查信息看不懂？见<a href="faq.html">常见问题与排查</a>。</li>
    </ul>
    """,
}

CHAPTERS["machine"] = {
    "title": "GRBL / FluidNC 联机控制",
    "summary": "通过 USB 串口连接 GRBL / FluidNC 控制器，实时显示状态和进度地发送任务，并使用暂停、回零、清零、急停和解锁。",
    "lead": "如果你有 GRBL 或 FluidNC 雕刻机，Machine 标签页可以让你直接在 FarisCAM 里运行任务，不需要额外的发送软件。本章介绍连接、发送任务、每个控制按钮，以及真机加工必须遵守的安全规则。",
    "body": """
    <div class="warn">
      <span class="tag">安全第一</span>CNC 雕刻机是真家伙：零点设错、夹具松动或刀长不对，都可能折断刀具、损坏工件甚至机器。务必先仿真，再空跑，最后才切材料；实体急停开关要放在随手可及的位置，运行中的任务不要无人看管。软件里的 E-STOP 按钮发送的是软复位，不能替代硬件急停。
    </div>

    <h2 id="connect">1. 连接控制器</h2>
    <ol class="steps">
      <li>用 USB 数据线把控制板（GRBL 1.1 或 FluidNC）接到 Mac，然后给机器上电。</li>
      <li>打开右侧检查器，点击 <strong>Machine</strong> 标签页。</li>
      <li>在<strong>端口下拉框</strong>里选择控制器（例如 <code>/dev/cu.usbserial-…</code>）。如果列表为空会显示 \"(no serial ports found)\"：插好线后点击旁边的小 <strong>⟳</strong> 刷新按钮，关掉其他串口程序（Arduino IDE、Candle 等），或换一根数据线 / 换直连 USB 口。</li>
      <li>选择<strong>波特率</strong>：115200 是 GRBL 默认值，适用于大多数控制板；FluidNC 一般也用 115200。其他可选 250000、230400、57600。</li>
      <li>点击 <strong>Connect</strong>。按钮会变成 \"Disconnect\"，读数开始刷新：<strong>State</strong>（Idle / Run / Hold / Alarm 等）、<strong>Position</strong>（X、Y、Z）和 <strong>Feed / S</strong>（实时进给和主轴转速）。</li>
    </ol>
    <p>连接成功后，FarisCAM 会自动发送 <code>$I</code> 和 <code>$$</code>，把控制器的固件版本和真实行程（<code>$130</code> X、<code>$131</code> Y、<code>$132</code> Z）显示在 <strong>Controller</strong>（控制器）一行里；连接期间，仿真的软限位检查也会改用这台机器的真实行程，而不是默认的 300 mm。</p>
    <figure class="shot">
      <img src="{{P}}images/machine-panel.png" alt="FarisCAM 检查器 Machine 标签页">
      <figcaption><b>图 8-1</b>　Machine 标签页：端口选择和刷新、波特率与 Connect、实时读数、任务进度，以及运行 / 回零 / 清零 / 急停等按钮</figcaption>
    </figure>
    <p>连接前除 Connect 外的命令按钮都是灰显的。任务发送过程中只有 Pause、Resume 和 E-STOP 可用。</p>

    <h2 id="run">2. 发送程序</h2>
    <ol class="steps">
      <li>先连接控制器（见上）。</li>
      <li>点击 <strong>Run G-code on machine…</strong>（或 <strong>File → Run G-code on machine…</strong>），选择你导出并在仿真器里验证过的 <code>.nc</code> 文件。</li>
      <li>任务按 GRBL 的字符计数流控逐行发送，控制器缓冲区不会被塞爆。进度条推进，标签显示类似 <code>Sending… 240 / 1658 lines</code>。</li>
      <li>最后一行被确认后，标签显示 <code>Done ✓ (N lines)</code>；如果控制器报错，标签显示 <code>Error ✖ — press E-STOP, then Unlock $X</code>。</li>
    </ol>
    <p>如果任务因报警停止：点 <strong>E-STOP</strong>（软复位），排除原因，再点 <strong>Unlock $X</strong> 解除报警状态后才能重新运行。</p>

    <h2 id="controls">3. 控制按钮</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>按钮（英文界面）</th><th>G 代码 / 动作</th><th>何时可用</th></tr></thead>
        <tbody>
          <tr><td>Connect / Disconnect</td><td>打开 / 关闭串口，开始 / 停止状态轮询。</td><td>始终（选好端口后）。</td></tr>
          <tr><td>Run G-code on machine…</td><td>选择一个 <code>.nc</code> / <code>.gcode</code> 文件并发送到控制器。</td><td>已连接且没有任务运行。</td></tr>
          <tr><td>Pause</td><td>进给保持（<code>!</code>）——暂停运动并保持当前位置。</td><td>已连接（任务进行中）。</td></tr>
          <tr><td>Resume</td><td>循环启动（<code>~</code>）——从暂停处继续。</td><td>已连接（任务进行中）。</td></tr>
          <tr><td>$H Home</td><td>执行回零，寻找限位开关。</td><td>已连接且没有任务运行。</td></tr>
          <tr><td>Zero XY</td><td><code>G10 L20 P1 X0 Y0</code> — 把当前 X/Y 位置设为工作零点。</td><td>已连接且没有任务运行。</td></tr>
          <tr><td>Zero Z</td><td><code>G10 L20 P1 Z0</code> — 把当前 Z 位置设为工作零点（板材上表面）。</td><td>已连接且没有任务运行。</td></tr>
          <tr><td>E-STOP</td><td>软复位（Ctrl-X）——立即中止运动，GRBL 进入复位状态。</td><td>已连接。</td></tr>
          <tr><td>Unlock $X</td><td>确认机器安全后清除 GRBL 报警锁定。</td><td>已连接且没有任务运行。</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="flow">4. 第一次上机检查清单</h2>
    <ol class="steps">
      <li>在 FarisCAM 里仿真 <code>.nc</code> 文件，确认没有 ✖ 错误。</li>
      <li>牢固夹紧板材，装好正确的刀具并确认拧紧。</li>
      <li>给机器上电，在 Machine 标签页连接并执行 <strong>$H Home</strong>（有回零开关的机器；没有的话手动移到安全位置）。</li>
      <li>移动到想要的工作原点，点 <strong>Zero XY</strong>；让刀尖轻触板材上表面，点 <strong>Zero Z</strong>。</li>
      <li>做一次<strong>空跑</strong>（抬高刀具或不放材料）：用 <strong>Run G-code on machine…</strong> 运行，手放在 E-STOP 附近，确认刀具沿零件轮廓走一圈并回到 Safe Z。</li>
      <li>开始正式切削，观察前几层和集尘情况；听到或看到异常随时按 <strong>Pause</strong>。</li>
      <li>结束后主轴停止（M5）、刀具抬起；取下零件并清理桥位。</li>
    </ol>

    <h2 id="safety">5. 安全与限制</h2>
    <ul class="checks">
      <li>E-STOP 按钮是<strong>软件软复位</strong>；真正安全的停止只能靠切断电机供电的物理急停开关。</li>
      <li>FarisCAM 的软限位检查是在 Mac 上仿真时进行的，并不检查控制器自身的硬/软限位——请在 GRBL / FluidNC 配置里也设好行程限制。</li>
      <li>FarisCAM 只有在你点击 Connect 时才打开串口；关闭窗口或点击 Disconnect 时会释放串口。</li>
      <li>仿真和上机请使用相同的 FarisCAM 版本和设置；如果中途改了参数，要重新导出并重新仿真。</li>
    </ul>

    <h2 id="next">6. 下一步</h2>
    <ul class="checks">
      <li>切换界面语言或主题：见<a href="appearance.html">外观、语言与快捷键</a>。</li>
      <li>连不上或任务失败？见<a href="faq.html">常见问题与排查</a>。</li>
    </ul>
    """,
}

CHAPTERS["appearance"] = {
    "title": "外观、语言与快捷键",
    "summary": "跟随 macOS 的浅色 / 深色外观、六种界面语言（阿拉伯语从右到左）、全部键盘鼠标快捷键以及关于窗口。",
    "lead": "FarisCAM 希望用起来就像原生的 Mac 应用。本章介绍浅色与深色外观、六种界面语言，以及能让加工更高效的键盘和鼠标快捷键。",
    "body": """
    <h2 id="theme">1. 浅色与深色外观</h2>
    <p>FarisCAM 自动跟随 macOS 外观：在系统设置 → 外观中切换浅色 / 深色，应用会立即更新——浅色模式为奶油色底、酒红点缀和金色细节；深色模式为深炭底配同一套精致配色。绘图画布在两种主题下都保持深色，让轮廓和刀路始终保持良好对比度。</p>
    <figure class="shot">
      <img src="{{P}}images/dark-theme.png" alt="深色外观下的 FarisCAM">
      <figcaption><b>图 9-1</b>　深色外观：同样的示例零件和刀路，换成深色调色板</figcaption>
    </figure>

    <h2 id="language">2. 六种界面语言</h2>
    <p>FarisCAM 提供六种界面语言：<strong>简体中文、English、العربية、Deutsch、Français、Español</strong>。阿拉伯语会把整个布局切换为从右到左。</p>
    <ul class="checks">
      <li><strong>默认：</strong>启动时跟随 macOS 系统语言；如果系统语言不在支持的六种语言内，则使用<strong>英语</strong>。不会在首次启动时弹出选择窗口。</li>
      <li><strong>随时切换：</strong>选择 <strong>View → Language → 简体中文</strong>（或 English / العربية / Deutsch / Français / Español）。整个界面——工具栏、菜单、面板、对话框、状态提示和仿真检查结果——立即刷新。</li>
      <li><strong>记住选择：</strong>手动选择的语言保存到偏好设置（<code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code> 的 <code>ui/language</code> 键），下次启动优先使用它而不是系统语言。</li>
      <li><strong>恢复跟随系统：</strong>如果想让 FarisCAM 重新跟随 macOS 语言，在终端删除 <code>ui/language</code> 偏好设置（例如 <code>defaults delete com.fariscam.FarisCAM ui/language</code>）并重启应用。</li>
    </ul>
    <p>本指南的截图均使用英文界面；其他语言的布局和控件完全相同，只是文字经过翻译。</p>

    <h2 id="shortcuts">3. 键盘与鼠标快捷键</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>快捷键</th><th>动作</th><th>位置</th></tr></thead>
        <tbody>
          <tr><td><kbd>⌘O</kbd></td><td>Open DXF… — 载入图纸</td><td>File 菜单 / 工具栏</td></tr>
          <tr><td><kbd>⌘S</kbd></td><td>Export G-code… — 把当前刀路保存为 <code>.nc</code></td><td>File 菜单 / 工具栏 / CAM 标签页</td></tr>
          <tr><td><kbd>F</kbd></td><td>Fit view — 把零件或载入的程序适配到画布</td><td>View 菜单 / 工具栏</td></tr>
          <tr><td><kbd>⌘Q</kbd></td><td>退出 FarisCAM</td><td>File 菜单</td></tr>
          <tr><td>鼠标滚轮</td><td>放大 / 缩小画布</td><td>画布</td></tr>
          <tr><td>按住左键拖动</td><td>平移画布</td><td>画布</td></tr>
          <tr><td>鼠标悬停</td><td>右下角实时显示光标坐标（毫米）</td><td>画布 → 状态栏</td></tr>
          <tr><td>点击截图</td><td>在灯箱中放大（再点一次或按 <kbd>Esc</kbd> 关闭）</td><td>本指南</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="about">4. 关于与隐私</h2>
    <p><strong>Help → About FarisCAM</strong> 显示应用名称和版本号（<code>0.4.0</code>）。FarisCAM 完全在本地运行：只有点击 Connect 时才打开串口，不会向任何地方上传数据。界面偏好位于 <code>~/Library/Preferences/com.fariscam.FarisCAM.plist</code>；自定义预设位于 <code>~/Library/Application Support/FarisCAM/presets.json</code>。DXF 图纸和导出的 G 代码只会保存在你选择的保存位置。</p>

    <h2 id="next">5. 下一步</h2>
    <ul class="checks">
      <li>查找问题：见<a href="faq.html">常见问题与排查</a>。</li>
      <li>回到总览：见<a href="overview.html">界面总览与快速开始</a>。</li>
    </ul>
    """,
}

CHAPTERS["faq"] = {
    "title": "常见问题与排查",
    "summary": "一页看完完整流程、下刀前检查清单，以及 DXF、刀路、仿真、联机和语言最常见问题的解决办法。",
    "lead": "本章汇总新手最常问的问题：一页式完整流程、下刀前的安全检查清单，以及 DXF 导入、刀路、仿真、机器连接和语言问题的「现象 → 原因 → 解决办法」对照表。",
    "body": """
    <h2 id="flow">1. 完整流程一览</h2>
    <ol class="steps">
      <li><strong>画零件</strong>：在 CAD 软件里画成闭合的 2D 外轮廓和孔，导出 DXF（设好单位，几何在模型空间）。</li>
      <li>在 FarisCAM 里 <strong>Open DXF…</strong>（<kbd>⌘O</kbd>），在状态栏核对尺寸和轮廓数量（<code>outer / holes / islands / open</code>）。</li>
      <li>在 <strong>Inspector → CAM</strong> 里<strong>选择预设</strong>（例如「Carbon fibre 3 mm · ⌀3」），按需要调整刀具直径、切深、分层下刀、进给、主轴和桥位。</li>
      <li><strong>可选 — Nest…：</strong>按你的板材尺寸、边距、间距和份数把零件排满一张板。</li>
      <li><strong>Export G-code…</strong>（<kbd>⌘S</kbd>）保存 <code>.nc</code> 文件。</li>
      <li><strong>Simulate G-code…</strong>：打开导出的文件回放，消除所有 ✖ 错误。</li>
      <li><strong>可选 — Machine 标签页：</strong>USB 连接，设好工作原点（Zero XY / Zero Z），点击 <strong>Run G-code on machine…</strong> 选择验证过的文件。</li>
    </ol>
    <div class="tip">
      <span class="tag">提示</span>第 1–6 步只需要一台 Mac 就能完成，只有第 7 步需要 GRBL / FluidNC 雕刻机。
    </div>

    <h2 id="checklist">2. 下刀前检查清单</h2>
    <ul class="checks">
      <li>FarisCAM 里的刀具直径 = 主轴里实际装的刀具。</li>
      <li>切穿板材时 Cut depth = 板材厚度；桥位已开启（4 个、宽 6–8 mm 是不错的默认值）且厚度小于板材厚度。</li>
      <li>分层下刀、进给和扎入速度适合该材料（可参考内置预设作为起点）。</li>
      <li>如果用了排版：Margin 和 Gap 足以容纳刀具半径以及凸出的桥位。</li>
      <li>仿真显示「✓ No issues」，没有意外的空切。</li>
      <li>机器：板材已夹紧，工作原点（Zero XY / Zero Z）设在板材上表面，物理急停在手边，第一遍先空跑。</li>
    </ul>

    <h2 id="common">3. 常见问题与解决办法</h2>
    <div class="table-wrap">
      <table>
        <thead><tr><th>现象</th><th>可能原因</th><th>解决办法</th></tr></thead>
        <tbody>
          <tr><td>导入后零件尺寸不对</td><td>DXF 没有设置单位或单位设错</td><td>在 CAD 里设置单位后重新导出；把状态栏的 <code>W × H</code> 和实际尺寸对比。</td></tr>
          <tr><td>提示 \"No geometry\" 或画布空白</td><td>图纸只包含 FarisCAM 忽略的实体，或几何在块 / 图纸空间 / 三维里</td><td>把几何移到模型空间、分解块，使用 2D 的 LINE / LWPOLYLINE / CIRCLE / ARC / ELLIPSE / SPLINE 实体。</td></tr>
          <tr><td>轮廓显示为 <code>open</code> 而不是外轮廓 / 孔</td><td>多段线或圆弧之间有缺口</td><td>在 CAD 里闭合环（合并、闭合、端点吸附）后重新导出。</td></tr>
          <tr><td>\"hole loop skipped: too small for ⌀X mm tool\"</td><td>孔比刀具还小</td><td>换更小直径的刀具，或者不切这个孔。</td></tr>
          <tr><td>警告 \"cuts below plate bottom (Z &lt; −…)\"</td><td>CAM 的 <strong>Cut depth</strong> 小于程序里的切削深度</td><td>点 Simulate G-code… 之前先选中导出时使用的预设（或把 Cut depth 设为板材厚度）。</td></tr>
          <tr><td>仿真提示 \"exceeds soft limits\"</td><td>X/Y 坐标超出 ±300 mm 或 Z 超出范围</td><td>检查 CAD 图形位置 / 排版板材尺寸；把程序放在检查范围内或移到预期区域。</td></tr>
          <tr><td>Machine 标签页显示 \"(no serial ports found)\"</td><td>数据线、驱动问题，或端口被其他程序占用</td><td>使用 USB 数据线和直连端口，退出 Arduino IDE / Candle 等其他发送软件，重新插拔后点 ⟳，再选择新端口。</td></tr>
          <tr><td>任务因错误停止</td><td>控制器报警（限位、复位、错误行）</td><td>点 <strong>E-STOP</strong>（软复位），排查原因，再点 <strong>Unlock $X</strong>，检查文件后重新运行。</td></tr>
          <tr><td>macOS 拦截首次打开</td><td>临时签名，未公证</td><td>点 <strong>Done</strong>，执行 <code>xattr -dr com.apple.quarantine /Applications/FarisCAM.app</code> 后重新打开。见<a href="install.html">安装、启动与文件</a>。</td></tr>
          <tr><td>界面语言不对</td><td>在你手动选择前，FarisCAM 一直跟随系统语言</td><td>用 <strong>View → Language → 简体中文 / English / …</strong> 选择，选择会被记住。见<a href="appearance.html">外观、语言与快捷键</a>。</td></tr>
          <tr><td>预设删不掉 / 预设名称存不了</td><td>内置预设受保护；重名会被拒绝</td><td>只有用 <strong>Save…</strong> 保存的自定义预设能用 ✕ 删除；名称与内置预设冲突时换一个名字。</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="next">4. 了解更多</h2>
    <ul class="checks">
      <li>项目主页与下载：<a href="https://github.com/Kboushi/fariscam" target="_blank" rel="noopener">github.com/Kboushi/fariscam</a>；最新 DMG 在 Releases 中。</li>
      <li>命令行构建与重新生成图标：见<a href="install.html">安装、启动与文件</a>。</li>
      <li>示例文件：仓库中的 <code>examples/quad_plate.dxf</code> 和 <code>examples/quad_plate_cf3.nc</code>。</li>
      <li>还是没解决？查看对应章节：<a href="overview.html">快速开始</a>、<a href="dxf.html">DXF 导入</a>、<a href="toolpath.html">刀路参数</a>、<a href="nest.html">板材排版</a>、<a href="export.html">导出 G 代码</a>、<a href="simulate.html">仿真与检查</a>、<a href="machine.html">联机控制</a>。</li>
    </ul>
    """,
}

import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from fariscam_docs_3d import CHAPTERS_3D
CHAPTERS["threed"] = CHAPTERS_3D['zh']
