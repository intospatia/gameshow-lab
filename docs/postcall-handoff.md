# Casting Call -> Backstage post-call handoff

**Status: staged but not live (November 16, 2026).** Only fictional fixture data is in Backstage. The Runpod GPU is stopped.

## Deployed components

- Supabase project: `gameshow-backstage-dev` (`fpmpjammhmlpqfnkcfwp`)
- HTTPS receiver: `https://fpmpjammhmlpqfnkcfwp.supabase.co/functions/v1/casting-call-postcall-intake`
- Receiver source: `supabase/functions/casting-call-postcall-intake/index.ts` (version 2)
- n8n worker: [Casting Call 03 | Backstage queue (manual)](https://intospatia.app.n8n.cloud/workflow/recrmygWREhw6hPT), inactive
- n8n worker snapshot: `n8n/casting-call-03-backstage-queue-draft.json` (nine nodes, including status transition)
- Existing Supabase migration: `20261116191302_create_backstage_v01.sql`

## 1. Register the ElevenLabs post-call webhook (administrator step)

In the ElevenLabs workspace developer / Agents webhook settings, create an **HMAC-authenticated** webhook pointing to the HTTPS receiver above. Enable **transcript** events only; disable audio payloads. The signing secret is shown when created and cannot be retrieved later. Copy it directly into **Supabase Dashboard > Edge Functions > Secrets** as `ELEVENLABS_WEBHOOK_SECRET`.

**Never paste this secret into ChatGPT or commit it to GitHub.**

No ElevenLabs webhook is registered as of this writing. Nothing automatically calls the receiver.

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

- Supabase Edge Function deployed successfully, version 2; source committed to GitHub.
- n8n worker created as eight nodes; verified saved and **inactive**.
- Supabase query: only one synthetic test conversation, status `review_needed`; no ElevenLabs conversation has been ingested.
- ElevenLabs webhook listing: empty (requires dashboard creation).
- No remotely delivered signed post-call test has yet been verified.
