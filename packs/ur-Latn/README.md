# Language: Urdu (Roman script) / `ur-Latn` / Pakistan

A text-only, user-only language pack for Pakistani Urdu written in Latin
letters (Roman Urdu), the way most Pakistanis type Urdu in chat and SMS,
telecom domain. Proposal and pilot discussion: sierra-research/tau2-bench#766.

## Scope

- Submission: **user-only**, text mode only. No judges. The pack has no `voice:`
  sections, so voice runs refuse it by design.
- Pack revision: `tarazu-ur-latn-text-v2`; telecom domain revision
  `tarazu-telecom-canonical-v1`.
- Regional variety, script and declared name order: Pakistani Urdu typed in
  Latin script (Roman Urdu), with informal, non-standard spelling and English
  insertions as in everyday Pakistani texting. Personas are from Lahore and
  Karachi. `name_order: given_first`.
- Supported domains: telecom (text).
- Canonical task subsets and source inventory digests: `canonical_scenario: true`.
  The canonical English telecom database, tasks and policy are used unchanged,
  and task IDs are canonical. `tau2 tasks verify` lists `ur-Latn` under
  `telecom_50` (frame digest
  `1d07ab2f69e830ef731fe8168cc11180ef09e62c6d6f8c31a73bc60db92be7cc`).
  The pack was written by hand, not with `tau2 factory`, so there is no source
  inventory digest. Digests reported by `tau2 languages validate ur-Latn` at
  commit `c06b07d`:

  | Artifact | sha256 |
  | --- | --- |
  | pack (v2, this submission) | `7fd878578814038424133d2cf3b29543e906cc242f45ae659f45a7cc8961fdea` |
  | pack (v1, used in the smoke and pilot) | `2732871efbcf881af170c290eca612b24c9177fb1ee25353a5d996f8e8fe8de4` |
  | tasks | `d944fb0f728448db00b1fd6791ac85c8c6ea90ce4dfb70193e5395416830b2c8` |
  | metadata | `ad7f0bd3c2a4d799f9a8ea24af2c7abcea41b7ac3bde97b980b38f611a110b5e` |
  | scenario (same for v1 and v2) | `7dce27fcdd6e699b23479c9a0e4fbce1f4980c6f3e464f0a86f8724ea87586c1` |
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
    (`ValueError: language ur-Latn publishes no voice sections; it supports text runs only`),
    so no rendered prompt review page was produced (see review below).
  - Roman Urdu has no standard spelling. The personas describe common
    variants; they do not cover every spelling a real customer may use.

Adding a language does not change the official benchmark's frozen language or
task selection.

## Revision history

- **v0 → v1 (6 Nov 2026):** the native reviewers' three shorthand notes (`AoA`,
  `AH`, `G`) were added to the spelling clause of `sana_roman_v1`. Nothing else
  changed.
- **v1 → v2 (19 Nov 2026):** English guidance only, so that text prompts carry no
  phone-call wording (`tests/test_multilingual/test_text_mode_neutral.py`). No
  reviewed Roman Urdu text, task, database entry or persona behavior changed,
  and the scenario digest is identical.

| Where | v1 | v2 |
| --- | --- | --- |
| `sana_roman_v1`, first clause | "especially phone, network and money terms" | "especially mobile, network and money terms" |
| telecom `text_guidelines`, plan entry | "(Pakistanis call a mobile plan a 'package', e.g. 'monthly package')" | "(the everyday Pakistani word for a mobile plan, e.g. 'monthly package')" |
| telecom binding revision | `tarazu-telecom-canonical-v0` | `tarazu-telecom-canonical-v1` |

## User simulator

| Persona | Caller gender | Locale/register | Voice provider/model/ID |
| --- | --- | --- | --- |
| `sana_roman_v1` | female | Lahore, Pakistan; urban Pakistani Urdu in Roman script, roughly 25–30% English insertions, informal spelling and texting shorthand | none (text only) |
| `bilal_roman_v1` | male | Karachi, Pakistan; Roman Urdu with Persian-Arabic vocabulary, 5–10% English, fuller and more consistent spelling | none (text only) |

Localization decisions:

- **Names, addresses, dates, numbers:** the canonical scenario is unchanged. The
  text guidelines ask the simulator to write IDs, phone numbers, email
  addresses and codes exactly as given, in their original characters; numbers
  as digits; one consistent date form; and never to mix Urdu and English words
  inside one number.
- **Script:** Latin letters only; never Urdu (Perso-Arabic) or Devanagari script.
- **Code-switching:** set per persona (Sana uses more English than Bilal). Common
  English telecom terms stay in English where that is everyday Pakistani usage.
- **Spelling:** Sana uses informal variants and texting shorthand (for example
  `nahi`/`nahin`, `plz`, `AoA` for Assalam o Alaikum, `AH` for Allah Hafiz, `G`
  for ji); Bilal spells words in full.
- **Forms of address:** both personas use *aap*; Bilal never uses *tum*.
- **Domain terms:** a glossary of everyday Pakistani telecom terms (for example
  plan → `package`, network signal → `signals`).
- **Language preference:** Sana keeps writing Roman Urdu if the agent writes
  English but does not ask for Urdu; Bilal asks the agent to explain in Urdu.
