-- Kairós · esquema de Supabase
-- Pega TODO este archivo en Supabase → SQL Editor → New query → Run.
-- Se puede ejecutar varias veces sin romper nada.

-- 1) Tus datos (cada fila es un nodo de Kairós)
create table if not exists public.nodes (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  id text not null,
  data jsonb not null default '{}'::jsonb,
  upd bigint not null default 0,
  deleted boolean not null default false,
  primary key (user_id, id)
);
create index if not exists nodes_upd on public.nodes (user_id, upd);
alter table public.nodes enable row level security;
drop policy if exists "nodes propios" on public.nodes;
create policy "nodes propios" on public.nodes for all
  using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- 2) Token personal (para el calendario del iPhone y Siri). Solo tú lo ves.
create table if not exists public.tokens (
  user_id uuid primary key default auth.uid() references auth.users(id) on delete cascade,
  token text not null unique default replace(gen_random_uuid()::text || gen_random_uuid()::text, '-', ''),
  tz text not null default 'Europe/Rome'
);
alter table public.tokens enable row level security;
drop policy if exists "token propio" on public.tokens;
create policy "token propio" on public.tokens for all
  using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- 3) Suscripciones a notificaciones (una por dispositivo)
create table if not exists public.push_subs (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  endpoint text not null,
  sub jsonb not null,
  tz text not null default 'Europe/Rome',
  created_at timestamptz not null default now(),
  primary key (user_id, endpoint)
);
alter table public.push_subs enable row level security;
drop policy if exists "subs propias" on public.push_subs;
create policy "subs propias" on public.push_subs for all
  using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- 4) Uso interno de las funciones (nadie más puede leerlo)
create table if not exists public.push_log (
  user_id uuid not null,
  k text not null,
  at timestamptz not null default now(),
  primary key (user_id, k)
);
alter table public.push_log enable row level security;

create table if not exists public.app_keys (
  name text primary key,
  value text not null
);
alter table public.app_keys enable row level security;

-- 5) Compartir con otra persona (lista de la compra y gastos marcados como compartidos)
create table if not exists public.spaces (
  id uuid primary key default gen_random_uuid(),
  code text not null unique default upper(substr(replace(gen_random_uuid()::text, '-', ''), 1, 8)),
  created_by uuid not null default auth.uid() references auth.users(id) on delete cascade,
  created_at timestamptz not null default now()
);
create table if not exists public.space_members (
  space_id uuid not null references public.spaces(id) on delete cascade,
  user_id uuid not null references auth.users(id) on delete cascade,
  primary key (space_id, user_id)
);
create table if not exists public.shared_nodes (
  space_id uuid not null references public.spaces(id) on delete cascade,
  id text not null,
  data jsonb not null default '{}'::jsonb,
  upd bigint not null default 0,
  deleted boolean not null default false,
  primary key (space_id, id)
);
create index if not exists shared_upd on public.shared_nodes (space_id, upd);
alter table public.spaces enable row level security;
alter table public.space_members enable row level security;
alter table public.shared_nodes enable row level security;

create or replace function public.is_member(s uuid) returns boolean
language sql security definer stable set search_path = public as
$$ select exists(select 1 from space_members where space_id = s and user_id = auth.uid()) $$;

drop policy if exists "ver mis espacios" on public.spaces;
create policy "ver mis espacios" on public.spaces for select using (public.is_member(id));
drop policy if exists "ver miembros" on public.space_members;
create policy "ver miembros" on public.space_members for select using (public.is_member(space_id));
drop policy if exists "salir" on public.space_members;
create policy "salir" on public.space_members for delete using (user_id = auth.uid());
drop policy if exists "nodos compartidos" on public.shared_nodes;
create policy "nodos compartidos" on public.shared_nodes for all
  using (public.is_member(space_id)) with check (public.is_member(space_id));

create or replace function public.create_space() returns table(id uuid, code text)
language plpgsql security definer set search_path = public as $$
declare s spaces;
begin
  insert into spaces default values returning * into s;
  insert into space_members(space_id, user_id) values (s.id, auth.uid());
  return query select s.id, s.code;
end $$;

create or replace function public.join_space(c text) returns table(id uuid, code text)
language plpgsql security definer set search_path = public as $$
declare s spaces;
begin
  select * into s from spaces where spaces.code = upper(trim(c));
  if s.id is null then raise exception 'Código no válido'; end if;
  insert into space_members(space_id, user_id) values (s.id, auth.uid()) on conflict do nothing;
  return query select s.id, s.code;
end $$;
grant execute on function public.create_space() to authenticated;
grant execute on function public.join_space(text) to authenticated;

-- Permisos para la app (las reglas RLS de arriba siguen limitando a cada usuario a lo suyo)
grant usage on schema public to anon, authenticated;
grant select, insert, update, delete on public.nodes, public.tokens, public.push_subs, public.spaces, public.space_members, public.shared_nodes to authenticated;
