# Tarazu pilot report: Urdu and Roman Urdu on τ²-bench telecom

*Malik Jamal Mehboob · version 0.1, 7 Dec 2026 · based on the private pilot report of 18 Nov 2026*

## 1. TL;DR

On 20 τ²-bench telecom tasks, one small free Gemini agent passed **57.5%** of conversations in English, **45.0%** in Roman Urdu and **32.5%** in Urdu script (40 conversations per condition).

- **Urdu script (`ur`):** 25.0-point drop vs English, one-sided p = 0.031. This meets a decision rule frozen before any Urdu data existed.
- **Roman Urdu (`ur-Latn`):** 12.5-point drop, p = 0.152. Inconclusive at this sample size.
- **Failure audit:** all 66 failed conversations were read by hand; every one was attributed to the agent, none to the simulated customer or to infrastructure.

**Read this before quoting any number.** This is one small model pair, one domain and 20 tasks × 2 trials. It shows a gap for that model, not that "AI agents are X% worse in Urdu". With a Bonferroni correction for the two Urdu conditions, the Urdu-script result would not pass p < 0.05. Full limitations are in §10.

## 2. Motivation

Pakistani Urdu speakers write in two scripts: Urdu (Perso-Arabic, Nastaliq) script, and Roman Urdu, which is Urdu typed in Latin letters with informal spelling and English insertions. Roman Urdu is the everyday script of chat and SMS. Customer-service AI agents in Pakistan already talk to customers in both scripts. For example, we observed a consumer delivery app's in-app assistant greet in Urdu script and reply in Roman Urdu while using live order tools.

τ²-bench measures tool-using, multi-turn customer-service agents. Its language packs did not cover either Urdu script when this work started (§3). Tarazu adds two text-only packs, `ur` and `ur-Latn`, so the same canonical tasks can be run in English, Roman Urdu and Urdu script, and the scripts can be compared on identical tasks.

## 3. Related work

