# Next milestone: Conversation to emerging Dote

Acceptance checks:

1. Authenticated, signed post-call webhook rejects tampered/stale/replayed requests.
2. Idempotent ingest avoids duplicate conversations.
3. Exact original transcript and individual turns are saved before AI extraction.
4. If GPU is stopped, ingest succeeds and extraction waits safely.
5. AI notes cite original turns, distinguish process notes from Dote material, and can be edited.
6. Missing Dote fields remain null, not invented.
7. Draft stays unapproved; nothing is shared with an AI Rep.
8. No email is sent.
9. Human review can inspect and edit stored notes.
10. Tests use only fictional and deliberately non-sensitive material.

Database and one fictional fixture are complete. Webhook, extraction, and review UI are not yet deployed.
