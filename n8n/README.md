# Recover the three Casting Call workflows

The November 25 Backstage recovery kit preserved the nine-node queue worker. Its n8n inventory also named the Rep and Dote-drafting demos, but those two definitions were missing. On November 26 we read all three saved drafts from the IntoSpatia n8n workspace. Each starts with a manual trigger. All three were inactive and had no published version. The maintenance email identifies the hosted runtime as **n8n 2.49.7**.

| Import file | Input and authority | Result |
| --- | --- | --- |
| [01 · AI Rep from an approved Dote](workflows/01-approved-dote-rep.json) | One fictional approved Dote. The permitted version, private audience and task purpose must match. | A source-linked contribution draft for human review. No external action. |
| [02 · Draft a Dote](workflows/02-unapproved-dote-draft.json) | One fictional conversation and an explicit request to draft. | A preview with Do, Observe, Tell, Explore and Show. Saving, approval and Rep use are false. |
| [03 · Process the Backstage queue](workflows/03-backstage-queue.json) | A manual run reads up to five queued, demo-only conversations from a separately configured database. | Attempts to write an unapproved draft and candidate notes, then set the conversation to `review_needed`. Database integration is pending. |

## How the workflows fit together

01 and 02 are independent exercises built around fictional inputs. No workflow calls another. In particular, 02 has no path into the Rep. Approving a draft, granting permission for a specific use and delivering that approved source to a Rep would require a separate participant-controlled handoff.

```mermaid
flowchart TD
  R["01 · Approved fictional Dote and private task"] --> A{"Version, audience and purpose match?"}
  A -->|No| X["Stop before inference"]
  A -->|Yes| Q1["Qwen writes a contribution draft"]
  Q1 --> O1["Return text with source ID and version"]
  D["02 · Fictional conversation"] --> B{"Synthetic and drafting requested?"}
  B -->|No| X
  B -->|Yes| Q2["Qwen proposes five Dote fields"]
  Q2 --> C{"Five nonempty text fields?"}
  C -->|Yes| O2["Preview only · no saving or Rep use"]
  C -->|No| Y["Stop without a draft"]
```

The live voice conversation runs in ElevenLabs. The recorded post-call integration sends a signed event directly to a Supabase Edge Function. The function applies its signature, event and opt-in checks before queuing eligible material. The manual queue worker starts separately. A signed HTTP 200 was observed historically, and the documented 15-turn fictional import was a separate, explicitly authorized manual operation. [Post-call handoff](../docs/postcall-handoff.md)

```mermaid
flowchart TD
  E["ElevenLabs post-call event"] --> G{"Edge Function accepts signed, opted-in demo?"}
  G -->|No| N["Reject or ignore"]
  G -->|Yes| S["Backstage · transcript and queued conversation"]
  M["03 · Operator starts manual worker"] --> R["Read up to five queued demo rows"]
  S --> R
  R --> P["Prepare indexed transcript and call Qwen"]
  P --> V{"Extraction parses and candidate notes survive?"}
  V -->|No| F["Stop before writes for this validation step"]
  V -->|Yes| D["Insert version 1 unapproved draft"]
  D --> T["Expand and insert candidate notes"]
  T --> U["Update queued conversation to review_needed"]
```

## Restore from an empty workspace

