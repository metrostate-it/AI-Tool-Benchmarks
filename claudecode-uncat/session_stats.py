#!/usr/bin/env python3
"""Summarize duration and token usage of a Claude Code session transcript.
Usage: python3 session_stats.py [path/to/session.jsonl]
Defaults to the most recent transcript for this folder."""
import json, sys, glob, os
from datetime import datetime

if len(sys.argv) > 1:
    path = sys.argv[1]
else:
    proj = os.path.expanduser("~/.claude/projects/-Users-rg0445oo-Desktop-Fr-ai-day-benches")
    path = max(glob.glob(os.path.join(proj, "*.jsonl")), key=os.path.getmtime)

times, usage_by_msg = [], {}
for line in open(path):
    try:
        e = json.loads(line)
    except json.JSONDecodeError:
        continue
    if ts := e.get("timestamp"):
        times.append(datetime.fromisoformat(ts.replace("Z", "+00:00")))
    msg = e.get("message") or {}
    if isinstance(msg, dict) and msg.get("usage"):
        # one API response can span several lines; keep the last copy per message id
        usage_by_msg[msg.get("id") or id(e)] = msg["usage"]

keys = ["input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"]
tot = {k: sum(u.get(k, 0) or 0 for u in usage_by_msg.values()) for k in keys}

print(f"Transcript: {path}")
if times:
    start, end = min(times), max(times)
    print(f"Start:    {start.astimezone():%Y-%m-%d %H:%M:%S %Z}")
    print(f"End:      {end.astimezone():%Y-%m-%d %H:%M:%S %Z}")
    print(f"Duration: {end - start}")
print(f"API responses: {len(usage_by_msg)}")
for k in keys:
    print(f"  {k:30} {tot[k]:>12,}")
print(f"  {'TOTAL':30} {sum(tot.values()):>12,}")
