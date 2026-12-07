"""Pin vertical 1000x1500 para Pinterest del calendario fiscal 2027."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1000, 1500
im = Image.new("RGB", (W, H), "#f7f9fc")
d = ImageDraw.Draw(im)
F = "C:/Windows/Fonts/"
b = lambda s: ImageFont.truetype(F + "segoeuib.ttf", s)
r = lambda s: ImageFont.truetype(F + "segoeui.ttf", s)
d.rectangle([0, 0, W, 360], fill="#1e3a8a")
d.text((60, 60), "Calendario fiscal", font=b(84), fill="white")
d.text((60, 160), "2027 autónomos", font=b(84), fill="#fde68a")
d.text((60, 280), "Tus plazos de Hacienda, con aviso en el móvil", font=r(38), fill="#dbeafe")
filas = [("1 feb", "303 · 390 · 130 · 131 (4.º T 2026)"), ("1 mar", "347 operaciones con terceros"),
         ("20 abr", "1.er trimestre 2027"), ("30 jun", "Fin de la Renta 2026"),
         ("20 jul", "2.º trimestre 2027"), ("20 oct", "3.er trimestre 2027")]
y = 410
for f, t in filas:
    d.rounded_rectangle([60, y, W - 60, y + 120], 22, fill="white", outline="#c7d2fe", width=3)
    d.text((95, y + 30), f, font=b(48), fill="#1e3a8a")
    d.text((330, y + 38), t, font=r(36), fill="#1f2937")
    y += 145
d.rounded_rectangle([60, y + 20, W - 60, y + 150], 30, fill="#fde68a")
d.text((W // 2, y + 85), "Aviso 7 y 2 días antes · Gratis", font=b(46), fill="#1e3a8a", anchor="mm")
d.text((W // 2, H - 60), "Fechas calculadas · compruébalas en la AEAT · imagen hecha con IA", font=r(26), fill="#6b7280", anchor="mm")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pin_calendario_fiscal_2027.png")
im.save(out)
print(out)
