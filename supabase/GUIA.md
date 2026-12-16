# Kairós · Conectar tu nube (Supabase)

Tus claves no salen de tu iPhone. Esta guía la sigues tú solo, sin pasarle datos a nadie.
Tiempo aproximado: 15 minutos. Todo es copiar y pegar.

---

## 1. Crear el proyecto (gratis)

1. Entra en **supabase.com** → *Start your project* → regístrate (con GitHub o email).
2. *New project*:
   - **Name:** `kairos`
   - **Database password:** inventa una y guárdala (no la necesitará Kairós).
   - **Region:** *Central EU (Frankfurt)*.
3. Espera 1–2 minutos a que se cree.

## 2. Crear las tablas

1. Menú izquierdo → **SQL Editor** → *New query*.
2. Abre el archivo [`schema.sql`](schema.sql), copia **todo** y pégalo.
3. Pulsa **Run**. Debe decir *Success*.

Las tablas se crean con permisos de forma que **cada usuario solo puede ver lo suyo**.

## 3. Activar el registro por email

1. **Authentication** → **Sign In / Providers** → **Email**: activado.
2. Si quieres entrar sin confirmar el email, desactiva *Confirm email*. Si lo dejas activado, al crear la cuenta te llegará un correo de confirmación.

## 4. Conectar Kairós

1. En Supabase: **Project Settings** → **API Keys** (o *Data API*).
2. Copia:
   - **Project URL** (como `https://xxxx.supabase.co`)
   - **Publishable key** (empieza por `sb_publishable_`)
3. **Nunca uses la secret key** (`sb_secret_…`). Kairós la rechaza.
4. En Kairós: **Ajustes → Nube y cuenta** → pega las dos → **Conectar**.
5. La app se recarga. Vuelve a **Ajustes → Nube y cuenta** → **Crear cuenta** (email y contraseña).

✅ Desde aquí: **copia automática** y **sincronización** entre dispositivos.

---

## 4b. Copias e historial y adjuntos

1. **SQL Editor** → *New query* → pega el archivo [`extra.sql`](extra.sql) → **Run**.
2. Esto crea el historial de copias (diaria 30 días + mensual para siempre) y la carpeta privada de adjuntos.

## 5. Funciones del servidor (avisos, calendario, Siri, Claude)

Se crean igual las cuatro. En Supabase: **Edge Functions** → **Deploy a new function** → **Via Editor**.

| Nombre de la función | Archivo a pegar |
|---|---|
| `push` | [`functions/push/index.ts`](functions/push/index.ts) |
| `ics` | [`functions/ics/index.ts`](functions/ics/index.ts) |
| `capture` | [`functions/capture/index.ts`](functions/capture/index.ts) |
| `daily` | [`functions/daily/index.ts`](functions/daily/index.ts) |
| `claude` | [`functions/claude/index.ts`](functions/claude/index.ts) |

Para cada una:
1. Escribe el nombre exacto.
2. Borra el código de ejemplo y pega el del archivo.
3. **Deploy**.
4. En los ajustes de la función (*Details*), **desactiva "Verify JWT"** en `push`, `ics`, `capture` y `daily`. En **`claude` déjalo activado**.

### Clave de Claude
**Edge Functions** → **Secrets** → *Add new secret*:
- `ANTHROPIC_API_KEY` = tu clave de la API de Claude (empieza por `sk-ant-`).
- `ALLOWED_EMAILS` = tu email (así solo tu cuenta puede usarla).

Después, en Kairós: **Ajustes → Claude → Activar**.

## 6. Avisos automáticos cada 5 minutos

1. **Integrations** → **Cron** → actívalo si lo pide.
2. *Create job*:
   - **Name:** `kairos-avisos`
   - **Schedule:** `*/5 * * * *`
   - **Type:** *Supabase Edge Function* → `push` → método **POST**.
3. Guardar.
4. Crea otro igual para los fijos y el ahorro con la app cerrada:
   - **Name:** `kairos-diario`
   - **Schedule:** `0 * * * *` (cada hora)
   - Función `daily`, método **POST**.

## 7. Activarlo en el iPhone

Kairós tiene que estar **instalado en la pantalla de inicio** (Safari → Compartir → *Añadir a pantalla de inicio*).

En **Ajustes → Nube y cuenta**:
- **Activar avisos** → acepta el permiso.
- **Preparar mi enlace personal** → **Suscribirme en Calendario**.
- **Siri:** en la app Atajos, crea un atajo nuevo:
  1. *Dictar texto*
  2. *Obtener contenido de URL*: pega la **URL** que muestra Kairós. Método **POST**, cuerpo **JSON**, con dos campos: `t` (tu enlace personal, que copias en Kairós) y `text` (el *Texto dictado*).
  3. Nómbralo **«Apunta en Kairós»**.

  Después: *"Oye Siri, apunta en Kairós"*.

## 8. Compartir con otra persona (opcional)

1. La otra persona instala Kairós, conecta **la misma nube** (misma URL y Publishable key) y crea **su propia cuenta**.
2. Tú: **Ajustes → Nube y cuenta → Compartir con otra persona → Crear**. Te sale un código.
3. La otra persona escribe ese código y pulsa **Unirme**.

Compartís la **lista de la compra** y los **gastos que marquéis como "Compartido"** en su ficha. Todo lo demás sigue siendo privado de cada uno.

---

## Si algo falla

- Mándame una **captura del error sin las claves**, o descríbemelo, y lo arreglo.
- Para desconectar: **Ajustes → Nube y cuenta → Desconectar esta nube**. Tus datos se quedan en el iPhone.
