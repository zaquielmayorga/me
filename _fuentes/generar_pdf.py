#!/usr/bin/env python3
"""Genera guia/guia-estilo-old-money.pdf a partir de _fuentes/guia-pdf.html.

Uso:  python3 _fuentes/generar_pdf.py
Si Playwright no tiene su Chromium: CHROMIUM_PATH=/ruta/a/chrome python3 _fuentes/generar_pdf.py
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

raiz = Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    navegador = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
    pagina = navegador.new_page()
    pagina.goto((raiz / "_fuentes/guia-pdf.html").as_uri())
    pagina.pdf(path=str(raiz / "guia/guia-estilo-old-money.pdf"), prefer_css_page_size=True, print_background=True)
    navegador.close()
print("PDF generado")
