# Notas de mantenimiento (GitHub Pages no publica carpetas que empiezan por "_")

## Activar el formulario de Kit
Edita **solo** `assets/js/kit.js`: el formulario ya está activo con `KIT_FORM_ID = '10256696'`; si cambia, edita ese valor
del formulario (Kit → Grow → Landing Pages & Forms; aparece en `.../forms/1234567/subscriptions`).
Sirve para la portada, /guia/ y /test/. Después, en Kit:
- sube el PDF revisado como archivo del correo de bienvenida/confirmación;
- crea el campo `first_name` si no existe y revisa que el doble opt-in esté activado.

## Guía en PDF
Edita `_fuentes/guia-pdf.html` y ejecuta `python3 _fuentes/generar_pdf.py`.
Ojo: el PDF no está enlazado en la web, pero al publicarse el repo queda accesible en
`/guia/guia-estilo-old-money.pdf` para quien conozca la URL (y el repo, si es público).

## Imagen para redes (Open Graph / Twitter)
`python3 _fuentes/generar_og.py` regenera `assets/img/og-zaquiel.jpg` (1200×630) con Pillow.
Usa el recorte de `_fuentes/hero-detalle.jpg`. Cormorant Garamond o EB Garamond si están
instaladas; si no, otra serif del sistema.

## Foto del hero
`python3 _fuentes/generar_hero.py` exporta a `assets/img/` las versiones webp y jpg
(móvil 5/4, escritorio 4/5) a partir de `_fuentes/hero-detalle.jpg`.

## Vídeo de la portada
Short `NqT2LXc8ZtQ` (abrigo camel). `python3 _fuentes/generar_poster_video.py` exporta el póster
(360 y 720 px, webp y jpg) desde `_fuentes/video-abrigo-camel.jpg`, un fotograma del vídeo.
Para cambiar de vídeo: `data-video-id`, el enlace `noscript`, el póster, los textos y el `VideoObject` de `index.html`.

## Otros pendientes
Busca `PENDIENTE` en el repo (`grep -rn PENDIENTE . --exclude-dir=.git`).

## Icono para iOS
`python3 _fuentes/generar_icono.py` regenera `assets/img/apple-touch-icon.png` (180×180)
a partir de `img/favicon.svg`, con fondo #111111 y acento #D4A359.

## Favoritos
La página `/favoritos/` existe en el repo pero está oculta (sin enlaces, fuera del
sitemap y con `noindex`) hasta que haya un tag de Amazon Afiliados.
