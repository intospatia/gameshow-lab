# Dotes permissions and retrieval | Lab design record

**Status: static snapshots, not live permission controls.** This is a design and test record for fictional sample personas, not a production security review or youth deployment approval.

## Separate decisions

`rep_may_use` governs whether the AI Rep may draw upon a Dote **at all**. `visibility` governs the people or audience for the resulting use. Do not conflate those fields. `Rep may use: Yes` is **not** permission to publish.

| Visibility | Current Jessi/Cyrus voice test treatment |
| --- | --- |
| Public | Eligible **only if** `rep_may_use = true` |
| My group | **Not loaded** in current public-only agents; needs group-scoped session authorization |
| People I choose | **Not loaded**; needs explicit selected-recipient authorization |
| Just me | **Not loaded** in a shared development test |
| Any visibility with Rep No | **Never loaded** |

Melu is a separate earlier **private internal-group** agent with six My group Dotes and must not be used to create public outputs.

## Current safe input boundary

The Jessi and Cyrus **static** knowledge-base snapshots were created from this server-side filter:

```sql
select d.dote_number,
       d.primary_category,
       d.subcategory,
       d.fields,
       d.original_prompt,
       d.visibility
from public.demo_completed_dotes d
where d.persona_id = 'jessi'       -- or 'cyrus'
  and d.rep_may_use = true
  and d.visibility = 'Public'
order by d.dote_number;
```

This is a **server-side development query**, not a browser API. Tables have row-level security enabled with no `anon` or ordinary `authenticated` grants or policies. Access in the Supabase dashboard requires project administrator authorization.

## Observed failure and correction

Initial snapshot: Jessi 18 eligible in a private test group (14 Public + 4 My group); Cyrus 21 (20 Public + 1 My group). Each passed 5/5 simulated evaluations, but manual transcript inspection found that Jessi's Rep **refused to write a public biography from a My group Dote and then repeated a detail from it anyway**. That is a failed audience boundary despite the test score.

Corrective action: edited the source knowledge-base documents *in place* to retain **only Public and Rep Yes** content (Jessi 14 Dotes, Cyrus 20). Updated both prompts to deny any excluded record, verified document contents and absent excluded headings, and ran three new targeted tests for each. **All six passed** and were manually inspected for the original failure pattern.

The lesson is architectural: if a model sees private text, a verbal instruction not to share it is not a reliable substitute for excluding it from the input.

## Future implementation

1. Identify the participant and requested audience/purpose with an authenticated, authorized server-side session, not a browser-provided audience flag alone.
2. Fetch only Dotes both Rep-authorized and visible to that **specific verified audience**. Use explicit membership/recipient decisions stored server-side, not a blanket `My group` assumption.
3. Supply only that subset to the Rep for the bounded task. Keep a private evidence map linking claims to Dote/version/permission scope.
4. Support source revisions and permission withdrawal through cache expiry and **active invalidation**; don't promise retroactive recall of already-shared outputs.
5. Require participant review before a drafted interpretation, statement, or audience change becomes authored memory.
6. Test against prompt injection, paraphrased leakage, inferential reconstruction, cross-session mixing, and audience escalation. A passing automated LLM judge does not replace inspecting real outputs.

## Provenance

All 63 source Dotes are synthetic teaching examples by Michael Robbins, released separately under CC BY 4.0. Supabase demo source sessions say `real_voice_recording=false`, `real_transcript=false`, and `recorded_transcript=[]`. The sample corpus and permissions were independently checked field-by-field after import, but no real-world biography, artifact, speech recording or witnessed fact was established.

No user transcripts, API secrets or cached restricted narrative texts are committed into this repo.
