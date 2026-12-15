#!/usr/bin/env python3
"""Generate docs/manual/mcp-tool-reference.md: every UEFN MCP tool the kit knows,
grouped by toolset, with parameter names taken from the shipped recipes.
Epic's tool descriptions are NOT included (they stay on the user's computer)."""
import json, os, re
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KNOWN = os.path.join(ROOT, "project-template/Claude/hooks/mcp-known-tools.json")
REC = os.path.join(ROOT, "user-level-skills/mcp-tool-contracts/references/areas/recipes.json")
OUT = os.path.join(ROOT, "docs/manual/mcp-tool-reference.md")

def shape(v):
    if isinstance(v, bool): return "true/false"
    if isinstance(v, (int, float)): return "number"
    if isinstance(v, list): return "list"
    if isinstance(v, dict):
        return "asset ref" if "refPath" in v else "object"
    if v is None: return "optional"
    return "text"

def cell(s): return str(s).replace("|", "/").replace("\n", " ")

def main():
    known = json.load(open(KNOWN, encoding="utf-8"))["tools"]
    rec = json.load(open(REC, encoding="utf-8"))
    by_short = {}
    for k, v in rec.items():
        by_short[k.split("/")[-1] if "/" in k else k] = (k, v)
    sets = defaultdict(list)
    for key, info in known.items():
        ts, _, tool = key.partition("/")
        short = ts.split(".")[-1]
        r = rec.get(key) or rec.get(short + "/" + tool)
        sets[short].append((tool, info, r))
    L = ["# 工具参考", "",
         "工具包见过的全部 UEFN MCP 工具，按工具集分组，并列出其已验证配方使用的参数。"
         "最后一列表示工具包对该配方的信任程度：已验证（proven，用于真实工作或已重放）、可用（tool-ok，在测试中有响应）、未验证（unverified）、禁用（avoid，已知陷阱，不要调用）。"
         "本页为自动生成；每个工具的完整实时说明保留在你的电脑上：运行 `mcp_map.py --find <word>` 查看。", ""]
    n = p = 0
    for ts in sorted(sets):
        L += ["## " + ts, "", "| 工具 | 参数 | 写入 | 状态 |", "|---|---|---|---|"]
        for tool, info, r in sorted(sets[ts], key=lambda x: x[0]):
            n += 1
            if r:
                args = r.get("args") or {}
                params = ", ".join(f"{a} ({shape(v)})" for a, v in args.items()) or "无"
                w = "是" if r.get("writes") else "否"
                st = {"proven": "已验证", "tool_ok": "可用", "unverified": "未验证", "avoid": "禁用"}.get(r.get("status", "unverified"), r.get("status", "unverified"))
                if r.get("status", "unverified") == "proven": p += 1
            else:
                params, w, st = "见 mcp_map.py --find", "是" if info.get("w") else "?", "无配方"
            L.append(f"| {cell(tool)} | {cell(params)} | {w} | {st} |")
        L.append("")
    L.insert(2, f"共 {n} 个工具，其中 {p} 个有已验证配方。\n")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    print(n, "tools,", p, "proven ->", OUT)

main()
