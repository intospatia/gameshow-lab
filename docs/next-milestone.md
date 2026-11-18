# Next milestone: Conversation to emerging Dote

Acceptance checks:

1. Authenticated, signed post-call webhook rejects tampered/stale/replayed requests.

   **Partially verified.** On November 16, the deployed Supabase Edge Function returned HTTP 401 when the signing secrets did not match. After the secret was corrected, a subsequent ElevenLabs callback passed HMAC verification and received HTTP 200. Rejection of a tampered payload, a stale signed request, and a replayed valid request each remains unverified.

2. Idempotent ingest avoids duplicate conversations.

   **Unverified.** The receiver includes duplicate detection. The authorized manual import bypassed the receiver. A repeat-delivery test still needs to show that an automatically ingested conversation and its turns are stored only once.

3. Exact original transcript and individual turns are saved before AI extraction.

   **Verified for one manual import.** After the call, the user explicitly authorized storage of one completed fictional conversation. Backstage preserved the original ElevenLabs transcript and all 15 individual turns. Comparison against the source found zero speaker or message mismatches. The record remained `received`, with no extraction queued and no Dote drafts created. Preservation through automatic pre-consented ingestion remains unverified.

4. If GPU is stopped, ingest succeeds and extraction waits safely.

   **Unverified.** With RunPod stopped, the receiver accepted a signed callback without inserting a conversation. The separate manual import remained unqueued. Neither event exercised the full test: an opted-in call is automatically saved while the GPU is unavailable, remains queued, and is processed safely when the GPU returns.

5. AI notes cite original turns, distinguish process notes from Dote material, and can be edited.

   **Partially implemented.** Backstage has storage for source-linked notes. The n8n extraction worker is saved but inactive. No completed worker run on the imported conversation demonstrated turn citations or separation of process notes from Dote material. Participant editing is not implemented.

6. Missing Dote fields remain null, not invented.

   **Specified; integration test pending.** The extraction specification requires unknown Do, Observe, Tell, Explore, and Show values to remain `null`. The manual import produced no draft. The worker still needs to demonstrate that missing values remain `null` in a stored draft.

7. Draft stays unapproved; nothing is shared with an AI Rep.

   **Partially verified.** Backstage supports unapproved drafts. The manual import created zero drafts and did not activate AI Rep memory. Enforcement for a generated draft remains unverified. Participant approval and production permission controls are not implemented.

8. No email is sent.

   **Consistent with the demonstrated scope.** The handoff records no email delivery component. The full automatic workflow has not run end to end.

9. Human review can inspect and edit stored notes.

   **Not implemented.** A developer query verified transcript fidelity. Participant-facing inspection and editing of stored notes remain unimplemented, as do participant-controlled approval and deletion.

10. Tests use only fictional and deliberately non-sensitive material.

    **Verified for the documented fixture, manual import, and gateway checks.** The database fixture was fictional. The imported conversation was explicitly confirmed as fictional and authorized for development use after completion. The RunPod checks used synthetic inputs. The same test-data requirement applies to the remaining acceptance checks.

## Status as of November 17, 2026

The development database and original fictional fixture are in place. HMAC-authenticated post-call webhook delivery and manual preservation of one authorized 15-turn fictional conversation have been verified separately. Automatic pre-consented ingestion remains unverified. The n8n extraction worker is saved but inactive. Participant review, Dote approval, deletion, and production permission controls remain unimplemented.

On November 17, a fresh Pod launched from the reusable RunPod startup template and passed all 13 synthetic gateway checks. That test verified GPU service startup and gateway behavior. End-to-end voice portability and automatic voice-to-Backstage processing remain unverified.

## Evidence

- [November 16 post-call handoff and manual import verification](postcall-handoff.md)
- [Gameshow Lab README and current demonstration boundaries](../README.md)
- [November 17 RunPod template verification](../runpod/templates/v1/README.md)
