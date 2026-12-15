---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/your-team.md]
type: kit
status: current
---
# 你的团队

35 个智能体，每个负责一项狭窄工作，确保写代码的智能体永不批准自己的代码。

你不需要记住全部。日常工作中你和 OpenCode 交流，它会调用正确的智能体。你也可以按名称点名。

## 如何调用智能体

- 用平实语言：*用 coder 智能体添加重生检查点*。
- 按名称点名，确保交接：请求带任务的 `coder` 子智能体。
- 或直接描述任务，OpenCode 会根据每个智能体的描述选择。

## 一个任务的路径

每个改动都遵循相同的五个阶段，并在控制台实时显示：

1. **planner-docs** 在路线图中开启任务并写明验收标准。
2. **intent-gate** 检查任务是否足够具体，能否不靠猜测开始实现。
3. **coder** 编写代码并编译。
4. **intent-reviewer** 逐条检查结果是否符合验收标准。
5. **compliance-reviewer** 检查工具包的机械规则：日志、命名、多人权威等。只有这时 **planner-docs** 才把任务标记为 Done。

> **注意** 编码智能体永不关闭自己的任务。必须先通过两个独立评审。

## 智能体与它们使用的模型

每个智能体都通过 OpenCode 内置提供方使用 DeepSeek（默认 `deepseek/deepseek-chat`，支持工具调用）。你可以编辑 `model:` 行，把某个智能体或轻量任务指向 `opencode models deepseek` 中的其他模型。

| 智能体 | 模型 | 作用 |
|---|---|---|
| project-bootstrap | DeepSeek | 每个项目开始时用一次：梳理已有代码，或为新项目提问。 |
| planner-docs | DeepSeek | 负责路线图和状态，开启和关闭任务。 |
| intent-gate | DeepSeek | 在写任何代码前检查任务是否清晰。 |
| coder | DeepSeek | 在编译—修复循环中编写和修复代码。 |
| coder-prep | DeepSeek | 内部辅助：并行编写一个独立的代码区域。 |
| intent-reviewer | DeepSeek | 第一道评审门禁：它是否完成任务的验收要求？ |
| compliance-reviewer | DeepSeek | 第二道评审门禁：它是否遵循工具包规则？ |
| qa-regression | DeepSeek | 在改动和试玩后查找回归与未发现的缺陷。 |
| release-gate | DeepSeek | 根据项目自身文档决定发布通过或不通过。 |
| codebase-auditor | DeepSeek | 按需对整个代码库做独立审计。 |
| skill-reflector | DeepSeek | 在真实试玩后为你的游戏类型提出经验建议。 |
| piece-orchestrator | DeepSeek | 把大任务切成小块并在全新短会话中运行每块（`/pieces`）；失败块会再次切分（最多 3 层），然后在 `UEFN_PIECE_MODELS` 中的 DeepSeek 模型上重试（默认 `deepseek/deepseek-chat`），最后跳过：运行不会因失败停止。 |
| learn-slicer | DeepSeek | 内部：用全新上下文执行地图学习的一个切片（一批代码、一批文档、设备或蓝图）；仅由 `/learn-map` 启动。 |
| growth-manager | DeepSeek | 负责让地图被发现和游玩：标题、缩略图、预告片、发布计划。 |
| materials-expert | DeepSeek | 审计并复用项目中的材质。 |
| template-reader | DeepSeek | 只读地分析 Epic 模板。 |
| second-brain-librarian | DeepSeek | 可选：维护保存可复用机制的共享 Obsidian 知识库。 |
| second-brain-trainer | DeepSeek | 可选：有意扫描整个项目以填充知识库。 |
| Explore | DeepSeek | 只读搜索与阅读：查找文件、读取日志、列出文件夹内容、总结长文档。应使用它而不是通用智能体，它绝不编辑或做决定。 |
| second-brain-scout | DeepSeek | 训练师的内部辅助：只读分析一个区域。 |

工具包默认所有智能体使用 `deepseek/deepseek-chat`。如果你的账号有更便宜且支持工具调用的 DeepSeek 模型，可通过修改 `model:` 行供记账/评审类智能体使用。

> **提示** 只做检查的智能体会有意保持报告简短：报告会进入你的主会话，而主会话是文字成本最高的地方。

## 五个 MCP 子智能体

35 个智能体中有五个通过 UEFN MCP 做实际操作。你不需要自己调用它们：`coder` 调用它们，每个只做一个窄任务（约 15 次 MCP 调用，回复最多 10 行），然后整合结果。同一时间只有一个会写入，因为编辑器是单一共享实例。

