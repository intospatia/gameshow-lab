# Gameshow Lab

**Working experiments toward the AI that represents you.**

What should an AI Representative (AI Rep) do when someone changes their mind about a story it can use? Gameshow Lab is a public record of experiments with that question. It includes the Casting Call voice prompts, the Backstage data model, three saved n8n workflows, and 63 fictional Dotes. A Dote is a structured account of an experience. Each fictional record carries separate settings for who may see it and whether a Rep may use it.

[Visit Gameshow Lab](https://gameshow.app/lab/) for the story behind the work, or [try the permission experiment](https://gameshow.app/lab/edition/index.html) to see what changes when someone withdraws a Dote from their Rep.

## From Red Carpet to Gameshow

In November 2024, Michael Robbins and the W3C Human-Centric AI Community Group discussed RADIAL ecosystems and the idea of an “Everyone App” that a community could own. Robbins’s November 7 presentation drew on his work with the Brightwood AI Club in Washington, D.C. He called the proposed app **Red Carpet**. A person would build a Rep from stories about their life and get to judge how well it represented them. [Read the illustrated presentation](https://github.com/intospatia/RADIAL/blob/main/presentation.md) · [Read the group's November meeting recap](https://lists.w3.org/Archives/Public/public-humancentricai/2024Nov/0001.html)

Red Carpet became **Gameshow**. Slides 14–18 show what carried forward. **Casting Call** was the interview where people shaped their stories into Dotes. **Backstage** was where they reviewed the details and filled gaps. In **Game Show**, they challenged their Rep to get their story right. Gameshow kept the first two names and developed that challenge into the design for **the Arena**. This repository documents the later experiments with voice interviews, story permissions, and fictional Reps. [Explore the Lab’s community history](https://gameshow.app/lab/#community) · [See the archive’s provenance record](https://github.com/intospatia/RADIAL/blob/main/PROVENANCE.md)

## Start here

With Git and Python 3.8 or later, you can reproduce the first result on your own computer. After downloading the repository, the check runs offline and needs no provider accounts.

```sh
git clone https://github.com/intospatia/gameshow-lab.git
cd gameshow-lab
python3 recovery/scripts/validate.py
```

The check compares all 63 fictional Dotes to their sources. It finds 14 stories Jessi’s Rep can use in public and 20 for Cyrus. Melu’s Rep can use six in a private group. [Read the test that prompted these checks](demos/ai-reps/permissions.md) or [inspect the three workflows](n8n/README.md).

## Reconstructing Backstage

The November 25, 2026 recovery kit can reconstruct the fictional Backstage development baseline while the Supabase project is paused. Start with the [executive note](recovery/EXECUTION-NOTE.md) for people, tools and acceptance criteria. The dated kit preserves the instructions from when the Lab was private. The repository now publishes the full fictional kit so others can reproduce its tests. The [recovery guide](recovery/README.md) covers both a source rebuild and restoration from a separately obtained, authorized database backup.

[Download the self-contained recovery kit](recovery-archives/2026-11-25/Backstage_Recovery_Kit.zip) · [ZIP SHA-256](recovery-archives/2026-11-25/SHA256SUMS) · [component manifest](recovery/RECOVERY-MANIFEST.md)

To repeat the offline check from a repository checkout, run `python3 recovery/scripts/validate.py`. Packaging checks verified all 63 fictional Dotes and the exact permission-filtered positions for Melu (6 private-group), Jessi (14 public) and Cyrus (20 public). A [subsequent PostgreSQL rehearsal](https://github.com/intospatia/gameshow-lab/actions/runs/45885083180) rebuilt the fictional database and restored a dump of that database. Restoration from a historical participant or provider backup has yet to be verified. Recovery of the original 15-turn conversation requires an authorized original or backup. The [AI Rep portability addendum](recovery/AI_Rep_Portability.md) describes future community custody and handoff tests.

### Reconstructing n8n

The [n8n cold-restart guide and workflow diagrams](n8n/README.md) accompany the dated Backstage ZIP. The November 26 addendum includes all three manual Casting Call workflows, with their prompts, code and connections. It also lists the private bindings an operator needs, provides a clean-import drill for n8n 2.49.7 and defines a fictional acceptance test for each workflow.

## Current demonstrations

### Casting Call: conversational authorship

- **Working:** ElevenLabs voice conversations, with custom Qwen3.5-9B inference on on-demand Runpod GPUs and a hosted ElevenLabs model as fallback.
- **Verified 17 November:** A private Runpod template starts the cached Ollama runtime, warms Qwen3.5-9B, and launches the authenticated gateway on a fresh Pod. All 13 synthetic gateway checks passed. Attaching the existing volume, supplying the gateway credential, and reconnecting client URLs remain explicit deployment steps. See [Runpod operations](runpod/README.md) and the [tested template source and results](runpod/templates/v1/README.md).
- **Working:** A signed ElevenLabs post-call webhook reaches the Supabase Edge Function and passes signature verification.
- **Working in development:** One explicitly authorized fictional conversation was manually imported into Backstage with all 15 original turns verified. A successfully delivered webhook alone does **not** authorize persistence.
- **Research-informed:** The live Casting Call prompt now supports open check-ins, practical help, optional reflective conversation, and unapproved spoken five-part Dote drafts. It does not force every encounter into a lesson or a record.
- **Not yet built:** End-to-end automatic pre-consented Dote capture, review, approval, and participant-controlled persistence.

See [conversation-first agent instructions](agents/casting-call-conversation-first-v2-2026-11-16.md), [post-call handoff](docs/postcall-handoff.md), and the [previous prompt baseline](agents/casting-call-pre-conversational-design-baseline-2026-11-16.md).

### Backstage: sources, permissions, and review

- **Working:** Private Supabase development tables for original conversations, individual turns, source-linked notes, and incomplete, **unapproved** Dote drafts.
- **Working:** Separate private fictional persona tables hold **63 complete Dotes** across Melu (7), Jessi (21), and Cyrus (35). All five elements, canonical provenance, visibility, and Rep-use permissions are preserved and source-verified.
- **Not yet built:** A participant-facing approval UI, real participant identity and deletion controls, or automatic permission-aware retrieval and memory governance.

See [Backstage handoff](docs/postcall-handoff.md), [Melu demo schema](supabase/schema/demo_persona_dotes_v01.sql), and the relevant files under `supabase/`.

### Fictional AI Representatives: Melu, Jessi, Cyrus

Three separate, **authenticated and private** ElevenLabs voice Reps demonstrate how structured Dotes can support natural, source-grounded storytelling across different Life Acts. Each uses hosted GPT-5.4-mini and a STATIC, permission-filtered snapshot from Supabase.

| Persona | Dotes in Supabase | Dotes loaded into voice Rep | Access scope |
| --- | ---: | ---: | --- |
| Melu, First Act | 7 | 6 | Group-only / private test; not for public outputs |
| Jessi, Second Act | 21 | 14 | Public + Rep-use Yes only |
| Cyrus, Third Act | 35 | 20 | Public + Rep-use Yes only |

**Why Jessi and Cyrus are Public-only:** Early automated tests passed while Jessi's Rep still paraphrased a `My group` Dote in response to a request for public use. We corrected the *data supplied to the model*, not just its instructions: only Public/Rep-Yes records are now loaded. Targeted tests passed afterward, and their responses were inspected. The other fictional records are excluded from those two voice Reps’ snapshots. All 63 source records are available here for reproducing the tests.

- [Start with the AI Rep demos and test guide](demos/ai-reps/README.md)
- [Permission boundaries and the leakage finding](demos/ai-reps/permissions.md)
- [Melu's original test record](docs/melu-ai-rep-demo.md)

**Not built:** Live audience-specific retrieval, automatic cache invalidation, participant review/approval, or a deployed lasting personal AI Rep. A passing simulation is not a complete privacy or safety test.

### Arena

The game-based challenge environment is part of the Gameshow product vision. It is **not yet implemented** in this laboratory.

## Architecture at a glance

```text
Casting Call voice
    ElevenLabs ASR/TTS + conversation orchestration
        |-- Custom open-weight Qwen3.5-9B on rented Runpod GPU (when running)
        \-- ElevenLabs-hosted backup LLM

After-call transport (working)
    ElevenLabs signed webhook
        -> Supabase Edge Function (HMAC verification + consent gate)
        -> Backstage, only when explicitly authorized

Backstage (development)
    Original transcript + turns -> unapproved notes and draft Dotes
    Separate fictional completed-Dote collection + per-Dote permissions

Fictional Rep demonstrations (separate authenticated ElevenLabs agents)
    Melu: 6 group-only, Rep Yes Dotes -> static private voice snapshot
    Jessi: 14 Public + Rep Yes Dotes -> static voice snapshot
    Cyrus: 20 Public + Rep Yes Dotes -> static voice snapshot

The public fixtures include all 63 samples. The voice Reps use fixed subsets.

Planned, not connected end-to-end
    Authorized automatic ingest -> participant review / approval
        -> purpose-scoped live retrieval -> AI Rep -> correction / withdrawal
```

The three saved n8n workflows are **manual and inactive**. Two demonstrate Dote drafting and a bounded Rep task using synthetic input. The third is the Backstage queue worker and still needs a database integration test. The live voice loop runs independently. [Workflow diagrams, imports and restore checks](n8n/README.md)

## Repository guide

- [`demos/`](demos/README.md) — AI Rep index, fictional persona demo playbooks and explicit permission rules
- `agents/` — versioned live prompts, conversational design, and rollback baselines
- `docs/` — integration notes, test findings, architectural decisions, and research links
- `supabase/` — database and privacy boundaries for Backstage and fictional demos
- `prompts/` and `schemas/` — five-part Dote extraction specifications and structured outputs
- `fixtures/` — synthetic examples and test material
- `n8n/` and `runpod/` — orchestration and replaceable GPU operations, without credentials

See [ADR 0002: replaceable on-demand GPU compute](docs/decisions/0002-replaceable-on-demand-gpu-compute.md), [Runpod operations](runpod/README.md), and [Changelog](CHANGELOG.md).

## Boundaries

The source and fictional fixtures are public. The hosted voice Reps and service accounts still require authorization. Audience labels such as `My group` are inputs to the tests and apply whenever a demo Rep uses a record. Use fictional data for public demonstrations. Keep credentials, participant transcripts, and operational backups out of the repository.

A conversation is **not** an approved Dote. An unapproved draft is **not** permission for an AI Rep to use it. A Dote's visibility setting and its Rep-use permission are **separate**. A knowledge snapshot is not live or automatically revocable. Do not claim controls have been implemented until they have been verified.

## Licensing

The Lab has no repository-wide license. The fictional Dotes corpus is by Michael Robbins, published by Into Spatia under [CC BY 4.0](recovery/source/dotes/LICENSE). The [Dotes project](https://github.com/intospatia/dotes) documents its own licensing and attribution.

