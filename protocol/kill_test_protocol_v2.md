# Kill-test protocol v2 (frozen 10 Nov 2026)

Copied unedited from the project's working log (`CLAUDE.md` §0.4), where it was written and frozen on 10 Nov 2026, before any Urdu run. The task list is `protocol/tarazu_kill20.json`. The result line was added to the log after the runs on 17 Nov 2026 and is kept here as it appears there.

---

Tasks `tarazu_kill20.json`; agent `gemini/gemini-3.5-flash-lite`, user `gemini/gemini-3.1-flash-lite`; paired sign-flip test; STRONG GO = pooled drop ≥ 20 pt, p < 0.05, ≥ half extra failures agent-fault; else INCONCLUSIVE, never KILL. Project KILL only if: Urdu τ packs shipped by someone else first; Stage B (small + stronger model) bounds gap < 5 pt and upstream doesn't want text packs; simulator faults dominate. **Result: `ur` STRONG GO, `ur-Latn` INCONCLUSIVE.** Pilot commands `[RUN]`: `mapfile -t IDS < <(python3 -c "import json; print('\n'.join(json.load(open('tarazu_kill20.json'))))")`, then `uv run tau2 run --language <lang> --domain telecom --task-ids "${IDS[@]}" --agent-llm gemini/gemini-3.5-flash-lite --user-llm gemini/gemini-3.1-flash-lite --num-trials 1 --max-concurrency 1 --retry-delay 60 --communicate-scorer substring --verbose-logs --auto-resume [--seed 301] --save-to …`.

---

Analysis details (from `scripts/tarazu_compare.py`): per-task paired difference (baseline minus condition pass rate, averaged over trials); one-sided paired sign-flip permutation test, 20,000 permutations, seed 12345. Expected-action completion is printed as an exploratory metric and is never used for GO or KILL. Full description: `report/pilot_report.md` §6.
