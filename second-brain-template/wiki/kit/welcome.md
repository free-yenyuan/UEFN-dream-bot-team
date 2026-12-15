---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/welcome.md]
type: kit
status: current
---
# 这套工具包是什么

为你的 UEFN 地图服务的 35 个 AI 智能体团队，一个可以观看它们工作的控制台，以及一套会从你构建的每张地图中学习的工具包。

Dream Bot Team 是一套面向 UEFN（Unreal Editor for Fortnite）的 [OpenCode](https://opencode.ai/docs/) + DeepSeek 配置。不是一个助手包揽一切，而是由各司其职的专家组成团队：有人写 Verse 代码，有人检查代码，有人维护计划和文档，有人在发布前给出通过或不通过的判断。它由一位同时管理约 50 个岛屿的创作者制作，用来避免把这些岛屿搞混。

## 它能为你做什么

- **在安全闭环中编写和修复 Verse 代码。** 编码智能体遵循“编译—修复”循环，两个独立评审在任务算完成前检查每一项工作。
- **维护计划。** 每个改动都从 `Claude/docs/ROADMAP.md` 中的任务开始。写代码的智能体不能自行开启或关闭任务。
- **每次试玩后自动发现回归问题，** 并更新你的文档。
- **从你的地图中学习。** 它读取你的 Verse 代码、文档和设备，为你的游戏类型提出经验建议，由你批准。参见[[skills-and-lessons|技能与经验]]。
- **让你看到正在发生什么。** 本地控制台会在每个智能体工作时点亮它。参见[[the-console|控制台]]。
- **帮助地图被更多人发现，** 提供八个增长技能，覆盖标题、缩略图、预告片、发布计划和更新公告。

## 它不做什么

- 它不替代 UEFN 或 OpenCode。它运行在 OpenCode 中，在项目 `Content/` 文件夹打开的终端里使用。
- 它不会自行把任何内容发送给任何人。社区经验分享默认开启，但只有在你按下按钮后才会发送，而且只发送经验。参见[[community|社区]]。
- 每个实际改动仍需要你确认。控制台会直白说明：*每次实际改动仍需你确认*。

> **注意** 本工具包采用 MIT 许可证，免费开源，与 Epic Games 无关联。

## 你需要什么

- 已安装 UEFN，并准备好要处理的项目。
- 已登录的 OpenCode。
- Python 3，控制台服务器和学习脚本会用到。主要平台是 Windows；macOS 和 Linux 也提供 `.sh` 版本的钩子。

准备好了吗？前往[[quick-start|快速开始]]。

## Related articles
- [[skills-and-lessons|技能与经验]]
- [[the-console|控制台]]
- [[community|社区]]
- [[quick-start|快速开始]]

## Sources
- The kit manual, chapter "这套工具包是什么" (docs/manual/welcome.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.