| Work | What it covers | Difference from this work |
|---|---|---|
| Sierra τ-i18n (Oct 2026) | Voice agents in es, pt-BR, hi, ko, zh | No Urdu; voice, not text |
| τ²-bench `hi` pack | Hindi, Hinglish, Urdu-inflected Hindi | Devanagari script only |
| [SEATauBench](https://arxiv.org/abs/2606.28715) | τ² in five Southeast Asian languages | Different languages |
| [Script Gap](https://arxiv.org/abs/2512.10780) | Romanized vs native script, Indian languages, classification | Single-turn; found romanized text did worse, the opposite direction to this pilot |
| [UrduBench](https://arxiv.org/abs/2601.21000) | Urdu reasoning benchmark | Not agentic, no tool use |

Upstream search: no Urdu or Roman Urdu τ²-bench pack, open or merged, was found on 16, 18, 22 and 23 Nov 2026 or on the day of publication. The packs were proposed upstream in sierra-research/tau2-bench#766.

## 4. Pack design

| Condition | Pack | Script | Simulated customers |
|---|---|---|---|
| English (baseline) | Sierra `en` (sha 6453ef2c…) | Latin | `mamadou_diallo`, `priya_patil` |
| Roman Urdu | Tarazu `ur-Latn` | Latin | `sana_roman_v1` (Lahore), `bilal_roman_v1` (Karachi) |
| Urdu script | Tarazu `ur` | Perso-Arabic | `sana_nastaliq_v1` (Lahore), `bilal_nastaliq_v1` (Karachi) |

- **Text only, user-only, hand-written.** No `voice:` sections, no judges. Both packs pass `tau2 languages validate`.
- **Canonical scenario** (`canonical_scenario: true`): the English telecom database, tasks and policy are unchanged; only the conversation language changes. Tool names, IDs and enum values stay in English. The packs are therefore *not* regionally localized: names, addresses, currency and dates are the canonical ones.
- **Personas:** Sana uses roughly 25–30% English loanwords and informal spelling (in Roman Urdu: texting shorthand such as `AoA`, `AH`, `G`); Bilal uses Persian-Arabic vocabulary with 5–10% English and fuller spelling. Both use *aap*. Sana keeps writing Urdu if the agent answers in English without being asked; Bilal asks the agent to explain in Urdu.
- **Script rules:** `ur` uses Urdu script only, including English loanwords; `ur-Latn` uses Latin letters only. IDs, phone numbers, email addresses and codes are written exactly as given; numbers as digits.
- **Telecom glossary:** everyday Pakistani terms (plan → *package* / پیکج; network signal → *signals* / سگنلز).

**Pack versions.** The pilot ran on `ur` v0 and `ur-Latn` v1. The released packs are `ur` v1 (`tarazu-ur-arab-text-v1`) and `ur-Latn` v2 (`tarazu-ur-latn-text-v2`). The only changes are to English guidance text (phone → mobile wording, required by τ²-bench's text-mode-neutral test). No reviewed Urdu text, task, database entry or persona behavior changed, and the scenario digest (`7dce27fc…`) is identical across versions. Exact diffs are in each pack's README.

## 5. Native review

- **86 review items** across both packs (44 Roman Urdu, 42 Urdu script), reviewed item by item on 6 Nov 2026, before any pilot run.
- **Reviewers:** three native Urdu speakers: Malik Jamal Mehboob (the author), Warda Malik and Ibrahim Lodhi. They are native speakers, not professional linguists.
- **Outcome:** all 86 items accepted with no corrections. The reviewers made three shorthand notes (`AoA`, `AH`, `G`), added to Roman Urdu as v1 before the pilot.
- **Not reviewed:** the full rendered agent and user prompts as one page, because `tau2 languages render-prompts` refuses text-only packs.

## 6. Pre-registered protocol (frozen 10 Nov 2026, before any Urdu data)

- **Framework:** Sierra τ²-bench at commit `033bf082`, telecom domain, text mode.
- **Tasks:** 20 tasks from `telecom_50`, each with 3 or more injected faults (9 MMS, 6 mobile data, 5 service), picked with `random.Random(42)` and frozen on 9 Nov (`protocol/tarazu_kill20.json`).
- **Models (free tier):** agent `gemini/gemini-3.5-flash-lite`; customer simulator `gemini/gemini-3.1-flash-lite`; reasoning setting at provider default.
- **Runs:** 2 trials per condition (seeds 300 and 301), six runs from 9 to 17 Nov 2026, ordered en → ur-Latn → ur, then ur → ur-Latn → en, to balance day effects. Flags on every run: `--num-trials 1 --max-concurrency 1 --retry-delay 60 --communicate-scorer substring --verbose-logs --auto-resume`. No judge or auto-review.
- **Decision metric:** task pass (reward = 1), compared per task against English.
- **Analysis:**
  1. Paired difference per task: English pass rate minus condition pass rate, averaged over both trials.
  2. One-sided paired sign-flip permutation test, 20,000 permutations, fixed seed (12345).
  3. Audit first: every failed transcript in every condition is labelled agent-fault, simulator-fault or infrastructure before the gap is read.
  4. **Decision rule:** STRONG GO if the pooled drop is at least 20 points, p < 0.05, and at least half of the extra failures are agent-fault. Anything else is INCONCLUSIVE, never "no gap".
  5. Noise floor: English trial 1 against English trial 2.
- **Why there is no "no gap" verdict:** in a simulation of this design, a true 10-point gap is detected about 20% of the time and a 20-point gap about 50–58%. One conversation moves a pass rate by 2.5 points.
- Expected-action completion was tracked as an exploratory metric and is never used for the decision.

## 7. Results

| Condition | Trial 1 (seed 300) | Trial 2 (seed 301) | Pooled pass | Drop vs English | Tasks worse / better / same | One-sided p | Verdict |
|---|---|---|---|---|---|---|---|
| English | 12/20 | 11/20 | 23/40 (57.5%) | — | — | — | baseline |
| Roman Urdu | 10/20 | 8/20 | 18/40 (45.0%) | 12.5 pt | 7 / 2 / 11 | 0.152 | INCONCLUSIVE |
| Urdu script | 6/20 | 7/20 | 13/40 (32.5%) | 25.0 pt | 9 / 3 / 8 | 0.031 | STRONG GO |

**Noise floor:** English trial 1 vs trial 2 differs by 5.0 points (3 tasks worse, 2 better, 15 same; p = 0.50).

All 120 conversations ended normally; none was lost to an infrastructure error.

## 8. Sensitivity check (18 Nov 2026)

Three service tasks expect only a transfer to a human agent. Removing them leaves 17 tasks and changes neither verdict.

| Condition | Drop, 20 tasks | p, 20 tasks | Drop, 17 tasks | p, 17 tasks |
|---|---|---|---|---|
| Roman Urdu | 12.5 pt | 0.152 | 14.7 pt | 0.155 |
| Urdu script | 25.0 pt | 0.031 | 29.4 pt | 0.032 |

## 9. Failure analysis

**Attribution:** all 66 failures were agent-fault; 0 simulator-fault, 0 infrastructure. Failures per run: English 8 and 9, Roman Urdu 10 and 12, Urdu script 14 and 13. Three agent-fault failures carry a small simulator contribution (one each in English trial 2, Roman Urdu trial 1 and Urdu script trial 1).

**Method:** each failure was labelled from its unmet checks and the last 12 messages before the transfer or the end of the conversation, using `scripts/tarazu_context.py` and `scripts/tarazu_audit.py`. One person labelled; there was no second labeller.

Observations (counts, not findings):

- **Transfer announced in text only:** the agent told the customer it was transferring them to a human but never called the transfer tool, **9 times across the four Urdu runs and 0 times in the two English runs.**
- **Wrong line:** the agent acted on line L1001 instead of L1002 in 4 Urdu conversations (Urdu script trial 2 tasks 1–3; Roman Urdu trial 1 task 2).
- **Missed data refuel:** `refuel_data` is the most-missed expected action in every condition, English included.
- **Not Urdu-specific:** calling customer-side tools and printing raw JSON as a message also occur in English.

## 10. Limitations

The result supports "a gap for one small model in Urdu script". It does not support "AI agents are X% worse in Urdu".

1. **Scope:** one small free model pair, one domain (telecom), 20 tasks × 2 trials. Larger or different models may show a smaller gap or none.
2. **Multiple tests:** two conditions were tested at 0.05. With a Bonferroni correction (0.025), Urdu script (p = 0.031) would not pass. The frozen rule set no correction; both readings are reported.
3. **Close to the bar:** p = 0.031 rests on 9 tasks worse, 3 better and 8 the same.
4. **Simulator quality:** the simulated customer is also a small model writing Urdu. It was checked only by reading failed conversations, not by a judge and not on passing conversations.
5. **Direction:** Urdu script did worse than Roman Urdu here, the opposite of the Script Gap finding for Indian languages. The cause is untested; tokenization and training-data volume are hypotheses only.
6. **Labelling:** one labeller, no inter-annotator agreement check.
7. **Not localized:** the database and tasks are the canonical English ones, so this measures conversation language, not a Pakistan-localized scenario.
8. **Versions:** the pilot ran on `ur` v0 and `ur-Latn` v1; the released packs differ only in English guidance text, with identical scenario digests (§4).

## 11. Reproduction

```sh
# 1. τ²-bench at the release base commit, plus the Tarazu packs and patch
git clone https://github.com/jamal-awan56/tarazu.git
git clone https://github.com/sierra-research/tau2-bench.git
cd tau2-bench
git checkout c06b07d
cp -r ../tarazu/packs/ur ../tarazu/packs/ur-Latn data/tau2/multilingual/
git apply ../tarazu/patches/tau2-bench-c06b07d.patch
uv sync --extra dev

# 2. Offline checks (expected: pass, modes text and telecom:text, 2,285 tasks; ur and ur-Latn listed under telecom_50)
uv run tau2 languages validate ur
uv run tau2 languages validate ur-Latn
uv run tau2 tasks verify

# 3. Pilot runs (needs GEMINI_API_KEY in .env)
cp ../tarazu/protocol/tarazu_kill20.json .
mapfile -t IDS < <(python3 -c "import json; print('\n'.join(json.load(open('tarazu_kill20.json'))))")
uv run tau2 run --language ur --domain telecom --task-ids "${IDS[@]}" \
  --agent-llm gemini/gemini-3.5-flash-lite --user-llm gemini/gemini-3.1-flash-lite \
  --num-trials 1 --max-concurrency 1 --retry-delay 60 --communicate-scorer substring \
  --verbose-logs --auto-resume --save-to tarazu_kill_ur_t1
# Trial 2: same command with --seed 301 --save-to tarazu_kill_ur_t2
# Repeat for English (--language en, --save-to tarazu_kill_en_t1 / _t2)
# and Roman Urdu (--language ur-Latn, --save-to tarazu_kill_urlatn_t1 / _t2).

# 4. Analysis
python3 ../tarazu/scripts/tarazu_compare.py \
  en=tarazu_kill_en_t1,tarazu_kill_en_t2 \
  ur-Latn=tarazu_kill_urlatn_t1,tarazu_kill_urlatn_t2 \
  ur=tarazu_kill_ur_t1,tarazu_kill_ur_t2
```

The pilot itself ran at commit `033bf082` with pack versions `ur` v0 / `ur-Latn` v1. Model outputs are not deterministic, so a rerun will not reproduce the exact pass counts. `results/per_task_rewards.csv` reproduces every pass count, drop and p-value in this report; `results/failure_labels.csv` records the attribution of each of the 66 failures (per-failure notes are not published).

## 12. Next steps

1. **Upstream:** the packs were proposed in sierra-research/tau2-bench#766, and a branch on current `main` is ready to open as a pull request once maintainers say which form they accept (canonical text-only vs localized). Two framework gaps for text-only packs were reported there: `render-prompts` refuses them, and a backchannel test assumed every pack has voice.
2. **Stage B:** a pre-registered rerun with a stronger agent model on the same 20 tasks (English vs Urdu script), with its own validity gate and decision rule written before any data. Free-tier attempts in November 2026 could not complete a single conversation (provider overload and daily request limits), so Stage B is paused. No Stage B results exist.
3. **More coverage:** more domains, a Pakistan-localized scenario, a second labeller and a judge-based check of the simulated customer.

## 13. Acknowledgements

Thanks to Warda Malik and Ibrahim Lodhi, who reviewed both packs as native Urdu speakers, and to Sierra for τ²-bench and its multilingual framework.
