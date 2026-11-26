#!/usr/bin/env python3
"""Export per-task rewards from tau2-bench runs to one CSV. Standard library only.

Usage (run from the tau2-bench folder that holds data/simulations/):
  python3 tarazu_export_rewards.py <out.csv> <cond>=<run>[,<run>...] [<cond>=...]

Example (the Tarazu pilot):
  python3 tarazu_export_rewards.py results/per_task_rewards.csv \
      en=tarazu_kill_en_t1,tarazu_kill_en_t2 \
      ur-Latn=tarazu_kill_urlatn_t1,tarazu_kill_urlatn_t2 \
      ur=tarazu_kill_ur_t1,tarazu_kill_ur_t2

Runs listed for one condition are numbered trial 1, 2, ... in the order given.
Columns: condition, trial, run, seed, task_id, reward, termination_reason.
reward is empty when tau2 recorded no reward (for example infrastructure errors).
Every value comes from data/simulations/<run>/results.json.
"""
import csv
import json
import os
import sys

SIM_DIR = os.path.join("data", "simulations")
FIELDS = ["condition", "trial", "run", "seed", "task_id", "reward", "termination_reason"]


def load_run(name):
    path = os.path.join(SIM_DIR, name, "results.json")
    if not os.path.isfile(path):
        sys.exit("ERROR: run not found: " + path)
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def parse_specs(specs):
    parsed = []
    seen = set()
    for spec in specs:
        if "=" not in spec:
            sys.exit(__doc__)
        cond, runs = spec.split("=", 1)
        run_list = [r for r in runs.split(",") if r]
        if not cond or not run_list:
            sys.exit("ERROR: bad condition spec: " + spec)
        if cond in seen:
            sys.exit("ERROR: condition given twice: " + cond)
        seen.add(cond)
        parsed.append((cond, run_list))
    return parsed


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    out_path = argv[0]
    if "=" in out_path:
        sys.exit("ERROR: the first argument must be the output CSV path\n" + __doc__)
    specs = parse_specs(argv[1:])

    rows = []
    for cond, run_list in specs:
        for trial, run in enumerate(run_list, start=1):
            for sim in load_run(run).get("simulations", []):
                info = sim.get("reward_info") or {}
                reward = info.get("reward")
                rows.append({
                    "condition": cond,
                    "trial": trial,
                    "run": run,
                    "seed": "" if sim.get("seed") is None else sim.get("seed"),
                    "task_id": sim.get("task_id", ""),
                    "reward": "" if reward is None else float(reward),
                    "termination_reason": sim.get("termination_reason") or "",
                })

    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    print("wrote %d rows to %s" % (len(rows), out_path))
    for cond, _ in specs:
        cond_rows = [r for r in rows if r["condition"] == cond]
        scored = [r for r in cond_rows if r["reward"] != ""]
        passed = sum(1 for r in scored if r["reward"] >= 1.0)
        print("  %s: rows %d | scored %d | passed %d | no-reward %d"
              % (cond, len(cond_rows), len(scored), passed, len(cond_rows) - len(scored)))


if __name__ == "__main__":
    main(sys.argv[1:])
