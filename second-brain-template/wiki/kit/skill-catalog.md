---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/skill-catalog.md]
type: kit
status: current
---
# 技能目录

技能是小型知识文件夹，Claude 只在任务需要时读取。每个技能都有简短描述（让 Claude 不加载内容也知道何时相关）、高密度正文，以及按需加载细节的 `references/` 文件夹。这能让会话保持低成本。想了解会从你的地图中学习的技能，请阅读[[skills-and-lessons|技能与经验]]。

## 构建地图

| 技能 | 它能给你什么 |
|---|---|
| `verse-patterns` | 可复用 Verse 写法：状态机、多人权威、集中日志与计时器、对象池、回合推进。编码智能体在从头编写常见模式前会阅读对应文件。 |
| `uefn-device-gotchas` | 各类设备怪癖：DemoDisplay 尺寸与朝向、Elimination Manager 与 Item Granter 时机、Storm Controller 与 Player Spawner 放置。 |
| `uefn-lessons` | 跨所有项目遇到的 Verse、UEFN 与 MCP 错误。编写或调试 Verse 前阅读，发现不显然的问题时补充。 |
| `mcp-tool-contracts` | 一张“我想通过 MCP 服务器做什么”和“确实能用的精确工具”对照表。编码、QA 和初始化智能体都使用它，而不是各自描述检查。 |
| `performance-uefn-checklist` | 项目初始化静态审查时运行的简短检查清单，QA 观察帧率时也会使用。 |
| `brand-collections-uefn` | 识别项目基于哪个官方 Fortnite 合集（TMNT、LEGO、Fall Guys 等），以及如何为新合集记录标记。 |
| `game-ui-designer` | 商店、任务或传送点等游戏内界面的风格指南。仍是草稿，会随着你添加参考示例而增长。 |
| `ui-motion-decisions` | 决定游戏内 UI 时刻是否应该做动画，然后在构建任何动效前确定目的、频率、属性、曲线和时长。 |
| `motion-review` | 审查现有 UI 动效并给出排序发现、具体修复和 BLOCK、APPROVE WITH CHANGES 或 APPROVE 结论。 |
| `motion-performance` | 诊断卡顿的 UEFN UI 动效：指出原因、最小修复以及能在目标硬件上证明的测量方法。 |
| `motion-audit-plan` | 审查整个 UEFN 项目的 UI 动效，写出带优先级且自包含的修复计划，不改源代码文件。 |
| `ui-stress-test` | 向 UEFN 界面输入现实最坏情况数据，暴露仅开发用的演示/最坏开关，并在修复前报告所有问题。 |
| `motion-vocabulary` | 把模糊的动效描述转化为精确术语、相近替代方案以及可能的 UEFN 实现方式。 |
| `verse-ui-kit` | 如何用 Epic 免费的 Verse UI Kit 构建和连接界面：焦点、手柄、返回、共享点击事件，以及 Epic 更新指南时该做什么。仍是草稿。 |
| `console-ui` | 如何用工具包共享颜色和部件构建或修改控制台任意页面，使所有页面外观与脉冲节奏一致。`Claude/hooks/ui_lint.py` 会检查。 |
| `dream-illustration` | README、宣言和理念中的手绘图片风格，以及绘制它们的脚本，让新图片与旧图一致。 |
| `project-scoring` | 控制台评分页如何按项目计划衡量进展：每个标准计算什么、任务如何关联标准，以及新标准如何提出和批准。 |
| `fab-product` | 准备 Fab 产品：对照 Epic 规则检查包，根据代码生成 Documentation 和 FabListing 文本，并写出干净的 zip。 |
| `economy-sim` | 用数字规划经营或竞技场经济：每个里程碑耗时、哪个生成器永远不值得买。纯算术，无需编辑器。 |
| `genre` | 你的类型技能，从真实地图中填充。见[[skills-and-lessons|技能与经验]]。 |
| `uefn-disciplines` | 索引：你指出一个概念（反馈、布局、镜头、敌人、波次、商店、任务）或类型，它告诉你该读哪个技能或配方。 |
| `game-feel-uefn` | 按事件重要程度，用声音、特效和屏幕文字分层反馈。 |
| `uefn-pcg` | 用 MCP 制作的 PCG 图在区域中散布道具、树和石头：顺序、放置陷阱以及该问负责人什么。 |
| `uefn-profiling` | 通过 MCP 测量性能：Spatial Profiler 指标与热点、Insights 轨迹和内存快照，以及该报告什么。 |
| `uefn-asset-budget` | 生成或导入道具的门禁：三角面范围、单一材质、简单碰撞、贴图尺寸、厘米缩放、编辑器测试和记录。 |
| `uefn-quests` | 使用 UEFN 43.00 可发布的 Verse Progression API 制作自定义任务：部件、工作流、编译错误及修复、最小示例。 |
| `uefn-version-upgrade` | 每个新 UEFN 发布的固定流程（约每 15 天）：对比 Verse API 和工具，更新工具包中少数版本事实位置，发布前检查项目。每次发布的说明，从 43.00 开始。 |
| `uefn-epic-skills` | 何时阅读 MCP 提供的 Epic 官方编辑器技能（PCG、Sequencer、MetaSound、灯光、生成媒体），以及 Epic 和工具包技能同时适用时以哪个为准。 |
| `level-design-uefn` | 先灰盒，尺寸按真实角色测量，张弛有度，门禁先教学再考核，没有死路。 |
| `camera-audio-uefn` | 何时切换镜头及如何还给玩家，以及保持可读性的音频混音。 |
| `game-ai-uefn` | 敌人和生物的角色、数量与压力，以及如何保持地图流畅。 |

