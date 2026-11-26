#!/usr/bin/env python3
"""Compact failure view for attribution. Standard library only.
Shows unmet checks and the last N messages up to the transfer (or the end).

Usage (from ~/tarazu/tau2-bench):
  python3 tarazu_context.py <run> [<run> ...] [--n 12]
"""
import json
import os
import sys

SIM_DIR = os.path.join("data", "simulations")
TRANSFER_TOOL = "transfer_to_human_agents"


def call_parts(tc):
    if not isinstance(tc, dict):
        return str(tc), None
    name = tc.get("name")
    args = tc.get("arguments")
    if name is None and isinstance(tc.get("function"), dict):
        name = tc["function"].get("name")
        args = tc["function"].get("arguments")
    return name, args


def describe(msg):
    parts = []
    text = (msg.get("content") or "").replace("\n", " ").strip()
    if text:
        parts.append(text[:300])
    for tc in msg.get("tool_calls") or []:
        name, args = call_parts(tc)
        parts.append("CALL %s %s" % (name, json.dumps(args, ensure_ascii=False, default=str)[:160]))
    return " | ".join(parts) if parts else "(empty)"


def action_label(check):
    act = check.get("action") or {}
    who = (act.get("requestor") or "?")[:1]
    return "%s:%s" % (who, act.get("name"))


def show_run(run, n):
    path = os.path.join(SIM_DIR, run, "results.json")
    if not os.path.isfile(path):
        sys.exit("ERROR: run not found: " + path)
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    print("########## %s" % run)
    k = 0
    for sim in data.get("simulations", []):
        info = sim.get("reward_info") or {}
        reward = info.get("reward")
        if reward is None or float(reward) >= 1.0:
            continue
        k += 1
        msgs = sim.get("messages", [])
        checks = info.get("action_checks") or []
        hit = [action_label(c) for c in checks if c.get("action_match")]
        miss = [action_label(c) for c in checks if not c.get("action_match")]
        envs = []
        for e in info.get("env_assertions") or []:
            fn = (e.get("env_assertion") or {}).get("func_name")
            envs.append("%s=%s" % (fn, "met" if e.get("met") else "NOT"))
        transfer_at = None
        for i, m in enumerate(msgs):
            if m.get("role") == "assistant" and any(
                    call_parts(tc)[0] == TRANSFER_TOOL for tc in (m.get("tool_calls") or [])):
                transfer_at = i
                break
        end = transfer_at if transfer_at is not None else len(msgs) - 1
        print("\n== FAIL %02d | %s" % (k, sim.get("task_id", "?")[:100]))
        print("   msgs %d | transfer at %s | end %s" % (len(msgs), transfer_at, sim.get("termination_reason")))
        print("   env: %s" % ", ".join(envs))
        print("   actions met: %s" % ", ".join(hit))
        print("   actions MISSED: %s" % ", ".join(miss))
        for i in range(max(0, end - n + 1), end + 1):
            print("   [%d] %s: %s" % (i, msgs[i].get("role"), describe(msgs[i])))
    print("\nfailures shown: %d" % k)


def main(argv):
    n = 12
    runs = []
    i = 0
    while i < len(argv):
        if argv[i] == "--n" and i + 1 < len(argv):
            n = int(argv[i + 1])
            i += 2
            continue
        runs.append(argv[i])
        i += 1
    if not runs:
        sys.exit(__doc__)
    for run in runs:
        show_run(run, n)


if __name__ == "__main__":
    main(sys.argv[1:])
