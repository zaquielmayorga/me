/*
 * Formulario de captura de Kit (ConvertKit), usado en /guia/ y /test/.
 *
 * CÓMO ACTIVARLO (único sitio que hay que cambiar):
 *   1. En Kit: Grow → Landing Pages & Forms → crea o abre el formulario.
 *   2. Copia su ID numérico (aparece en la URL del editor o en el código
 *      de inserción HTML: .../forms/1234567/subscriptions).
 *   3. Sustituye el valor de KIT_FORM_ID de abajo por ese número.
 *
 * Mientras no sea un número, no se envía nada y se muestra
 * "Formulario en configuración". El atributo action del HTML se
 * sobrescribe desde aquí: no hace falta editar las páginas.
 */
(function () {
  'use strict';
  var KIT_FORM_ID = '[PENDIENTE_KIT_FORM_ID]';
  var configurado = /^\d+$/.test(KIT_FORM_ID);

  document.querySelectorAll('form.kit-form').forEach(function (form) {
    var estado = form.querySelector('.kit-estado');
    if (configurado) {
      form.action = 'https://app.kit.com/forms/' + KIT_FORM_ID + '/subscriptions';
    }
    form.addEventListener('submit', function (evento) {
      if (configurado) return;
      evento.preventDefault();
      estado.textContent = 'Formulario en configuración: todavía no se ha enviado ningún dato. Inténtalo más adelante.';
    });
    // El botón viene desactivado en el HTML: sin JavaScript no se envía nada.
    form.querySelector('button[type="submit"]').disabled = false;
  });
})();
