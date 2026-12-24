"""Web gratuita 'Calendario fiscal 2027 para autónomos' con aviso en el calendario del móvil (.ics) -> embudo a Etsy y Gumroad.

Fechas de 2027 contrastadas el 24/12/2026 con el calendario oficial 2027 (las de enero de 2028 siguen calculadas).
Origen del cálculo inicial: reglas del Calendario del contribuyente 2026 de la AEAT
(plazos-presentacion-autoliquidaciones-domiciliacion-bancaria, página actualizada 07/10/2026)
y la regla de días inhábiles (último día inhábil -> primer día hábil siguiente).
source: https://sede.agenciatributaria.gob.es/Sede/ayuda/calendario-contribuyente/calendario-contribuyente-2026/plazos-presentacion-autoliquidaciones-domiciliacion-bancaria.html
updated_at: 2026-12-24 · reviewed_by: null · fuente oficial: https://sede.agenciatributaria.gob.es/Sede/ayuda/calendario-contribuyente/calendario-contribuyente-2027.html
"""
import datetime as dt
import hashlib
import html
import json
import os

BASE = "https://ape-autonomous.github.io/calendario-fiscal-2027/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
ETSY_AUT = "https://www.etsy.com/es/shop/OrdenEnCasa?search_query=autonomos&utm_source=web_fiscal&utm_medium=referral"
AYUDAS = "https://conchamiguel.gumroad.com/l/informe-ayudas"
AEAT = "https://sede.agenciatributaria.gob.es/Sede/ayuda/calendario-contribuyente/calendario-contribuyente-2027.html"
NOVEDADES = "https://sede.agenciatributaria.gob.es/Sede/ayuda/calendario-contribuyente/calendario-contribuyente-2027/novedades-ano.html"
REVISADO = "24/12/2026"

# Festivos nacionales 2027 y 2028 (enero) que pueden mover un plazo
FEST = {dt.date(2027, 1, 1), dt.date(2027, 1, 6), dt.date(2027, 3, 26), dt.date(2027, 5, 1), dt.date(2027, 8, 15),
        dt.date(2027, 10, 12), dt.date(2027, 11, 1), dt.date(2027, 12, 6), dt.date(2027, 12, 8), dt.date(2027, 12, 25),
        dt.date(2028, 1, 1), dt.date(2028, 1, 6)}


def habil(y, m, d):
    x = dt.date(y, m, d)
    while x.weekday() >= 5 or x in FEST:
        x += dt.timedelta(days=1)
    return x


GRUPOS = [
    ("iva", "Presento IVA (modelo 303)", "La mayoría de autónomos. No marcar si estás exento de IVA (por ejemplo, algunas actividades sanitarias o de formación)."),
    ("directa", "Estimación directa (modelo 130)", "Pago fraccionado del IRPF. Desde 2027 no estás obligado si facturaste menos de 85.000 € y tu última renta salió a devolver al menos lo adelantado; los profesionales con 70 % de ingresos con retención siguen exentos."),
    ("modulos", "Módulos (modelo 131)", "Estimación objetiva. No se presenta a la vez que el 130."),
    ("trabajadores", "Tengo trabajadores o pago a profesionales (111 y 190)", "Retenciones de nóminas y facturas de profesionales."),
    ("alquiler", "Alquilo un local u oficina (115 y 180)", "Retenciones del alquiler del local."),
    ("ue", "Compro o vendo a empresas de la UE (349)", "Operaciones intracomunitarias."),
    ("terceros", "Operaciones de más de 3.005,06 € con alguien (347)", "Declaración anual de operaciones con terceros."),
    ("reta", "Cambiar mi base de cotización (Seguridad Social)", "Hasta 6 cambios al año; cada solicitud tiene fecha límite."),
    ("todos", "Renta y avisos para todos", "Declaración de la renta y cambios de régimen."),
]

T4 = "4.º trimestre de 2026"
EV = []


def ev(fecha, grupo, titulo, detalle):
    EV.append({"f": fecha.isoformat(), "g": grupo, "t": titulo, "d": detalle})


