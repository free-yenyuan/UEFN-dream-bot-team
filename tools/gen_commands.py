#!/usr/bin/env python3
"""gen_commands.py - writes docs/manual/commands.md, the list of every custom command of the kit, from the command files themselves
(user-level-commands/ and project-template/.opencode/commands/). The description of each command is the 'description' line of its file,
so the list can never drift from the commands. build_manual.py runs it first; run it alone with: python tools/gen_commands.py"""
import os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DIRS = [os.path.join(ROOT, "user-level-commands"), os.path.join(ROOT, "project-template", ".opencode", "commands")]
OUT = os.path.join(ROOT, "docs", "manual", "commands.md")
GROUPS = [
    ("按顺序从想法到游戏", ["spec", "mechanic", "game-plan", "task-list", "consistency", "environment", "audit", "delivery"]),
    ("看看工具包如何工作", ["demo"]),
    ("Fab 与 Game Jam", ["fab-check", "concept-card", "jam-check", "devlog", "text-scan", "ui-kit-check"]),
    ("Verse 与编辑器", ["verse-check", "verse-map", "editor-changes", "mcp-snapshot", "learn-map", "performance"]),
    ("安全与连续性", ["restore-point", "handoff"]),
    ("工具包自身", ["kit-update", "kit-doctor", "riavvia-server"]),
]
WHEN = {
    "spec": "你有想法，或者还没有想法：从这里开始。",
    "mechanic": "正在决定游戏玩法：查一个机制，或在动手前检查一组机制。",
    "game-plan": "规格已经获批。",
    "task-list": "计划已经获批。",
    "consistency": "动手前：规格、计划和任务是否一致？",
    "environment": "开始构建前以及试玩前。",
    "audit": "构建完成：对照规则、Fab 与岛屿合规要求进行检查。",
    "delivery": "私有发布之前。",
    "performance": "地图卡顿或过重：在游玩会话中测量（新功能，尚未在真实地图上验证）。",
    "demo": "你想在全新的空测试项目中观看试点游戏的完整流程。",
}
ZH_DESC = {
    "spec": "从想法开始做游戏，或迭代其规格：类型、评分后的创意、5 行核心循环、规格 v0、技术风险，一次审批",
    "mechanic": "查询游戏机制（所需内容、参数、边界情况、常见问题、UEFN 实现方式），或在构建前检查一组机制",
    "game-plan": "把已批准的游戏规格转化为原则（CONSTITUTION.md）和技术计划（PLAN.md），一次审批",
    "task-list": "把已批准的计划拆成带可验证标准、故事、依赖和并行标记的任务（T-xxx），供编码使用",
    "consistency": "对规格、计划和任务做只读一致性检查，为每个发现标注严重程度，在构建前或改动后运行",
    "environment": "检查计划游戏的运行环境（只读），修好安全项，列出只能由负责人完成的步骤，然后生成试玩清单",
    "audit": "审计完成的游戏并找缺陷：在限制内自行修复小问题，列出严重问题交给负责人",
    "delivery": "交付前：列出只能由负责人完成的步骤、私有发布、带负责人标记的内存检查，然后试玩",
    "demo": "在试点游戏上走完整个工具包流程，从想法到试玩并计时：/demo 由你确认，/demo --auto 全程自动确认",
    "fab-check": "对此产品运行全部 Fab 检查，然后为每个问题提出修复方案并应用负责人选择的方案",
    "concept-card": "按 Epic 的七项 Game Jam 标准加可行性与范围给游戏创意评分（满分 100），并写出概念卡",
    "jam-check": "提交前检查 Game Jam 作品（Verse 头注释、资源命名与路径长度、开发日志、概念卡）及人工清单",
    "devlog": "根据工具包日志编写 Game Jam 开发日志（逐日构建内容以及如何使用 AI）",
    "text-scan": "扫描发布文本中的表情符号、装饰性 Unicode 字符和不可见字符",
    "ui-kit-check": "检查 Epic 的 Verse UI Kit 及其 AGENTS.md 是否已安装，以及 Epic 是否更新了指南",
    "verse-check": "请求当前 UEFN 构建 Verse 项目，并报告结果为通过 / 有错误 / 未分析",
    "verse-map": "构建或刷新 Verse 地图（索引、组件卡、符号、连接关系），避免重复阅读",
    "editor-changes": "按会话列出智能体在当前编辑器中改了什么，并给出撤销最新会话的方案",
    "mcp-snapshot": "立即映射 UEFN 的 MCP 工具（工具包也会自动执行），并显示新增内容",
    "learn-map": "立即从 Verse 代码、项目文档和关卡设备中学习，每次一个切片、每个切片使用全新智能体；排队技能提案；报告文档与代码不一致之处",
    "performance": "在游玩会话中用性能分析器测量当前地图并写入 Claude/docs/PERFORMANCE.md（指标对比预算、最差区域、修复建议）；绝不改动地图",
    "restore-point": "为 Verse 代码和文档创建还原点：创建一个、查看自那以后的变化，或执行撤销",
    "handoff": "写一份简短的 HANDOFF.md，让新会话（或另一个模型）无需重读全部内容即可继续",
    "kit-update": "立即把本项目更新到最新工具包版本；带 --fetch 时先从 GitHub 下载最新发布",
    "kit-doctor": "检查本项目工具包健康状况并修复常见问题（版本、钩子、.verse 备份、第二大脑路径）",
    "riavvia-server": "重启本项目的 Agent Console 服务（工具包更新后，或页面提示服务器还没有该路由时）",
    "learn-slice": "学习的一个切片（类型、一批代码、一批文档、设备或蓝图）；由 /learn-map 启动，每个切片使用全新智能体",
    "pieces": "把大任务切成小块，每块在全新的短会话中运行；失败会再次切分或换模型重试，不会停下",
    "relay": "担任邮箱工作者：轮询 Claude/relay/inbox，并行运行最多 5 条命令（relay_plan.py），在 outbox 中回复（或用 `status` 查看状态）",
    "release-run": "根据 ROADMAP 行端到端运行一次发布：创建中继包，循环执行 pm_routine/integrate/gate/task_status，结束时输出摘要",
    "verse-test": "Verse 游戏内测试流程 — 编写测试、在会话中运行并读取结果",
}


