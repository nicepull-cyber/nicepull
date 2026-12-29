-- Right-answer text log (Austin, Dec 28, 2026): what people type when it counts, so one-word answers ("Smith") can be counted.
-- Same rules as 013_guesses: no user id, IP, device id or cookie; insert-only from the site. Kept apart from guesses, which is wrong answers only.
create table if not exists public.right_guesses (
  id bigint generated always as identity primary key,
  game_no int not null check (game_no >= 0),
  prompt_id text not null check (char_length(prompt_id) between 1 and 60),
  guess text not null check (char_length(guess) between 1 and 40),
  matched text check (char_length(matched) <= 80),
  how text check (char_length(how) <= 20),
  tier smallint check (tier between 0 and 5),
  at timestamptz not null default now()
);
alter table public.right_guesses enable row level security;
revoke all on public.right_guesses from anon, authenticated;
grant insert (game_no, prompt_id, guess, matched, how, tier) on public.right_guesses to anon, authenticated;
drop policy if exists right_guesses_insert on public.right_guesses;
create policy right_guesses_insert on public.right_guesses for insert to anon, authenticated with check (true);
drop trigger if exists right_guesses_check on public.right_guesses;
create trigger right_guesses_check before insert on public.right_guesses for each row execute function public.np_guess_check();
create index if not exists right_guesses_prompt_idx on public.right_guesses (prompt_id, game_no);
create index if not exists right_guesses_at_idx on public.right_guesses (at);
