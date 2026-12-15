// Kairós · calendario para el iPhone (suscripción .ics)
// Despliega en Supabase → Edge Functions → Deploy a new function → nombre: ics
// Marca "Verify JWT" en OFF para esta función (el acceso va con tu token personal).
import { createClient } from "npm:@supabase/supabase-js@2";

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const esc = (s: string) => String(s || "").replace(/@\{[\w-]+\}/g, "").replace(/[\;,]/g, (m) => "\\" + m).replace(/\n/g, "\\n");
const dt = (d: string, h: string) => d.replace(/-/g, "") + "T" + h.replace(":", "") + "00";
const plusMin = (h: string, m: number) => { const [a, b] = h.split(":").map(Number); const t = Math.min(a * 60 + b + m, 23 * 60 + 59); return String(Math.floor(t / 60)).padStart(2, "0") + ":" + String(t % 60).padStart(2, "0"); };

Deno.serve(async (req) => {
  const t = new URL(req.url).searchParams.get("t") || "";
  if (t.length < 20) return new Response("Falta el token", { status: 401 });
  const { data: tk } = await db.from("tokens").select("user_id,tz").eq("token", t).maybeSingle();
  if (!tk) return new Response("Token no válido", { status: 401 });
  const from = new Date(Date.now() - 30 * 864e5).toISOString().slice(0, 10);
  const { data: rows } = await db.from("nodes").select("data").eq("user_id", tk.user_id).eq("deleted", false);
  const L = (rows || []).map((r: any) => r.data).filter((n: any) =>
    n && n.fecha && n.fecha >= from && n.estado !== "archivo" &&
    (["turno", "cita", "bloque"].includes(n.tipo) || (n.tipo === "tarea" && n.hora && n.estado !== "hecho")));
  const tz = tk.tz || "Europe/Rome";
  const ev = L.map((n: any) => {
    const tit = n.tipo === "turno" ? (n.text && n.text !== "Turno" ? "Turno: " + n.text : "Turno") : String(n.text || "");
    const lines = ["BEGIN:VEVENT", "UID:" + n.id + "@kairos", "DTSTAMP:" + new Date().toISOString().replace(/[-:]/g, "").slice(0, 15) + "Z", "SUMMARY:" + esc(tit)];
    if (n.hora) {
      lines.push("DTSTART;TZID=" + tz + ":" + dt(n.fecha, n.hora));
      lines.push("DTEND;TZID=" + tz + ":" + dt(n.fecha, n.fin && n.fin > n.hora ? n.fin : plusMin(n.hora, +n.tiempo || 60)));
    } else {
      lines.push("DTSTART;VALUE=DATE:" + n.fecha.replace(/-/g, ""));
    }
    if (n.lugar) lines.push("LOCATION:" + esc(n.lugar));
    lines.push("END:VEVENT");
    return lines.join("\r\n");
  });
  const body = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Kairos//ES", "CALSCALE:GREGORIAN", "X-WR-CALNAME:Kairós", "X-WR-TIMEZONE:" + tz, "REFRESH-INTERVAL;VALUE=DURATION:PT1H", ...ev, "END:VCALENDAR"].join("\r\n");
  return new Response(body, { headers: { "Content-Type": "text/calendar; charset=utf-8", "Cache-Control": "no-cache" } });
});
