# Language: Urdu (Urdu script) / `ur` / Pakistan

A text-only, user-only language pack for Pakistani Urdu written in Urdu
(Perso-Arabic, Nastaliq) script, telecom domain. Proposal and pilot discussion:
sierra-research/tau2-bench#766.

## Scope

- Submission: **user-only**, text mode only. No judges. The pack has no `voice:`
  sections, so voice runs refuse it by design.
- Pack revision: `tarazu-ur-arab-text-v1`; telecom domain revision
  `tarazu-telecom-canonical-v1`.
- Regional variety, script and declared name order: Pakistani Urdu as typed on
  mobile keyboards in Urdu (Perso-Arabic, Nastaliq) script, with English
  loanwords also written in Urdu script. Personas are from Lahore and Karachi.
  `name_order: given_first`.
- Supported domains: telecom (text).
- Canonical task subsets and source inventory digests: `canonical_scenario: true`.
  The canonical English telecom database, tasks and policy are used unchanged,
  and task IDs are canonical. `tau2 tasks verify` lists `ur` under `telecom_50`
  (frame digest `1d07ab2f69e830ef731fe8168cc11180ef09e62c6d6f8c31a73bc60db92be7cc`).
  The pack was written by hand, not with `tau2 factory`, so there is no source
  inventory digest. Digests reported by `tau2 languages validate ur` at commit
  `c06b07d`:

  | Artifact | sha256 |
  | --- | --- |
  | pack (v1, this submission) | `7cac51e079382a3c62fa822f8f2ea61d78afe3dfc5b9ec2db7112f57e532e63f` |
  | pack (v0, used in the pilot) | `14302f4f232e6383889ca150b6b449b9948aac423bab0f5cc58d65c7ee327906` |
  | tasks | `d944fb0f728448db00b1fd6791ac85c8c6ea90ce4dfb70193e5395416830b2c8` |
  | metadata | `ad7f0bd3c2a4d799f9a8ea24af2c7abcea41b7ac3bde97b980b38f611a110b5e` |
  | scenario (same for v0 and v1) | `7dce27fcdd6e699b23479c9a0e4fbce1f4980c6f3e464f0a86f8724ea87586c1` |
  | runtime rules (`regional-tools-v1`) | `8e9241f06cfa67d779fb34c8ce0dd8474af2c39c120891b9fab8e44ba6a8b5b9` |

- Known limitations:
  - Text only; no voice section, voices or auditions.
  - Not regionally localized. Names, addresses, currency and dates in the
    database and tasks are the canonical English ones; only the conversation
    language changes.
  - Telecom only.
  - Hand-written, so there is no factory draft digest or content approval
    artifact.
  - `tau2 languages render-prompts` refuses text-only packs
    (`ValueError: language ur publishes no voice sections; it supports text runs only`),
    so no rendered prompt review page was produced (see review below).

Adding a language does not change the official benchmark's frozen language or
task selection.

## Changes from v0 to v1

v1 changes English guidance only, so that text prompts carry no phone-call
wording (`tests/test_multilingual/test_text_mode_neutral.py`). No reviewed Urdu
text, task, database entry or persona behavior changed, and the scenario digest
is identical.

| Where | v0 | v1 |
| --- | --- | --- |
| `agent_language_clause` | "the way Pakistanis type on phone keyboards" | "the way Pakistanis type on mobile keyboards" |
| `sana_nastaliq_v1`, first clause | "as Pakistanis type on a phone keyboard" | "as Pakistanis type on a mobile keyboard" |
| telecom `text_guidelines`, plan entry | "(Pakistanis call a mobile plan a package)" | "(the everyday Pakistani word for a mobile plan)" |
| telecom binding revision | `tarazu-telecom-canonical-v0` | `tarazu-telecom-canonical-v1` |

## User simulator

| Persona | Caller gender | Locale/register | Voice provider/model/ID |
| --- | --- | --- | --- |
| `sana_nastaliq_v1` | female | Lahore, Pakistan; urban Pakistani Urdu in Urdu script, roughly 25–30% English loanwords written in Urdu script | none (text only) |
| `bilal_nastaliq_v1` | male | Karachi, Pakistan; Urdu script with Persian-Arabic vocabulary, 5–10% English loanwords | none (text only) |

Localization decisions:

- **Names, addresses, dates, numbers:** the canonical scenario is unchanged. The
  text guidelines ask the simulator to write IDs, phone numbers, email
  addresses and codes exactly as given, in their original characters; numbers
  as digits; one consistent date form; and never to mix Urdu and English words
  inside one number.
- **Script:** Urdu script only, including English loanwords; never Roman Urdu or
  Devanagari.
- **Code-switching:** set per persona (Sana uses more English loanwords than
  Bilal).
