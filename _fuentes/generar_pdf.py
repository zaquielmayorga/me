#!/usr/bin/env python3
"""Genera el PDF local para subir a Kit a partir de guia-pdf.html.

Uso:  python3 _fuentes/generar_pdf.py
Si Playwright no tiene su Chromium: CHROMIUM_PATH=/ruta/a/chrome python3 _fuentes/generar_pdf.py
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

fuentes = Path(__file__).resolve().parent
destino = fuentes / "guia-estilo-old-money.pdf"
with sync_playwright() as p:
    navegador = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
    pagina = navegador.new_page()
    pagina.goto((fuentes / "guia-pdf.html").as_uri())
    pagina.pdf(path=str(destino), prefer_css_page_size=True, print_background=True)
    navegador.close()
print(f"PDF generado: {destino}")
