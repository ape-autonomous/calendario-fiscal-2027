"""Parche único (24/12/2026): contraste con el calendario oficial 2027 de la AEAT y novedades del modelo 130."""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_site.py")
s = open(P, encoding="utf-8").read()
CAL = "https://sede.agenciatributaria.gob.es/Sede/ayuda/calendario-contribuyente/calendario-contribuyente-2027"


def c(viejo, nuevo):
    global s
    assert viejo in s, viejo[:60]
    s = s.replace(viejo, nuevo)


c('Fechas: calculadas con las reglas', 'Fechas de 2027 contrastadas el 24/12/2026 con el calendario oficial 2027 (las de enero de 2028 siguen calculadas).\nOrigen del cálculo inicial: reglas')
c('updated_at: 2026-12-07 · reviewed_by: null  (el calendario oficial 2027 de la AEAT aún no estaba publicado)',
  f'updated_at: 2026-12-24 · reviewed_by: null · fuente oficial: {CAL}.html')
c('AEAT = "https://sede.agenciatributaria.gob.es/Sede/ayuda/calendario-contribuyente.html"',
  f'AEAT = "{CAL}.html"\nNOVEDADES = "{CAL}/novedades-ano.html"')
c('REVISADO = "07/12/2026"', 'REVISADO = "24/12/2026"')
c('Si sale a pagar y lo domicilias, el plazo acaba unos días antes (en 2026 fue el 25 de junio). La AEAT anuncia la fecha de inicio, normalmente a primeros de abril.',
  'Del 6 de abril al 30 de junio. Si sale a pagar y lo domicilias, hasta el 25 de junio.')
c('EV.sort(key=', 'ev(dt.date(2027, 3, 31), "todos", "Marzo: plazo para acogerte en 2027 a las novedades de IVA anual o del 130",\n'
  '   "Modelo 036, durante marzo de 2027. Solo si quieres el régimen anual de IVA para pequeños empresarios o el nuevo cálculo del pago fraccionado.")\n\nEV.sort(key=')
c('"Pago fraccionado del IRPF. Si más del 70 % de tus ingresos llevan retención, normalmente no lo presentas."',
  '"Pago fraccionado del IRPF. Desde 2027 no estás obligado si facturaste menos de 85.000 € y tu última renta salió a devolver al menos lo adelantado; los profesionales con 70 % de ingresos con retención siguen exentos."')
c('El calendario oficial de 2027 aún no está publicado: compruébalas en el <a href="{AEAT}">calendario del contribuyente de la AEAT</a>. No es asesoramiento fiscal.</p>',
  'Las de 2027 están contrastadas con el <a href="{AEAT}">calendario oficial de la AEAT</a>; las de enero de 2028 son calculadas. No es asesoramiento fiscal.</p>\n'
  '<div class="box" style="border:2px solid #f59e0b"><b>Novedad 2027: puede que ya no tengas que presentar el modelo 130.</b> <a href="{BASE}modelo-130-2027-quien-deja-de-presentarlo/">Mira si te afecta</a>.</div>')
c('Fechas calculadas el {REVISADO} con las reglas de la Agencia Tributaria (si',
  'Fechas revisadas el {REVISADO} (si')
c('f"No. Las fechas están calculadas el {REVISADO} con las reglas del calendario del contribuyente de la AEAT, porque el calendario oficial de 2027 aún no estaba publicado. Si te suscribes, tu calendario se actualizará solo cuando lo revisemos con el oficial."',
  'f"No es una página de la Agencia Tributaria. Las fechas de 2027 se contrastaron el {REVISADO} con su calendario oficial; las de enero de 2028 son calculadas. Si te suscribes, tu calendario se actualiza solo si algo cambia."')
c('Fechas calculadas el {REVISADO} con las reglas de la Agencia Tributaria; el calendario oficial de 2027 aún no está publicado. Compruébalas en el <a href="{AEAT}">calendario del contribuyente</a>.',
  'Fechas revisadas el {REVISADO} con el <a href="{AEAT}">calendario oficial de la AEAT</a> (las de enero de 2028 son calculadas).')
c('" Fecha calculada el " + REVISADO + "; compruébala en el calendario del contribuyente de la AEAT. "', '" Revisada el " + REVISADO + "; calendario oficial en la web de la AEAT. "')
c('footer>Fechas calculadas el {REVISADO} a partir de las reglas del calendario del contribuyente 2026 de la AEAT y de la Ley 39/2015 (días inhábiles);',
  'footer>Fechas de 2027 contrastadas el {REVISADO} con el calendario del contribuyente 2027 de la AEAT;')
c('(en 2026 fue el 27 de enero)', '(para el cuarto trimestre de 2026, el 27 de enero de 2027)')
c('20261207T120000Z', '20261224T220000Z')
c('<lastmod>2026-12-07</lastmod>', '<lastmod>2026-12-24</lastmod>')
c('LANDINGS = [\n', 'LANDINGS = [\n'
  '    ("modelo-130-2027-quien-deja-de-presentarlo", ["directa"],\n'
  '     "Modelo 130 en 2027: quién deja de presentarlo",\n'
  '     "Desde el 1 de enero de 2027 no estás obligado si en tu última declaración de la renta tu cifra de negocios fue inferior a 85.000 € y la cuota diferencial salió negativa (a devolver) por un importe igual o mayor que los pagos fraccionados que hiciste por la actividad.",\n'
  '     "Si sigues obligado y facturaste menos de 250.000 €, el porcentaje baja del 20 % al 19 %. Se mantiene la exención de los profesionales con al menos el 70 % de ingresos con retención. El 4.º trimestre de 2026 (hasta el 1 de febrero de 2027) es anterior al cambio. Confírmalo con tu gestoría. Fuente: novedades del calendario del contribuyente 2027 de la AEAT."),\n')
c('<p>{html.escape(extra)}</p>', '<p>{html.escape(extra)}</p><p><a href="{NOVEDADES}">Novedades oficiales de 2027 en la AEAT</a></p>')
open(P, "w", encoding="utf-8").write(s)
print("parche aplicado")