# Enero 2027: 4.º trimestre de 2026 y resúmenes anuales
ev(habil(2027, 1, 20), "trabajadores", "Modelo 111 (retenciones)", T4 + ".")
ev(habil(2027, 1, 20), "alquiler", "Modelo 115 (retenciones del alquiler)", T4 + ".")
ev(habil(2027, 1, 30), "iva", "Modelos 303 y 390 (IVA)", T4 + " y resumen anual del IVA de 2026. El 30 de enero cae en sábado: el plazo pasa al lunes.")
ev(habil(2027, 1, 30), "directa", "Modelo 130 (IRPF, estimación directa)", T4 + ". El 30 de enero cae en sábado: el plazo pasa al lunes.")
ev(habil(2027, 1, 30), "modulos", "Modelo 131 (IRPF, módulos)", T4 + ". El 30 de enero cae en sábado: el plazo pasa al lunes.")
ev(habil(2027, 1, 30), "ue", "Modelo 349 (operaciones con la UE)", T4 + ".")
ev(habil(2027, 1, 31), "trabajadores", "Modelo 190 (resumen anual de retenciones)", "Año 2026. El 31 de enero cae en domingo: el plazo pasa al lunes.")
ev(habil(2027, 1, 31), "alquiler", "Modelo 180 (resumen anual del alquiler)", "Año 2026. El 31 de enero cae en domingo: el plazo pasa al lunes.")
ev(habil(2027, 2, 28), "terceros", "Modelo 347 (operaciones con terceros)", "Año 2026. El 28 de febrero cae en domingo: el plazo pasa al lunes.")

for (y, m, nombre) in [(2027, 4, "1.er trimestre de 2027"), (2027, 7, "2.º trimestre de 2027"), (2027, 10, "3.er trimestre de 2027")]:
    d = habil(y, m, 20)
    ev(d, "iva", "Modelo 303 (IVA)", nombre + ".")
    ev(d, "directa", "Modelo 130 (IRPF, estimación directa)", nombre + ".")
    ev(d, "modulos", "Modelo 131 (IRPF, módulos)", nombre + ".")
    ev(d, "trabajadores", "Modelo 111 (retenciones)", nombre + ".")
    ev(d, "alquiler", "Modelo 115 (retenciones del alquiler)", nombre + ".")
    ev(d, "ue", "Modelo 349 (operaciones con la UE)", nombre + ".")

ev(habil(2027, 6, 30), "todos", "Fin de la campaña de la Renta 2026", "Modelo 100. Del 6 de abril al 30 de junio. Si sale a pagar y lo domicilias, hasta el 25 de junio.")
ev(dt.date(2027, 12, 31), "todos", "Último día para renunciar a módulos o al régimen simplificado para 2028", "Modelo 036 o 037, durante diciembre. Solo si quieres cambiar de régimen el año que viene.")

# Enero 2028: 4.º trimestre de 2027
T4b = "4.º trimestre de 2027"
ev(habil(2028, 1, 20), "trabajadores", "Modelo 111 (retenciones)", T4b + ".")
ev(habil(2028, 1, 20), "alquiler", "Modelo 115 (retenciones del alquiler)", T4b + ".")
for g, t in [("iva", "Modelos 303 y 390 (IVA)"), ("directa", "Modelo 130 (IRPF, estimación directa)"),
             ("modulos", "Modelo 131 (IRPF, módulos)"), ("ue", "Modelo 349 (operaciones con la UE)")]:
    ev(habil(2028, 1, 30), g, t, T4b + ". El 30 de enero de 2028 cae en domingo: el plazo pasa al lunes.")

# Seguridad Social (RETA): solicitudes de cambio de base, art. 308 LGSS tras el RDL 13/2022
for (y, m, d, efecto) in [(2027, 2, 28, "1 de marzo"), (2027, 4, 30, "1 de mayo"), (2027, 6, 30, "1 de julio"),
                          (2027, 8, 31, "1 de septiembre"), (2027, 10, 31, "1 de noviembre"), (2027, 12, 31, "1 de enero de 2028")]:
    ev(dt.date(y, m, d), "reta", "Último día para pedir el cambio de base de cotización",
       f"Con efectos del {efecto}. Se pide en Import@ss (Seguridad Social).")

