---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/install.md]
type: kit
status: current
---
# 完整安装

[[quick-start|快速开始]] 是简短路径。本章补充它没有展开的全部内容：DeepSeek 配置、从旧版升级、可选附加项、第一次会话做什么，以及如何在不丢失任何内容的情况下更新项目。

## 两个阶段，两个文件夹

混淆阶段是最常见的困惑来源，记住这张表：

| | 阶段 1：环境 | 阶段 2：项目 |
|---|---|---|
| 频率 | 每台电脑一次 | 每个 UEFN 项目一次 |
| 从哪里运行安装 | 工具包文件夹 | （无需手动运行：复制模板） |
| 从哪里启动 `opencode` | 任意位置（配置电脑） | 项目自己的 `Content/` 文件夹 |
| 做什么 | 把智能体、命令、技能、规则和插件安装到 `~/.config/opencode/`，启动 UEFN MCP 服务器并在 OpenCode 中注册 | 安装项目脚手架并连接到该项目 |

## 阶段 1 详解

[[quick-start|快速开始]] 的步骤（`.mcp.json`、*Auto Start Server*、复制智能体和技能、注册服务器）都是阶段 1。这里补充它没有重复的部分。

### 检查服务器是否监听

默认端口是 8000。Windows 运行 `netstat -ano | findstr :8000`；macOS 或 Linux 运行 `lsof -i :8000`。出现该端口监听的行说明成功。完全没有输出表示没成功：检查 `.mcp.json` 是否在正确文件夹、UEFN 是否在创建文件**之后**重启、以及 *Auto Start Server* 是否真的开启。

### 从旧版工具包升级：删除已退役的智能体

把 `user-level-agents/` 复制到 `~/.config/opencode/agents/` 只会新增或替换文件。工具包后来改名或退役的智能体仍留在磁盘上，可能被习惯性调用。它们会在控制台中显示为不在花名册里的智能体。复制新版本前，先比较文件列表与 `~/.config/opencode/agents/` 中的内容，删除不属于[[your-team|你的团队]]所列智能体的文件。

### DeepSeek 与 OpenCode

工具包使用 OpenCode 内置的 DeepSeek 提供方。在 https://platform.deepseek.com/api_keys 获取 API Key，然后在启动 OpenCode 前设置 `DEEPSEEK_API_KEY` 环境变量，或在 OpenCode 内运行 `/connect` 并选择 DeepSeek。`opencode.json` 中的默认模型是 `deepseek/deepseek-chat`（支持工具调用）。运行 `opencode models deepseek` 查看你账号可用的模型 ID；如果想用其他模型，修改 `opencode.json` 或智能体文件中的 `model` 行。

### 可选：Obsidian 中的第二大脑

一个独立于项目的 wiki，由 `second-brain-librarian` 智能体维护。可复用机制、经验和工具包自身知识只写一次，就能在每个项目中找到。没有给它文件夹时它是关闭的：跳过这一步工具包仍可工作，但每张地图都从零开始。[[how-the-kit-thinks|工具包如何思考]]介绍了它保存什么以及助手如何使用。

1. 在电脑任意位置创建知识库（不要放在 UEFN 项目内），包含 `raw/`、`wiki/` 和 `output/` 文件夹，并把 `second-brain-template/AGENTS.md` 复制到知识库根目录。
2. 在终端检查文件名（Windows：`dir AGENTS*`；其他系统：`ls AGENTS*`）。必须正好是 `AGENTS.md`。
3. 把 `second-brain-template/wiki/kit/` 复制到知识库 `wiki/` 文件夹，并在 `wiki/index.md` 中为它加一行。它把工具包手册保存为 wiki 页面，方便助手从第二大脑回答“工具包怎么做这件事？”。
4. 打开 `~/.config/opencode/AGENTS.md`，在规则 11 中把知识库完整路径设为“Second brain path”。从下一次会话起，一个钩子会打印 `wiki/hot.md` 和尚未摄入的原始资料数量；另一个会在图书管理员写入每个页面后运行免费检查（坏链接、在 `raw/` 中找不到的引用）。

> **警告** Windows 资源管理器会隐藏已知扩展名，文件可能被保存为 `AGENTS.MD.md` 却看起来和正确名称一样。只有终端能告诉你真相。

### 可选：更简短的回答

工具包自己的成本规则（小/中/大任务分级、Token 纪律）已经节省了大部分。如果 `opencode models deepseek` 中有更便宜的 DeepSeek 模型，OpenCode 也允许你为轻量智能体选择它。

## 阶段 2 详解

