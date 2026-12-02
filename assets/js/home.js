/* Portada: fachada del vídeo de YouTube y aparición suave de las secciones. */
(function () {
  'use strict';

  // El reproductor (youtube-nocookie) solo se carga cuando el usuario lo pide.
  document.querySelectorAll('.video-marco').forEach(function (marco) {
    var boton = marco.querySelector('.video-play');
    var id = marco.dataset.videoId;
    // El póster es un fotograma propio (assets/img/), no la miniatura de YouTube.

    boton.addEventListener('click', function () {
      var iframe = document.createElement('iframe');
      iframe.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&playsinline=1';
      iframe.title = marco.dataset.videoTitulo;
      iframe.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      iframe.referrerPolicy = 'strict-origin-when-cross-origin';
      boton.replaceWith(iframe);
      iframe.focus();
    });
  });

  if (!('IntersectionObserver' in window) ||
      window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var observador = new IntersectionObserver(function (entradas) {
    entradas.forEach(function (entrada) {
      if (!entrada.isIntersecting) return;
      entrada.target.classList.add('is-visible');
      observador.unobserve(entrada.target);
    });
  }, { rootMargin: '0px 0px -8% 0px' });

  document.documentElement.classList.add('animar');
  document.querySelectorAll('.reveal').forEach(function (seccion) {
    observador.observe(seccion);
  });
})();
