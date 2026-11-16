-- Backstage v0.1. Development-only, source-linked, incomplete Dote material.
-- No approved Dote memory or public client access is created.

create table if not exists public.backstage_conversations (
  id uuid primary key default gen_random_uuid(),
  provider text not null default 'elevenlabs'
    check (provider in ('elevenlabs','synthetic')),
  provider_conversation_id text unique,
  demo_label text,
  demo_only boolean not null default true,
  consent_context text not null default 'fictional_or_adult_demo_only',
  started_at timestamptz,
  ended_at timestamptz,
  agent_version text,
  model_id text,
  source_metadata jsonb not null default '{}'::jsonb,
  original_transcript jsonb not null default '[]'::jsonb,
  processing_status text not null default 'received'
    check (processing_status in ('received','queued','analyzing','analyzed','review_needed','failed','discarded')),
  failure_note text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create table if not exists public.backstage_turns (
  id uuid primary key default gen_random_uuid(),
  conversation_id uuid not null references public.backstage_conversations(id) on delete cascade,
  turn_index integer not null check (turn_index >= 0),
  speaker text not null check (speaker in ('participant','agent','tool','system','other')),
  original_text text not null,
  time_offset_ms integer check (time_offset_ms is null or time_offset_ms >= 0),
  source_metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  unique (conversation_id,turn_index)
);
create table if not exists public.backstage_notes (
  id uuid primary key default gen_random_uuid(),
  conversation_id uuid not null references public.backstage_conversations(id) on delete cascade,
  kind text not null check (kind in ('evidence','observation','possible_interpretation','open_question','potential_addition','process_note')),
  suggested_field text check (suggested_field in ('Do','Observe','Tell','Explore','Show')),
  body text not null check (char_length(btrim(body)) > 0),
  source_turn_indices integer[] not null default '{}',
  created_by text not null default 'model' check (created_by in ('model','editor')),
  review_status text not null default 'candidate'
    check (review_status in ('candidate','accepted','edited','rejected')),
  editor_note text,
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create table if not exists public.backstage_dote_drafts (
  id uuid primary key default gen_random_uuid(),
  conversation_id uuid not null references public.backstage_conversations(id) on delete cascade,
  version integer not null check (version >= 1),
  status text not null default 'unapproved'
    check (status in ('unapproved','in_review','rejected')),
  fields jsonb not null default '{"Do":null,"Observe":null,"Tell":null,"Explore":null,"Show":null}'::jsonb
    check (jsonb_typeof(fields) = 'object'
      and fields ?& array['Do','Observe','Tell','Explore','Show']),
  open_questions jsonb not null default '[]'::jsonb
    check (jsonb_typeof(open_questions) = 'array'),
  proposed_additions jsonb not null default '[]'::jsonb
    check (jsonb_typeof(proposed_additions) = 'array'),
  source_turn_indices integer[] not null default '{}',
  editor_note text,
  created_by text not null default 'model'
    check (created_by in ('model','editor')),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (conversation_id,version)
);

create or replace function public.backstage_set_updated_at()
returns trigger language plpgsql set search_path = public as $$
begin
  new.updated_at := now();
  return new;
end;
$$;
revoke all on function public.backstage_set_updated_at() from public, anon, authenticated;

create trigger backstage_conversations_touch_updated_at
before update on public.backstage_conversations
for each row execute function public.backstage_set_updated_at();
create trigger backstage_notes_touch_updated_at
before update on public.backstage_notes
for each row execute function public.backstage_set_updated_at();
create trigger backstage_dote_drafts_touch_updated_at
before update on public.backstage_dote_drafts
for each row execute function public.backstage_set_updated_at();

create index if not exists backstage_turns_by_conversation
on public.backstage_turns(conversation_id,turn_index);
create index if not exists backstage_notes_by_conversation
on public.backstage_notes(conversation_id,kind,created_at);
create index if not exists backstage_drafts_by_conversation
on public.backstage_dote_drafts(conversation_id,version desc);
create index if not exists backstage_conversations_by_status
on public.backstage_conversations(processing_status,created_at);

alter table public.backstage_conversations enable row level security;
alter table public.backstage_turns enable row level security;
alter table public.backstage_notes enable row level security;
alter table public.backstage_dote_drafts enable row level security;
revoke all on public.backstage_conversations from anon, authenticated;
revoke all on public.backstage_turns from anon, authenticated;
revoke all on public.backstage_notes from anon, authenticated;
revoke all on public.backstage_dote_drafts from anon, authenticated;

comment on table public.backstage_conversations is
  'Demo-only original transcript and processing metadata; not approved Dote memory.';
comment on table public.backstage_notes is
  'Source-linked candidates, missing information, and separate process notes.';
comment on table public.backstage_dote_drafts is
  'Incomplete unapproved Dote drafts. Approval is deliberately not implemented.';
