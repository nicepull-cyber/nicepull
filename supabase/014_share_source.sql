-- Share-link tagging (Austin, Dec 25, 2026): which finished games came from someone arriving on a shared link.
-- The site adds ?s=sh to main-game shares and ?s=qs to Quick Pull shares; a visitor who arrives that way
-- sends the tag with the games they finish in that visit. No account, device or IP: just the 2-letter tag.
alter table public.finishes add column if not exists src text check (src is null or src ~ '^[a-z]{1,8}$');
alter table public.bonus_finishes add column if not exists src text check (src is null or src ~ '^[a-z]{1,8}$');
grant insert (src) on public.finishes to anon, authenticated;
grant insert (src) on public.bonus_finishes to anon, authenticated;
