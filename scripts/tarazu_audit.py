#!/usr/bin/env python3
"""Dump full transcripts of failed tau2 conversations for failure attribution.
Standard library only. Reads data/simulations/<run>/results.json.

Usage (from ~/tarazu/tau2-bench):
  python3 tarazu_audit.py tarazu_kill_en_t1 [more runs ...]
Writes tarazu_audit/<run>/NN_<task>.txt and prints one summary block per failure.
"""
import json
import os
import re
import sys

SIM_DIR = os.path.join("data", "simulations")
OUT_DIR = "tarazu_audit"
TRANSFER_TOOL = "transfer_to_human_agents"


def short_name(task_id):
    return re.sub(r"[^A-Za-z0-9]+", "_", task_id).strip("_")[:80]


def call_parts(tc):
    if not isinstance(tc, dict):
        return str(tc), None
    name = tc.get("name")
    args = tc.get("arguments")
    if name is None and isinstance(tc.get("function"), dict):
        name = tc["function"].get("name")
        args = tc["function"].get("arguments")
    return name, args


def format_message(index, msg):
    lines = ["--- [%d] %s" % (index, msg.get("role"))]
    content = msg.get("content")
    if content:
        lines.append(str(content))
    for tc in msg.get("tool_calls") or []:
        name, args = call_parts(tc)
        lines.append("    CALL %s %s" % (name, json.dumps(args, ensure_ascii=False, default=str)))
    return "\n".join(lines)


def agent_calls(msgs):
    seq = []
    for i, m in enumerate(msgs):
        if m.get("role") != "assistant":
            continue
        for tc in m.get("tool_calls") or []:
            name, _ = call_parts(tc)
            seq.append((i, name))
    return seq


def audit_run(run):
    path = os.path.join(SIM_DIR, run, "results.json")
    if not os.path.isfile(path):
        sys.exit("ERROR: run not found: " + path)
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    print("=== %s | top-level keys: %s" % (run, sorted(data.keys())))

    tasks = {}
    for t in data.get("tasks") or []:
        if isinstance(t, dict) and "id" in t:
            tasks[t["id"]] = t
    print("  tasks with definitions in results.json: %d" % len(tasks))

    out = os.path.join(OUT_DIR, run)
    os.makedirs(out, exist_ok=True)
    n = 0
    for sim in data.get("simulations", []):
        info = sim.get("reward_info") or {}
        reward = info.get("reward")
        if reward is None or float(reward) >= 1.0:
            continue
        n += 1
        tid = sim.get("task_id", "?")
        msgs = sim.get("messages", [])
        fname = os.path.join(out, "%02d_%s.txt" % (n, short_name(tid)))
        calls = agent_calls(msgs)
        transfer_at = next((i for i, name in calls if name == TRANSFER_TOOL), None)

        with open(fname, "w", encoding="utf-8") as fh:
            fh.write("TASK %s\nREWARD %s\nTERMINATION %s\nDURATION %s\nMESSAGES %d\n\n"
                     % (tid, reward, sim.get("termination_reason"), sim.get("duration"), len(msgs)))
            fh.write("=== REWARD_INFO\n")
            fh.write(json.dumps(info, indent=2, ensure_ascii=False, default=str) + "\n\n")
            task = tasks.get(tid)
            if task is not None:
                fh.write("=== TASK EVALUATION_CRITERIA\n")
                fh.write(json.dumps(task.get("evaluation_criteria"), indent=2,
                                    ensure_ascii=False, default=str) + "\n\n")
            fh.write("=== TRANSCRIPT\n")
            for i, m in enumerate(msgs):
                fh.write(format_message(i, m) + "\n")

        names = [name for _, name in calls]
        print("  FAIL %02d | %s" % (n, tid[:90]))
        print("     msgs %d | agent tool calls %d | transfer at msg %s | reward_info keys %s"
              % (len(msgs), len(calls), transfer_at, sorted(info.keys())))
        print("     agent calls: %s" % (", ".join(str(x) for x in names))[:400])
        print("     file: %s" % fname)
    print("  failures written: %d" % n)


def main(argv):
    runs = [a for a in argv if not a.startswith("--")]
    if not runs:
        sys.exit(__doc__)
    for run in runs:
        audit_run(run)


if __name__ == "__main__":
    main(sys.argv[1:])
