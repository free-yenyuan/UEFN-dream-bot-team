---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/quick-start.md]
type: kit
status: current
---
# 快速开始

从零开始到第一次正常工作会话。A 部分每台电脑做一次，B 部分每个项目做一次。

本页是简短路径。[[install|完整安装]] 提供详细版本和所有可选步骤。

## A 部分：每台电脑做一次

1. 从 [GitHub 仓库](https://github.com/mimmo-the-root/UEFN-dream-bot-team) 下载工具包（绿色 Code 按钮，然后 Download ZIP），解压到容易记住的位置。
2. **让 UEFN 运行它的 MCP 服务器。** 在 UEFN 安装目录（Windows 通常为 `C:\Program Files\Epic Games\Fortnite`）创建名为 `.mcp.json` 的文件，内容如下，然后启动 UEFN。（UEFN 的 *Auto Start Server* 会读取此文件；OpenCode 在第 6 步单独配置。）

```
{
  "mcpServers": {
    "unreal-mcp": { "type": "http", "url": "http://127.0.0.1:8000/mcp" }
  }
}
```

3. **启动服务器：** 在 UEFN 中依次打开 Edit、Editor Preferences、Model Context Protocol，打开 *Auto Start Server*。
4. **安装 OpenCode profile。** 在工具包文件夹运行 `update-my-profile.cmd`（其他系统运行 `python tools/install-opencode-profile.py`）。它会把智能体、命令、技能、`AGENTS.md` 基础规则、钩子、工具包模板和 OpenCode 插件复制到 `~/.config/opencode/`（Windows：`%USERPROFILE%\.config\opencode\`）。
5. **配置 DeepSeek。** 启动 OpenCode 前设置环境变量 `DEEPSEEK_API_KEY`（在 https://platform.deepseek.com/api_keys 获取），或在 OpenCode 内运行 `/connect` 并选择 DeepSeek。工具包的智能体使用 `deepseek/deepseek-chat`；如果你的账号有其他 DeepSeek 模型，可在 `opencode.json` 或智能体文件中修改。
6. **注册 UEFN 服务器一次**（安装器已经把它加入 `~/.config/opencode/opencode.json`；下面的命令可手动完成同样的事）：

```
opencode mcp add unreal-mcp --global --url http://127.0.0.1:8000/mcp
```

> **检查点** `opencode mcp list` 显示 `unreal-mcp` 已连接。

## B 部分：每个项目做一次

> **快捷方式** 如果项目还没有工具包，从它的 `Content/` 文件夹打开会话：工具包会问它是地图还是 Fab 产品，如果是地图，会主动替你完成第 2 到 4 步（见 *UEFN 地图项目* 和 *Fab 产品项目*）。下面步骤是手动方式。

1. 在 UEFN 中打开 **Project Settings**，为此项目启用 *Python Editor Scripting* 和 *UEFN MCP Toolsets*。
2. 把工具包的 `project-template/` 文件夹**内容**复制到项目的 `Content/` 文件夹。
3. 在该 `Content/` 文件夹内打开终端，启动 `opencode`。
4. 告诉它：*Read Claude/SETUP-INSTRUCTIONS.md and set up this project.* 它会检查连接、询问项目类型，并完成其余设置。
5. 在第一次会话中请求 **project-bootstrap**。已有代码时，它会梳理项目并写出首份规格和缺陷清单；空项目时，它会向你提问，而不是凭空编造。

> **检查点** 在浏览器打开 `http://127.0.0.1:8765/`。控制台正在运行，显示 35 个智能体全部空闲，界面为中文。

> **提示** 请通过上面的网址打开控制台，不要直接打开磁盘文件，否则它无法连接本地服务器。

## 你的第一个想法

新游戏从想法开始。告诉 OpenCode 你想做什么，或让它给你想法（“给我 5 个几天内能做完的游戏创意”），然后用 `/concept-card` 评分，并请求 **project-bootstrap** 把最佳创意变成计划。步骤见[[daily-work|日常工作]]的“开始新游戏：从想法出发”一节；比赛相关内容见[[epic-ai-megajam|Game Jam 章节]]。

## 接下来

照常工作。向编码智能体提出功能需求，让检查运行，并在结束前让规划者更新 `STATUS.md`。下一章[[your-team|你的团队]]会说明每个智能体负责什么。

## Related articles
- [[install|完整安装]]
- [[daily-work|日常工作]]
- [[epic-ai-megajam|2026 Epic AI MegaJam]]
- [[your-team|你的团队]]

## Sources
- The kit manual, chapter "快速开始" (docs/manual/quick-start.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.
