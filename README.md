# Tarazu (ترازو)

*Weighing AI agents in the languages Pakistan actually writes.*

AI customer-service agents in Pakistan already talk to customers who write in Urdu script or in Roman Urdu (Urdu typed in Latin letters). Tarazu measures whether such an agent still resolves the customer's problem when the conversation moves from English to either script, using the same tasks in all three. It is built on τ²-bench, Sierra's open benchmark in which an AI agent uses tools to solve a simulated customer's problem. In a small pilot on telecom tasks, one small agent model solved 57.5% of conversations in English, 45.0% in Roman Urdu and 32.5% in Urdu script; read the caveats below before quoting these numbers.

Tarazu provides two text-only language packs for Sierra's [τ²-bench](https://github.com/sierra-research/tau2-bench), so the same customer-service tasks can be run in **Urdu script** (`ur`) and **Roman Urdu** (`ur-Latn`, Urdu typed in Latin letters) as well as English. It also includes a small pre-registered pilot that compares one agent across the three.

This repository is the open benchmark only: packs, protocol, scripts, derived results and an honest report.

## Status

**Pilot, pre-review.** The packs were proposed upstream in [sierra-research/tau2-bench#766](https://github.com/sierra-research/tau2-bench/issues/766). A branch on current `main` is ready to open as a pull request once maintainers say which form they accept. Until then the packs are published here so others can use them.

## Pilot results

20 telecom tasks × 2 trials per condition; agent `gemini-3.5-flash-lite`, simulated customer `gemini-3.1-flash-lite`; decision rule frozen before any Urdu data.

| Condition | Pass (40 conversations) | Drop vs English | One-sided p | Verdict (frozen rule) |
|---|---|---|---|---|
| English | 23/40 (57.5%) | — | — | baseline |
| Roman Urdu (`ur-Latn`) | 18/40 (45.0%) | 12.5 pt | 0.152 | INCONCLUSIVE |
| Urdu script (`ur`) | 13/40 (32.5%) | 25.0 pt | 0.031 | STRONG GO¹ |

¹ STRONG GO is the project's pre-registered decision label (pooled drop ≥ 20 points, one-sided p < 0.05, at least half of the extra failures agent-fault). It means "worth continuing", not a general claim about Urdu. With a Bonferroni correction for the two Urdu comparisons (threshold 0.025), p = 0.031 does not pass.

**Read these caveats before quoting any number:**

- One small free model pair, one domain (telecom), 20 tasks × 2 trials. Larger or different models may show a smaller gap or none.
- With a Bonferroni correction for the two Urdu conditions (0.025), the Urdu-script result would **not** pass. The frozen rule set no correction; both readings are reported.
- p = 0.031 rests on 9 tasks worse, 3 better and 8 the same. English varies by 5.0 points between its own two trials.
- The simulated customer is also a small model writing Urdu; it was checked only by reading failed conversations.
- All 66 failures were labelled by one person (all agent-fault); there was no second labeller.
- This shows a gap for one small model. It does **not** show that AI agents in general are X% worse in Urdu.

Details: [`report/pilot_report.md`](report/pilot_report.md) · numbers: [`results/summary.md`](results/summary.md).

## Install

> **Which commit?** Install and run on τ²-bench `c06b07d`: the packs and patch are built for it, and this install was tested from a fresh clone on 7 Dec 2026. The published pilot numbers were produced earlier, at `033bf082`, with pack revisions `ur` v0 / `ur-Latn` v1; the released packs differ only in English guidance text and have the same scenario digest. A rerun on `c06b07d` will not reproduce the exact pilot counts, because model outputs are not deterministic.

Requires [uv](https://docs.astral.sh/uv/) and git.

```sh
git clone https://github.com/jamal-awan56/tarazu.git
git clone https://github.com/sierra-research/tau2-bench.git
cd tau2-bench
git checkout c06b07d
cp -r ../tarazu/packs/ur ../tarazu/packs/ur-Latn data/tau2/multilingual/
git apply ../tarazu/patches/tau2-bench-c06b07d.patch
uv sync --extra dev
uv run tau2 languages validate ur
uv run tau2 languages validate ur-Latn
```

Expected for each `validate`: pass, modes `text` and `telecom:text`, 2,285 tasks.

The patch adds the packs' files to τ²-bench's `migration_manifest.json` (its tests require every pack file to be registered) and lets one pack test skip packs that have no voice section. It changes nothing else.

## Reproduce the pilot

Needs a Gemini API key (`GEMINI_API_KEY` in `.env` inside `tau2-bench`). The pilot ran at τ²-bench commit `033bf082` with pack versions `ur` v0 / `ur-Latn` v1; the published packs differ only in English guidance text, with identical scenario digests (see each pack's README).

```sh
cp ../tarazu/protocol/tarazu_kill20.json .
mapfile -t IDS < <(python3 -c "import json; print('\n'.join(json.load(open('tarazu_kill20.json'))))")
# Trial 1 (seed 300, the tau2 default)
for L in en ur-Latn ur; do
  uv run tau2 run --language "$L" --domain telecom --task-ids "${IDS[@]}" \
    --agent-llm gemini/gemini-3.5-flash-lite --user-llm gemini/gemini-3.1-flash-lite \
    --num-trials 1 --max-concurrency 1 --retry-delay 60 --communicate-scorer substring \
    --verbose-logs --auto-resume --save-to "my_${L}_t1"
done
# Trial 2 (seed 301; the pilot ran trial 2 in reverse order)
for L in ur ur-Latn en; do
  uv run tau2 run --language "$L" --domain telecom --task-ids "${IDS[@]}" \
    --agent-llm gemini/gemini-3.5-flash-lite --user-llm gemini/gemini-3.1-flash-lite \
    --num-trials 1 --max-concurrency 1 --retry-delay 60 --communicate-scorer substring \
    --verbose-logs --auto-resume --seed 301 --save-to "my_${L}_t2"
done
python3 ../tarazu/scripts/tarazu_compare.py en=my_en_t1,my_en_t2 ur-Latn=my_ur-Latn_t1,my_ur-Latn_t2 ur=my_ur_t1,my_ur_t2
```

Model outputs are not deterministic, so a rerun will not reproduce the exact pass counts. The per-conversation rewards behind every number are in `results/per_task_rewards.csv`.

## Pack design and native review

- **Hand-written, text only, user-only.** No voice sections and no judges.
- **Canonical scenario.** The English telecom database, tasks and policy are unchanged; only the conversation language changes. Tool names, IDs and enum values stay in English. The packs are not regionally localized.
- **Two simulated customers per pack:** Sana (Lahore; more English loanwords, informal spelling and texting shorthand) and Bilal (Karachi; Persian-Arabic vocabulary, fuller spelling).
- **Native review:** 86 items (44 Roman Urdu, 42 Urdu script) reviewed before any run by three native Urdu speakers, Malik Jamal Mehboob (author), Warda Malik and Ibrahim Lodhi. They are native speakers, not professional linguists. All items were accepted; three shorthand notes were added to Roman Urdu.

Each pack folder has a README with exact versions, digests, personas and validation results.

## Repository layout

```
packs/ur/, packs/ur-Latn/    the two language packs (drop into data/tau2/multilingual/)
patches/                     tau2-bench patch: manifest entries + text-only test skip
protocol/                    frozen protocol and the 20 task IDs
scripts/                     comparison, audit and export scripts (standard library only)
results/                     per-conversation rewards, failure labels, summary
report/                      pilot report
```

## Limitations

Text only; telecom only; not regionally localized; Roman Urdu has no standard spelling, so the personas cover common variants only; `tau2 languages render-prompts` refuses text-only packs, so the fully rendered prompts were not reviewed as one page. See `report/pilot_report.md` §10 for the full list.

## Related work

τ²-bench and its multilingual packs (including `hi`, which covers Urdu-inflected Hindi in Devanagari); SEATauBench; Script Gap (romanized vs native script, single-turn); UrduBench (Urdu reasoning, not agentic). Comparison table: `report/pilot_report.md` §3.

## Licence and citation

- Packs, patch, protocol, results, report and documentation: **MIT** ([LICENSE](LICENSE)).
- `scripts/`: **Apache-2.0** ([LICENSE-SCRIPTS](LICENSE-SCRIPTS)).
- τ²-bench-derived content keeps its MIT notice ([NOTICE](NOTICE), [LICENSE-TAU2BENCH](LICENSE-TAU2BENCH)).

Citation metadata: [CITATION.cff](CITATION.cff).

## Contact

Malik Jamal Mehboob, Islamabad. Please open an issue in this repository.
