---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/glossary.md]
type: kit
status: current
---
# 术语表

本手册使用术语的简短定义。

## ***anonymized***
工具包在报告、文档和日志中代替个人标识（Windows 用户名、邮箱、主目录路径）的词，遵循 GDPR（欧盟法规 2016/679）的数据最小化原则。二进制资源中名称会被同长度星号覆盖。仅适用于你自己的文件，绝不触碰 Epic 创建的资源。

## 智能体
只有一个窄职责并拥有自己指令的辅助，例如 coder 或 QA 智能体。智能体是 `~/.config/opencode/agents/` 中的文件。见[[your-team|你的团队]]。

## Aura
控制台的强调色（六种选择，用标题下的小方块选择）。状态颜色永不受它影响。

## 蓝图
工具包学到的某类地图构建方式：布局、游戏循环、设备及其连线、带观察数值的规则、构建顺序。保存在类型技能中，地图变化时重写。

## 控制台
本地网页 `http://127.0.0.1:8765/`，显示智能体工作。见[[the-console|控制台]]。

## 章程
`/game-plan` 写在 `CONSTITUTION.md` 中的一页游戏规则：带理由的原则、禁用词、名称和预算，以及自我修复块。违反它的计划或任务是 CRITICAL 发现。见[[from-idea-to-game|从想法到可玩的游戏]]。

## Content 文件夹
UEFN 项目的 `Content/` 文件夹。在这里启动 OpenCode，工具包的项目文件也放在其中。

## 策展
社区流程中的一步，提出哪些经验应被推广。维护者在发布前验证每项提案。见[[community|社区]]。

## Doctor / 健康检查
`/kit-doctor`，检查项目工具包文件健康状况的命令。

## Drift
控制台按钮，让 Aura 自行从一个颜色淡入下一个。

## 五个需求
`/kit-doctor` 在项目中检查的：说明、状态、验证、范围、交接。

## 游戏规格
`/spec` 写的 `GAME-SPEC.md`：创意、循环、故事、成功标准和风险。说明游戏是什么和为什么，从不说明如何构建。与 `SPEC.md` 不同，后者从已有代码推导。

## 类型
Epic 官方 Discover 类型之一。工具包在保存任何内容前请你确认类型和地图变体。

## 钩子
事件发生时 OpenCode 自行运行的命令，例如试玩结束。

## 工具包
整个包：智能体、技能、规则、项目脚手架和控制台。

## 经验
从地图学到的一条简短通用知识，带信任等级。你批准、编辑或拒绝每条。见[[skills-and-lessons|技能与经验]]。

## 循环（MVP）
五行描述的最小可玩游戏：行动、规则、奖励、结束、重玩（为什么再玩）。规格的第一段故事就是循环本身。

## 地图变体
类型内某类地图的自由名称，例如 pillars 或 checkpoint-race。

## MCP
Model Context Protocol，Claude 与运行中的 UEFN 编辑器通信的方式。服务器监听 8000 端口。见[[mcp-engine|MCP 引擎]]。

## 试点演示
Chicken Roundup，随工具包附带的完整示例（规格、章程、计划、任务、试玩清单）。`/demo`（或 `/demo --auto`）在全新的空测试项目中运行，绝不在你的真实地图中。

## 像素波
数据变化时一小波半透明方块扫过面板的动画。

## 计划
`/game-plan` 写的 `PLAN.md`：每段故事的设备、Verse 文件、资源、手动步骤、构建顺序以及降低每个风险的任务。

## 计划优先
在 `ROADMAP.md` 中打开带验收标准的任务前不写代码的规则。

## 已发布地图
在 Epic 一侧有岛屿代码的地图。只有已发布地图的经验才能与社区分享。

## 准备度
评分页满分 100 的一个诚实数字：只有已验证工作才计入。

## 配方
逐步重建某物（设备、机制、地图模板、材质）的方法，带 Verse 代码。与经验不同：经验是短规则。见[[community|社区]]。

## 还原点
用 `/restore-point` 创建的 Verse 代码与文档快照。

## 第二大脑
项目外的纯文本文件夹（Obsidian 知识库），由 `second-brain-librarian` 维护。它保存有效和无效做法、经验以及工具包自身知识，每个项目都会读取。没有给它文件夹时关闭。见[[the-second-brain|第二大脑]]。

## 热缓存
第二大脑中的 `wiki/hot.md`：十几行说明正在做什么、最近变化以及未完成事项。每次会话首先读取。

## 自我修复
工具包自行修复小缺陷，只限章程封闭清单中的项（每个缺陷 3 次尝试、每次会话 10 次，带还原点和撤销）。更大的先询问。

## 技能
一文件夹知识，Claude 只在任务需要时读取。见[[skill-catalog|技能目录]]。

## 参考来源
规格和计划中列出研究步骤使用了什么（第二大脑、类型经验、技能、配方）的章节。“未找到”也是诚实答案。

## UEFN
Unreal Editor for Fortnite。

## Verse
UEFN 的编程语言。

## Related articles
- [[your-team|你的团队]]
- [[the-console|控制台]]
- [[from-idea-to-game|从想法到可玩的游戏]]
- [[community|社区]]
- [[skills-and-lessons|技能与经验]]
- [[mcp-engine|MCP 引擎]]
- [[the-second-brain|第二大脑]]
- [[skill-catalog|技能目录]]

## Sources
- The kit manual, chapter "术语表" (docs/manual/glossary.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.
