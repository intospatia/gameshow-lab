# Casting Call -> Backstage post-call handoff

**Status: real conversation and webhook delivery tested; signature mismatch currently blocks ingest (November 16, 2026).** Only fictional fixture data is in Backstage. The GPU is managed on-demand and should be stopped between tests.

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

ElevenLabs webhook **Gameshow Backstage - Post Call** is registered, enabled and assigned to post-call transcript events with HMAC authentication and retries; no audio webhooks. A real completed conversation was delivered to the Supabase URL on November 16, but the receiver returned HTTP 401. Do not recreate the webhook casually, as its signing secret would change.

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
- The current receiver implements the same `HMAC-SHA256(timestamp + "." + raw body)` verification pattern documented by ElevenLabs. A mismatch in the saved signing secret is a leading explanation, but other signature-format/timestamp issues are possible. **Next fix:** verify the exact signing secret in Supabase Edge Function secrets against the webhook's original creation secret; if unavailable, deliberately regenerate/recreate the webhook and immediately save its new secret as `ELEVENLABS_WEBHOOK_SECRET`. Never paste secrets into chat or Git.
- ElevenLabs does not retry HTTP 401 even with retries enabled. After fixing authentication, send one explicit fictional demo call and verify a 200 response such as `ignored_not_opted_in`. Separately enable demo-specific storage with explicit opt-in; do not loosen authentication or bypass consent gates to make the test pass.