第一次会话前，在 UEFN 中打开该项目的 **Project Settings**，启用 *Python Editor Scripting* 和 *UEFN MCP Toolsets*。这是按项目设置的，不能跳过。

把 `project-template/` 的**内容**复制到项目的 `Content/` 文件夹，在终端进入那里，启动 `opencode` 并说：*Read Claude/SETUP-INSTRUCTIONS.md and set up this project.* 然后智能体会：

1. 从 `Content/` 上一级文件夹读取真实项目名称并写入 `AGENTS.md`；
2. 检查 MCP 连接是否真的能从此文件夹响应；
3. 询问项目是什么、项目类型以及约定；
4. 列出可用 MCP 工具并设置试玩后钩子；
5. 检查 UEFN 中打开的项目是否正确；
6. 只有确认后才运行 `project-bootstrap` 做首次分析。

之后可以把 `SETUP-INSTRUCTIONS.md` 留在原处，它没有坏处。

> **注意** MCP 服务器始终服务 **UEFN 中打开的项目**，而不是启动 OpenCode 的文件夹。请先在 UEFN 中打开项目，再开始会话。每个使用服务器的智能体在动手前都会检查这一点。

## 更新项目

> **注意** 如果工具包是在 **v1.108.3 之前** 安装的，需要手动更新一次：在会话中运行 `/kit-update --fetch`（或在仓库文件夹运行 `update-my-profile.cmd`），然后打开新会话。旧版工具包从不访问 GitHub，无法自行发现新版。从 v1.108.3 起，会话开始时的后台检查（最多每 6 小时一次）会自动下载新版，每个项目在下次会话时跟进。要关闭它，创建空文件 `~/.config/opencode/kit-auto-update.off`。

更简单的方法见[[troubleshooting|故障排查]]：有了 `~/.config/opencode/kit-template/`，每次会话都会更新你打开的项目的工具包文件。如果希望手动更新，规则如下。

**随时可以安全覆盖：** `Claude/hooks/`（控制台、服务器和所有钩子）、`Claude/reference/`、`Claude/community/`、`Claude/SETUP-INSTRUCTIONS.md` 和 `opencode.json`（如果你改过钩子匹配器，请先对比差异）。

**绝不要覆盖：** `Claude/docs/`（SPEC、STATUS、ROADMAP、BUGS：项目全部历史）、你自己的 `AGENTS.md` 和 `Claude/logs/`。它们是项目自己的数据。智能体的按项目记忆完全存放在文件夹外，也不会被触碰。

更新后，请强制刷新控制台标签页。旧页面可能还留在浏览器里。

## 在第二台电脑上使用项目

MCP 服务器注册信息按电脑保存，因此在电脑 A 上设置好的项目，第一次在电脑 B 打开时不会显示 MCP 工具。这并不表示需要重新设置。在电脑 B 上做一次阶段 1 即可；智能体发现服务器缺失时会自行注册。

## 两个都叫 opencode.json 的配置文件 {#two-configuration-files-called-opencode-json}

你的电脑有两个 `opencode.json` 文件，永远不要手动合并它们。

| | `~/.config/opencode/opencode.json` | `<project>/opencode.json` |
|---|---|---|
| 位置 | 用户文件夹中，每台电脑一个 | 每个项目中一个 |
| 创建者 | OpenCode / 工具包安装器 | 工具包，从 `project-template/` 复制 |
| 包含 | 默认模型、提供方和全局插件注册 | 该项目权限、MCP 服务器和默认 DeepSeek 模型 |
| 怎么做 | 让 `update-my-profile.cmd` 合并工具包条目（保留你的设置） | 随 `project-template/` 其余内容一起复制 |

OpenCode 会读取两者并把项目配置叠加在全局配置之上。工具包的自动化钩子位于 `.opencode/plugins/dream-team/`，不在任何一个 JSON 文件中。

> **升级旧 Claude Code 项目**：在工具包文件夹运行 `python tools/migrate-project-to-opencode.py <project>/Content`。它会把 `CLAUDE.md` 改名为 `AGENTS.md`（转换旧路径）、把 `.claude/commands/` 移到 `.opencode/commands/`、备份并删除 `.claude/settings.json`，并安装 `opencode.json` 和 `.opencode/plugins/dream-team/`。脚本绝不触碰 `Claude/docs/` 或 `Claude/logs/`。

## Related articles
- [[quick-start|快速开始]]
- [[your-team|你的团队]]
- [[how-the-kit-thinks|工具包如何思考]]
- [[troubleshooting|故障排查]]

## Sources
- The kit manual, chapter "完整安装" (docs/manual/install.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.