## 降低 Token 消耗

| 技能 | 它能给你什么 |
|---|---|
| `token-aware-coding` | 适用所有智能体的习惯：定向搜索而不是读整个文件、精确提及文件、不重读已在上下文中的内容。 |
| `docs-librarian` | 文档改动的一次性规则：分类变化、更新所有涉及文件（控制台、手册、CHANGELOG、发布文本）、重建并检查一次，然后用五行报告。 |
| `second-brain-query` | 狭义查询第二大脑以保持回答简短的规则，以及不消耗 Token 的免费检查（`status`、`done`、`quotes`、`links`、`hot`）。 |
| `discover-retention` | Discover 使用的信号事实（跳出率、QPTR 等），以及尝试过的留存想法和结果的日志。 |

## 发展地图

这八个技能关注地图存在之后的事：被发现、被点击、被玩得更久和被再次访问。你不需要知道它们名字。用平实语言和 **growth-manager** 交流（*帮我规划发布*、*为什么我的点击率低*、*给这张地图写个缩略图*），它会选一个技能或按合理顺序串联多个。你也可以自己指定技能：*这次用 fortnite-thumbnail-pro 技能*。

| 技能 | 何时使用 |
|---|---|
| `fortnite-analytics-coach` | 你粘贴 Creator Portal 数据（点击率、游玩时长、第 1 天和第 7 天留存、CCU）或请求性能解读。它返回按优先级排列的计划。 |
| `fortnite-competitor-analyzer` | 你问所在类型中什么有效。它研究公开跟踪器上的热门地图并找出你能脱颖而出的地方。 |
| `fortnite-marketing-launch` | 你即将发布，或想推广在线地图。带内容日历的发布前、发布和发布后计划。 |
| `fortnite-retention-gamedesign` | 玩家太早离开。从设计层面修复新手引导、核心循环、进度和节奏。 |
| `fortnite-social-trailer` | 围绕强有力的第一秒编写预告片脚本、短视频钩子和说明文字。 |
| `fortnite-thumbnail-pro` | 遵循 Epic 规则（1920x1080、无标题党）的缩略图概念和生成提示词。 |
| `fortnite-title-description` | 完整发布包：标题、描述、类型、四个标签、三行玩法说明（检查字符数），以及社区博客文本。 |
| `fortnite-update-writer` | 更新说明、简短 Discord 版本和让玩家想回来的公告。 |
| `fortnite-growth-lessons` | 共享记录：增长工作中真正有效或失败的做法。在上面八个技能之前阅读，有真实结果时补充。 |

> **注意** `growth-manager` 不碰 Verse 或设备，也绝不写 `STATUS.md`、`ROADMAP.md` 或 `BUGS.md`。

## UEFN MCP 技能

十四个基于 Epic MCP 的 388 个工具构建的技能，在实验室项目中测试过。按区域的细节、配方（每个都有 `verified` 或 `unverified` 状态）和覆盖报告位于 `mcp-tool-contracts` 的参考文件中。

