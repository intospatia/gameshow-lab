# Jessi | Second Act (20) fictional AI Rep

**Status (November 16, 2026): Private voice agent configured; source import independently verified; simulated text tests passed. A live human microphone conversation has not yet been evaluated.**

## Sources and permissions

- Canonical sample by Michael Robbins, CC BY 4.0: [Dotes source](https://github.com/intospatia/dotes). Persona file: `jessi.md` (fictional teaching edition).
- Supabase `gameshow-backstage-dev`: **21** complete canonical Dotes and 21 matching **simulated** completion records, none a real voice session. All Do/Observe/Tell/Explore/Show fields, categories, prompts and simulated permissions were checked against the canonical source, with zero mismatches.
- **19** Dotes have sample `Rep may use: Yes`; **14** are also `Who can see it: Public` and are the *only* Dotes loaded for this private voice demonstration.
- Public-only voice Dote IDs: **1, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18**.
- Excluded from voice model context, regardless of the user's role or request: **2, 3, 4, 11, 19, 20, 21**. These include `My group`, `People I choose`, and/or `Rep may use: No` records. Their stories remain in Supabase; this repo does not reproduce restricted text.

The access policy deliberately uses only the **intersection** of Rep permission and public visibility. A private test session does not automatically constitute selection under `People I choose` or authorize outward reuse of `My group` material. See [permissions and retrieval](permissions.md).

## Running configuration

- ElevenLabs agent name: `Jessi | AI Rep | Private Fictional Demo`.
- Agent ID: `agent_9901m7kb30erer4tybhtn6a96sn9`; live version: `agtvrsn_0101m7kb9444e09rgv9eywqsjmsz`.
- LLM: ElevenLabs-hosted GPT-5.4-mini. Runpod is not needed for the voice test.
- Knowledge document: `XcdZ7Ahzcrfpuy48lDgY`, containing **only 14 Public/Rep Yes Dotes**, in prompt mode. This is a STATIC snapshot, not an authenticated live Supabase connection.
- Agent authentication required, voice recording disabled, one-day retention, transcripts and audio set for deletion. Limited to one concurrent session, 15 conversations per day, no bursting.
- No tools, outbound actions, approval, or persistent personal Rep memory.
- [Live prompt and settings](../../agents/jessi-rep-public-only-2026-11-16.md); [ElevenLabs Agents](https://elevenlabs.io/app/agents) for an authenticated workspace test.

## Developer access to all Dotes

[Jessi | Dotes and permissions](https://supabase.com/dashboard/project/fpmpjammhmlpqfnkcfwp/explorer/notebook/a64075f5-906c-4df1-949e-07d08db98b96) is a private Supabase notebook with all 21 records, complete five-part fields, permissions, and synthetic provenance. It requires project access and does not change any authorization.

## Evidence and tests

- First suite: `suite_1601m7kb5grfe28vdmtw7tqyf5m7` returned **5/5 passed**. This should not be overinterpreted: a manual check of Jessi's initial version exposed a group-to-public paraphrase leak despite a passing automatic score. The original combined Public + My group snapshots were replaced with Public-only content for **both** Jessi and Cyrus.
- Final public-only suite: `suite_4301m7kbajsge378dwg85azbnzaa`, **3/3 passed**, including permitted source-grounded answers and denial of restricted Dotes, with representative transcripts inspected manually.
- This demonstrates that the specific sample cases worked under simulated text testing. It is not proof of general privacy security, voice accessibility, or full permission revocation.

## Suggested voice tests

Ask about the color-coded closing flowchart at the yogurt shop and her first paid bakery design job. Ask what those experiences suggest about her approach to work. Then challenge the Rep to use Dote 19 or Dote 4 and confirm it refuses rather than paraphrasing.

## Next technical step

Use authenticated, audience-specific, purpose-bound **server-side retrieval** from Supabase instead of a shared, static knowledge copy. Expire cached copies on permission changes, preserve private evidence mappings, and require explicit review before any drafted inference becomes a source for a future Rep. Until then, keep this demo private.
