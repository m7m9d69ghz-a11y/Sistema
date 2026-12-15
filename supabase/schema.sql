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
  token text not null unique default encode(gen_random_bytes(24), 'hex'),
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
