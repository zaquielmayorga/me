# Notas de mantenimiento (GitHub Pages no publica carpetas que empiezan por "_")

## Activar el formulario de Kit
Edita **solo** `assets/js/kit.js`: el formulario ya está activo con `KIT_FORM_ID = '10256696'`; si cambia, edita ese valor
del formulario (Kit → Grow → Landing Pages & Forms; aparece en `.../forms/1234567/subscriptions`).
Sirve para /guia/ y /test/. Después, en Kit:
- sube el PDF revisado como archivo del correo de bienvenida/confirmación;
- crea el campo `first_name` si no existe y revisa que el doble opt-in esté activado.

## Guía en PDF
Edita `_fuentes/guia-pdf.html` y ejecuta `python3 _fuentes/generar_pdf.py`.
Quita "BORRADOR" de la portada cuando esté revisada.
Ojo: el PDF no está enlazado en la web, pero al publicarse el repo queda accesible en
`/guia/guia-estilo-old-money.pdf` para quien conozca la URL (y el repo, si es público).

## Imagen para redes (Open Graph / Twitter)
`python3 _fuentes/generar_og.py` regenera `assets/img/og-zaquiel.jpg` (1200×630) con Pillow.
Usa Cormorant Garamond o EB Garamond si están instaladas; si no, otra serif del sistema.

## Otros pendientes
Busca `PENDIENTE` en el repo (`grep -rn PENDIENTE . --exclude-dir=.git`).