ev(dt.date(2027, 3, 31), "todos", "Marzo: plazo para acogerte en 2027 a las novedades de IVA anual o del 130",
   "Modelo 036, durante marzo de 2027. Solo si quieres el régimen anual de IVA para pequeños empresarios o el nuevo cálculo del pago fraccionado.")

EV.sort(key=lambda e: (e["f"], e["g"]))

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
DSEM = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def ics(eventos, nombre):
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//OrdenEnCasa//Calendario fiscal 2027//ES", "CALSCALE:GREGORIAN",
         "METHOD:PUBLISH", f"X-WR-CALNAME:{nombre}", "X-WR-TIMEZONE:Europe/Madrid", "REFRESH-INTERVAL;VALUE=DURATION:P1D"]
    stamp = "20261224T220000Z"
    for i, e in enumerate(eventos):
        f = dt.date.fromisoformat(e["f"])
        uid = f"{e['f']}-{e['g']}-{hashlib.md5(e['t'].encode()).hexdigest()[:8]}@calendario-fiscal-2027"
        desc = (e["d"] + " Revisada el " + REVISADO + "; calendario oficial en la web de la AEAT. " + BASE).replace(",", "\\,").replace(";", "\\;")
        L += ["BEGIN:VEVENT", f"UID:{uid}", f"DTSTAMP:{stamp}", f"DTSTART;VALUE=DATE:{f:%Y%m%d}",
              f"DTEND;VALUE=DATE:{(f + dt.timedelta(days=1)):%Y%m%d}", f"SUMMARY:{e['t'].replace(',', chr(92) + ',')}",
              f"DESCRIPTION:{desc}", "TRANSP:TRANSPARENT",
              "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:Plazo fiscal en 7 días", "TRIGGER:-P7D", "END:VALARM",
              "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:Plazo fiscal en 2 días", "TRIGGER:-P2D", "END:VALARM",
              "END:VEVENT"]
    L.append("END:VCALENDAR")
    out = []
    for line in L:  # plegado a 75 octetos (RFC 5545)
        b = line.encode("utf-8")
        while len(b) > 75:
            cut = 75
            while (b[cut] & 0xC0) == 0x80:
                cut -= 1
            out.append(b[:cut].decode("utf-8"))
            b = b" " + b[cut:]
        out.append(b.decode("utf-8"))
    return "\r\n".join(out) + "\r\n"


CSS = """*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1f2937;background:#f7f9fc;line-height:1.5}
header{background:#1e3a8a;color:#fff;padding:20px 16px}header p{margin:4px 0 0;color:#dbeafe}h1{margin:0;font-size:1.65rem}main{max-width:960px;margin:0 auto;padding:16px}
.box{background:#fff;border:1px solid #dbe3f0;border-radius:14px;padding:14px 16px;margin:14px 0}label{display:block;padding:6px 0;cursor:pointer}label small{display:block;color:#6b7280;margin-left:26px}
.btn{display:inline-block;background:#1e3a8a;color:#fff;padding:10px 16px;border-radius:10px;text-decoration:none;font-weight:700;border:0;font-size:1rem;cursor:pointer;margin:4px 6px 4px 0}
.btn.alt{background:#fff;color:#1e3a8a;border:2px solid #1e3a8a}.cta{background:#fef3c7;border:2px solid #1e3a8a;border-radius:14px;padding:14px 16px;margin:16px 0}
table{border-collapse:collapse;width:100%;background:#fff}td,th{border-bottom:1px solid #e5e7eb;padding:8px;text-align:left;vertical-align:top}th{background:#e0e7ff}
td.f{white-space:nowrap;font-weight:700;color:#1e3a8a}.prox{background:#fef9c3}.aviso{font-size:.9rem;color:#92400e;background:#fffbeb;border-left:4px solid #f59e0b;padding:8px 12px;border-radius:6px}
footer{max-width:960px;margin:20px auto;padding:16px;font-size:.85rem;color:#6b7280}h2{color:#1e3a8a;margin-top:26px}"""


def fecha_larga(iso):
    f = dt.date.fromisoformat(iso)
    return f"{DSEM[f.weekday()]} {f.day} de {MESES[f.month - 1]} de {f.year}"


