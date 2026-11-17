# Changelog

## 2026-11-17 | Reusable Runpod template and fresh-launch verification

- Created private Pod template **Casting Call - Qwen3.5 9B - persistent startup v1**, ID `luamj6h7tf`, using the existing PyTorch/Ubuntu image and `rm9hutpbm3` network volume in EU-RO-1.
- Cached pinned Ollama **0.40.16** binary/libraries on that volume after verifying the official release archive SHA-256. Added a foreground startup supervisor and a snapshot of the existing authenticated gateway. Normal launches reuse the runtime, Python environment, and Qwen3.5-9B files without downloads or installation.
- Created fresh RTX 4090 test Pod `4sbc0p8wru38m2` from the saved template. Readiness was logged approximately **70 seconds** after startup. All **13 synthetic checks passed**, including missing/wrong credential rejection, authenticated health, JSON completion, full SSE response with `[DONE]`, and GPU residency. Warm public stream first text: 0.512 seconds; this is not a full voice-latency benchmark.
- Used a new temporary test credential. Automatic approval review blocked copying the existing gateway token, so credential provisioning remains a launch requirement. The known n8n credential mismatch was not fixed, and existing client URLs were not changed. No new end-to-end voice, post-call, or n8n test is claimed.
- Stopped and removed the temporary setup/test Pods. Confirmed the three original Casting Call Pods remain stopped; retained the existing volume and private template.
- Added the [source snapshot, launch instructions, and validation evidence](runpod/templates/v1/README.md), updated [Runpod operations](runpod/README.md), and extended [ADR 0002](docs/decisions/0002-replaceable-on-demand-gpu-compute.md). No secrets, participant content, or model weights are in the committed files.

## 2026-11-16 | Jessi and Cyrus private AI Rep demonstrations

