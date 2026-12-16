-- Kairós · extra: historial de copias (30 días) y adjuntos
-- Pégalo en SQL Editor → New query → Run (es seguro ejecutarlo más de una vez).

create table if not exists public.snapshots (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  kind text not null default 'd',  -- d = diaria (30 días) · m = mensual (se guarda siempre) · r = antes de restaurar
  day date not null,
  n int not null default 0,
  data jsonb not null,
  created timestamptz not null default now(),
  primary key (user_id, kind, day)
);
alter table public.snapshots enable row level security;
drop policy if exists "mis copias" on public.snapshots;
create policy "mis copias" on public.snapshots for all using (user_id = auth.uid()) with check (user_id = auth.uid());
grant select, insert, update, delete on public.snapshots to authenticated;

-- Adjuntos: carpeta privada; cada usuario solo ve su carpeta (empieza por su id)
insert into storage.buckets (id, name, public, file_size_limit)
values ('adjuntos', 'adjuntos', false, 15728640)
on conflict (id) do nothing;
drop policy if exists "adjuntos propios ver" on storage.objects;
create policy "adjuntos propios ver" on storage.objects for select to authenticated
  using (bucket_id = 'adjuntos' and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists "adjuntos propios subir" on storage.objects;
create policy "adjuntos propios subir" on storage.objects for insert to authenticated
  with check (bucket_id = 'adjuntos' and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists "adjuntos propios borrar" on storage.objects;
create policy "adjuntos propios borrar" on storage.objects for delete to authenticated
  using (bucket_id = 'adjuntos' and (storage.foldername(name))[1] = auth.uid()::text);
