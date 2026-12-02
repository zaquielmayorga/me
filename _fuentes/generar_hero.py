#!/usr/bin/env python3
"""Exporta las fotos del hero a assets/img/ (webp + jpg de respaldo).

Uso:  python3 _fuentes/generar_hero.py
Parte de _fuentes/hero-detalle.jpg (2316×1368). Recorta la casa del lado
derecho: en móvil encuadra manos y reloj (5/4); en escritorio, un 4/5.
"""
from pathlib import Path
from PIL import Image

raiz = Path(__file__).resolve().parent.parent
origen = raiz / "_fuentes/hero-detalle.jpg"
destino = raiz / "assets/img"

# Recortes en píxeles del original 2316×1368.
MOVIL = (210, 168, 1710, 1368)       # 1500×1200, 5/4, manos y reloj
ESCRITORIO = (550, 0, 1644, 1368)    # 1094×1368, 4/5, sin el interior

VARIANTES = {
    "movil": (MOVIL, (800, 1500)),
    "escritorio": (ESCRITORIO, (440, 880)),
}


def exportar(recorte, anchos, prefijo):
    foto = Image.open(origen).convert("RGB").crop(recorte)
    for ancho in anchos:
        if ancho >= foto.size[0]:
            im = foto
            ancho = foto.size[0]
        else:
            alto = round(foto.size[1] * ancho / foto.size[0])
            im = foto.resize((ancho, alto), Image.LANCZOS)
        base = destino / f"hero-detalle-{prefijo}-{ancho}"
        im.save(base.with_suffix(".webp"), "WEBP", quality=80, method=6)
        im.save(base.with_suffix(".jpg"), "JPEG", quality=85, optimize=True, progressive=True)
        webp = base.with_suffix(".webp").stat().st_size
        jpg = base.with_suffix(".jpg").stat().st_size
        print(f"{base.relative_to(raiz)}  {im.size[0]}×{im.size[1]}  "
              f"webp {webp//1024} KB  jpg {jpg//1024} KB")


def main():
    if not origen.is_file():
        raise SystemExit(f"Falta {origen}")
    destino.mkdir(parents=True, exist_ok=True)
    for prefijo, (recorte, anchos) in VARIANTES.items():
        exportar(recorte, anchos, prefijo)


if __name__ == "__main__":
    main()
