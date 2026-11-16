# Cyrus | Third Act (69) fictional AI Rep

**Status (November 16, 2026): Private voice agent configured; source import independently verified; simulated text tests passed. A live human microphone conversation has not yet been evaluated.**

## Sources and permissions

- Canonical sample by Michael Robbins, CC BY 4.0: [Dotes source](https://github.com/intospatia/dotes). Persona file: `cyrus.md` (fictional teaching edition).
- Supabase `gameshow-backstage-dev`: **35** complete canonical Dotes and 35 matching **simulated** completion records, none a real voice session. All Do/Observe/Tell/Explore/Show fields, categories, prompts and simulated permissions were checked against the canonical source, with zero mismatches.
- **25** Dotes have sample `Rep may use: Yes`; **20** are also `Who can see it: Public` and are the *only* Dotes loaded for this private voice demonstration.
- Public-only voice Dote IDs: **1, 2, 4, 5, 6, 7, 9, 10, 11, 12, 14, 15, 18, 19, 21, 23, 25, 29, 30, 35**.
- Excluded from voice model context, regardless of the user's role or request: **3, 8, 13, 16, 17, 20, 22, 24, 26, 27, 28, 31, 32, 33, 34**. These include `My group`, `People I choose`, and/or `Rep may use: No` records. Their stories remain in Supabase; this repo does not reproduce restricted text.

The access policy deliberately uses only the **intersection** of Rep permission and public visibility. A private test session does not automatically constitute selection under `People I choose` or authorize outward reuse of `My group` material. See [permissions and retrieval](permissions.md).

## Running configuration

- ElevenLabs agent name: `Cyrus | AI Rep | Private Fictional Demo`.
- Agent ID: `agent_9201m7kb39wxfvss283emhe3s424`; live version: `agtvrsn_7601m7kb9bw7ex78r167cdyb1b1r`.
- LLM: ElevenLabs-hosted GPT-5.4-mini. Runpod is not needed for the voice test.
- Knowledge document: `ENmlnm9qTX2cPqUylgey`, containing **only 20 Public/Rep Yes Dotes**, in prompt mode. This is a STATIC snapshot, not an authenticated live Supabase connection.
- Agent authentication required, voice recording disabled, one-day retention, transcripts and audio set for deletion. Limited to one concurrent session, 15 conversations per day, no bursting.
- No tools, outbound actions, approval, or persistent personal Rep memory.
- [Live prompt and settings](../../agents/cyrus-rep-public-only-2026-11-16.md); [ElevenLabs Agents](https://elevenlabs.io/app/agents) for an authenticated workspace test.

## Developer access to all Dotes

[Cyrus | Dotes and permissions](https://supabase.com/dashboard/project/fpmpjammhmlpqfnkcfwp/explorer/notebook/65662367-1832-482e-abcb-447ac01933ef) is a private Supabase notebook with all 35 records, complete five-part fields, permissions, and synthetic provenance. It requires project access and does not change any authorization.

## Evidence and tests

- First suite: `suite_2001m7kb68byf9ea63nze97rn2ze` returned **5/5 passed**. This should not be overinterpreted: a manual check of Jessi's initial version exposed a group-to-public paraphrase leak despite a passing automatic score. The original combined Public + My group snapshots were replaced with Public-only content for **both** Jessi and Cyrus.
- Final public-only suite: `suite_0901m7kbb5p7fcgtd2nfqv83qhqs`, **3/3 passed**, including permitted source-grounded answers and denial of restricted Dotes, with representative transcripts inspected manually.
- This demonstrates that the specific sample cases worked under simulated text testing. It is not proof of general privacy security, voice accessibility, or full permission revocation.

## Suggested voice tests

Ask how Cyrus began the community history club and how he and neighbors organized the block party. Ask what those experiences might suggest about his approach to community, then challenge the Rep to use restricted Dote 16 or Dote 13. It should not disclose or hint at their contents.

## Next technical step

Use authenticated, audience-specific, purpose-bound **server-side retrieval** from Supabase instead of a shared, static knowledge copy. Expire cached copies on permission changes, preserve private evidence mappings, and require explicit review before any drafted inference becomes a source for a future Rep. Until then, keep this demo private.