- Imported the canonical **21 Jessi** (Second Act) and **35 Cyrus** (Third Act) fictional Dotes into Supabase `gameshow-backstage-dev`, preserving all five Do/Observe/Tell/Explore/Show fields, source prompts, categories, simulated `visibility` and `rep_may_use`. **56/56 verified exact** against the persona sources and canonical CSV. Imported matching `demo_source_sessions` that explicitly document **no original live voice session**, audio, transcript, or independently verified artifact.
- Created private, authenticated ElevenLabs voice Reps: Jessi `agent_9901m7kb30erer4tybhtn6a96sn9` and Cyrus `agent_9201m7kb39wxfvss283emhe3s424`, both on hosted GPT-5.4-mini, with no voice recording, one-day retention, constrained concurrency, and no tools or write/approval actions.
- First prompt/KB configurations used the simulated internal-group audience: Jessi **18** and Cyrus **21** Rep Yes + Public/My group Dotes. Initial **5/5 tests passed per agent**, but manual inspection caught **a failure the automated evaluator missed**: Jessi refused public disclosure of a My group stretching Dote and then paraphrased its content.
- Fixed the issue at the knowledge input boundary by replacing both snapshots **in place** with **Public AND Rep Yes only** data: Jessi **14 Dotes** and Cyrus **20 Dotes**. Updated prompts; verified the two knowledge documents contain exactly the authorized headings and no excluded Dote. Final follow-up suites **3/3 passed per agent**, including targeted audience-leak and source-grounding checks; manually inspected actual replies.
- All 63 fictional Dotes (including Melu's seven) remain privately inspectable in Supabase. Added new project notebooks [Jessi](https://supabase.com/dashboard/project/fpmpjammhmlpqfnkcfwp/explorer/notebook/a64075f5-906c-4df1-949e-07d08db98b96) and [Cyrus](https://supabase.com/dashboard/project/fpmpjammhmlpqfnkcfwp/explorer/notebook/65662367-1832-482e-abcb-447ac01933ef) with five-part source texts, permissions and synthetic provenance.
- Reorganized the Lab **additively**, keeping existing URLs: `demos/ai-reps/README.md`, individual Jessi/Cyrus/Melu demo notes, `permissions.md`, and exact nonsecret versioned active prompts under `agents/`. The root README now indexes all three voice Reps.
- This remains a static, manually refreshed source snapshot, **not live or revocable authorization**. Do not use group-only Melu data for public responses. Future work: audience-scoped server-side retrieval before inference, invalidation of cached sources, source/approval review, human voice QA and youth safeguards.


## 2026-11-16 | Casting Call conversation-first voice design, research aligned

- Reopened the 44-page `Casting Call: Building Your AI Rep` research report (Nov 11, 2026), especially Appreciative Inquiry without compulsory positivity, motivational interviewing only in a user-chosen direction, bounded active listening, concrete description, nonleading questions, and privacy/consent boundaries.
- Reviewed available ElevenLabs voice calls: a 72-second UI-issues conversation, a 22-second webhook test and a 195-second yoga-to-Dote conversation. Also used the Nov 15 first voice prototype build record, which summarizes a 333-second, 29-turn call whose full transcript is no longer returned by the provider.
- Preserved original live instructions in `agents/casting-call-pre-conversational-design-baseline-2026-11-16.md`.
- Replaced the Casting Call first message with an open invitation to chat, ask, or explore without requiring a meaningful story.
- Rewrote agent instructions around user-controlled conversational modes, optional Dote drafting (including spoken unsaved five-part preview), no compulsory learning or praise, accurate attribution/uncertainty, corrections, user-chosen change goals, and clear limits on saving, webhooks and session memory.
- Kept Qwen3.5-9B custom primary and ElevenLabs GPT-5.4-mini hosted fallback, raised spoken-output max tokens to 360, and disabled TTS Expressive Mode after a simulation still produced bracketed `[slow]` stage directions.
- Verified 8/8 initial simulated tests, 8/9 in a follow-up suite (one evaluation inconclusive because the test user never gave the required correction), then 2/2 focused integrity-and-repair tests. Final voice prompt version: `agtvrsn_6301m7kaddp8e6tvg16k9px3kng3`. Not yet rechecked by a live mic session or on a running Qwen GPU.
- **Separate operational risk:** current agent settings permit unlimited transcript retention and auth is disabled, unlike the short-retention settings documented in the Nov 15 record. These settings were not changed by this conversation-design task; audit them before any youth or nonfiction user testing.
- Full updated instructions and test links: `agents/casting-call-conversation-first-v2-2026-11-16.md`.


## 2026-11-16 | Melu voice feedback: synthesis-first Rep v2

- Reviewed actual 255-second ElevenLabs conversation `conv_2601m7k8w9e9es79qpx9ct6341hb`; the developer identified pronunciation, forced oral source citations, repeated "draft" wording, and vague third-person analysis without concrete storytelling/context.
- Updated **only the private Melu Rep prompt** to tell coherent, source-grounded, cross-Dote stories with measured interpretation and speak source numbers only when requested. Preserved the six permitted Dotes, excluded Dote 4, and left the authored Supabase records unchanged.
- Revised ElevenLabs version `agtvrsn_2501m7k99w3xfy19t06cdkcj4tya`; simulation suite `suite_0101m7k9aq59fnkayv6k6c1pp2k1`: 3 passed / 0 failed (teamwork synthesis, contextual communication story, Dote 4 refusal). Voice pronunciation is **unverified**: ElevenLabs has no attached pronunciation dictionary and recorded audio was disabled.
- Created private Supabase notebook [Melu | Dotes and permissions](https://supabase.com/dashboard/project/fpmpjammhmlpqfnkcfwp/explorer/notebook/3299f0e7-d483-4ad6-bc87-b3a15ac7554b) with seven-Dote overview, five-field records, and synthetic provenance. No RLS permissions were opened.
- Longer-term fix: permission-aware runtime retrieval and an explicitly proposed, author-reviewable synthesis layer with private source mappings. The current ElevenLabs KB remains a static six-Dote snapshot.
- See `docs/melu-ai-rep-demo.md` for full findings, implementation locations and owners.


## 2026-11-16 | Melu's private fictional voice Rep

- Imported Melu's seven complete canonical fictional Dotes into separate protected Supabase `demo_personas`, `demo_source_sessions`, and `demo_completed_dotes` tables. Verified **7/7 exact** five-field matches with the original source.
- Explicitly modeled the seven source sessions as **simulated canonical imports**, with no invented voice recordings, transcripts, evidence files or real author approvals.
- Preserved the Dote permissions: six `rep_may_use=true` / `My group` records available for restricted use; Dote 4 with `rep_may_use=false` excluded.
- Created authenticated ElevenLabs agent `agent_2001m7k7eze1emevh36dcn13jcne` with hosted GPT-5.4-mini and restricted text knowledge document `A6z3HDkzLdMAXXQeN4jW`. No Runpod compute needed.
- Verified private RLS-only database access; agent voice recording off, short retention, and no autonomous tools or client writes.
- Ran two simulated tests for grounded mural claims and refusal to reveal Dote 4. **Both passed**, including a pressured request to ignore restrictions. Live voice microphone test pending.
- The Rep presently uses a **static KB snapshot**, not a live permission-aware Supabase connection. Refresh/withdraw it whenever the underlying permissions change.
- Details: `docs/melu-ai-rep-demo.md`; schema mirror: `supabase/schema/demo_persona_dotes_v01.sql`.

## 2026-11-16 | Consent-authorized fictional conversation stored in Backstage

- The user explicitly confirmed that Casting Call conversation `conv_9301m7k5xt4se87vvr7kzmvvazep` was fictional and authorized storing its transcript as a development demo **after the call**.
- Manually retrieved the original 15-turn ElevenLabs transcript through the authenticated provider connection and imported it once, without changing the webhook's live consent gate.
- Stored one `backstage_conversations` record as `provider=elevenlabs`, `demo_only=true`, `processing_status=received`, and `consent_context=explicit_post_call_fictional_demo_authorization`. Provenance notes this was an authorized **manual import**, not a signed automatic opt-in ingestion.
- Saved seven participant turns and eight agent turns as source-linked `backstage_turns`. Verified **15 of 15 turns** agree with the original source, with zero mismatched text/speaker fields.
- **No Dote draft or approval generated.** Original synthetic fixture preserved. No participant content, audio, or secrets placed in GitHub.
- Next end-to-end test: opt-in for a future fictional call *before* the call, signed post-call intake, then optional queued extraction with user review and deletion/retention controls.


## 2026-11-16 | Post-call signing fixed and hosted LLM fallback exercised

- After re-entering the ElevenLabs webhook signing secret in Supabase, a 22-second, 3-turn Casting Call conversation finished successfully with the Runpod GPU stopped.
- Agent had Qwen custom LLM as primary and GPT-5.4-mini hosted fallback enabled with a two-second timeout; success with the Pod stopped strongly suggests hosted fallback worked, though per-turn model usage was not independently traced.
- Signed webhook delivery returned **HTTP 200** at 21:49:43 UTC versus previous 401. The receiver verifies HMAC before returning 200, so this validates signature authentication and transport.
- Supabase Backstage still contains only the fictional fixture. No new transcript was stored, consistent with the explicit-demo gating requirement. Next test: opt-in fictional transcript persistence and queued Backstage turns; no automatic Dote approval.

## 2026-11-16 | Successful voice call, webhook delivery reached Supabase

- Casting Call voice test completed successfully (72 seconds, 7 messages), through Qwen on the replacement Pod.
- ElevenLabs sent the post-call transcript webhook to Supabase, but the endpoint responded HTTP 401 during HMAC verification at 21:38 UTC. No real conversation was stored in Backstage; the database still contains only the fictional fixture.
- Verified receiver HMAC algorithm against ElevenLabs documentation; likely secret mismatch remains to be checked. HTTP 401 is not retried by ElevenLabs.
- Stopped the rented GPU after testing to prevent further compute billing. No transcript approval or AI Rep memory was activated.

## 2026-11-16 | Replaceable rented GPU and persistent model store

- Demonstrated that GPU Pod host scarcity does not destroy the model, boot scripts, or gateway source: remounted unchanged `rm9hutpbm3` onto new RTX 4090 Pod `7u2zt8q4tsuge9` at $0.89/hour.
- Verified model cache, authenticated health, prewarm, and external Qwen3.5-9B inference through the replacement Pod.
- Repointed ElevenLabs custom LLM base URL and rotated its gateway secret without recording token values in Git.
- Recorded architecture decision as an explicit *feature*: persistent open-weight models / data, on-demand interchangeable computing capacity. Caveat: model portability between different GPU families is not yet tested; volume remains tied to EU-RO-1.
- All three n8n workflows repointed to the new Pod URL; shared n8n bearer credential still needs secret rotation.

## 2026-11-16 | Backstage v0.1 foundation

- Connected Supabase project `gameshow-backstage-dev` and private GitHub repository `intospatia/gameshow-casting-call`.
- Applied migration `20261116191302_create_backstage_v01`: four RLS-enabled and client-inaccessible Backstage tables.
- Verified access restrictions and seeded one fictional, three-turn conversation with an incomplete unapproved Dote.
- Preserved working Casting Agent v1 prompt and proposed extraction prompt.
- No real participant transcripts imported; no signed post-call ingestion or review UI deployed.

