#!/usr/bin/env python3
"""Genera assets/img/og-zaquiel.jpg (1200×630) para Open Graph y Twitter.

Uso:  python3 _fuentes/generar_og.py      (necesita Pillow; no descarga nada)
"""
import subprocess
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

raiz = Path(__file__).resolve().parent.parent
FONDO, TEXTO, ACENTO = "#111111", "#F4F1EA", "#D4A359"
ANCHO, ALTO = 1200, 630
ANCHO_FOTO = 560
RECORTE = (420, 110, 1380, 1190)  # cara y torso, en píxeles de la foto original


def ruta_fuente():
    """Primera serif instalada de la pila del sitio."""
    for familia in ("Cormorant Garamond", "EB Garamond", "TeX Gyre Pagella", "DejaVu Serif"):
        salida = subprocess.run(["fc-match", "-f", "%{family}|%{file}", f"{familia}:style=Regular"],
                                capture_output=True, text=True, check=True).stdout
        nombres, fichero = salida.split("|")
        if familia in nombres.split(",") and "Italic" not in fichero:
            return fichero
    raise SystemExit("No se ha encontrado ninguna fuente serif")


def fuente(fichero, cuerpo, peso):
    f = ImageFont.truetype(fichero, cuerpo)
    try:
        f.set_variation_by_axes([peso])
    except OSError:
        pass  # fuente no variable
    return f


lienzo = Image.new("RGB", (ANCHO, ALTO), FONDO)

foto = Image.open(raiz / "images/NQXDx354cvFC.jpg").convert("RGB").crop(RECORTE)
foto = foto.resize((ANCHO_FOTO, ALTO), Image.LANCZOS)
# El negro del estudio es más oscuro que el fondo de marca: se iguala a #111111.
foto = ImageChops.lighter(foto, Image.new("RGB", foto.size, FONDO))
fundido = Image.new("L", foto.size, 255)
d = ImageDraw.Draw(fundido)
for x in range(120):
    d.line([(x, 0), (x, ALTO)], fill=round(255 * x / 120))
lienzo.paste(foto, (ANCHO - ANCHO_FOTO, 0), fundido)

d = ImageDraw.Draw(lienzo)
fichero = ruta_fuente()
x = 72
d.text((x, 118), "Zaquiel Mayorga", font=fuente(fichero, 44, 600), fill=ACENTO, anchor="ls")
d.line([(x, 150), (x + 96, 150)], fill=ACENTO, width=3)
titular = fuente(fichero, 76, 600)
for i, linea in enumerate(["Estilo masculino", "old money con", "presupuesto real"]):
    d.text((x, 262 + i * 88), linea, font=titular, fill=TEXTO, anchor="ls")
d.text((x, 548), "zaquiel.com", font=fuente(fichero, 34, 500), fill=ACENTO, anchor="ls")

destino = raiz / "assets/img/og-zaquiel.jpg"
lienzo.save(destino, quality=90, optimize=True, progressive=True)
print(f"Imagen generada: {destino.relative_to(raiz)} ({ANCHO}×{ALTO}), fuente {Path(fichero).name}")
