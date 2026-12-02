/*
 * Formulario de captura de Kit (ConvertKit), usado en la portada, /guia/ y /test/.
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
  var KIT_FORM_ID = '10256696';
  var configurado = /^\d+$/.test(KIT_FORM_ID);
  var OK = 'Te hemos enviado un email para confirmar y descargar la guía. Si no lo ves, revisa el correo no deseado o las promociones.';
  var ERROR = 'No se ha podido enviar. Prueba otra vez o escribe a Info@zaquiel.com.';

  document.querySelectorAll('form.kit-form').forEach(function (form) {
    var estado = form.querySelector('.kit-estado');
    var boton = form.querySelector('button[type="submit"]');
    if (configurado) {
      form.action = 'https://app.kit.com/forms/' + KIT_FORM_ID + '/subscriptions';
    }
    // El botón viene desactivado en el HTML: sin JavaScript no se envía nada.
    boton.disabled = false;
    form.addEventListener('submit', function (evento) {
      evento.preventDefault();
      if (!configurado) {
        estado.textContent = 'Formulario en configuración: todavía no se ha enviado ningún dato. Inténtalo más adelante.';
        return;
      }
      var cuerpo = new URLSearchParams();
      var email = form.querySelector('[name="email_address"]');
      var nombre = form.querySelector('[name="fields[first_name]"]');
      cuerpo.set('email_address', email.value.trim());
      if (nombre && nombre.value.trim()) {
        cuerpo.set('fields[first_name]', nombre.value.trim());
      }
      boton.disabled = true;
      estado.textContent = 'Enviando…';
      fetch(form.action, {
        method: 'POST',
        headers: {
          'Accept': 'application/json',
          'Content-Type': 'application/x-www-form-urlencoded'
        },
        body: cuerpo.toString()
      }).then(function (res) {
        if (!res.ok) throw new Error('http');
        return res.json().catch(function () { return {}; });
      }).then(function () {
        estado.textContent = OK;
        form.reset();
      }).catch(function () {
        estado.textContent = ERROR;
      }).then(function () {
        boton.disabled = false;
      });
    });
  });
})();
