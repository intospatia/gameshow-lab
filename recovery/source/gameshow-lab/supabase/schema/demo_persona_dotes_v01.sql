-- Mirror of migration applied to gameshow-backstage-dev on 2026-11-16:
-- create_private_demo_persona_dotes_v01
-- Private fictional samples; these are NOT participant records or real voice sessions.
-- Do not expose the tables directly to untrusted clients.

create table if not exists public.demo_personas (
  id text primary key,
  display_name text not null,
  life_act text not null,
  fictional boolean not null default true check (fictional = true),
  rep_mode text not null default 'private_fictional_demonstration'
    check (rep_mode in ('private_fictional_demonstration')),
  source_uri text not null,
  author_credit text not null,
  license text not null,
  created_at timestamptz not null default now()
);

create table if not exists public.demo_source_sessions (
  id text primary key,
  persona_id text not null references public.demo_personas(id) on delete cascade,
  dote_number integer not null check (dote_number between 1 and 35),
  completion_state text not null default 'fictional_canon_completed'
    check (completion_state = 'fictional_canon_completed'),
  capture_type text not null default 'canonical_corpus_import_for_simulated_voice_completion'
    check (capture_type = 'canonical_corpus_import_for_simulated_voice_completion'),
  real_voice_recording boolean not null default false check (real_voice_recording = false),
  real_transcript boolean not null default false check (real_transcript = false),
  recorded_transcript jsonb not null default '[]'::jsonb
    check (jsonb_typeof(recorded_transcript)='array' and jsonb_array_length(recorded_transcript)=0),
  source_uri text not null,
  import_provenance jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  unique (persona_id,dote_number)
);

create table if not exists public.demo_completed_dotes (
  id text primary key,
  persona_id text not null references public.demo_personas(id) on delete cascade,
  source_session_id text not null unique references public.demo_source_sessions(id) on delete restrict,
  dote_number integer not null check (dote_number between 1 and 35),
  primary_category text not null check (primary_category in
    ('Character','Excellence','Service','Relationships','Adventure','Making','Wellbeing')),
  subcategory text not null,
  also_seen_through text[] not null default '{}',
  original_prompt text not null,
  fields jsonb not null check (
    jsonb_typeof(fields)='object' and fields ?& array['Do','Observe','Tell','Explore','Show']
    and nullif(btrim(fields->>'Do'),'') is not null
    and nullif(btrim(fields->>'Observe'),'') is not null
    and nullif(btrim(fields->>'Tell'),'') is not null
    and nullif(btrim(fields->>'Explore'),'') is not null
    and nullif(btrim(fields->>'Show'),'') is not null
  ),
  sensitive_topics text[] not null default '{}',
  visibility text not null default 'Just me'
    check (visibility in ('Just me','People I choose','My group','Public')),
  rep_may_use boolean not null default false,
  completion_status text not null default 'completed_fictional_canonical_sample'
    check (completion_status='completed_fictional_canonical_sample'),
  evidence_status text not null default 'descriptions_only_no_artifacts_attached'
    check (evidence_status='descriptions_only_no_artifacts_attached'),
  source_provenance jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (persona_id,dote_number)
);

create index if not exists demo_completed_dotes_permission_idx
  on public.demo_completed_dotes(persona_id,rep_may_use,visibility);
create index if not exists demo_source_sessions_persona_idx
  on public.demo_source_sessions(persona_id,dote_number);

alter table public.demo_personas enable row level security;
alter table public.demo_source_sessions enable row level security;
alter table public.demo_completed_dotes enable row level security;

-- No public or ordinary signed-in Data API access. No broad RLS policies.
revoke all on public.demo_personas from anon, authenticated;
revoke all on public.demo_source_sessions from anon, authenticated;
revoke all on public.demo_completed_dotes from anon, authenticated;

comment on table public.demo_personas is 'Private, fictional CC BY 4.0 test personas. No actual participant account.';
comment on table public.demo_source_sessions is 'Fictional corpus-import stages, NOT real voice recordings or original transcripts.';
comment on table public.demo_completed_dotes is 'Source-faithful completed fictional sample Dotes; per-Dote visibility and Rep permission remain separate.';
