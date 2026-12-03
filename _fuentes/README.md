# Notas de mantenimiento (GitHub Pages no publica carpetas que empiezan por "_")

## Activar el formulario de Kit
Edita **solo** `assets/js/kit.js`: el formulario ya está activo con `KIT_FORM_ID = '10256696'`; si cambia, edita ese valor
del formulario (Kit → Grow → Landing Pages & Forms; aparece en `.../forms/1234567/subscriptions`).
Sirve para la portada, /guia/ y /test/. Mantén el correo de confirmación activado
y la confirmación automática desactivada. Revisa que el campo `first_name` exista en Kit.

## Guía en PDF
Edita `_fuentes/guia-pdf.html` y ejecuta `python3 _fuentes/generar_pdf.py`.
El PDF se genera en `_fuentes/guia-estilo-old-money.pdf` y se ignora en Git.
La copia publicada está en `guia/descarga-12c3b0ae4df6cc6c/guia-estilo-old-money.pdf`
(https://zaquiel.com/guia/descarga-12c3b0ae4df6cc6c/guia-estilo-old-money.pdf)
y también se entrega desde el formulario en Kit.
Para actualizar la descarga, sustituye ese archivo en el repo y súbelo al
formulario en Kit desde Settings → Confirmation email → Download, y guarda el formulario.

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

## Favicon e iconos
`python3 _fuentes/generar_icono.py` regenera a partir de `img/favicon.svg` (fondo #111111, acento #D4A359)
`assets/img/favicon-{48x48,96x96,192x192,512x512}.png`, `assets/img/apple-touch-icon.png` (180×180) y `favicon.ico` (16, 32 y 48).
El manifest es `site.webmanifest`. El favicon viejo de `images/` no se publica (excluido en `_config.yml`).

## Favoritos
La página `/favoritos/` existe en el repo pero está oculta (sin enlaces, fuera del
sitemap y con `noindex`) hasta que haya un tag de Amazon Afiliados.
