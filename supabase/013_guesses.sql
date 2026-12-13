-- Wrong-guess log (Dec 13, 2026). Austin: track incorrect submissions so missing answers (Dirk in Like Mike) and
-- spellings get fixed. One row per wrong guess: game, question, the text typed (40 chars max) and, when the text
-- matched a real player somewhere else in the database, that player. No user id, no IP, no device id, no cookie.
-- Insert-only from the site; nobody can read it except Austin through admin_guesses(). Safe to re-run.
create table if not exists public.guesses (
  id bigint generated always as identity primary key,
  game_no int not null check (game_no >= 0),
  prompt_id text not null check (char_length(prompt_id) between 1 and 60),
  guess text not null check (char_length(guess) between 1 and 40),
  matched text check (char_length(matched) <= 80),
  how text check (char_length(how) <= 20),
  at timestamptz not null default now()
);
alter table public.guesses enable row level security;
revoke all on public.guesses from anon, authenticated;
grant insert (game_no, prompt_id, guess, matched, how) on public.guesses to anon, authenticated;
drop policy if exists guesses_insert on public.guesses;
create policy guesses_insert on public.guesses for insert to anon, authenticated with check (true);

create or replace function public.np_guess_check() returns trigger language plpgsql as $$
declare latest int := ((now() at time zone 'Pacific/Kiritimati')::date - date '2026-11-26') + 1;
begin
  if new.game_no > latest then raise exception 'game_not_out'; end if;   -- same rule as finished games
  new.at := now();                                                         -- the server sets the time
  new.guess := btrim(new.guess);
  return new;
end $$;
drop trigger if exists guesses_check on public.guesses;
create trigger guesses_check before insert on public.guesses for each row execute function public.np_guess_check();
create index if not exists guesses_prompt_idx on public.guesses (prompt_id, game_no);
create index if not exists guesses_at_idx on public.guesses (at);

-- admin_guesses(days): most common wrong guesses per question, for Austin (np_admins) only.
create or replace function public.admin_guesses(days int default 7)
returns table (game_no int, prompt_id text, guess text, matched text, n bigint)
language plpgsql stable security definer set search_path = public, auth as $$
begin
  if auth.uid() is null or not exists (select 1 from public.np_admins where user_id = auth.uid()) then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  return query
    select g.game_no, g.prompt_id, lower(g.guess), max(g.matched), count(*)
    from public.guesses g where g.at > now() - make_interval(days => greatest(1, least(days, 90)))
    group by 1, 2, 3 order by 5 desc, 1 desc limit 500;
end $$;
revoke all on function public.admin_guesses(int) from public, anon;
grant execute on function public.admin_guesses(int) to authenticated;
