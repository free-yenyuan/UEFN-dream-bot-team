---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/the-second-brain.md]
type: kit
status: current
---
# 第二大脑

一个纯文本文件夹，每个项目都会读取，辅助脚本持续更新它。下一次会话从上一次停止的地方开始。

每个新对话都从空白开始。计划、决策以及上周有效做法，如果不放在辅助脚本能读取的地方就会消失。第二大脑就是那个地方。它位于**任何项目之外**，所以一张地图教的东西，下一张地图可以直接使用。没有给它文件夹时关闭，工具包没有它也能工作；启用后，每张地图都从工具包已知内容开始。

## 它保存什么

| 部分 | 内容 | 谁写入 |
| --- | --- | --- |
| `raw/` | 来源：项目规格与缺陷、Verse 片段、笔记。只读，从不编辑 | 你，或已完成项目 |
| `wiki/` | 相互链接的页面：每个机制、设备、经验或工具包章节一页 | 一个辅助，图书管理员（`second-brain-librarian`） |
| `wiki/hot.md` | 十几行：正在做什么、最近变化、未完成事项 | 图书管理员，每次编译后 |
| `wiki/kit/` | 本手册的 wiki 页面版本，让工具包能回答“工具包怎么做这件事？” | 工具包每次发布构建 |
| `output/` | 可以丢弃的回答和草稿 | 任何辅助 |
| `AGENTS.md` | 知识库规则：页面格式、原地更新规则、工作流 | 你，一次（工具包给模板） |

最先保存的是有效**机制**（Verse 拾取、回合计时器、分数面板）、无效做法（作为反证保留）、每张地图的**经验**以及**工具包自身知识**。一个机制只有一页，而不是每个项目一页：更好的实现出现时，旧版本移到带日期的历史，不同但有效的做法保留为变体。

## 开启它

五步，只做一次。也见[[install|安装]]。

1. 在 UEFN 项目外任意位置创建文件夹，例如 `C:\UEFN_Progetti\second-brain`，包含 `raw`、`wiki`、`output`。
2. 把工具包的 `second-brain-template/AGENTS.md` 复制到该文件夹根目录。在终端检查真实文件名（`dir AGENTS*`）：必须正好是 `AGENTS.md`。
3. 把 `second-brain-template/wiki/kit/` 复制到知识库 `wiki/` 文件夹，并创建 `wiki/index.md` 加一行。
4. 运行工具包的 `update-my-profile.cmd`，然后把知识库完整路径填到 `~/.config/opencode/AGENTS.md` 规则 11（“Second brain path”）。更新还会添加规则 15，告诉每次会话如何使用它。
5. 重启 Claude 会话，运行 `/kit-doctor`。它会说明是否找到知识库以及还缺什么（通常只有 `wiki/hot.md`，由图书管理员首次编译后写入）。

> **提示** 你可以让 OpenCode 完成全部步骤：中继命令“turn the second brain on”会执行五步并用真实输出证明每一步。

## 会话中会发生什么

- **开始时**，钩子打印 `wiki/hot.md`、阅读顺序以及还有多少原始资料等待摄入。不消耗 AI Token。
- **在询问你问题前**，辅助会先在知识库（和类型经验）中寻找答案。找到就提出答案，只问你同意与否。
- **阅读顺序始终是** `hot.md`、`wiki/index.md`、主题索引、具体页面。普通编码问题不读取知识库，保持低成本。
- **辅助构建了可复用内容时**，用简短说明交给图书管理员。图书管理员更新该机制的唯一页面并重写 `hot.md`。
- **每次在 `wiki/` 下写入页面后**，钩子运行下方免费检查。链接断开或引用不在来源中，问题会在同一轮返回并先修好页面。

## 免费检查

它们是普通脚本（`second-brain-query` 技能中的 `vault_check.py`）。不涉及 AI，所以零成本，也不会被说服同意错误。

| 命令 | 告诉你什么 |
| --- | --- |
| `status` | 哪些原始文件自上次摄入后新增、变化或删除（按内容而非日期），以及哪些页面过期。例如：`status: 2 pending (1 new, 1 changed, 0 deleted)` |
| `done raw/<file> wiki/<page>...` | 记录某份来源已摄入这些页面 |
| `quotes` | 每条引用块 `> "exact text" - raw/<file>` 必须逐字存在于原文件中。例如：`quotes: 3 checked, 0 problem(s)` |
| `links` | 页面间损坏链接。例如：`links: 22 article file(s), 0 broken link(s)` |
| `stats`、`dups`、`names` | 缺少字段或章节、可能重复页面、文件夹名称（英文和意大利文知识库都支持） |
| `hot` | 打印 `wiki/hot.md` |

## 保持诚实

写页面的辅助不能是唯一检查页面的人：模型评审自己的工作往往倾向于同意自己。因此检查由脚本完成。硬性声明带引用行，脚本证明引用存在于来源中。来源在摄入后被编辑会标出，并列出依赖它的页面。

检查证明页面复制了来源，而不是来源正确。错误来源会产生忠实但错误的页面。因此来源有分歧时，图书管理员把双方都写进*反证*，而不是抹平；`audit` 命令在你要求时查找矛盾、孤立页面和过期页面。

## 它的弱点

- **开始时是空的。** 少于约五十页时它像好的搜索。经过很多地图后才会回报。
- **页面会过期。** 偶尔运行审计。只增不减的 wiki 最终会自相矛盾。
- **它的质量取决于你喂什么。** 不要把私密文件、岛屿代码和密钥放进 `raw/`。辅助读取的内容会发送给模型。
- **它属于你。** 纯文本文件：可在 Obsidian 打开、编辑、移动，不被锁定。

## 如果无法工作

| 你看到 | 含义 |
| --- | --- |
| `/kit-doctor`：`second brain: off (placeholder)` | 规则 11 仍有 `<SECOND_BRAIN_PATH>`。设置路径（第 4 步） |
| "not a valid vault" | 文件夹根目录需要 `AGENTS.md` 和 `wiki/` |
| "the kit's own knowledge is not in the vault yet" | 复制 `wiki/kit/`（第 3 步） |
| 会话开始时没有打印任何内容 | 项目还没有 `brain_brief.py` 钩子：运行 `/kit-update` 并重启会话 |
| 页面一直无法通过 `quotes` | 引用没有逐字出现在原始文件中：完全复制或删掉引用行 |

## Related articles
- [[install|完整安装]]

## Sources
- The kit manual, chapter "第二大脑" (docs/manual/the-second-brain.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.
