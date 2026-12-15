---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/faq.md]
type: kit
status: current
---
# 常见问题

## 工具包会改动我的地图吗？

只有当你请求编码修改时才会，而且只通过编辑器自己的工具。工具包还会写自己的文件：`Claude/docs/` 中的文档、`Claude/logs/` 中的日志，以及 `Claude/hooks/` 中它管理的文件。

## 需要花钱吗？

工具包是免费的（MIT 许可证）。OpenCode 和 DeepSeek 的费用按正常使用支付。工具包会尽量压低成本：轻量检查和辅助使用更便宜的模型、任务分级、历史裁剪。[[your-team|团队章节]]列出了每个智能体使用的模型。

## 我需要 Obsidian、API Key 或 Discord 账号吗？

都不需要。第二大脑是可选的；社区策展分类器需要可选的 API Key，工具包没有它也能工作；Discord 只是提问交流的地方。

## 可以同时用于多张地图吗？

可以，这正是它的设计目标。阶段 1 做一次，每个项目做阶段 2。工具包学到的类型经验会在你的地图间共享；每张地图的私密笔记保留在该地图内。

## 什么内容会离开我的电脑？

什么都不离开，除非你开启社区分享并在查看确切文本后按下某条经验的“贡献”。地图名称、代码、蓝图和笔记绝不会离开。参见[[community|社区]]。

## 支持 macOS 或 Linux 吗？

本手册中的命令优先给出 Windows 版本，因为 UEFN 运行在 Windows 上。工具包脚本使用 Python 和 shell，控制台服务器有 Python 和 PowerShell 两种版本，`.sh` 钩子可在 macOS/Linux 使用。

## OpenCode 说看不到我在 UEFN 里的项目。

MCP 服务器服务 UEFN 中当前打开的项目。请先打开正确项目，然后查看[[troubleshooting|Claude 找不到 UEFN]]。

## 控制台是空的。

请通过 `http://127.0.0.1:8765/` 打开，而不是打开文件。如果顶部圆点是红色，参见[[troubleshooting|控制台显示红色状态]]。

## 更新页是空的。

参见[[troubleshooting|更新页为空]]。

## 如何更新？

在会话中运行 `/kit-update --fetch`，然后打开新会话。参见[[troubleshooting|故障排查]]。

## 可以修改智能体吗？

可以。把同名智能体放到项目的 `.opencode/agents/` 文件夹中，它只会在该项目覆盖用户级智能体。

## 在哪里报告错误或提出功能请求？

在 [GitHub](https://github.com/mimmo-the-root/UEFN-dream-bot-team/issues/new/choose) 提交 Issue，或在 [Discord](https://discord.gg/WXF9UgzvRX) 提问。

## 这是官方产品吗？

不是。本工具包与 Epic Games 无关联。Fortnite 和 UEFN 是 Epic Games 的商标。

## Related articles
- [[your-team|你的团队]]
- [[community|社区]]
- [[troubleshooting|故障排查]]

## Sources
- The kit manual, chapter "常见问题" (docs/manual/faq.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.