def meta(path):
    t = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---", t, re.S)
    f = {}
    for l in (m.group(1) if m else "").splitlines():
        if ":" in l:
            k, v = l.split(":", 1)
            f[k.strip()] = v.strip().strip('"').replace('\\"', '"')
    return f


def collect():
    out = {}
    for d in DIRS:
        if os.path.isdir(d):
            for n in sorted(os.listdir(d)):
                if n.endswith(".md"):
                    out[n[:-3]] = meta(os.path.join(d, n))
    return out


def desc(c, n):
    return ZH_DESC.get(n, c[n].get("description", "")).replace("|", "/")


def build():
    c = collect()
    L = ["# 全部命令", "",
         "在 OpenCode 对话中输入命令。命令不会自行运行：需要你输入，而且每次改动仍会等待你批准。"
         "本列表由命令文件自动生成，因此始终与真实命令一致。", ""]
    seen = set()
    for title, names in GROUPS:
        rows = [n for n in names if n in c]
        if not rows:
            continue
        L += ["## " + title, "", "| 命令 | 作用 | 何时使用 |", "|---|---|---|"]
        for n in rows:
            seen.add(n)
            h = c[n].get("argument-hint", "")
            L.append("| `/%s%s` | %s | %s |" % (n, (" " + h) if h else "", desc(c, n), WHEN.get(n, "")))
        L.append("")
    rest = [n for n in sorted(c) if n not in seen]
    if rest:
        L += ["## 其他", "", "| 命令 | 作用 |", "|---|---|"]
        L += ["| `/%s` | %s |" % (n, desc(c, n)) for n in rest] + [""]
    L += ["## 观看流程工作的两种方式", "",
          "- `/demo`：在试点游戏上走完整轮流程（创意、规格、计划、任务、环境、构建、审计、交付），每次审批都会询问你。",
          "- `/demo --auto`：同样的流程，不再提问：AI 替你批准并记录下来。文档页会显示计时。", ""]
    return "\n".join(L)


if __name__ == "__main__":
    open(OUT, "w", encoding="utf-8", newline="\n").write(build())
    print("wrote", OUT)
