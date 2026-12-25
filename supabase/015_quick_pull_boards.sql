-- Quick Pull scoreboard (Austin, Dec 25, 2026): signed-in players' Quick Pull scores, one per game,
-- shown on the Quick Pull section's own board (global + leagues; a game day or all-time).
create table if not exists public.qp_plays (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  game_no int not null,
  total numeric(5,1) not null,
  results jsonb not null,
  played_at timestamptz not null default now(),
  primary key (user_id, game_no)
);
alter table public.qp_plays enable row level security;
revoke all on public.qp_plays from anon, authenticated;
grant select (user_id, game_no, total, results, played_at) on public.qp_plays to authenticated;
grant insert (game_no, total, results) on public.qp_plays to authenticated;
drop policy if exists qp_plays_own_select on public.qp_plays;
create policy qp_plays_own_select on public.qp_plays for select to authenticated using (user_id = auth.uid());
drop policy if exists qp_plays_own_insert on public.qp_plays;
create policy qp_plays_own_insert on public.qp_plays for insert to authenticated with check (user_id = auth.uid());
create index if not exists qp_plays_game on public.qp_plays (game_no, total desc);

-- a saved Quick Pull must look like a real one: 5 answers, 0-150 each (to a tenth), total = their sum,
-- and not a game that hasn't come out anywhere yet
create or replace function public.np_check_qp() returns trigger language plpgsql set search_path = public as $$
declare s numeric := 0; a jsonb;
begin
  if jsonb_typeof(new.results) <> 'array' or jsonb_array_length(new.results) <> 5 then raise exception 'bad_results'; end if;
  for a in select * from jsonb_array_elements(new.results) loop
    if (a->>'pts') is null or (a->>'pts')::numeric < 0 or (a->>'pts')::numeric > 150 then raise exception 'bad_points'; end if;
    s := s + (a->>'pts')::numeric;
  end loop;
  if round(s, 1) <> round(new.total, 1) then raise exception 'bad_total'; end if;
  if new.game_no < 1 or new.game_no > ((now() at time zone 'Pacific/Kiritimati')::date - date '2026-11-26') + 1 then raise exception 'not_out_yet'; end if;
  new.user_id := auth.uid(); new.played_at := now();
  return new;
end $$;
drop trigger if exists qp_plays_check on public.qp_plays;
create trigger qp_plays_check before insert on public.qp_plays for each row execute function public.np_check_qp();

-- board for one Quick Pull game: global (on_global profiles, top 100 plus you) or a league (every member)
create or replace function public.qp_board_day(p_league uuid, p_game int)
returns table(pos int, username text, total numeric, is_me boolean)
language plpgsql stable security definer set search_path = public as $$
#variable_conflict use_column
declare me uuid := auth.uid();
begin
  if p_league is null then
    return query
      with r as (
        select (rank() over (order by q.total desc))::int as pos, pr.username, q.total, (q.user_id = me) as is_me
        from qp_plays q join profiles pr on pr.user_id = q.user_id
        where q.game_no = p_game and pr.on_global)
      select * from r where r.pos <= 100 or r.is_me order by r.pos, r.username;
  else
    if me is null or not exists (select 1 from league_members m where m.league_id = p_league and m.user_id = me) then
      raise exception 'not_member'; end if;
    return query
      select case when q.total is null then null else (rank() over (order by q.total desc nulls last))::int end,
             pr.username, q.total, (m.user_id = me)
      from league_members m join profiles pr on pr.user_id = m.user_id
      left join qp_plays q on q.user_id = m.user_id and q.game_no = p_game
      where m.league_id = p_league
      order by q.total desc nulls last, pr.username;
  end if;
end $$;

-- all-time Quick Pull board: average, games, best (global needs p_min games)
create or replace function public.qp_board_all(p_league uuid, p_min int)
returns table(pos int, username text, avg numeric, games int, best numeric, is_me boolean)
language plpgsql stable security definer set search_path = public as $$
#variable_conflict use_column
declare me uuid := auth.uid();
begin
  if p_league is not null and (me is null or not exists (select 1 from league_members m where m.league_id = p_league and m.user_id = me)) then
    raise exception 'not_member'; end if;
  return query
    with t as (
      select q.user_id, round(avg(q.total), 1) as avg, count(*)::int as games, max(q.total) as best
      from qp_plays q group by q.user_id),
    r as (
      select (rank() over (order by t.avg desc))::int as pos, pr.username, t.avg, t.games, t.best, (t.user_id = me) as is_me
      from t join profiles pr on pr.user_id = t.user_id
      where (p_league is null and pr.on_global and t.games >= greatest(p_min, 1))
         or (p_league is not null and exists (select 1 from league_members m where m.league_id = p_league and m.user_id = t.user_id)))
    select * from r where p_league is not null or r.pos <= 100 or r.is_me order by r.pos, r.username;
end $$;
revoke execute on function public.qp_board_day(uuid, int), public.qp_board_all(uuid, int) from public, anon;
grant execute on function public.qp_board_day(uuid, int), public.qp_board_all(uuid, int) to authenticated;
