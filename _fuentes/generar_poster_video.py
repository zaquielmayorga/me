#!/usr/bin/env python3
"""Exporta el póster del vídeo de la portada a assets/img/ (webp + jpg de respaldo).

Uso:  python3 _fuentes/generar_poster_video.py
Parte de _fuentes/video-abrigo-camel.jpg (1080×1920, 9:16), un fotograma del
Short NqT2LXc8ZtQ (abrigo camel con luz dorada). No usa la miniatura de YouTube.
"""
from pathlib import Path
from PIL import Image

raiz = Path(__file__).resolve().parent.parent
origen = raiz / "_fuentes/video-abrigo-camel.jpg"
destino = raiz / "assets/img"

foto = Image.open(origen).convert("RGB")
for ancho in (360, 720):
    alto = round(foto.size[1] * ancho / foto.size[0])
    im = foto.resize((ancho, alto), Image.LANCZOS)
    base = destino / f"video-abrigo-camel-{ancho}"
    im.save(base.with_suffix(".webp"), "WEBP", quality=80, method=6)
    im.save(base.with_suffix(".jpg"), "JPEG", quality=84, optimize=True, progressive=True)
    print(f"{base.relative_to(raiz)}  {im.size[0]}×{im.size[1]}  "
          f"webp {base.with_suffix('.webp').stat().st_size//1024} KB  "
          f"jpg {base.with_suffix('.jpg').stat().st_size//1024} KB")
