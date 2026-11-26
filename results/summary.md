# Pilot results summary

Source data: `per_task_rewards.csv` (one row per conversation) and `failure_labels.csv` (one row per failed conversation). Full report: `../report/pilot_report.md`.

| Condition | Trial 1 (seed 300) | Trial 2 (seed 301) | Pooled pass | Drop vs English | Tasks worse / better / same | One-sided p | Verdict |
|---|---|---|---|---|---|---|---|
| English | 12/20 | 11/20 | 23/40 (57.5%) | — | — | — | baseline |
| Roman Urdu (`ur-Latn`) | 10/20 | 8/20 | 18/40 (45.0%) | 12.5 pt | 7 / 2 / 11 | 0.152 | INCONCLUSIVE |
| Urdu script (`ur`) | 6/20 | 7/20 | 13/40 (32.5%) | 25.0 pt | 9 / 3 / 8 | 0.031 | STRONG GO |

**Caveats:** one small free model pair (agent `gemini-3.5-flash-lite`, simulator `gemini-3.1-flash-lite`), one domain (telecom), 20 tasks × 2 trials. With a Bonferroni correction for the two Urdu conditions (0.025), the Urdu-script result would not pass. p = 0.031 rests on 9 tasks worse, 3 better, 8 the same. The simulated customer was checked only by reading failed conversations. One labeller. This shows a gap for one small model, not that AI agents in general are worse in Urdu.

**Noise floor:** English trial 1 vs trial 2: 5.0 points (3 worse, 2 better, 15 same; p = 0.50).

**Sensitivity check** (without the 3 tasks that expect only a transfer to a human; 17 tasks):

| Condition | Drop, 20 tasks | p, 20 tasks | Drop, 17 tasks | p, 17 tasks |
|---|---|---|---|---|
| Roman Urdu | 12.5 pt | 0.152 | 14.7 pt | 0.155 |
| Urdu script | 25.0 pt | 0.031 | 29.4 pt | 0.032 |

**Failure audit:** 66 failures, all agent-fault (0 simulator-fault, 0 infrastructure). Per run: English 8 and 9, Roman Urdu 10 and 12, Urdu script 14 and 13.

Reproduce the table: `python3 scripts/tarazu_compare.py en=tarazu_kill_en_t1,tarazu_kill_en_t2 ur-Latn=tarazu_kill_urlatn_t1,tarazu_kill_urlatn_t2 ur=tarazu_kill_ur_t1,tarazu_kill_ur_t2` from a tau2-bench folder holding the six runs.