| 子智能体 | 模型 | 职责 |
|---|---|---|
| mcp-build | DeepSeek | 探索实验室：Verse 写入、`BuildAll`、脚本批处理，在一次性实验室项目中使用。不用于构建你的游戏。 |
| mcp-session | DeepSeek | 编辑器内游玩冒烟测试及日志结论。 |
| mcp-level | DeepSeek | 探索实验室：Actor、设备、事件绑定、实体、网格、物理资源，在一次性实验室项目中。不用于构建你的游戏。 |
| mcp-ui-assets | DeepSeek | 控件蓝图、资源和数据表。 |
| mcp-material-vfx | DeepSeek | 探索实验室：材质、材质实例和 Niagara，在一次性实验室项目中。不用于构建你的游戏。 |

## 十个区域智能体

对于你自己的游戏，另外十个智能体各自负责 UEFN 工具的一个区域。主会话（或作为协调者的 OpenCode）把步骤交给正确的智能体；每个智能体读回自己改了什么，并用十行回答。工具包守卫会拒绝属于其他智能体的工具并说明归属，避免两个智能体争抢编辑器。对编辑器核心的读取对所有智能体开放。

| 智能体 | 模型 | 负责范围 |
|---|---|---|
| scene-scout | DeepSeek | 读取场景和资源；场景捕获。绝不改动任何东西。 |
| env-builder | DeepSeek | Actor、组件、文件夹、数据层、相机、PCG、几何体、物理资源。 |
| asset-builder | DeepSeek | 材质、贴图、数据表、集合、网格、导入。 |
| device-builder | DeepSeek | 放置设备、属性、事件绑定、玩法标签。 |
| entity-builder | DeepSeek | Scene Graph 实体、组件、预制体。 |
| verse-dev | DeepSeek | Verse 构建、推送、会话、日志。 |
| ui-builder | DeepSeek | 控件、视图模型、控件动画。 |
| fx-audio | DeepSeek | Niagara 与 MetaSound。 |
| perf-profiler | DeepSeek | Spatial Profiler 和 Insights 测量。 |
| cinematics | DeepSeek | Sequencer 序列、轨道、关键帧。 |

## 报告会告诉你什么

审计类智能体（`qa-regression`、`release-gate`、`codebase-auditor`）每份报告结尾都有两行：它们**验证过**什么，以及**没有验证**什么。通过结论绝不会隐瞒它没有检查的部分。

## 为单个项目覆盖智能体

在该项目的 `.opencode/agents/` 文件夹创建同名智能体。它只在该项目中生效并覆盖全局版本。

## 减少 Token 消耗

负责写作的会话保持在一个模型上（默认 `deepseek/deepseek-chat`），而且是唯一在编辑器中写入的会话。节省主要来自谁负责读取以及每个上下文的大小，而不是靠更大的模型。

- **读取交给 `explore` 子智能体。** 查找文件、读取日志、列出文件夹或关卡、总结长文档：请求 `explore`，而不是通用智能体。
- **学习分片运行**（`/learn-map`）：每个切片使用全新的 `learn-slicer`。过去单个智能体反复恢复会话，每次恢复都重读 136k 到 425k Token，是测量项目中最大的单项成本。
- **任务的第一条消息保持简短准确**，带上文件名，避免任何智能体扫描整个项目。

### 在真实工作中测量

在改动其他东西前，先测量真实工作（Game Jam 是很好的场景）。每完成一个任务，在 `Claude/logs/token-notes.md` 加一行：日期、任务 ID、会话模型和投入级别、运行了哪些子智能体（类型和模型），以及 `/usage` 的数字（会话开始时的 `/context`）。只比较同样大小的任务。

之后每次只改一项，与这些记录对比：
1. 有自动检查的任务（`/verse-check`、测试、Fab 检查清单）：低投入运行，只有检查失败时才用高投入重试。
2. 在更便宜的 DeepSeek 模型（如果有）上运行 `learn-slicer`：只有它排队的提案质量不下降才保留。
3. 把两个 `AGENTS.md` 中情境相关部分移到按需读取的参考文件，先用 `/context` 看固定部分到底多大。
只有在每个完成任务成本不高于单个写作者、最终检查相同的情况下，才采用会启动写作智能体的协调者。

## Sources
- The kit manual, chapter "你的团队" (docs/manual/your-team.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.
