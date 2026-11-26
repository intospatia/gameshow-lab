# Casting Call -> Backstage post-call handoff

**Status: ElevenLabs post-call webhook verified and authenticated; one explicitly authorized fictional completed conversation was manually imported into Backstage (November 16, 2026).** Automatic capture remains deliberately opt-in, and the GPU is stopped between tests.

## Deployed components

- Supabase project: `gameshow-backstage-dev` (`fpmpjammhmlpqfnkcfwp`)
- HTTPS receiver: `https://fpmpjammhmlpqfnkcfwp.supabase.co/functions/v1/casting-call-postcall-intake`
- Receiver source: `supabase/functions/casting-call-postcall-intake/index.ts` (deployed version 3)
- n8n worker: [Casting Call 03 | Backstage queue (manual)](https://intospatia.app.n8n.cloud/workflow/recrmygWREhw6hPT), inactive
- n8n worker snapshot: `n8n/casting-call-03-backstage-queue-draft.json` (nine nodes, including status transition)
- Existing Supabase migration: `20261116191302_create_backstage_v01.sql`

## 1. Register the ElevenLabs post-call webhook (administrator step)

In the ElevenLabs workspace developer / Agents webhook settings, create an **HMAC-authenticated** webhook pointing to the HTTPS receiver above. Enable **transcript** events only; disable audio payloads. The signing secret is shown when created and cannot be retrieved later. Copy it directly into **Supabase Dashboard > Edge Functions > Secrets** as `ELEVENLABS_WEBHOOK_SECRET`.

**Never paste this secret into ChatGPT or commit it to GitHub.**

ElevenLabs webhook **Gameshow Backstage - Post Call** is registered, enabled and assigned to post-call transcript events with HMAC authentication and retries; no audio webhooks. The first completed conversation was delivered but rejected with HTTP 401. After the user corrected `ELEVENLABS_WEBHOOK_SECRET` in Supabase, a second completed conversation was delivered and accepted with HTTP 200. Do not recreate the working webhook unnecessarily, as its signing secret would change.

## 2. Enable the demo intake deliberately

The receiver rejects POST requests when `ELEVENLABS_WEBHOOK_SECRET` is absent. With a valid signature, it filters to the one known agent ID, completed calls, and an explicit demo opt-in. It saves the complete original provider transcript and turn records before any extraction.

Supabase Edge Function environment variables:

- `ELEVENLABS_WEBHOOK_SECRET`: private HMAC signing secret from webhook creation.
- `BACKSTAGE_DEMO_INGEST_ENABLED`: set to `true` **only during tests**.
- Opt-in: supply signed conversation-initiation `dynamic_variables.backstage_demo = "true"` from a controlled demo client, **or** an exact comma-separated `BACKSTAGE_DEMO_CONVERSATION_IDS` allowlist in Edge Function secrets.
- Supabase-managed `SUPABASE_URL` plus `SUPABASE_SECRET_KEYS` or `SUPABASE_SERVICE_ROLE_KEY` provide server-side DB access; do not send these to n8n clients or browsers.

A known, signed callback without the opt-in returns `ignored_not_opted_in` and does not save data. A missing or invalid signature is rejected. Duplicate callback IDs are skipped.

## 3. Configure the n8n worker

In n8n Cloud, create a **Supabase credential** for the project server-side, naming it `Casting Call Backstage Supabase`. Use a project secret/server key within the n8n credential vault, not a workflow parameter. Attach it to the four Supabase nodes in workflow 03. The existing Runpod HTTP credential is already referenced in its Qwen HTTP node; verify that credential connection in n8n.

Do not activate workflow 03 yet. It is manual-only, and the Runpod GPU must be running and warmed before testing. Qwen responses still need an integration test against the real node outputs and database JSON columns. If the GPU is stopped, queued transcripts stay in Supabase.

After validating with fictional test data, connect a bounded schedule or a trusted internal trigger to process queued jobs, with idempotency and failure/retry protection. Do not schedule the current v0.1 workflow without those measures: it now attempts a queued-to-review status transition after saving notes, but has not yet been tested end-to-end; re-execution and partial-failure handling still need review.

## 4. Known limitations and safety requirements

- No approval UI, automatic Dote approval, AI Rep memory, youth access, or email delivery.
- Current Postgres schema has no automatic transcript deletion; configure deletion and backup retention before handling actual participant data.
- The receiver stores only explicitly opt-in demos; consent cannot be inferred from the fact that someone spoke.
- The current n8n worker is a development draft and has not completed a production-path test. Review and adjust JSONB/array mappings before activation.
- Raw transcript source is separate from generated notes. Unknown Do/Observe/Tell/Explore/Show values remain `null`.
- Supabase Edge Function `verify_jwt=false` is intentional for third-party signed webhooks; HMAC verification and demo gate are required instead.

## Verification log

- Supabase Edge Function deployed successfully, version 3; source committed to GitHub.
- n8n worker has nine nodes; saved and **inactive**. All three inactive Runpod HTTP URLs are pointed to replacement Pod `7u2zt8q4tsuge9`, but their shared n8n bearer credential still requires updating.
- Supabase query: only one synthetic test conversation, status `review_needed`; no ElevenLabs conversation has been ingested.
- ElevenLabs HMAC webhook is active and configured for transcript events, retries enabled.
- **Real call test, November 16, 2026:** conversation `conv_7001m7k4nha2fxx96jaf8jqhf976`, `done`, 72 seconds, 7 messages and successful custom-LLM interaction. Supabase `function_edge_logs` contains `POST | 401` to `casting-call-postcall-intake` at `2026-11-16T21:38:18.803Z`. The receiver rejected the request before it could check demo opt-in or store data. Backstage contains only one synthetic record; no real conversation imported.
- The original 401 was resolved after the signing secret was repasted in Supabase. **Second test:** conversation `conv_2101m7k5c0a4fxnt6698ssfkmt1y` completed normally (22 seconds, 3 turns, agent model configured with custom Qwen primary and `gpt-5.4-mini` fallback). Runpod remained stopped, and the ElevenLabs-managed fallback apparently handled the conversation. Supabase `function_edge_logs` showed `POST | 200` to `casting-call-postcall-intake` at `2026-11-16T21:49:43.370Z`. The receiver's code verifies HMAC **before** producing a 200 response; signature verification therefore passed. No ElevenLabs conversation was inserted in Backstage, consistent with the explicit-demo consent gate.
- The exact HTTP response body (`ignored_not_opted_in` versus another 200 acknowledgement) was not captured in these logs. Do not claim the precise branch without a response-body trace. Enable a **single deliberately opt-in fictional demo** for the next persistence test, while preserving HMAC, duplicate detection, and consent controls. No non-demo conversation has been imported.

## Authorized fictional development demo: manual post-call import

After the successful signed HTTP 200 webhook, the user explicitly confirmed the **already-completed** 195-second conversation `conv_9301m7k5xt4se87vvr7kzmvvazep` was fictional and authorized storage as a development demo. Its original event had **not** carried an opt-in variable, so the live Edge Function appropriately declined to store it.

On **2026-11-16**, we retrieved the completed transcript directly from the ElevenLabs account and inserted **only this authorized conversation** into Supabase, without editing webhook secrets, HMAC validation, consent settings, or automatic ingress.

- Supabase record ID: `ea984024-c7bb-46a4-b5dc-56260b0d448d`
- Provider conversation ID: `conv_9301m7k5xt4se87vvr7kzmvvazep`
- `provider=elevenlabs`; `demo_only=true`
- `consent_context=explicit_post_call_fictional_demo_authorization`
- `processing_status=received`, **not yet queued for n8n processing**
- Source metadata records `import_method=manual_authorized_post_call`, the explicit after-call authorization context, and the provenance from the ElevenLabs conversation API.
- One original provider transcript containing 15 turns, plus 15 normalized `backstage_turns` (seven participant / eight agent). Verification query returned **0 mismatched speaker or message fields**.
- The conversation carries agent version `agtvrsn_7401m7k5asq2em48v0mzbak23rx6`, and the ElevenLabs transcript attributes seven agent messages to hosted `gpt-5.4-mini` and one initial agent message to `custom-llm`. Runpod was stopped.
- **Zero `backstage_dote_drafts` created.** No approval UI or AI Rep memory has been activated.

**Limit:** This verifies manual, user-authorized transcript preservation, not the automatic signed webhook's `backstage_demo` consent path. For the next full integration test, provide a controlled fictional opt-in at conversation initiation and enable only bounded demo ingestion. Keep this user's completed conversation out of any future youth dataset.

**Retention:** Backstage v0.1 does not yet auto-expire transcripts. Implement explicit deletion and backup-retention handling before accepting ordinary participant material.

