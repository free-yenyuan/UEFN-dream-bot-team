<p align="center"><img src="docs/images/logo.jpg" alt="Dream Bot Team for UEFN：Fortnite 地图的 AI 智能体" width="640"></p>

# UEFN Dream Bot Team：面向 Fortnite 地图的 AI 智能体与 MCP 工具

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square)](LICENSE) [![Latest release](https://img.shields.io/github/v/release/mimmo-the-root/UEFN-dream-bot-team?style=flat-square)](https://github.com/mimmo-the-root/UEFN-dream-bot-team/releases) [![Tests](https://img.shields.io/github/actions/workflow/status/mimmo-the-root/UEFN-dream-bot-team/tests.yml?branch=main&label=tests&style=flat-square)](https://github.com/mimmo-the-root/UEFN-dream-bot-team/actions/workflows/tests.yml) [![GitHub stars](https://img.shields.io/github/stars/mimmo-the-root/UEFN-dream-bot-team?style=flat-square)](https://github.com/mimmo-the-root/UEFN-dream-bot-team/stargazers)
![UEFN: Unreal Editor for Fortnite](https://img.shields.io/badge/UEFN-Unreal_Editor_for_Fortnite-blueviolet?style=flat-square&logo=fortnite&logoColor=white) ![Verse code](https://img.shields.io/badge/Verse-code-informational?style=flat-square) ![format: Agent Skills](https://img.shields.io/badge/format-Agent_Skills-0A7BBF?style=flat-square) ![last commit](https://img.shields.io/github/last-commit/mimmo-the-root/UEFN-dream-bot-team?style=flat-square) ![OpenCode kit](https://img.shields.io/badge/OpenCode%20%2B%20DeepSeek-kit-orange?style=flat-square) ![Fortnite maps](https://img.shields.io/badge/Fortnite-maps-blue?style=flat-square) [![Sitemap](https://img.shields.io/badge/sitemap-xml-lightgrey?style=flat-square)](https://mimmo-the-root.github.io/UEFN-dream-bot-team/sitemap.xml) [![Downloads](https://img.shields.io/github/downloads/mimmo-the-root/UEFN-dream-bot-team/total?style=flat-square&label=kit%20downloads&color=success)](https://github.com/mimmo-the-root/UEFN-dream-bot-team/releases)
![UEFN MCP tools mapped](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmimmo-the-root%2FUEFN-dream-bot-team%2Fmain%2Fdocs%2Fkit-stats.json&query=%24.mcp_tools&label=UEFN%20MCP%20tools%20mapped&color=informational&style=flat-square) ![proven UEFN MCP recipes](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmimmo-the-root%2FUEFN-dream-bot-team%2Fmain%2Fdocs%2Fkit-stats.json&query=%24.recipes_proven&label=proven%20MCP%20recipes&color=success&style=flat-square) ![AI agents](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmimmo-the-root%2FUEFN-dream-bot-team%2Fmain%2Fdocs%2Fkit-stats.json&query=%24.agents&label=AI%20agents&color=success&style=flat-square) ![skills](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmimmo-the-root%2FUEFN-dream-bot-team%2Fmain%2Fdocs%2Fkit-stats.json&query=%24.skills&label=skills&color=informational&style=flat-square) ![lessons](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fmimmo-the-root%2FUEFN-dream-bot-team%2Fmain%2Fdocs%2Fkit-stats.json&query=%24.lessons&label=genre%20lessons&color=success&style=flat-square)


**Dream Bot Team** 是一套免费、开源的 **OpenCode + DeepSeek** 工具包，用一支 AI 智能体团队来构建、测试和改进 **UEFN**（Unreal Editor for Fortnite）地图。你描述游戏；团队负责规划，通过 **UEFN MCP** 构建，编写 **Verse** 代码，由两个独立评审检查工作，并在轮到你的步骤停下来询问你。不会背着你删除任何内容，也不会在你同意前发布任何东西。

**[背后的理念](docs/PHILOSOPHY.md)**（五分钟） | **[故事](docs/MANIFESTO.md)** | **[使用手册](https://mimmo-the-root.github.io/UEFN-dream-bot-team/)**

v1.114 是**第一个里程碑**，不是终点：从想法到可玩 MVP 的完整闭环，也是继续改进的基础。我们不会停在这里。

## 你能得到什么

- **35 个智能体，各司其职**（17 个团队智能体、5 个用于实验室的 UEFN MCP 子智能体，以及 10 个各自负责编辑器一部分工具的区域智能体）。写代码的智能体从不评审自己的代码。
- **计划优先的闭环。** 创意、规格、计划、任务、环境、构建、审计、交付。任务只有在两个独立评审都同意后才算完成，属于你的步骤会显示为“轮到你”，绝不会显示成绿色完成。
- **完整映射并遵循 UEFN MCP。** UEFN 43.00 上有 807 个工具（42.40 上有 388 个），由工具包自行发现和对比，因此静默更新、工具改名都会被发现；每个工具处于四种状态之一（已验证、已响应、未尝试、待重放），已知会导致编辑器崩溃的工具会被拒绝调用。
- **223 个游戏机制目录**（`/mechanic`）：每个机制需要什么、边界情况、常见问题，以及 UEFN 的实现方式。
- **Agent Console 管理后台。** 本地仪表盘：谁在工作、游戏进展到哪里、什么需要你处理、花了多少成本，还有一个按计划逐项评分的评分页。
- **从你的地图中学习**，并把数据保留在你的电脑上。分享经验是可选的，默认私密。
- **Fab 模式**：面向出售的产品，工具包会按 Epic 规则检查包，生成上架文案和用户手册，并且不会在产品里安装任何东西。
- **免费，MIT 许可**，无论是一个岛屿还是五十个岛屿都能用。

## 哪些经过验证，哪些还没有

我们把在真实编辑器中运行过的内容，与只做过离线检查的内容分开列出。每次发布都会重复这张表。

| 部分 | 状态 |
|---|---|
| UEFN MCP 配方（387） | 在真实编辑器中验证，每一项都已运行并读回结果 |
| Chicken Roundup 试点地图（通过 MCP 构建，Verse 可编译，引用可读回） | 已在真实编辑器中构建并读回；完整多人对局仍在验证，试玩后此行会更新 |
| 控制台页面、设计规则、工具包测试（80 步） | 通过测试和 `ui_lint.py` 离线检查；`tool/shoot_consoles.py` 会在真实浏览器中打开每个页面 |
| Fab 检查、经济模拟器、Game Jam 检查、Verse 静态检查 | 在示例项目上离线检查 |

## 什么时候不需要这个工具包

- 你只是改一个设备或一行 Verse。直接问 OpenCode 即可；工具包的计划、评审和文档对十分钟的小修来说太繁琐。
- 你已经很熟悉 Verse，一个助手就够了。当你要同时管理很多地图或需要审计记录时，工具包才更有价值。
- 你的项目不是 UEFN。配方、MCP 地图和智能体全都面向 Unreal Editor for Fortnite。
- 你不使用 OpenCode，或不想在项目里增加额外文件。地图项目会得到 `Claude/` 文件夹和项目规则（Fab 产品不会得到）。
- 你想把 Token 成本压到最低。两个评审和持续更新的文档本来就会消耗 Token。

## 从想法到可玩的游戏

| 步骤 | 你输入 | Claude 编写 | 你决定 |
|---|---|---|---|
| 创意、类型、规格 | `/spec "your idea"` | `GAME-SPEC.md`（5 行核心循环、故事、成功标准、风险、来源） | 类型、一次审批 |
| 原则与计划 | `/game-plan` | `CONSTITUTION.md`、`PLAN.md` | 一次审批 |
| 任务 | `/task-list` | `ROADMAP.md` 中的任务表 | 无需决定 |
| 检查 | `/consistency` | 只读报告 | 先修什么 |
| 环境与试玩 | `/environment`、`/environment --playtest` | 环境检查结果、`PLAYTEST.md` | 只有你能做的步骤 |
| 审计 | `/audit` | `AUDIT.md`：修复小问题，列出严重问题 | 每个严重问题怎么处理 |
| 交付 | `/delivery` | `DELIVERY-GATE.md` | 自己勾选每项，制作私有发布 |

### 试用试点演示

工具包附带 Chicken Roundup：规格、计划、任务和试玩清单。**不要使用你的真实地图。** 新建一个空的 UEFN 项目，在它的 `Content` 文件夹中打开 OpenCode，运行 `/kit-update`，然后运行 `/demo`（由你参与确认）或 `/demo --auto`（AI 自动批准每一步）。文档页上的秒表会为整个流程计时。如果流程停在红色，只做它提示的事，然后继续。

## Agent Console 管理后台

所有页面共用一套设计系统：颜色表示状态（绿色完成，琥珀色轮到你，红色阻塞，青色运行中，灰色未开始），只使用轻量动画，保持可读对比度，用平实语言描述。参见[控制台设计](docs/console/DESIGN.md)与[控制台产品说明](docs/console/PRODUCT.md)。

**控制台**，团队工作总览（演示数据）：

![Agent Console](docs/images/agent-console.png)

**文档**，从创意到交付，显示下一步以及需要你处理的事项：

![Docs page, Plan tab](docs/images/agent-console-docs-plan.png)

**知识**，等待你处理的内容以及工具包学到的东西：

![Knowledge page](docs/images/agent-console-skills.png)

**流程**，以看板方式显示流水线以及各智能体的 Token 消耗：

![Flow page](docs/images/agent-console-flow-of-flows.png)

此外还有：**统计**（时间与 Token）、**评分**（逐项对照计划评估游戏）、**更新**（工具包变更内容）和 **Fab**（产品包是否就绪）。

## 更新内容（v1.108 - v1.124.70）

- **v1.124.70**：OpenCode 通过脚本认领每个中继包（运行文件夹、租约心跳、HEARTBEAT、路线图任务），因此任务页能实时显示它正在做的工作。
- **v1.124.68**：更新页移除 Game Jam 卡片，暂存文件列表会自行重试。
- **v1.124.67**：`exit` 会关闭控制台服务器和流水线守护进程，工具包更新后的 Stop 钩子错误也已消失。
- **v1.124.66**：GitHub 上的发布检查通过：卡住的测试不再让运行器崩溃，仅限 Windows 的重置实验测试在其他平台会跳过。

- **v1.124.61**：路由器安全修复：响应头值不能再拆分响应，对话压缩改为一次读取文本，Origin 检查会拒绝末尾换行。

- **v1.124.60**：三种成本模式（付费/混合/免费）、进度探针保留已启动的包、模型守护上限解除、按工作进程热缓存、守护/看门狗修复、统一模型决策路径。

- **v1.119，每个领域一个智能体。** 十个智能体各自负责 807 个编辑器工具的一部分（读取、关卡与 PCG、资源、设备、Scene Graph、Verse 与会话、UI、特效与音频、性能分析、Sequencer）；守卫会确保每个智能体只在自己的领域内操作。
- **v1.118，机制。** 223 个机制目录，支持 `/mechanic find`、`show` 和 `check`；九种类型的 90 条参考经验；交付门禁加入无障碍检查；经验包支持“全部批准”；知识页数字跟随实验室。
- **v1.117，UEFN 43.00。** 新工具名称、自动发现新增/改名/移除的工具、Epic 技能、每次发布使用的 `uefn-version-upgrade`、任务、性能分析与 PCG 技能、文档页的发布循环条，以及控制台能查看工作进程脚本。
- **v1.116，诚实的检查。** 无法检查的项目会报告“未评估”，绝不报告为通过（交付门禁、评分、`/kit-doctor`），超过 40 KB 的文档分段读取而不是整篇读取。
- **v1.115，类型指南与设计规则。** 策略（塔防）、射击、跑酷/平台、冒险与 RPG、模拟与经营，以及生存和 roguelike 的入门指南；七种机制配方（战利品箱、波次、商店、关卡、需求、有序步骤、检查点）；手感、布局、镜头、声音和敌人的简短设计规则；动效按钮和顶部灯光恢复工作。
- **v1.114，研究与设计。** `/spec` 和 `/game-plan` 从工具包知识出发并记录来源；`/environment` 列出只有你能做的事；所有控制台页面共用一套设计系统（`console-ui` 技能和 `ui_lint.py`）、更轻的脉冲、对齐的数字、无侧边条；理念与哲学以文字和图片呈现。
- **v1.113，从规格到任务。** `/game-plan`、`/task-list`、`/consistency`。
- **v1.112，从想法开始。** `/spec` 支持类型、三个方案和可衡量标准。
- **v1.111，分享内容的统一流程。** 经验、配方、技能和 MCP 证明共用状态与按钮。
- **v1.110，知识页标签页、LEARN、Fab 检查清单。**
- **v1.109，Fab 产品、经济模拟器、安全编辑**（编辑器锁、撤销方案、Verse 静态检查）。
- **v1.108，为 Game Jam 和评分页做好准备**；工具包从 GitHub 自我更新。

所有版本见 [CHANGELOG.md](CHANGELOG.md)。

## 快速开始

阅读 **[使用手册](https://mimmo-the-root.github.io/UEFN-dream-bot-team/)**：15 分钟快速开始、完整安装（每台电脑一次，然后每个项目一次）、团队介绍、逐页控制台说明和故障排查。控制台服务器运行时，同一份手册也会在工具包内 `http://127.0.0.1:8765/manual/` 提供。安装有少数手动步骤，这是有意为之，让你看清装了什么。

## 仓库结构

```
project-template/       复制到每个地图项目 Content/ 文件夹的内容：
                         AGENTS.md、opencode.json、.opencode/commands、.opencode/plugins/dream-team
                         （OpenCode V2 插件 + bridge）、Claude/ 钩子、模板、Agent Console
user-level-agents/      35 个智能体定义，安装到 ~/.config/opencode/agents/
user-level-commands/    13 个全局斜杠命令，安装到 ~/.config/opencode/commands/
user-level-memory/      每次 OpenCode 会话加载的基础规则（AGENTS.md）
user-level-skills/      共享技能，安装到 ~/.config/opencode/skills/
user-level-hooks/       Profile 级 Python 辅助脚本（Fab 实验、工具包安装/同步）
second-brain-template/  可选 Obsidian 知识库，用于复用机制
docs/                   使用手册、OpenCode 集成说明、控制台设计、理念、决策
CHANGELOG.md             版本历史
```

## OpenCode + DeepSeek 快速要点

- **每台电脑安装一次：** 运行 `update-my-profile.cmd`（或 `python tools/install-opencode-profile.py`）。它会合并 `~/.config/opencode/opencode.json`，安装智能体、命令、技能、基础规则、钩子和 OpenCode 插件。
- **DeepSeek：** 启动 OpenCode 前设置 `DEEPSEEK_API_KEY`，或在 OpenCode 中运行 `/connect` 并选择 DeepSeek。工具包默认使用 `deepseek/deepseek-chat`；详见 `data/model-map.json` 和 `docs/OPENCODE-INTEGRATION.md`。
- **UEFN MCP：** `opencode mcp add unreal-mcp --global --url http://127.0.0.1:8000/mcp`（安装器也会把它加入全局配置）。
- **项目：** 把 `project-template/` 复制到 `Content/`，在 `Content/` 中启动 `opencode`，然后让它读取 `Claude/SETUP-INSTRUCTIONS.md`。
- 项目数据文件夹 `Claude/` 和环境变量 `CLAUDE_PROJECT_DIR` 保留历史名称；工具包不再依赖 Claude Code。

## 参与贡献

欢迎提交 Issue 和 Pull Request，见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。如果你发现工具包本身的缺陷，请附上涉及的智能体或钩子、预期结果和实际发生的情况。请遵守[行为准则](CODE_OF_CONDUCT.md)；安全问题请按 [`SECURITY.md`](.github/SECURITY.md) 私下报告。技能机制的部分设计思路改编自第三方项目（MIT，见 `THIRD-PARTY-NOTICES.md`）。

## 许可证

MIT，见 [`LICENSE`](LICENSE)。可用于、复刻、发布到你自己团队的配置中。