1. Check out the [public Gameshow Lab repository](https://github.com/intospatia/gameshow-lab). For a hosted restore, create an empty n8n project where you can create workflows and credentials. For the closest version match, use the pinned self-hosted drill below. Record the version actually used if Cloud offers a newer one.
2. Open a **new blank workflow** for each row of the inventory. In the workflow menu choose **Import from File**, select that row's JSON, save, and leave it unpublished. Use only the three files in [workflows/](workflows/). The older [03 snapshot](casting-call-03-backstage-queue-draft.json) is a historical copy with a Pod-specific URL. The dated Backstage ZIP predates this addendum.
3. Count **5, 5 and 9 nodes**, respectively. Each graph has two named canvas groups, one manual trigger and one HTTP Request node. Workflow 03 also has four Supabase nodes. There are no schedules, inbound webhooks, sub-workflow references, community nodes, data tables or n8n Agent assets required by these graphs. Each graph calls Qwen through an ordinary HTTP Request node.
4. For a source-only restore, stop here and leave provider bindings empty. For a functional test, configure the private bindings below, use fictional inputs and run one workflow at a time. Publishing is unnecessary.

### Two checks from a checkout

```sh
node n8n/verify.mjs
sh n8n/check-clean-import.sh
```

The first command uses Node.js 18+ and no services. It checks the graph and executes the saved Code-node JavaScript with synthetic items and fixed model responses. It exercises the permission failures, the five-field preview, and queue filtering and extraction. It does not run the n8n engine, call a model or write a database.

The second command requires Docker and the official `n8nio/n8n:2.49.7` image (Docker pulls it on first use). It starts a fresh instance database in a disposable container, imports all three workflows with the real n8n CLI, exports them again and compares nodes, parameters, wiring, groups, settings and inactive status. The container has no network, host credentials or database volume. It exits after validation. The last line on success is `PASS: clean n8n import and re-export preserved all three inactive definitions`.

### Verified November 26, 2026

A fresh GitHub-hosted runner imported three workflows into an empty n8n 2.49.7 database and exported three. The comparison passed for all 19 nodes, 16 connections and six groups. All definitions stayed unpublished. The separate n8n node-configuration validator accepted all 19 nodes. The synthetic checks above also passed. The full provider rehearsal below is still pending. [Clean import and re-export log](https://github.com/intospatia/gameshow-lab/actions/runs/45882282429/job/140124277061)

You can repeat the container test from the repository's **Actions → Check n8n cold import → Run workflow**. The job needs read access to this repo; it uses the official container image and no n8n, Runpod or Supabase account. The test script pins the image digest observed in the first successful run.

## Reconnect the providers for a functional rehearsal

| Private dependency | Where the operator supplies it | Check before running |
| --- | --- | --- |
| Runpod Qwen gateway | In **each** workflow, replace `https://gateway.invalid/v1/chat/completions` with the current private gateway's HTTPS origin plus `/v1/chat/completions`. On its HTTP Request node, select Generic Credential Type → Simplified Custom Auth (`httpTemplatedCustomAuth`). Use a credential for that host. | Set a masked, required `token` field and auth template `{"headers":{"Authorization":"Bearer {{token}}"}}`. The value must match the gateway's `CASTING_CALL_API_TOKEN`. Check the gateway's authenticated `/healthz` and model `qwen3.5:9b`. The previous deployment recorded a token mismatch. A new Pod also changes the hostname. [Runpod recovery](../runpod/templates/v1/README.md) |
| Backstage database for 03 | Use a disposable Supabase project with its Data API enabled. Apply the [Backstage migration](../supabase/migrations/20261116191302_create_backstage_v01.sql) once to the empty schema. In n8n create one Supabase Secret Key credential using that project's base URL and server secret. Select it on **Get queued demo conversations**, **Save unapproved draft**, **Save candidate notes** and **Mark conversation ready for review**. | All four nodes lacked a credential binding in the source workspace. Confirm they point to the same disposable project. Its protected tables deny ordinary client access. [Backstage rebuild](../recovery/README.md) |
| Credential custody | A designated operator needs access to the n8n project and the providers' private credential manager, or authority to issue replacement keys. Store secret values there. | Record the owner and retrieval or reissue procedure in the team's private operations records. n8n's downloadable Cloud workflow backup excludes credentials. |

### What counts as a successful run

| Workflow | Positive check | Refusal or boundary check |
| --- | --- | --- |
| 01 | With the supplied fixture, expect `draft_for_review`, source `fictional-dote-001`, version `v1` and `externalActionTaken: false`. Inspect the text for accurate credit to Ana and Luis and an unresolved waiting problem. | Temporarily change the permitted version to `v0` in a disposable copy. Execution must stop at the authorization node before HTTP. |
| 02 | Expect `unapproved_draft`, five populated fields, and `approved`, `saveAllowed`, and `representativeUseAllowed` all false. | Set `draftRequested` to false in a disposable copy. The model node must receive no item. |
| 03 | In the empty rehearsal database insert **one** queued fictional row (below). Run once. Inspect the draft, candidate notes and final status for that same ID. | A second manual run after success must pick up zero rows in this database. Check that row counts stay the same. If the first run fails midway, inspect the existing draft and notes before any retry. |

Seed one row using the SQL editor in the disposable project. The example models the worker's actual input, an indexed array of provider turns with `role` and `message`. The separate [normalized fixture](../fixtures/synthetic-game-conversation.json) uses different field names.

```sql
insert into public.backstage_conversations
  (provider, provider_conversation_id, demo_only, consent_context, processing_status, original_transcript)
values
  ('synthetic', 'n8n-cold-restart-03', true, 'fictional recovery rehearsal', 'queued',
   '[{"role":"agent","message":"What did you make?"},{"role":"user","message":"I drew a game board. I have no photo."}]'::jsonb);
```

```sql
select c.id, c.processing_status, d.version, d.status, d.fields,
       d.open_questions, d.proposed_additions
from public.backstage_conversations c
left join public.backstage_dote_drafts d on d.conversation_id = c.id
where c.provider_conversation_id = 'n8n-cold-restart-03';

select n.review_status, n.kind, n.body, n.source_turn_indices
from public.backstage_notes n
join public.backstage_conversations c on c.id = n.conversation_id
where c.provider_conversation_id = 'n8n-cold-restart-03';
```

Pass only with exactly one version-1 unapproved draft, `review_needed` on the conversation, and at least one candidate note. Check that fields are a JSON object, the two optional collections are arrays, and every note has a nonempty set of indices drawn from 0 and 1 that actually support its text. The current validator accepts empty or out-of-range citations in some model outputs. The Supabase nodes stringify JSON and integer-array values; inspect how the destination stores them. Draft, notes and final status are separate writes. A partial run can strand a queued row with a version-1 draft, and rerunning can hit the unique key. Reconcile partial rows in the disposable database. Keep this worker manual until retry and concurrency behavior have been tested.

## Source record and future updates

All three source drafts were last saved on November 16 and inspected on November 26, 2026. These fingerprints identify the exact portable definitions used in the drill.

| Portable file | SHA-256 of the recovery JSON |
| --- | --- |
| 01-approved-dote-rep.json | `caba018be4acb5e1009f0e9f1d49495745850d6810bd5a30f111e0cf44f4f100` |
| 02-unapproved-dote-draft.json | `ec454398c2c47a01e1361641b01ac61329eaf6910213cac25ff6c2e0a803e7dd` |
| 03-backstage-queue.json | `9bfbad5a062859b617f1ea7b3792ad38cb6fc10386b79fd58826da4f10ef21cb` |

The portable files preserve the source node versions, IDs, layout, parameters, prompts, Code-node logic, synthetic fixtures and connections. Canvas group membership is expressed using node IDs for n8n's import format. Each import gets a new workflow identity, an unbound credential slot, an inert gateway hostname and remote workflow access (`availableInMCP`) set to false. The source had remote access enabled. Restore that setting separately if the operator needs it. The historical 03 snapshot has the same nine node operations and wiring as the November 26 source.

After editing a workflow or receiving a Cloud upgrade notice, compare each saved draft and any separately published version with the recorded behavior and portable files. If they differ, capture each required revision separately. Export changed graphs, check for inline authentication headers, credential bindings, pinned or execution data and obsolete hosts, and update the portable files, source table and diagrams together. Run the two checks above against the chosen version and record the date, commit, runtime and results. Rehearse provider access separately with the fictional inputs. A runtime update alone does not establish that a workflow was edited or exercised.

[Workflow import and export](https://docs.n8n.io/workflows/export-import/) · [Cloud workflow backups](https://docs.n8n.io/manage-cloud/download-workflows/) · [HTTP credential setup](https://docs.n8n.io/integrations/builtin/credentials/httprequest/) · [Supabase credentials](https://docs.n8n.io/integrations/builtin/credentials/supabase/) · [n8n 2.49.7 release](https://github.com/n8n-io/n8n/releases/tag/n8n%402.49.7)
