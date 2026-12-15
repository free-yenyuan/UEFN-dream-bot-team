---
tags: [kit, manual]
created: kit-1.124.70
updated: kit-1.124.70
sources: [docs/manual/troubleshooting.md]
type: kit
status: current
---
# 故障排查

更新、健康检查以及最常见的问题。

## 保持工具包最新

每次在项目中启动 `opencode`，工具包都会把项目文件与 `~/.config/opencode/kit-template/` 中的副本比较，并更新旧文件或缺失文件。被替换文件的旧版本保存在 `Claude/logs/kit-backup/`。你自己的数据绝不会被触碰：`Claude/docs/`、`Claude/logs/` 以及 kit 区块外的 `AGENTS.md`。

> **注意** 早于 v1.108.3 的工具包不会自行更新：运行一次 `/kit-update --fetch`（见[[install|安装]]）。

`~/.config/opencode/` 中的副本也会自行更新：最多每 6 小时，会话开始在后台检查 GitHub，如果有新版就在不拖慢会话的情况下下载。项目在下次会话开始时更新。更新下载发布文件 `kit.zip`；GitHub 统计这些下载，作者借此大致知道每台机器使用的版本（不会从你的电脑发送任何东西）。检查在 `~/.config/opencode/kit-auto-update.log` 写一行。要关闭它，创建空文件 `~/.config/opencode/kit-auto-update.off`。项目钩子和全局钩子都会启动检查。第一次使用时请运行一次 `/kit-update --fetch`（或 `update-my-profile.cmd`），让新文件就位。

- `/kit-update` 立即更新当前项目。
- `/kit-update --fetch` 先从 GitHub 下载最新发布到 `~/.config/opencode/kit-template/`，然后更新项目。
- 更新后请**打开新会话**（规则、智能体和钩子在开始时读取）并刷新控制台页面。
- 更新后的首次启动会用数字告诉你改了什么，例如 "Updated to v1.119.0. Got 8 features, 4 fixes and 1 other change"，统计你当前版本以来的所有发布，并最多列出三条亮点。数字来自发布说明（`CHANGELOG.md`）；以 `[feature]`、`[fix]` 或 `[other]` 开头的条目按类型计数，其他按措辞归类。

## 健康检查

`/kit-doctor` 检查项目健康状况：版本、钩子、备份以及项目的**五个需求**，每项标注关键或建议，并用平实语言给出补救方法：说明（项目规则已就位）、状态（任务列表和状态页不超过 14 天）、验证（有内容 Done 后要有试玩或审计列表）、范围（每个任务说明如何知道它有效）和交接（没有半途而废的命令，有交接说明）。它用几行告诉你什么是好的、什么有问题、该做什么。`/kit-doctor --fix` 修复常见问题。

## 检查工具包本身

官方检查是 `python tests/run_all.py`，在工具包仓库根目录运行。它在独立进程中运行每个测试文件，然后运行隐私、技能和 Token 检查，最后输出类似 `247/247 steps passed`。用这个数字判断改动是否安全。

不要把普通 `pytest tests` 当作全工具包检查。若干旧独立测试文件在导入时调用 `sys.exit()`，pytest 会在收集时以 `INTERNALERROR` 停止。在开发单个文件时用 pytest 指定一个测试文件仍然可以；发布检查始终是 `python tests/run_all.py`。

## 控制台没有动画

Windows 有“动画效果”设置（设置、辅助功能、视觉效果）。关闭时浏览器告诉页面减少动效，控制台会停止运动部分：顶部流光、面板抬起、进度条光泽。面板呼吸、脉冲圆点和像素波保留。按页头**动效**按钮可仍然查看全部效果。只关闭方块波，可在页面浏览器控制台运行 `localStorage.setItem("kit-pixel-wave","off")`。

## 还原点

`/restore-point` 为 Verse 代码和文档制作快照、显示自那以后的变化或撤销更改。不带参数运行可查看变化。还原在执行任何操作前都会显示将发生什么，并且绝不删除文件。

## 智能体在编辑器中改了什么

`/editor-changes` 按会话列出智能体写入当前编辑器的内容（创建、设置、移动、删除；读取调用不列）。`/editor-changes undo-plan` 打印撤销最新会话的步骤。它绝不触碰编辑器：创建可以通过删除创建物撤销，但修改值、移动或重命名无法撤销，因为旧值没有记录。对这些会标记“手动”：使用编辑器自带 Undo 或 Verse 代码还原点。真实项目中的删除总是等待你的同意。

同一时间只允许一个会话写入编辑器。第二个 Claude 会话尝试时会被拒绝并说明第一个会话；读取永不被阻塞。十分钟没有写入后锁会过期。`python Claude/hooks/editor_lock.py status` 显示持有者，`release` 移除，`UEFN_KIT_LOCK=0` 为单个会话关闭它。

## 一次读取被拒绝

如果智能体试图读取超过 40 KB 的整篇文档（长更新日志、大手册页、大 json），工具包会拒绝并给出标题或键名及行号。智能体随后读取其中一部分。这节省 Token，不是错误。要故意整篇读取，把 `UEFN_KIT_READ_KB` 设大，或 `UEFN_KIT_READ_GUARD=0` 关闭守卫。

## 门禁显示“未评估”

