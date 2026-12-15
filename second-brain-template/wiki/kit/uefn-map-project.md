---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/uefn-map-project.md]
type: kit
status: current
---
# UEFN 地图项目

工具包会向一个作为**地图**（你会游玩并发布的岛屿）的项目中放入什么，以及会生成哪些文档。

## 初始设置

从项目的 `Content` 文件夹打开会话。如果项目还没有工具包，工具包会问它是地图还是 Fab 产品。回答**地图**，它会显示将复制多少文件、征求你的同意、把 `project-template/` 的内容复制到 `Content/`（绝不覆盖已存在文件）并运行设置步骤。钩子从下一次会话开始生效。手动方式见[[quick-start|快速开始]]。

## 从地图中学习

工具包在每次会话开始时读取 Verse 代码、文档和设备。如果想立即执行，在知识页按**从本地图学习**：工具包会自行准备设备与机制配方，智能体在下一条回答末尾完成学习（蓝图与操作经验）。你在“待批准”标签页批准结果。

## 项目里有什么

| 位置 | 内容 |
|---|---|
| `AGENTS.md` | 项目身份以及智能体遵循的规则。 |
| `.opencode/` | 命令（`/verse-check`、`/handoff`、`/devlog`、`/jam-check`、`/concept-card` 等）和预先批准的安全命令。 |
| `Claude/hooks/` | 脚本和控制台页面，由工具包自行更新。 |
| `Claude/docs/` | 项目自己的文档，列在下方。这是**你的数据**：工具包绝不覆盖。 |
| `Claude/logs/` | 日志：Verse 改动、构建错误、控制台事件。 |

## 工具包生成的文档

- **`SPEC.md`**：地图是什么以及如何运作。
- **`ROADMAP.md`** 和 **`STATUS.md`**：计划以及当前进度。
- **`BUGS.md`**：已知问题，已解决项会压缩保留。
- **`RETENTION-NOTES.md`**、**`RELEASE-READINESS.md`**、**`TEST-PLAN.md`**、**`DESIGN-SYSTEM.md`**、**`DEPENDENCY-MAP.md`**：按工作需要填写。
- **`map/`**：Verse 代码与设备地图，智能体读取它而不是整个项目。
- **`HANDOFF.md`**：由 `/handoff` 为下一次会话编写。
- **`concept-card.md`** 和 **`devlog.md`**：由 `/concept-card` 和 `/devlog` 编写，主要用于 Game Jam。
- **`archive/`**：从智能体读取的文件中移出的旧状态条目和旧头注释历史。

## Verse 文件

每个 Verse 文件开头都有文件名、始终保持更新的英文摘要、真实日期和版本。文件里不保存修改历史：每次修改是一行记录，写入 `Claude/logs/verse-changes.jsonl`。

## 为什么工具包放在项目里

`Content` 是 UEFN 同步的文件夹，所以更换电脑时文档和日志会随项目一起走。地图由你发布，把工具包文件放进去没有危害。Fab 产品恰好相反：见下一章。

## Related articles
- [[quick-start|快速开始]]

## Sources
- The kit manual, chapter "UEFN 地图项目" (docs/manual/uefn-map-project.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.