| 技能 | 它能给你什么 |
|---|---|
| `uefn-mcp-lab-guard` | 智能体如何在实验室项目中安全尝试 MCP 工具：GUID 路径形式、守卫拒绝什么及原因、绝不绕过拒绝。 |
| `uefn-validation-failure-diagnosis` | 当 `StartSession` 因 `Validation failed` 失败时该做什么（例如多余的 TargetPoint Actor），以及如何阅读验证日志。 |
| `uefn-create-use-remove-one-script` | 在一次脚本调用中创建、使用并移除测试对象，让失败不会在关卡里留下杂物。 |
| `uefn-mcp-heavy-calls` | 重型 MCP 读写成本限制：哪些调用慢或大，以及如何批处理或过滤。最严重的两个还会被钩子拒绝。 |
| `uefn-ui-widgets` | 通过 MCP 操作控件蓝图：控件树、文本、Verse 字段、MVVM 绑定、动画。 |
| `uefn-assets-data` | 通过 MCP 创建、查找、复制、移动和删除资源与数据表。 |
| `uefn-editor-logs` | 只读取操作后新增的编辑器日志行；日志过滤器和客户端日志限制。 |
| `uefn-level-devices` | 放置和编辑 Actor 与设备、标签、文件夹、事件绑定、实体和设备属性。 |
| `uefn-editor-dispatch` | 编辑器写入的唯一受检入口：检查岛屿、命名所碰资源、串行化冲突、读回。 |
| `uefn-plan-verify` | 小型任务叶子，带书面 Done.when 检查，然后诊断、修复、用独立证据验证。 |
| `uefn-private-publish` | 上传私有岛屿构建、保存访问代码，并在声称可发布前于客户端验证。 |
| `uefn-safe-verification` | 在一次性状态下验证构建或脚本；读回结果且不在负责人项目中留下痕迹。 |
| `uefn-agent-discipline` | 效率与证据规则：批量读取、只搜索一次、守住自己的通道、优先使用已映射工具、证明结果。 |
| `uefn-verse-build` | 通过 MCP 读取、写入、构建和修复 Verse：写入、BuildAll、读取错误、修复循环。 |
| `uefn-session-regression` | 编辑器内游玩冒烟测试：StartSession、StartGame 就绪检查、日志结论、StopGame、StopSession。 |
| `uefn-scripting-batch` | 在一次服务器端脚本中运行五个或更多 MCP 调用，以及其中的陷阱（无回滚、守卫在脚本内失效）。 |
| `uefn-materials` | 材质与材质实例：创建、参数、父级、使用标志。 |
| `uefn-vfx-niagara` | Niagara 系统和发射器：创建、添加与设置模块、读取和恢复。 |
| `uefn-physics-mesh` | 通过 MCP 处理静态网格、骨骼网格、物理资源和贴图，并列出已知被拒绝或易崩溃的工具。 |
| `scenegraph` | 从 Verse 创建和连接 Scene Graph 实体、组件和实体预制体：生成、查询、物品授予、相机以及服务器权威下的读回。 |
| `virtualpointer` | 跨平台指针输入：TouchMapping、PointerSelect/PointerZoom、点按和滑动手势、屏幕反投影与世界追踪。 |
| `localization` | 项目本地化、PO 导出、经审核的自动与人工翻译、L10N 资源和可本地化的 Verse 或 UMG 文本。 |
| `animation` | 导入、重定向、烘焙和播放骨骼动画：Mixamo/FBX、IK Rig、AnimSequence、Animated Mesh 设备和玩家动画控制器。 |
| `playtester` | 带步骤脚本、每步证据和并发测试者的短时观察试玩，用于判断玩家实际看到和做了什么。 |
| `asset-authoring` | 集成式 3D 资产制作路线：建模、雕刻、UV、PBR、绑定、QA，然后对照 UEFN 预算检查并导出。 |
| `blender` | 通过 MCP 驱动 Blender：检查场景、运行 bpy 编辑、清理 UV、材质和碰撞、按明确轴向与缩放导出给 UEFN。 |
| `asset-optimization` | 导入前预算门禁：三角面、单一材质、简单碰撞、贴图尺寸、厘米缩放、LOD 和编辑器结论。 |
| `unreal-export` | 从 Blender 导出到 UEFN：UCX 碰撞命名、应用变换、稳定插槽与骨骼、LOD、材质槽和导入后检查。 |
| `islandsettings` | 会话核心设置：MaxPlayers、起始职业、队伍和重生规则，每个玩家槽一个 Player Spawn Pad，并检查满员房间。 |
| `metahuman` | UEFN 的 MetaHuman 流程：Creator、Mesh to MetaHuman、UEFN Export、NPC Spawner 连接、面部与身体动画以及毛发预算。 |
| `tester` | 可重复的 UEFN 测试：设备图模拟、Verse 测试断言和会话探针，带清理和记录的结论。 |
| `game-design-review` | 跨领域设计分诊：把平淡、迟缓或不公平的反馈转化为三个带优先级、负责人技能和证据的修复。 |
| `balance-check` | 找出过强选项、断裂进度和支配策略，然后给出可重复检查的单旋钮修复。 |
| `art-bible` | 岛屿的一页式视觉契约：玩法可读性、形状语言、调色板、表面处理、UI 基调和验收标准。 |
| `asset-audit` | 项目级资源清单：命名漂移、重复、孤立、缺失引用，以及按优先级排序并可审查的清理计划。 |
| `content-audit` | 设计到岛屿的差距表：承诺功能与已交付、部分、占位或未记录功能的对照，按玩家影响排序。 |
| `playtest-report` | 结构化试玩证据：每步结果、严重程度、系统、一个修复和下次运行的一个证明步骤。 |
| `soak-test` | 长会话 UEFN 测试协议：泄漏、FPS 衰减、重复生成缺陷、迟到加入者和循环疲劳。 |
| `security-audit` | 奖励、库存和隐藏状态的滥用路径审查：客户端信任、重复触发、权威和验证修复。 |
| `vertical-slice` | 最小完整可玩岛屿：一个循环、一个区域、一个遭遇、一个奖励，以及明确的继续/修复/停止结论。 |
| `review-all-gdds` | 跨文档冲突矩阵：对立规则、支配策略、依赖缺口和支柱漂移，并给出负责人决策。 |
| `prototype` | 针对一个带预先定义信号的设计假设的最便宜一次性测试，给出 PROCEED / PIVOT / KILL 结论。 |
| `uefn-editor-automation` | 已安装 Python 编辑器自动化的安全地图：批量编辑、关卡健康、竞技场、Verse 桥接和怪癖，同时优先使用 Epic 官方 MCP。 |