`Claude/hooks/release_gate.py` 无法查看项目某部分时以 `NOT ASSESSED` 和退出码 2 结束：包扫描未运行、没有审计，或试玩行尚未观察。它不是失败也不是通过：运行 `/audit`，通过游玩填写 `PLAYTEST.md`，然后再次检查。评分页对没有任务衡量的标准显示同样词语，`/kit-doctor` 对无法运行的检查也如此。

## 构建前检查 Verse

`python Claude/hooks/verse_static.py` 在不打开编辑器的情况下读取 Verse 文件，并报告从文本可以确定的错误：括号不平衡、混合制表符和空格、在 `var` 上使用 `@editable`、`OnBegin` 缺少 `<override>`、两个文件定义同名类以及缺少导入（警告）。结果干净不代表代码能编译：只有 `/verse-check`（需要打开编辑器）能说明。

## 控制台显示红色状态 {#the-console-shows-a-red-status}

页面无法连接本地服务器。按顺序：

1. 通过 `http://127.0.0.1:8765/` 打开控制台，而不是磁盘文件。
2. 在项目打开的终端中手动启动服务器：

```
powershell -ExecutionPolicy Bypass -File Claude\hooks\agent-console-server.ps1
```

或在任何有 Python 3 的系统：

```
python3 Claude/hooks/agent-console-server.py
```

3. 刷新页面。如果服务器运行时刚更新工具包，请重启服务器：它不会自行发现文件变化。打开新会话会替你完成。

## 智能体工作时控制台没有动静

智能体真正运行前不会显示任何内容。如果智能体已运行但页面一直空白，检查项目的 `opencode.json` 是否仍有工具包钩子，`/kit-doctor` 会替你检查。OpenCode 更新重命名内部调度工具后，控制台也会安静，直到工具包更新钩子。

## 修改引用后回合开始时有 0 名参与者

通过 MCP 设置了引用（设备到设备、控件、资源）或引用列表后，游戏管理器丢失链接：设置看起来正常但没人参加。编辑器不报错。打开设备检查引用字段，手动恢复或从还原点恢复（`/restore`）。此后智能体在修改引用前后都会读取，如果不同就停止（技能 `mcp-tool-contracts`）。如果你没有要求该修改，让智能体列出它写入的每个引用（`/editor-changes`）。

## Claude 找不到 UEFN {#claude-loses-uefn}

UEFN 服务器默认监听 `http://127.0.0.1:8000/mcp`。

**工具包会自行恢复（v1.124.54）。** 当 MCP 调用因服务器消失而失败时，会话最多等待 8 分钟让 UEFN 再次响应，然后继续；如果 OpenCode 自己的连接保持关闭，它通过每次新建连接的 `python Claude/hooks/uefn_mcp.py call` 调用工具。因 MCP 而试图结束回合等你的会话会被送回工作（`uefn_mcp.py wait`，然后做不需要编辑器的任务）。发生的事情记录在 `Claude/logs/mcp-reconnect.log`。`python Claude/hooks/uefn_mcp.py status` 立即告诉你服务器是否响应。

如果一直不通，按顺序：

1. **端口 8000 上是否有监听？** PowerShell：`Get-NetTCPConnection -LocalPort 8000 -State Listen`。没有结果表示服务器关闭。
2. **查看编辑器 Output Log** 中的服务器启动行。端口冲突会显示在那里。
3. **有监听但不响应？** 运行 `npx @modelcontextprotocol/inspector`，用 Streamable HTTP 传输连接 `http://127.0.0.1:8000/mcp`。如果列出工具，服务器正常，问题在 Claude 这边：重启会话。
4. **从编辑器控制台手动重启服务器**：`ModelContextProtocol.StartServer`，可带端口，例如 `ModelContextProtocol.StartServer 8000`。

## 有两个叫 opencode.json 的文件

它们不同，绝不能手动合并。`~/.config/opencode/opencode.json` 属于你：OpenCode 自己的偏好和全局插件注册。`<project>/opencode.json` 属于该项目：工具包权限、MCP 服务器和 DeepSeek 默认值。OpenCode 读取并合并两者。完整表格见[[install|完整安装]]。自动化钩子位于 `.opencode/plugins/dream-team/`。

## Fab 产品的知识页看起来旧，或没有检查清单标签页

控制台是在上次更新前启动的。运行 `update-my-profile.cmd`，然后用 `fab_lab.py console <project> --foreground` 重新启动；它会自行替换同产品旧控制台。在浏览器按 Ctrl+F5。

## 更新页为空 {#the-what-s-new-page-is-empty}

它显示随工具包附带的最近发布摘要。发布后运行 `/kit-update --fetch` 并打开新会话。贡献者部分只会在来自其他创作者的经验到达时填充。

## 我的地图显示“未发布”

页面会说明原因。常见原因：项目未保存岛屿代码、Epic 还没有公开数据，或无法连接 Epic。参见[[community|社区]]。

## 社区经验有问题

使用更新页的**提交 Issue**。参见[[community|社区]]。

## 还是卡住？

在 [GitHub 仓库](https://github.com/mimmo-the-root/UEFN-dream-bot-team/issues/new/choose) 提交 Issue，或在创作者 [Discord](https://discord.gg/WXF9UgzvRX) 提问。告诉我们你的工具包版本（每个控制台页顶部显示）以及 `/kit-doctor` 的输出。

## Related articles
- [[install|完整安装]]
- [[community|社区]]

## Sources
- The kit manual, chapter "故障排查" (docs/manual/troubleshooting.md), kit v1.124.70. Rebuilt on every kit release: do not edit this page, edit the manual.
