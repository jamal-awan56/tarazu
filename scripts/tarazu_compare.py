#!/usr/bin/env python3
"""Tarazu paired comparison of tau2-bench runs. Standard library only.

Usage (from ~/tarazu/tau2-bench):
  python3 tarazu_compare.py en=tarazu_kill_en_t1 ur-Latn=tarazu_kill_urlatn_t1
  python3 tarazu_compare.py en=tarazu_kill_en_t1,tarazu_kill_en_t2 ur=tarazu_kill_ur_t1,tarazu_kill_ur_t2 --show-fail

The first condition is the baseline. Several runs per condition are pooled as trials.
Every number printed comes from data/simulations/<run>/results.json.

Two comparisons are printed:
  1. pass/fail (reward)            -> the only one used by the decision rule in CLAUDE.md section 0.4
  2. expected-action completion    -> EXPLORATORY, added 2026-11-11, never used for GO or KILL
"""
import json
import os
import random
import sys
from collections import Counter, defaultdict

SIM_DIR = os.path.join("data", "simulations")
N_PERM = 20000
PERM_SEED = 12345


def load_run(name):
    path = os.path.join(SIM_DIR, name, "results.json")
    if not os.path.isfile(path):
        sys.exit("ERROR: run not found: " + path)
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def reward_of(sim):
    info = sim.get("reward_info") or {}
    value = info.get("reward")
    return None if value is None else float(value)


def action_counts(sim):
    """Return (met, total) over reward_info.action_checks; (0, 0) when there are none."""
    info = sim.get("reward_info") or {}
    checks = info.get("action_checks") or []
    met = sum(1 for c in checks if c.get("action_match"))
    return met, len(checks)


def permutation_p(diffs):
    """One-sided paired sign-flip test: H1 = baseline value is higher."""
    observed = sum(diffs) / len(diffs)
    rng = random.Random(PERM_SEED)
    hits = 0
    for _ in range(N_PERM):
        total = 0.0
        for d in diffs:
            total += d if rng.random() < 0.5 else -d
        if total / len(diffs) >= observed - 1e-12:
            hits += 1
    return (hits + 1) / (N_PERM + 1)


def mean(values):
    return sum(values) / len(values)


def paired(base_map, cond_map):
    """Per-task paired differences (baseline - condition) on tasks present in both maps."""
    common = sorted(set(base_map) & set(cond_map))
    diffs = []
    worse = better = same = 0
    for t in common:
        b = mean(base_map[t])
        c = mean(cond_map[t])
        diffs.append(b - c)
        if b > c + 1e-12:
            worse += 1
        elif c > b + 1e-12:
            better += 1
        else:
            same += 1
    return common, diffs, worse, better, same


def print_paired(title, base, cond, base_map, cond_map, list_tasks):
    common, diffs, worse, better, same = paired(base_map, cond_map)
    if not common:
        print("\n=== %s | %s vs %s: no common tasks" % (title, base, cond))
        return
    print("\n=== %s | %s vs %s on %d common tasks" % (title, base, cond, len(common)))
    print("  drop (baseline - condition): %+.1f points" % (100.0 * mean(diffs)))
    print("  tasks worse %d | better %d | same %d" % (worse, better, same))
    print("  one-sided paired sign-flip p = %.4f  (%d permutations)" % (permutation_p(diffs), N_PERM))
    if list_tasks:
        for t, d in sorted(zip(common, diffs), key=lambda x: -abs(x[1])):
            if abs(d) > 1e-12:
                print("    %+.2f  %s" % (d, t[:90]))


def main(argv):
    show_fail = "--show-fail" in argv
    specs = [a for a in argv if not a.startswith("--")]
    if len(specs) < 1 or any("=" not in s for s in specs):
        sys.exit(__doc__)

    per_task = {}
    per_task_actions = {}
    order = []
    for spec in specs:
        cond, runs = spec.split("=", 1)
        order.append(cond)
        rewards = defaultdict(list)
        action_frac = defaultdict(list)
        roles = Counter()
        seeds = set()
        n_sims = 0
        missing = 0
        act_met = 0
        act_total = 0
        failed = []
        for run in runs.split(","):
            data = load_run(run)
            for sim in data.get("simulations", []):
                n_sims += 1
                r = reward_of(sim)
                if r is None:
                    missing += 1
                    continue
                rewards[sim["task_id"]].append(r)
                met, total = action_counts(sim)
                act_met += met
                act_total += total
                if total > 0:
                    action_frac[sim["task_id"]].append(met / total)
                seeds.add(sim.get("seed"))
                for m in sim.get("messages", []):
                    roles[m.get("role")] += 1
                if r < 1.0:
                    failed.append((run, sim))
        per_task[cond] = rewards
        per_task_actions[cond] = action_frac
        all_r = [r for rs in rewards.values() for r in rs]
        rate = mean(all_r) if all_r else float("nan")
        print("=== %s | runs: %s" % (cond, runs))
        print("  sims %d | scored %d | no-reward %d | tasks %d | pass rate %.3f"
              % (n_sims, len(all_r), missing, len(rewards), rate))
        if act_total:
            print("  expected actions met: %d/%d (%.1f%%) | tasks with action checks %d  [exploratory]"
                  % (act_met, act_total, 100.0 * act_met / act_total, len(action_frac)))
        else:
            print("  expected actions met: none found in reward_info.action_checks  [exploratory]")
        print("  messages by role: %s  (assistant ~ agent requests, user ~ simulator requests; "
              "retries not counted)" % dict(roles))
        print("  seeds seen: %s" % sorted(str(s) for s in seeds))
        if show_fail:
            for run, sim in failed:
                msgs = sim.get("messages", [])
                print("  FAIL %s | %s | msgs %d | dur %.0fs | end %s"
                      % (run, sim["task_id"][:70], len(msgs),
                         float(sim.get("duration") or 0), sim.get("termination_reason")))
                for m in msgs[-4:]:
                    text = (m.get("content") or "").replace("\n", " ")[:220]
                    print("      [%s] %s" % (m.get("role"), text))

    base = order[0]
    for cond in order[1:]:
        print_paired("PASS/FAIL (decision metric)", base, cond,
                     per_task[base], per_task[cond], True)
    for cond in order[1:]:
        print_paired("ACTION COMPLETION (exploratory - never GO/KILL)", base, cond,
                     per_task_actions[base], per_task_actions[cond], False)


if __name__ == "__main__":
    main(sys.argv[1:])
