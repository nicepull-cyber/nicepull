-- np_game_pulse(game): anonymous crowd numbers for one game, shown to players after they answer (Nov 29, 2026).
-- Totals of every finished game and how many finishes named each answer, per prompt position.
-- Reads public.finishes (no user ids, no personal data) and only for games that are already out.
create or replace function public.np_game_pulse(p_game int)
 returns jsonb
 language sql
 stable
 security definer
 set search_path = public
as $function$
  select case
    when p_game is null or p_game < 0
      or p_game > ((now() at time zone 'Pacific/Kiritimati')::date - date '2026-11-26') + 1 then null
    else jsonb_build_object(
      'players', (select count(*) from public.finishes where game_no = p_game),
      'totals',  (select coalesce(jsonb_agg(total order by total), '[]'::jsonb) from public.finishes where game_no = p_game),
      'answers', (select coalesce(jsonb_agg(jsonb_build_object('k', k, 'q', q, 'name', name, 'c', c)), '[]'::jsonb) from (
          select e.k::int as k, e.x->>'q' as q, e.x->>'name' as name, count(*) as c
            from public.finishes f, jsonb_array_elements(f.results) with ordinality as e(x, k)
           where f.game_no = p_game and coalesce((e.x->>'t')::int, -1) >= 0
           group by 1, 2, 3) a)
    ) end;
$function$;

revoke all on function public.np_game_pulse(int) from public;
grant execute on function public.np_game_pulse(int) to anon, authenticated;
