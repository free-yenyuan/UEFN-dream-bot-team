import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PROJECT = os.environ.get("KIT_TEST_PROJECT", r"C:\UEFN_Progetti\root_ai_lab\Content")  # optional: the owner project; skipped when absent
EN_ROWS = (
    "| One click | green checks are enough | acceptance PASS and read-back of the changed file |",
    "| Cleanup needed | green checks plus trace and a second opinion | expected / saw / dead ends, frozen artifact hash, independent reviewer PASS |",
    "| No undo (publish, delete, send, money) | owner decision only | explicit yes recorded in DECISIONS.md or the relay outbox |",
)
ZH_ROWS = (
    "| 一键撤销 | 绿色检查即可 | 验收 PASS 并读回被修改的文件 |",
    "| 需要清理 | 绿色检查，加上追踪记录和第二意见 | 预期 / 实际 / 死路、冻结产物哈希、独立评审 PASS |",
    "| 不可撤销（发布、删除、发送、付费） | 仅由负责人决定 | 在 DECISIONS.md 或中继 outbox 中记录的明确同意 |",
)


def read(path):
    with open(path, encoding="utf-8-sig") as f:
        return f.read()


for path, rows in ((os.path.join(ROOT, "docs", "manual", "how-the-kit-thinks.md"), ZH_ROWS),
                   (os.path.join(ROOT, "docs", "PHILOSOPHY.md"), EN_ROWS),
                   (os.path.join(ROOT, "second-brain-template", "wiki", "kit", "how-the-kit-thinks.md"), ZH_ROWS)):
    text = read(path)
    for row in rows:
        assert row in text, (path, row)

html = read(os.path.join(ROOT, "project-template", "Claude", "hooks", "manual", "how-the-kit-thinks.html"))
for phrase in ("撤销代价", "一键撤销", "需要清理", "不可撤销", "绿色检查", "第二意见", "仅由负责人决定"):
    assert phrase in html, phrase

for path in (os.path.join(ROOT, "project-template", "AGENTS.md"), os.path.join(PROJECT, "AGENTS.md")):
    if not os.path.exists(path):
        print("skip (project copy not on this machine):", path)
        continue
    text = read(path)
    assert "undo-price table" in text and "one-click ships on green" in text and "no-undo needs the owner" in text, path
print("ok undo price")