- **Task identities and lookups:** tasks and database are canonical (the tasks
  file is byte-identical to the `ur` pack's). The language content adds no
  lookup procedures, identity requirements, retry tactics or spelling guidance.

## Content and voice review

- Native-language reviewers: Malik Jamal Mehboob (author; native Urdu speaker,
  Rawalpindi, Pakistan), Warda Malik (native Urdu speaker) and Ibrahim Lodhi
  (native Urdu speaker). They are native speakers, not professional linguists,
  and the author is one of the three.
- Exact content revision reviewed: 44 review items from v0 (agent: 2;
  `sana_roman_v1`: 8; `bilal_roman_v1`: 8; content shared by both personas:
  26), review round 1, 6 Nov 2026. All 44 were accepted; the reviewers' three
  shorthand notes became v1. The v2 changes touch English guidance only and
  were not part of a separate native review.
- Prompt review: the pack strings were reviewed item by item. The full rendered
  agent and user prompts, including tool/no-tool variants, were **not** reviewed
  as a rendered page, because `render-prompts` does not support text-only packs.
- Voice audition: not applicable (text only).
- Issues found: no corrections; three shorthand notes, applied in v1.

## User validation

| Check | Command / input revision | Result | Evidence |
| --- | --- | --- | --- |
| Pack and domain initialization | `uv run tau2 languages validate ur-Latn` at `c06b07d` | pass: modes `text`, `telecom:text`, 2,285 tasks | digests in Scope |
| Frozen task IDs and lookup behavior | `uv run tau2 tasks verify` at `c06b07d` | `ur-Latn` listed under `telecom_50` | frame digest in Scope |
| Voice assets and persona/gender mapping | — | not applicable (text only) | — |
| Live smoke | text runs on v1; audio-native smoke not applicable | 5-task smoke: 5/5 passed; pilot: 40 conversations, all normal stops (details below) | local results, available on request |
| Lint and format | `make check-all` at `c06b07d` | pass ("All checks passed!") | — |
| Tests touching packs | `pytest` on `test_text_mode_neutral.py`, `test_published_packs.py`, `test_pack_runtime_contracts.py`, `test_cli_output.py` | 109 passed, 8 skipped, 3 failed | the 3 failures are `test_help_is_only_help`, which also fail on `c06b07d` without these packs when voice extras are not installed |

Live smoke details: the audio-native smoke in the template does not apply to a
text-only pack. The pack was run in text mode at commit `033bf08` as revision
v1, whose scenario digest is identical to v2's.

- Agent `gemini/gemini-3.5-flash-lite`; user simulator
  `gemini/gemini-3.1-flash-lite`; reasoning setting not set (provider default).
- Smoke, 6 Nov 2026: `--num-tasks 5`, 5 of 5 passed; both sides wrote Roman Urdu.
- Pilot: language `ur-Latn`, domain `telecom`. 20 tasks from `telecom_50`, each
  with three or more injected faults, selected with `random.Random(42)` and
  frozen before any Urdu run. Trial 1: `--seed` default (300), 10 Nov 2026.
  Trial 2: `--seed 301`, 16 Nov 2026.
- All 40 pilot conversations ended normally; 18 of 40 passed. Every failed
  transcript was read by hand: all failures were attributed to the agent, none
  to the user simulator or infrastructure.
- These runs establish execution, not judge accuracy or a benchmark score.

## Agent judges (optional)

No judges included.

## Reproduction

```sh
uv sync --extra dev
uv run tau2 languages validate ur-Latn
uv run tau2 tasks verify

# Smoke (needs GEMINI_API_KEY in .env)
uv run tau2 run --language ur-Latn --domain telecom \
  --agent-llm gemini/gemini-3.5-flash-lite --user-llm gemini/gemini-3.1-flash-lite \
  --num-tasks 5 --num-trials 1 --max-concurrency 1 --retry-delay 60 \
  --communicate-scorer substring --verbose-logs --save-to tarazu_smoke_urlatn_5_lite

# Pilot text runs (needs tarazu_kill20.json, a JSON list of the 20 task IDs,
# available on request)
mapfile -t IDS < <(python3 -c "import json; print('\n'.join(json.load(open('tarazu_kill20.json'))))")
uv run tau2 run --language ur-Latn --domain telecom --task-ids "${IDS[@]}" \
  --agent-llm gemini/gemini-3.5-flash-lite --user-llm gemini/gemini-3.1-flash-lite \
  --num-trials 1 --max-concurrency 1 --retry-delay 60 --communicate-scorer substring \
  --verbose-logs --auto-resume --save-to tarazu_kill_urlatn_t1
# Trial 2: the same command with --seed 301 --save-to tarazu_kill_urlatn_t2
```

## PR checklist

- [x] README and required pack/task files included; staged scratch files excluded.
- [x] User content reviewed (voices not applicable); automated checks and smoke status recorded.
- [x] Domain goals, authentication policy and frozen subsets preserved (canonical scenario).
- [x] Optional judges have explicit individual status and scope (none included).
- [x] Validation claims reproduce against the submitted versions (offline checks on v2; live runs on v1, whose scenario digest is identical).
- [x] User-only or unvalidated submissions do not enable new production diagnostics.
