-- Read-only assertions for a fresh source-only PostgreSQL rebuild.
DO $$
DECLARE
    r record;
    n int;
    yes_count int;
    eligible int[];
    tbl text;
BEGIN
    FOREACH tbl IN ARRAY ARRAY['backstage_conversations','backstage_turns','backstage_notes',
      'backstage_dote_drafts','demo_personas','demo_source_sessions','demo_completed_dotes'] LOOP
        IF NOT (SELECT relrowsecurity FROM pg_class WHERE oid=format('public.%I',tbl)::regclass)
          OR EXISTS (SELECT FROM pg_policies WHERE schemaname='public' AND tablename=tbl)
          OR has_table_privilege('anon',format('public.%I',tbl),'SELECT,INSERT,UPDATE,DELETE')
          OR has_table_privilege('authenticated',format('public.%I',tbl),'SELECT,INSERT,UPDATE,DELETE') THEN
            RAISE EXCEPTION 'Unexpected access on %', tbl;
        END IF;
        IF tbl LIKE 'backstage%' THEN
            EXECUTE format('SELECT count(*) FROM public.%I',tbl) INTO n;
            IF n <> 0 THEN RAISE EXCEPTION 'Unexpected source-only rows: %',tbl; END IF;
        END IF;
    END LOOP;
    IF (SELECT count(*) FROM public.demo_personas) <> 3
        OR (SELECT count(*) FROM public.demo_source_sessions) <> 63
        OR (SELECT count(*) FROM public.demo_completed_dotes) <> 63
        OR EXISTS (SELECT FROM public.demo_completed_dotes d JOIN public.demo_source_sessions s
                   ON s.id=d.source_session_id WHERE (s.persona_id,s.dote_number)<>(d.persona_id,d.dote_number)
                   OR s.real_transcript OR s.real_voice_recording OR s.recorded_transcript <> '[]'::jsonb)
        THEN RAISE EXCEPTION 'Fictional corpus/session mismatch'; END IF;
    FOR r IN SELECT * FROM (VALUES
        ('melu',7,6,'My group',ARRAY[1,2,3,5,6,7]),
        ('jessi',21,19,'Public',ARRAY[1,5,6,7,8,9,10,12,13,14,15,16,17,18]),
        ('cyrus',35,25,'Public',ARRAY[1,2,4,5,6,7,9,10,11,12,14,15,18,19,21,23,25,29,30,35])
    ) AS e(person,total,yes,audience,positions) LOOP
        SELECT count(*), count(*) FILTER (WHERE rep_may_use),
            array_agg(dote_number ORDER BY dote_number) FILTER (WHERE rep_may_use AND visibility=r.audience)
            INTO n, yes_count, eligible FROM public.demo_completed_dotes WHERE persona_id=r.person;
        IF (n,yes_count,eligible) IS DISTINCT FROM (r.total,r.yes,r.positions) THEN
            RAISE EXCEPTION 'Permission mismatch for %',r.person;
        END IF;
    END LOOP;
END $$;