## 设计评审、测试、美术与动效

| 技能 | 它能给你什么 |
|---|---|
| `art-bible` | 在资产制作前定义 UEFN 或 Fortnite 岛屿的视觉规则：轮廓、调色板、形状语言、表面处理、UI 基调和验收标准。 |
| `asset-audit` | 审计 UEFN 项目资源清单中的命名漂移、重复或孤立内容、缺失引用、错误文件夹和损坏依赖。 |
| `asset-authoring` | 用集成 Blender 制作引擎创建并交付 3D 资产：硬表面、雕刻、重拓扑、UV、PBR、绑定、动画、QA 和导出到 UEFN、UE、Unity、Godot、Roblox 或打印。 |
| `asset-optimization` | 导入前对照 UEFN 预算检查道具或材质：三角面范围、单一材质、简单碰撞、贴图尺寸、厘米缩放、LOD 和编辑器测试。 |
| `balance-check` | 找出 UEFN 或 Fortnite 游戏中的平衡问题——过强或无用的选项、断裂进度、支配策略和不公平奖励——并返回带可重复检查的简明排序修复列表。 |
| `blender` | 通过 MCP 驱动 Blender 完成 UEFN 资产工作：检查场景、运行 bpy 操作、导入导出 FBX 或 glTF、设置材质、UV 和碰撞，并路由依赖干净 Blender 场景的许多美术子技能。 |
| `content-audit` | 比较游戏设计文档承诺与 UEFN 项目实际包含的内容，找出已宣布但缺失或仅部分构建的模式、关卡、角色、物品或机制。 |
| `game-design-review` | 对 UEFN 或 Fortnite 游戏创意、原型或设计文档进行跨领域评审，把平淡、迟缓或不公平等模糊反馈转化为简短的优先级修复列表。 |
| `islandsettings` | 设置 UEFN 岛屿会话核心：MaxPlayers、起始职业、队伍和重生规则，并强制每个玩家槽一个 Player Spawn Pad。 |
| `localization` | 本地化 UEFN 岛屿：项目设置、导出本地化 PO 文件、自动与人工翻译、L10N 资源文件夹，以及真正可翻译的 Verse 或 UMG 文本。 |
| `metahuman` | 为 UEFN 创建和组装 MetaHuman 角色：MetaHuman Creator、Mesh to MetaHuman、UEFN Export、NPC Spawner 连接、面部与身体动画以及毛发性能。 |
| `motion-audit-plan` | 审计 UEFN 项目中的所有 UI 动效，并写出带优先级、自包含的修复计划，不改源代码文件。 |
| `motion-performance` | 诊断 UEFN 中卡顿或掉帧的 UI 动效，返回明确原因、有限修复和能证明效果的测量方法。 |
| `motion-review` | 审查 UEFN 项目中现有 UI 动效，返回排序发现、具体修复和清晰结论。 |
| `motion-vocabulary` | 把模糊的动效描述转化为精确术语和相近替代方案，再映射到 UEFN 实现方式。 |
| `playtest-report` | 把原始试玩笔记、录像或观察转化为结构化 UEFN 报告：每步证据、严重程度、受影响原则、具体修复和下次运行的证明步骤。 |
| `playtester` | 与一或多个测试者运行真实可观察试玩：简短步骤脚本、约每秒一个操作，并记录 Fortnite、UEFN、UE 或 Godot 构建中的反应。 |
| `prototype` | 用最便宜的一次性构建测试一个游戏创意，回答一个设计问题，然后明确给出 PROCEED、PIVOT 或 KILL 结论。 |
| `review-all-gdds` | 交叉检查多份 UEFN 设计文档中的矛盾、冲突规则、支配策略、依赖缺口和偏离岛屿核心支柱的问题。 |
| `scenegraph` | 从 Verse 创建和连接 UEFN Scene Graph 实体、组件和实体预制体，带读回和权威检查。 |
| `security-audit` | 审查 UEFN 岛屿中的作弊、客户端信任、利用路径、存档或分数操纵以及玩家间信息泄露，并给出服务器权威修复。 |
| `soak-test` | 运行更长 UEFN 会话，发现短时冒烟测试漏掉的失败：内存增长、FPS 衰减、重复生成缺陷、循环疲劳和会话后期边界情况。 |
| `tester` | 运行 UEFN 测试套件：设备图模拟、Verse 测试断言和会话探针，无需人工试玩即可验证设备和逻辑。 |
| `uefn-editor-automation` | 把已安装的 UEFN Python 自动化包映射到安全的游戏制作任务——关卡健康、程序化竞技场、资源整理、Verse 桥接和已记录的编辑器怪癖——同时优先使用 Epic 官方 MCP。 |
| `ui-motion-decisions` | 决定游戏内 UI 时刻是否应该有任何动画，然后为 UEFN 界面确定目的、频率、属性、曲线和时长。 |
| `ui-stress-test` | 用现实的极端数据压力测试 UEFN 界面，在任何修复前报告每个问题。 |
| `unreal-export` | 把 Blender 资产导出到 Unreal 和 UEFN，处理关键兼容细节：UCX 碰撞命名、LOD、插槽、骨骼网格、材质槽和导入后检查。 |
| `vertical-slice` | 构建 UEFN 岛屿的最小完整可玩切片——核心循环、一个区域、一个遭遇、最小 UI 和一个奖励——让团队在扩展内容前判断真实游戏。 |
| `virtualpointer` | 用 Verse Enhanced Input 为 UEFN 添加跨平台指针输入：TouchMapping、PointerSelect、PointerZoom、滑动与点按手势、屏幕反投影和世界追踪。 |

## 它们放在哪里

用户级技能安装到 `~/.config/opencode/skills/<name>/`。工具包不会删除你自己添加的技能。项目可以在自己的 `.opencode/agents/` 文件夹放入同名智能体来覆盖任意智能体；项目版本获胜，且只在该项目中生效。

## Related articles
- [[skills-and-lessons|技能与经验]]

## Sources
- The kit manual, chapter "技能目录" (docs/manual/skill-catalog.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.
