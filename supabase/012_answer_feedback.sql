-- Answer feedback from the results screen (Dec 2, 2026). After a game, players can open every answer to a prompt
-- and tap one of three calls on any answer: "Deeper than that" (should score more), "That's chalk" (should score
-- less) or "Not a guy" (shouldn't count), or suggest a name that's missing. Anonymous like finishes: no user id,
-- no IP, no device id. Insert-only from the site; only the owner reads it (service role / SQL editor). Safe to re-run.
create table if not exists public.answer_feedback (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  game_no int not null check (game_no between 0 and 5000),
  prompt_id text not null check (char_length(prompt_id) between 1 and 80),
  prompt_q text check (char_length(prompt_q) <= 200),
  name text not null check (char_length(name) between 1 and 80),
  tier int check (tier between -1 and 5),
  kind text not null check (kind in ('deeper', 'chalk', 'notaguy', 'missing')),
  signed_in boolean not null default false
);
alter table public.answer_feedback enable row level security;
revoke all on public.answer_feedback from anon, authenticated;
grant insert (game_no, prompt_id, prompt_q, name, tier, kind, signed_in) on public.answer_feedback to anon, authenticated;
drop policy if exists answer_feedback_insert on public.answer_feedback;
create policy answer_feedback_insert on public.answer_feedback for insert to anon, authenticated with check (true);

create or replace function public.np_feedback_stamp() returns trigger language plpgsql as $$
begin new.created_at := now(); return new; end $$;          -- the server sets the time
drop trigger if exists answer_feedback_stamp on public.answer_feedback;
create trigger answer_feedback_stamp before insert on public.answer_feedback for each row execute function public.np_feedback_stamp();
create index if not exists answer_feedback_prompt_idx on public.answer_feedback (prompt_id, name);
create index if not exists answer_feedback_created_idx on public.answer_feedback (created_at);