- **Forms of address:** both personas use آپ; Bilal never uses تم.
- **Domain terms:** a glossary of everyday Pakistani telecom terms in Urdu script
  (for example plan → پیکج, network signal → سگنلز).
- **Language preference:** Sana keeps writing Urdu if the agent writes English but
  does not ask for Urdu; Bilal asks the agent to explain in Urdu.
- **Task identities and lookups:** tasks and database are canonical (the tasks
  file is byte-identical to the `ur-Latn` pack's). The language content adds no
  lookup procedures, identity requirements, retry tactics or spelling guidance.

## Content and voice review

- Native-language reviewers: Malik Jamal Mehboob (author; native Urdu speaker,
  Rawalpindi, Pakistan), Warda Malik (native Urdu speaker) and Ibrahim Lodhi
  (native Urdu speaker). They are native speakers, not professional linguists,
  and the author is one of the three.
- Exact content revision reviewed: 42 review items from v0 (agent: 2;
  `sana_nastaliq_v1`: 7; `bilal_nastaliq_v1`: 7; content shared by both
  personas: 26), review round 1, 6 Nov 2026. All 42 were accepted without
  correction. The v1 changes listed above touch English guidance only and were
  not part of a separate native review.
- Prompt review: the pack strings were reviewed item by item. The full rendered
  agent and user prompts, including tool/no-tool variants, were **not** reviewed
  as a rendered page, because `render-prompts` does not support text-only packs.
- Voice audition: not applicable (text only).
- Issues found: none in round 1.

## User validation

| Check | Command / input revision | Result | Evidence |
| --- | --- | --- | --- |
| Pack and domain initialization | `uv run tau2 languages validate ur` at `c06b07d` | pass: modes `text`, `telecom:text`, 2,285 tasks | digests in Scope |
| Frozen task IDs and lookup behavior | `uv run tau2 tasks verify` at `c06b07d` | `ur` listed under `telecom_50` | frame digest in Scope |
| Voice assets and persona/gender mapping | — | not applicable (text only) | — |
| Live smoke | text runs on v0; audio-native smoke not applicable | 40 conversations, all normal stops (details below) | local results, available on request |
| Lint and format | `make check-all` at `c06b07d` | pass ("All checks passed!") | — |
| Tests touching packs | `pytest` on `test_text_mode_neutral.py`, `test_published_packs.py`, `test_pack_runtime_contracts.py`, `test_cli_output.py` | 109 passed, 8 skipped, 3 failed | the 3 failures are `test_help_is_only_help`, which also fail on `c06b07d` without these packs when voice extras are not installed |

Live smoke details: the audio-native smoke in the template does not apply to a
text-only pack. The pack was run in text mode at commit `033bf08` as revision
v0, whose scenario digest is identical to v1's.

- Agent `gemini/gemini-3.5-flash-lite`; user simulator
  `gemini/gemini-3.1-flash-lite`; reasoning setting not set (provider default).
- Language `ur`, domain `telecom`. 20 tasks from `telecom_50`, each with three or
  more injected faults, selected with `random.Random(42)` and frozen before any
  Urdu run.
- Trial 1: `--seed` default (300), 11 Nov 2026; interrupted after 6 tasks and
  completed with `--auto-resume`. Trial 2: `--seed 301`, 15 Nov 2026.
- All 40 conversations ended normally; 13 of 40 passed. Every failed transcript
  was read by hand: all failures were attributed to the agent, none to the user
  simulator or infrastructure.
- These runs establish execution, not judge accuracy or a benchmark score.

## Agent judges (optional)

No judges included.

## Reproduction

```sh
uv sync --extra dev
uv run tau2 languages validate ur
uv run tau2 tasks verify

# Pilot text runs (needs GEMINI_API_KEY in .env and tarazu_kill20.json,
# a JSON list of the 20 task IDs, available on request)
mapfile -t IDS < <(python3 -c "import json; print('\n'.join(json.load(open('tarazu_kill20.json'))))")
uv run tau2 run --language ur --domain telecom --task-ids "${IDS[@]}" \
  --agent-llm gemini/gemini-3.5-flash-lite --user-llm gemini/gemini-3.1-flash-lite \
  --num-trials 1 --max-concurrency 1 --retry-delay 60 --communicate-scorer substring \
  --verbose-logs --auto-resume --save-to tarazu_kill_ur_t1
# Trial 2: the same command with --seed 301 --save-to tarazu_kill_ur_t2
```

## PR checklist

- [x] README and required pack/task files included; staged scratch files excluded.
- [x] User content reviewed (voices not applicable); automated checks and smoke status recorded.
- [x] Domain goals, authentication policy and frozen subsets preserved (canonical scenario).
- [x] Optional judges have explicit individual status and scope (none included).
- [x] Validation claims reproduce against the submitted versions (offline checks on v1; live runs on v0, whose scenario digest is identical).
- [x] User-only or unvalidated submissions do not enable new production diagnostics.
