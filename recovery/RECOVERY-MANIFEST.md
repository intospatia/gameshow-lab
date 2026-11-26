# Backstage recovery manifest · November 25, 2026

Project: gameshow-backstage-dev, intospatia, ca-central-1. Package type: private source reconstruction. No database or Storage backup was obtained. Historical service identifiers in source documents are references, not credentials.

| Material | Preserved location under source/ | Scope |
| --- | --- | --- |
| Conversations, turns, notes and unapproved drafts | gameshow-lab/supabase/migrations/ | Original schema, indexes, triggers and RLS. Source rebuild creates four empty tables. |
| Fictional personas, simulated sessions, completed Dotes | gameshow-lab/supabase/schema/ | Original three-table schema. Seed creates 3 / 63 / 63 rows. |
| Canonical corpus | dotes/data/dotes.json, dotes/LICENSE | All 63 fictional Dotes by Michael Robbins, CC BY 4.0. Original text, metadata, order, permissions and provenance retained. |
| AI Rep design | gameshow-lab/demos/ai-reps/, agents/, docs/melu-ai-rep-demo.md | Historical static snapshot rules and test evidence. Hosted agents and knowledge attachments require separate recovery or reconstruction. |
| Intake and extraction | gameshow-lab/supabase/functions/, schemas/, prompts/, fixtures/ | Edge Function source, extraction schema, synthetic conversation and expected output. |
| Handoff and workflows | gameshow-lab/docs/postcall-handoff.md, n8n/ | Inactive queue workflow JSON and inventory. Historical manual authorization covered one conversation. Authentication alone never authorizes retention. |
| GPU runtime and voice instructions | gameshow-lab/runpod/templates/v1/, runpod/README.md, agents/ | Startup and gateway code, launch examples, historical test results and agent prompts. External images, weights, volumes and deployed configuration require separate recovery. |

## Provenance
source-inventory.json lists every included repository path, pinned commit and Git blob ID. Every source file matched its blob ID. SHA256SUMS covers every other package file. The nested Runpod checksum list also matched its nine files. Operational documents describe their date of record; the final entry in the post-call handoff records the authorized import.

- intospatia/gameshow-lab: 1fcbe3099aec663561bb4a8cf2d73ce55c77a6fb
- intospatia/dotes: 7b48e40bd3a448ebc28d5be0758d8499e17ab0f5

## Independent recovery required
Actual rows, database-generated IDs, original timestamps, revisions, original provider payloads, notes, drafts, logs and Storage objects require authorized originals. The 15-turn import has a verification record only. A future backup may contain it depending on its date and scope. Service settings, Auth configuration, deployed versions, signing secrets, provider and database keys, workflow credential bindings and GPU volumes require independent recovery or reconfiguration. No account credentials or original transcript were retrieved.

## Reconstruction conventions
Dote numbers are one-based positions within each persona in the canonical array. The seed uses canonical IDs for Dotes and deterministic reconstruction-prefixed IDs for simulated sessions. The fixed 2000-01-01 UTC timestamps identify reconstructed rows and carry no historical meaning. Source provenance and one-based global array positions are retained. Five element keys are capitalized for the database schema. No seed rows enter the four backstage tables.

Keep the full archive private. It includes corpus records outside the demos' permitted audiences. Apply the Rep-use gate and the verified audience gate before supplying text to a model. Melu's six records are limited to the private group demo. The historical snapshots did not provide live revocation.
