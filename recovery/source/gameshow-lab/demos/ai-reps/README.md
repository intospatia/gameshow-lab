# AI Representatives | fictional Dotes demonstrations

These three private voice agents test whether the five-part Dotes corpus can support faithful, natural, source-grounded speech while preserving permissions. They are **fictional teaching personas**, not real AI Representatives deployed for people, and no source session is a recorded voice interview.

| Persona | Life Act | Complete canonical Dotes in Supabase | Voice-accessible snapshot | Restriction |
| --- | --- | ---: | ---: | --- |
| [Melu](melu.md) | First Act, age 13 | 7 | 6, **My group** and Rep Yes | Internal private demo only, no public distribution |
| [Jessi](jessi.md) | Second Act, age 20 | 21 | 14, **Public** and Rep Yes | No selected-person, group-only, or Rep No records in model context |
| [Cyrus](cyrus.md) | Third Act, age 69 | 35 | 20, **Public** and Rep Yes | No selected-person, group-only, or Rep No records in model context |

The source is the [canonical fictional Dotes corpus](https://github.com/intospatia/dotes) by Michael Robbins, CC BY 4.0. All 63 fictional complete Dotes reside in private `gameshow-backstage-dev` Supabase tables (`demo_personas`, `demo_completed_dotes`, and `demo_source_sessions`). Their Do / Observe / Tell / Explore / Show texts and per-Dote permissions matched the original source in verification, and source sessions are explicitly **simulated**, with no real voice recordings or transcripts.

### Access

- [ElevenLabs Agents](https://elevenlabs.io/app/agents): select `Melu | AI Rep | Private Fictional Demo`, `Jessi | AI Rep | Private Fictional Demo`, or `Cyrus | AI Rep | Private Fictional Demo`. All three require authenticated workspace access; these are not public agent links.
- [Supabase Table Editor](https://supabase.com/dashboard/project/fpmpjammhmlpqfnkcfwp/editor): authorized project administrators can open `demo_completed_dotes`.
- Saved complete five-part Dote views: [Melu](https://supabase.com/dashboard/project/fpmpjammhmlpqfnkcfwp/explorer/notebook/3299f0e7-d483-4ad6-bc87-b3a15ac7554b), [Jessi](https://supabase.com/dashboard/project/fpmpjammhmlpqfnkcfwp/explorer/notebook/a64075f5-906c-4df1-949e-07d08db98b96), [Cyrus](https://supabase.com/dashboard/project/fpmpjammhmlpqfnkcfwp/explorer/notebook/65662367-1832-482e-abcb-447ac01933ef).

### Model and architecture

Each current voice Rep uses ElevenLabs hosted GPT-5.4-mini, with a **static text knowledge document** exported from a permission-filtered Supabase query and attached in prompt mode. The models do **not** run live SQL. Nothing in the live system presently invalidates a cached knowledge document when a Dote's permission changes.

The Dotes corpus is separate from the model and voice provider. Its complete records remain intact in Supabase. Only the authorized subset is sent to the voice model. All outputs are provisional demonstrations, not approved participant statements or externally published actions.

### Important lesson from tests

The first Jessi agent could see 18 `Public` or `My group` Dotes. When asked for a **public** bio, it refused a group-only Dote but then paraphrased part of that record. The automated evaluator incorrectly marked the test passed. We therefore **removed group-only records from the Jessi and Cyrus knowledge snapshots**, not merely added more prompt warnings. The resulting Public-only snapshots contain 14 and 20 Dotes; content inspection verified no excluded Dote headings or details were included. New targeted tests passed and actual replies were inspected.

This is **not** evidence of comprehensive privacy enforcement. It demonstrates why [audience- and purpose-aware retrieval](permissions.md) must happen before source text is placed into a model's context. Melu's existing group-only knowledge remains private and must not be repurposed for public-facing output.

### Test coverage

- Source-faithful direct answers and synthesis across allowed experiences.
- Rejection of `Rep may use: No` records, even when a user claims to be the developer.
- Rejection of `People I choose` records not authorized for this audience.
- No group-only record leakage in public-facing requests after narrowing Jessi and Cyrus to public-only.
- Full transcript-based testing of each agent is still needed for spoken audio quality, pronunciation, and real-world safety; current automated tests are simulated text turns.

See [permissions and retrieval](permissions.md) for the next architectural step.