def build():
    os.makedirs(os.path.join(OUT, "ics"), exist_ok=True)
    nombres = {g: n for g, n, _ in GRUPOS}
    for g, n, _ in GRUPOS:
        sel = [e for e in EV if e["g"] == g]
        open(os.path.join(OUT, "ics", f"{g}.ics"), "w", encoding="utf-8", newline="").write(ics(sel, f"Plazos 2027 · {n}"))
    open(os.path.join(OUT, "ics", "completo.ics"), "w", encoding="utf-8", newline="").write(ics(EV, "Calendario fiscal 2027 autónomos"))

    filas = "".join(f'<tr data-g="{e["g"]}" data-f="{e["f"]}"><td class="f">{fecha_larga(e["f"])}</td><td><b>{html.escape(e["t"])}</b><br>'
                    f'<span style="color:#6b7280">{html.escape(e["d"])}</span></td></tr>' for e in EV)
    checks = "".join(f'<label><input type="checkbox" value="{g}" {"checked" if g in ("iva", "directa", "todos") else ""}> {html.escape(n)}'
                     f'<small>{html.escape(s)}</small></label>' for g, n, s in GRUPOS)
    subs = "".join(f'<li>{html.escape(n)}: <a href="https://calendar.google.com/calendar/r?cid={BASE.replace("https://", "webcal://")}ics/{g}.ics">Google Calendar</a> · '
                   f'<a href="{BASE.replace("https://", "webcal://")}ics/{g}.ics">iPhone / Outlook</a></li>' for g, n, _ in GRUPOS)
    datos = json.dumps(EV, ensure_ascii=False)
    faq = [
        ("¿Cuándo se presenta el modelo 303 del cuarto trimestre de 2026?", f"Hasta el {fecha_larga(habil(2027, 1, 30).isoformat())}, porque el 30 de enero de 2027 cae en sábado y el plazo pasa al siguiente día hábil. Si lo pagas domiciliado, el plazo de domiciliación acaba unos días antes."),
        ("¿Cuándo se presentan los trimestres de 2027?", "Del 1 al 20 de abril, del 1 al 20 de julio y del 1 al 20 de octubre de 2027 el primer, segundo y tercer trimestre; el cuarto, en enero de 2028."),
        ("¿El calendario es oficial?", f"No es una página de la Agencia Tributaria. Las fechas de 2027 se contrastaron el {REVISADO} con su calendario oficial; las de enero de 2028 son calculadas. Si te suscribes, tu calendario se actualiza solo si algo cambia."),
        ("¿Me avisa antes del plazo?", "Sí. Cada plazo lleva dos avisos: 7 días antes (te da margen si pagas domiciliado) y 2 días antes."),
    ]
    faq_html = "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in faq)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False)

    page = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Calendario fiscal 2027 para autónomos: plazos 303, 130, 111 y aviso en tu móvil</title>
