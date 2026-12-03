#!/usr/bin/env python3
"""Genera los iconos de la web a partir de img/favicon.svg.

- assets/img/favicon-48x48.png, -96x96, -192x192 y -512x512 (favicon para Google y manifest)
- assets/img/apple-touch-icon.png (180×180)
- favicon.ico en la raíz (16, 32 y 48)

Fondo cuadrado #111111 (el SVG es un círculo; Google e iOS no tratan bien la
transparencia) y acentos #D4A359 de la paleta actual. No cambia el dibujo del SVG.

Uso:  python3 _fuentes/generar_icono.py
Si Playwright no tiene su Chromium: CHROMIUM_PATH=/ruta/a/chrome python3 _fuentes/generar_icono.py
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image

LADO = 1024  # se renderiza grande una vez y se reduce a cada tamaño
PNG = {
    "assets/img/favicon-48x48.png": 48,
    "assets/img/favicon-96x96.png": 96,
    "assets/img/favicon-192x192.png": 192,
    "assets/img/favicon-512x512.png": 512,
    "assets/img/apple-touch-icon.png": 180,
}
ICO = "favicon.ico"
ICO_TAMANOS = [(16, 16), (32, 32), (48, 48)]

raiz = Path(__file__).resolve().parent.parent
html = raiz / "_fuentes/_icono.html"
render = raiz / "_fuentes/_icono.png"
svg = (raiz / "img/favicon.svg").as_uri()
html.write_text(
    "<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
    f"html,body{{margin:0;background:#111111;width:{LADO}px;height:{LADO}px;overflow:hidden}}"
    f"img{{display:block;width:{LADO}px;height:{LADO}px}}</style></head>"
    f"<body><img src='{svg}' alt=''></body></html>",
    encoding="utf-8",
)
try:
    with sync_playwright() as p:
        navegador = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
        pagina = navegador.new_page(viewport={"width": LADO, "height": LADO})
        pagina.goto(html.as_uri())
        pagina.locator("img").wait_for()
        pagina.screenshot(path=str(render), type="png")
        navegador.close()
    base = Image.open(render).convert("RGB")
    for ruta, lado in PNG.items():
        base.resize((lado, lado), Image.Resampling.LANCZOS).save(raiz / ruta, "PNG", optimize=True)
        print(f"Icono generado: {ruta} ({lado}×{lado})")
    mayor = max(t[0] for t in ICO_TAMANOS)
    base.resize((mayor, mayor), Image.Resampling.LANCZOS).save(
        raiz / ICO, "ICO", sizes=ICO_TAMANOS,
        append_images=[base.resize(t, Image.Resampling.LANCZOS) for t in ICO_TAMANOS[:-1]],
    )
    print(f"Icono generado: {ICO} ({', '.join(f'{a}×{b}' for a, b in ICO_TAMANOS)})")
finally:
    html.unlink(missing_ok=True)
    render.unlink(missing_ok=True)
