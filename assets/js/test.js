/* Test de colorimetría. Todo se calcula en el navegador: no se guarda ni se envía nada. */
(function () {
  'use strict';
  var ESTACIONES = {
    primavera: {
      nombre: 'Primavera', resumen: 'Subtono cálido y colores claros y luminosos. Te favorecen los tonos limpios con fondo dorado.',
      colores: [['Crema', '#F3E9CF'], ['Camel claro', '#C9A26B'], ['Azul marino luminoso', '#24447A'], ['Verde hoja', '#5E8C4A'], ['Coral suave', '#E58066'], ['Turquesa apagado', '#3E9C9A'], ['Amarillo mantequilla', '#F0D57A'], ['Marrón miel', '#8F5E2E']],
      prendas: ['Blazer azul marino de tono vivo con botones dorados', 'Camisa oxford color crema o de rayas azul claro', 'Chinos beige claro', 'Polo de punto verde hoja o coral', 'Mocasines de ante color tabaco claro', 'Reloj de caja dorada con correa de cuero miel'],
      evita: 'El negro junto a la cara y los grises muy fríos: suelen apagar tu tono.'
    },
    verano: {
      nombre: 'Verano', resumen: 'Subtono frío y colores suaves. Te favorecen los tonos empolvados, con poco contraste estridente.',
      colores: [['Blanco roto', '#F0EEE9'], ['Azul cielo', '#9DBBD8'], ['Azul marino grisáceo', '#33435E'], ['Gris perla', '#B9BCC0'], ['Rosa empolvado', '#CF9FA6'], ['Verde salvia', '#8FA694'], ['Burdeos suave', '#7E3F52'], ['Topo', '#8B7F78']],
      prendas: ['Blazer azul marino grisáceo o azul acero', 'Camisa oxford azul cielo', 'Pantalón de franela gris medio', 'Jersey de merino gris perla o rosa empolvado', 'Mocasines burdeos o marrón frío', 'Reloj de acero con esfera blanca y correa negra o gris'],
      evita: 'Naranjas, mostazas y marrones muy dorados.'
    },
    otono: {
      nombre: 'Otoño', resumen: 'Subtono cálido y colores profundos o terrosos. Es la paleta más asociada a la ropa de campo clásica.',
      colores: [['Crema tostado', '#E9DCC0'], ['Camel', '#B5834A'], ['Verde oliva', '#6B6B2F'], ['Verde inglés', '#1F3A2E'], ['Teja', '#A8472B'], ['Mostaza', '#C79A27'], ['Chocolate', '#4E3020'], ['Petróleo', '#1F4E57']],
      prendas: ['Abrigo camel', 'Blazer verde inglés o marrón de tweed', 'Chinos caqui u oliva', 'Jersey de cuello redondo color teja o mostaza', 'Derby de piel o ante marrón chocolate', 'Reloj de caja dorada con correa de cuero coñac'],
      evita: 'Blanco óptico, rosa chicle y azules helados cerca de la cara.'
    },
    invierno: {
      nombre: 'Invierno', resumen: 'Subtono frío y colores intensos con mucho contraste. Aguantas bien los tonos rotundos.',
      colores: [['Blanco puro', '#FFFFFF'], ['Negro', '#111111'], ['Azul marino profundo', '#0F1B3D'], ['Gris marengo', '#3A3D42'], ['Burdeos', '#6D1A33'], ['Verde esmeralda', '#0B6B4F'], ['Azul real', '#2347A8'], ['Azul hielo', '#CFE3F3']],
      prendas: ['Blazer azul marino profundo', 'Camisa oxford blanco puro', 'Pantalón de franela gris marengo', 'Jersey de merino burdeos o esmeralda', 'Oxford o mocasines negros o marrón muy oscuro', 'Reloj de acero con correa de cuero negro'],
      evita: 'Beiges amarillentos y tonos pastel cálidos sin contraste.'
    }
  };

  var form = document.getElementById('test-color');
  var resultado = document.getElementById('resultado');

  function el(tag, texto, padre) {
    var nodo = document.createElement(tag);
    if (texto) nodo.textContent = texto;
    padre.appendChild(nodo);
    return nodo;
  }

  form.addEventListener('submit', function (evento) {
    evento.preventDefault();
    var puntos = { primavera: 0, verano: 0, otono: 0, invierno: 0 };
    var orden = Object.keys(puntos);
    // Cada respuesta lleva en data-p los puntos: primavera,verano,otoño,invierno.
    form.querySelectorAll('input:checked').forEach(function (r) {
      r.getAttribute('data-p').split(',').forEach(function (v, i) { puntos[orden[i]] += Number(v); });
    });
    orden.sort(function (a, b) { return puntos[b] - puntos[a]; });
    var e = ESTACIONES[orden[0]];

    resultado.textContent = '';
    resultado.hidden = false;
    resultado.dataset.estacion = orden[0];
    var titulo = el('h2', 'Tu resultado: ' + e.nombre, resultado);
    titulo.tabIndex = -1;
    el('p', e.resumen, resultado);
    if (puntos[orden[0]] - puntos[orden[1]] <= 2) {
      el('p', 'Estás muy cerca de ' + ESTACIONES[orden[1]].nombre + ': prueba también algunos colores de esa paleta.', resultado);
    }
    el('h3', 'Tu paleta recomendada', resultado);
    var lista = el('ul', '', resultado);
    lista.className = 'paleta';
    e.colores.forEach(function (c) {
      var li = el('li', '', lista);
      var muestra = el('span', '', li);
      muestra.style.background = c[1];
      muestra.setAttribute('aria-hidden', 'true');
      li.appendChild(document.createTextNode(c[0]));
    });
    el('h3', 'Prendas old money que te encajan', resultado);
    var prendas = el('ul', '', resultado);
    e.prendas.forEach(function (p) { el('li', p, prendas); });
    el('h3', 'Mejor con moderación', resultado);
    el('p', e.evita, resultado);
    el('p', 'Resultado orientativo: la luz, la pantalla y tu propia percepción influyen.', resultado).className = 'aviso';
    titulo.focus();
  });

  form.addEventListener('reset', function () { resultado.hidden = true; resultado.textContent = ''; });
  form.querySelector('button[type="submit"]').disabled = false;
})();