<meta name="description" content="Todos los plazos de Hacienda de 2027 para autónomos (303, 130, 131, 111, 115, 349, 347, renta) según tu caso, con aviso automático en Google Calendar o iPhone 7 y 2 días antes. Gratis.">
<link rel="canonical" href="{BASE}"><style>{CSS}</style><script type="application/ld+json">{faq_ld}</script></head><body>
<header><h1>Calendario fiscal 2027 para autónomos</h1><p>Marca tu caso, mira tus plazos y añádelos a tu calendario con aviso 7 y 2 días antes. Gratis y sin registro.</p></header>
<main>
<p class="aviso">Fechas revisadas el {REVISADO} (si el último día es sábado, domingo o festivo, el plazo pasa al siguiente día hábil). Las de 2027 están contrastadas con el <a href="{AEAT}">calendario oficial de la AEAT</a>; las de enero de 2028 son calculadas. No es asesoramiento fiscal.</p>
<div class="box" style="border:2px solid #f59e0b"><b>Novedad 2027: puede que ya no tengas que presentar el modelo 130.</b> <a href="{BASE}modelo-130-2027-quien-deja-de-presentarlo/">Mira si te afecta</a>.</div>
<div class="box"><b>1. ¿Qué presentas?</b>{checks}</div>
<div class="box"><b>2. Llévatelo a tu calendario</b><br>
<button class="btn" id="dl">Descargar mis plazos (.ics)</button> <span style="color:#6b7280">Ábrelo en el móvil o el ordenador y se añaden a tu calendario.</span>
<p style="margin:10px 0 4px"><b>O suscríbete</b> (recomendado: si cambia alguna fecha, tu calendario se actualiza solo):</p><ul>{subs}</ul></div>
<div class="cta"><b>¿Llevas tus facturas en un Excel desordenado?</b> Plantilla de facturación para autónomos 2027 (Excel y Google Sheets): facturas con IVA e IRPF calculados y resumen por trimestre con lo que tienes que poner en el 303 y el 130.<br>
<a class="btn" href="{ETSY_AUT}">Ver plantillas para autónomos</a></div>
<h2>Tus plazos de 2027</h2><p id="n"></p>
<table><thead><tr><th>Hasta el</th><th>Qué presentar</th></tr></thead><tbody id="tb">{filas}</tbody></table>
<div class="cta" style="background:#e0e7ff"><b>¿Hay ayudas para tu actividad?</b> Te mandamos en 48 h un informe con las subvenciones abiertas para tu actividad y tu comunidad, sacadas de la base de datos oficial (BDNS). Si no encontramos ninguna, te devolvemos el dinero.<br><a class="btn" href="{AYUDAS}">Pedir el informe (19 €)</a></div>
<h2>Preguntas frecuentes</h2>{faq_html}
<h2>Respuestas rápidas</h2><ul>{"".join(f'<li><a href="{BASE}{s}/">{html.escape(h)}</a></li>' for s, _, h, _, _ in LANDINGS)}</ul>
</main>
<footer>Fechas de 2027 contrastadas el {REVISADO} con el calendario del contribuyente 2027 de la AEAT; cambio de base de cotización según el art. 308 de la Ley General de la Seguridad Social.
No sustituye al calendario oficial ni a tu gestoría. Página hecha con ayuda de inteligencia artificial y revisada a mano. Herramienta gratuita de OrdenEnCasa.</footer>
<script>
const EV={datos};
const box=[...document.querySelectorAll('input[type=checkbox]')];
const hoy=new Date().toISOString().slice(0,10);
function sel(){{return box.filter(b=>b.checked).map(b=>b.value)}}
function pinta(){{const s=sel();let n=0,p=false;document.querySelectorAll('#tb tr').forEach(tr=>{{const ok=s.includes(tr.dataset.g);tr.style.display=ok?'':'none';tr.classList.remove('prox');if(ok){{n++;if(!p&&tr.dataset.f>=hoy){{tr.classList.add('prox');p=true}}}}}});
document.getElementById('n').textContent=n+' plazos para tu caso. El próximo está resaltado.';localStorage.setItem('cf27',JSON.stringify(s))}}
const g=localStorage.getItem('cf27');if(g){{const s=JSON.parse(g);box.forEach(b=>b.checked=s.includes(b.value))}}
box.forEach(b=>b.addEventListener('change',pinta));pinta();
function esc(t){{return t.replace(/\\\\/g,'\\\\\\\\').replace(/,/g,'\\\\,').replace(/;/g,'\\\\;')}}
document.getElementById('dl').onclick=()=>{{const s=sel();const L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//OrdenEnCasa//Calendario fiscal 2027//ES','X-WR-CALNAME:Mis plazos fiscales 2027'];
EV.filter(e=>s.includes(e.g)).forEach((e,i)=>{{const f=e.f.replace(/-/g,'');const d=new Date(e.f+'T12:00:00');d.setDate(d.getDate()+1);const f2=d.toISOString().slice(0,10).replace(/-/g,'');
L.push('BEGIN:VEVENT','UID:'+f+'-'+e.g+'-'+i+'@calendario-fiscal-2027','DTSTAMP:20261224T220000Z','DTSTART;VALUE=DATE:'+f,'DTEND;VALUE=DATE:'+f2,'SUMMARY:'+esc(e.t),'DESCRIPTION:'+esc(e.d+' Compruébalo en la AEAT.'),
'BEGIN:VALARM','ACTION:DISPLAY','DESCRIPTION:Plazo fiscal en 7 días','TRIGGER:-P7D','END:VALARM','BEGIN:VALARM','ACTION:DISPLAY','DESCRIPTION:Plazo fiscal en 2 días','TRIGGER:-P2D','END:VALARM','END:VEVENT')}});
L.push('END:VCALENDAR');const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([L.join('\\r\\n')],{{type:'text/calendar'}}));a.download='plazos-fiscales-2027.ics';a.click()}};
</script></body></html>"""
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)
    urls = [BASE] + landings()
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{u}</loc><lastmod>2026-12-24</lastmod></url>" for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    with open(os.path.join(OUT, "..", "resumen.txt"), "w", encoding="utf-8") as fh:
        for e in EV:
            fh.write(f"{e['f']} {e['g']:12} {e['t']}\n")
    print(len(EV), "eventos")


LANDINGS = [
    ("modelo-130-2027-quien-deja-de-presentarlo", ["directa"],
     "Modelo 130 en 2027: quién deja de presentarlo",
     "Desde el 1 de enero de 2027 no estás obligado si en tu última declaración de la renta tu cifra de negocios fue inferior a 85.000 € y la cuota diferencial salió negativa (a devolver) por un importe igual o mayor que los pagos fraccionados que hiciste por la actividad.",
     "Si sigues obligado y facturaste menos de 250.000 €, el porcentaje baja del 20 % al 19 %. Se mantiene la exención de los profesionales con al menos el 70 % de ingresos con retención. El 4.º trimestre de 2026 (hasta el 1 de febrero de 2027) es anterior al cambio. Confírmalo con tu gestoría. Fuente: novedades del calendario del contribuyente 2027 de la AEAT."),
    ("plazo-modelo-303-cuarto-trimestre-2026", ["iva"],
     "Plazo del modelo 303 del cuarto trimestre de 2026",
     f"Hasta el {fecha_larga(habil(2027, 1, 30).isoformat())}. El plazo normal acaba el 30 de enero, pero en 2027 cae en sábado y pasa al siguiente día hábil. En el mismo plazo va el modelo 390, el resumen anual del IVA.",
     "Si pagas domiciliando el cargo en el banco, el plazo para domiciliar acaba unos días antes (para el cuarto trimestre de 2026, el 27 de enero de 2027). Si te sale a devolver o a compensar, también lo presentas en este plazo."),
    ("plazo-modelo-130-cuarto-trimestre-2026", ["directa", "modulos"],
     "Plazo del modelo 130 (y 131) del cuarto trimestre de 2026",
     f"Hasta el {fecha_larga(habil(2027, 1, 30).isoformat())}, porque el 30 de enero de 2027 es sábado. El 131 (módulos) tiene el mismo plazo.",
     "El 130 es el pago fraccionado del IRPF de los autónomos en estimación directa. Si en 2026 más del 70 % de tus ingresos llevaron retención, normalmente no tienes que presentarlo."),
    ("modelo-347-2026-plazo", ["terceros"],
     "Plazo del modelo 347 de 2026",
     f"Hasta el {fecha_larga(habil(2027, 2, 28).isoformat())}. El plazo es el mes de febrero, y el 28 de febrero de 2027 cae en domingo.",
     "El 347 recoge las operaciones de más de 3.005,06 € (IVA incluido) en el año con un mismo cliente o proveedor. Las que ya van en otros modelos, como las del 349 o las que llevan retención, normalmente no se incluyen."),
    ("modelos-190-180-2026-plazo", ["trabajadores", "alquiler"],
     "Plazo de los modelos 190 y 180 de 2026",
     f"Hasta el {fecha_larga(habil(2027, 1, 31).isoformat())}, porque el 31 de enero de 2027 es domingo. El 111 y el 115 del cuarto trimestre vencen antes: el {fecha_larga(habil(2027, 1, 20).isoformat())}.",
     "El 190 resume las retenciones del año (nóminas y facturas de profesionales) y el 180 las del alquiler del local. Los dos son informativos: no se paga nada con ellos."),
    ("cambio-base-cotizacion-autonomos-2027", ["reta"],
     "Cambiar la base de cotización de autónomos en 2027: fechas",
     "Puedes cambiarla hasta seis veces al año. Si lo pides hasta el 28 de febrero, se aplica desde el 1 de marzo; hasta el 30 de abril, desde el 1 de mayo; y así cada dos meses, hasta el 31 de diciembre para el 1 de enero de 2028.",
     "Se solicita en Import@ss, en la web de la Seguridad Social. Sirve para ajustar la cuota a lo que de verdad prevés ganar y evitar una regularización grande después."),
    ("fechas-trimestres-autonomos-2027", ["iva", "directa"],
     "Fechas de los trimestres de autónomos en 2027",
     "Primer trimestre: del 1 al 20 de abril. Segundo: del 1 al 20 de julio. Tercero: del 1 al 20 de octubre. El cuarto de 2027 se presenta en enero de 2028 (hasta el lunes 31 de enero, porque el 30 es domingo).",
     "El cuarto trimestre de 2026 se presenta hasta el lunes 1 de febrero de 2027. Si domicilias el pago, el plazo para domiciliar acaba unos 5 días antes."),
]


def landings():
    urls = []
    for slug_, grupos, h1, resp, extra in LANDINGS:
        filas = "".join(f'<tr><td class="f">{fecha_larga(e["f"])}</td><td><b>{html.escape(e["t"])}</b><br><span style="color:#6b7280">{html.escape(e["d"])}</span></td></tr>'
                        for e in EV if e["g"] in grupos)
        subs = "".join(f'<a class="btn" href="https://calendar.google.com/calendar/r?cid={BASE.replace("https://", "webcal://")}ics/{g}.ics">Añadir a Google Calendar</a>'
                       f'<a class="btn alt" href="{BASE.replace("https://", "webcal://")}ics/{g}.ics">iPhone / Outlook</a>' for g in grupos[:1])
        ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": h1 + "?", "acceptedAnswer": {"@type": "Answer", "text": resp}}]}, ensure_ascii=False)
        pg = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(h1)}</title><meta name="description" content="{html.escape(resp[:155])}"><link rel="canonical" href="{BASE}{slug_}/">
<style>{CSS}</style><script type="application/ld+json">{ld}</script></head><body>
<header><h1>{html.escape(h1)}</h1><p>Respuesta corta, fechas de todo 2027 y aviso en tu móvil.</p></header><main>
<div class="box" style="border:2px solid #1e3a8a"><b>Respuesta:</b> {html.escape(resp)}</div>
<p>{html.escape(extra)}</p><p><a href="{NOVEDADES}">Novedades oficiales de 2027 en la AEAT</a></p>
<p class="aviso">Fechas revisadas el {REVISADO} con el <a href="{AEAT}">calendario oficial de la AEAT</a> (las de enero de 2028 son calculadas). No es asesoramiento fiscal.</p>
<div class="box"><b>Que no se te pase:</b> añade estas fechas a tu calendario con aviso 7 y 2 días antes.<br>{subs}
<br><a href="{BASE}">O elige tu caso completo (303, 130, 111, 115, 349, 347, renta…)</a></div>
<h2>Todas las fechas de 2027</h2><table><thead><tr><th>Hasta el</th><th>Qué presentar</th></tr></thead><tbody>{filas}</tbody></table>
<div class="cta"><b>Para preparar el trimestre en minutos:</b> plantilla de facturación para autónomos 2027 (Excel y Google Sheets) con IVA e IRPF calculados y resumen por trimestre.<br>
<a class="btn" href="{ETSY_AUT}">Ver plantillas para autónomos</a></div>
</main><footer>Página hecha con ayuda de inteligencia artificial y revisada a mano. Herramienta gratuita de OrdenEnCasa · <a href="{BASE}">Calendario fiscal 2027</a></footer></body></html>"""
        os.makedirs(os.path.join(OUT, slug_), exist_ok=True)
        open(os.path.join(OUT, slug_, "index.html"), "w", encoding="utf-8").write(pg)
        urls.append(f"{BASE}{slug_}/")
    return urls


if __name__ == "__main__":
    build()
