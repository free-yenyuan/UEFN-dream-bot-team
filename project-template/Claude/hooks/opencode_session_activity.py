#!/usr/bin/env python3
"""OpenCode session activity + token snapshot for the Agent Console.

Replaces the Claude transcript readers (agent-console-tokens.ps1/.sh) on
OpenCode: marks this session active and stores the token totals of the current
OpenCode session (the root session plus its subagent child sessions) in
Claude/logs/agent-console-tokens.json. Never blocks or fails a tool call; reads
OpenCode's SQLite database read-only and stores only counters, provider and
model (no prompt text, no personal paths).
"""
import json
import os
import sqlite3
import sys
import time


def project_dir():
    env = os.environ.get("CLAUDE_PROJECT_DIR") or os.environ.get("UEFN_PROJECT_DIR")
    if env:
        p = os.path.abspath(env)
        return os.path.dirname(p) if os.path.basename(p).lower() == "claude" else p
    return os.getcwd()


def data_dir():
    return (os.environ.get("OPENCODE_DATA")
            or os.path.join(os.path.expanduser("~"), ".local", "share", "opencode"))


def db_path():
    if os.environ.get("OPENCODE_DB"):
        return os.environ["OPENCODE_DB"]
    base = data_dir()
    p = os.path.join(base, "opencode.db")
    if os.path.isfile(p):
        return p
    try:
        for root, _dirs, files in os.walk(base):
            for name in sorted(files):
                if name.endswith(".db"):
                    return os.path.join(root, name)
    except OSError:
        pass
    return None


def _empty():
    return {"provider": "", "model": "", "input": 0, "output": 0, "cache_read": 0, "cache_creation": 0}


def _read_tokens_v2(conn, out):
    """OpenCode V2 schema (session_v2): sum the root session and its child subagent sessions.
    Returns True when a V2 session was found and filled. False falls back to the legacy message table."""
    try:
        has = conn.execute("select 1 from sqlite_master where type='table' and name='session_v2'").fetchone()
    except sqlite3.Error:
        return False
    if not has:
        return False
    sid = str(os.environ.get("OPENCODE_SESSION_ID") or "").strip()
    root = None
    try:
        if sid and conn.execute("select 1 from session_v2 where id=?", (sid,)).fetchone():
            root = sid
        if root is None:
            norm = project_dir().replace("\\", "/").rstrip("/").lower()
            rows = conn.execute("select id, directory from session_v2 where parent_id is null or parent_id = '' "
                                "order by time_updated desc limit 100").fetchall()
            for rid, directory in rows:
                if str(directory or "").replace("\\", "/").rstrip("/").lower() == norm:
                    root = rid
                    break
            if root is None and rows:
                root = rows[0][0]
        if root is None:
            return False
        row = conn.execute(
            "with recursive t(id) as (select ? union all select s.id from session_v2 s join t on s.parent_id = t.id) "
            "select coalesce(sum(tokens_input),0), coalesce(sum(tokens_output),0), "
            "coalesce(sum(tokens_cache_read),0), coalesce(sum(tokens_cache_write),0) "
            "from session_v2 where id in (select id from t)", (root,)).fetchone()
        if not row:
            return False
        out["input"], out["output"], out["cache_read"], out["cache_creation"] = [int(x or 0) for x in row]
        mrow = conn.execute("select model from session_v2 where id=?", (root,)).fetchone()
        if mrow and mrow[0]:
            try:
                md = json.loads(mrow[0]) if isinstance(mrow[0], str) else mrow[0]
                if isinstance(md, dict):
                    out["provider"] = str(md.get("providerID") or md.get("provider") or out["provider"])
                    out["model"] = str(md.get("id") or md.get("modelID") or out["model"])
            except (TypeError, ValueError):
                pass
        return True
    except sqlite3.Error:
        return False


def _read_tokens_legacy(conn, out):
    try:
        rows = conn.execute("select data from message order by time_created desc").fetchall()
    except sqlite3.Error:
        return out
    current = None
    seen = set()
    for (raw,) in rows:
        try:
            d = json.loads(raw)
        except (TypeError, ValueError):
            continue
        if d.get("role") != "assistant":
            continue
        sid = str(d.get("sessionID") or d.get("session_id") or "")
        if current is None:
            current = sid
        if sid and current and sid != current:
            continue
        if not out["provider"] and d.get("providerID") and d.get("modelID"):
            out["provider"] = str(d["providerID"])
            out["model"] = str(d["modelID"])
        mid = str(d.get("id") or d.get("messageID") or "")
        if mid and mid in seen:
            continue
        if mid:
            seen.add(mid)
        tok = d.get("tokens") or {}
        cache = tok.get("cache") or {}
        for key, val in (("input", tok.get("input")), ("output", tok.get("output")),
                         ("cache_read", cache.get("read")), ("cache_creation", cache.get("write"))):
            try:
                out[key] += max(0, int(val or 0))
            except (TypeError, ValueError):
                pass
    return out


def read_tokens():
    out = _empty()
    path = db_path()
    if not path:
        return out
    conn = None
    try:
        conn = sqlite3.connect("file:%s?mode=ro" % str(path).replace("\\", "/"), uri=True)
        if _read_tokens_v2(conn, out):
            return out
        return _read_tokens_legacy(conn, out)
    except (OSError, sqlite3.Error):
        return out
    finally:
        if conn is not None:
            conn.close()


def main():
    try:
        root = project_dir()
        out_dir = os.path.join(root, "Claude", "logs")
        os.makedirs(out_dir, exist_ok=True)
        now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        tmp = os.path.join(out_dir, "agent-console-session.json.tmp")
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            json.dump({"active": True, "ts": now}, f)
        os.replace(tmp, os.path.join(out_dir, "agent-console-session.json"))
        tok = read_tokens()
        total = tok["input"] + tok["output"] + tok["cache_read"] + tok["cache_creation"]
        tok["total"] = total
        tok["updated"] = now
        tmp = os.path.join(out_dir, "agent-console-tokens.json.tmp")
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            json.dump(tok, f)
        os.replace(tmp, os.path.join(out_dir, "agent-console-tokens.json"))
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(0)
