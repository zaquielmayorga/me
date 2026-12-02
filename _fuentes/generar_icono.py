#!/usr/bin/env python3
"""Genera assets/img/apple-touch-icon.png (180×180) a partir de img/favicon.svg.

Fondo cuadrado #111111 (el SVG es un círculo; iOS no admite transparencia bien)
y acentos #D4A359 de la paleta actual.

Uso:  python3 _fuentes/generar_icono.py
Si Playwright no tiene su Chromium: CHROMIUM_PATH=/ruta/a/chrome python3 _fuentes/generar_icono.py
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

raiz = Path(__file__).resolve().parent.parent
destino = raiz / "assets/img/apple-touch-icon.png"
html = raiz / "_fuentes/_icono.html"
svg = (raiz / "img/favicon.svg").as_uri()
html.write_text(
    "<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
    "html,body{margin:0;background:#111111;width:180px;height:180px;overflow:hidden}"
    "img{display:block;width:180px;height:180px}</style></head>"
    f"<body><img src='{svg}' alt=''></body></html>",
    encoding="utf-8",
)
try:
    with sync_playwright() as p:
        navegador = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
        pagina = navegador.new_page(viewport={"width": 180, "height": 180}, device_scale_factor=2)
        pagina.goto(html.as_uri())
        pagina.locator("img").wait_for()
        pagina.screenshot(path=str(destino), type="png")
        navegador.close()
    from PIL import Image
    icono = Image.open(destino).convert("RGB").resize((180, 180), Image.Resampling.LANCZOS)
    icono.save(destino, "PNG")
finally:
    html.unlink(missing_ok=True)
print(f"Icono generado: {destino}")
