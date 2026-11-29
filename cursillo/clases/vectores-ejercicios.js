/* SeraWeb · Cursillo · Vectores: la clase de ejercicios.

   Los 40 ejercicios de la unidad 2 de Geometría Analítica y Cálculo
   (Ejercitario 2.1 y Ejercitario 2.2 de fijación), agrupados por categoría: la
   idea que los resuelve, no el tema del enunciado. La unidad no tiene
   cuestionario, y para este tema no hay capítulo de Matemáticas esenciales.
   Este archivo lo leen dos páginas:
     · vectores-ejercicios.html, la clase que se proyecta;
     · vectores-lamina.html, la lámina que se imprime y se reparte.
   Se carga después de assets/pizarra.js (usa Q y M).

   El 2.2 de fijación es el 2.1 con otros números: de cada par se proyecta el
   del 2.1, y el otro va solo a la lámina (soloLamina), como práctica del mismo
   tipo. Excepciones: del par 11 se proyecta el 2.2 (el 2.1 tiene la clave
   dudosa), y del par 10, el 2.1 (el dudoso es el 2.2).

   Cada ejercicio: cod (E21-3 es el 2.1-3), ref (como lo nombra la lámina),
   dif (A base, B tipo examen, C desafío), titulo, enun (tal cual, con su
   fuente), opciones (tal cual; la correcta con ok, y las incorrectas que salen
   de un error claro, con su error), y para las Notas las tres pistas y la
   resolución, que empieza por la fórmula general que usa. dudoso: por qué la
   clave es dudosa. sinClave: los conceptuales, que se resuelven en clase.
   Todo se recalcula en verificacion/cursillo_vectores_ejercicios.py. */

/* ── la notación, la de vectores.html ──
   V('u') es el vector u, con su flecha arriba. En R() y W() el vector se marca
   con ~: '~u · ~v', '‖~u + ~v‖', y '_~v' lo pone como subíndice (proy_~v ~u).
   W() además lo escribe como fórmula. VV() pone la flecha a todas las
   mayúsculas y al 0: es para las figuras (A + B = 0). */
const V = l => `<span class="vec${/^[ıȷ]$/.test(l) ? ' vec-angosta' : ''}">${l}</span>`;
const R = s => s.replace(/_~([\wıȷ])/g, (m, l) => `<sub>${V(l)}</sub>`).replace(/~([\wıȷ]+)/g, (m, l) => V(l));
const W = s => M(R(s));
const VV = s => M(s.replace(/[A-Z0]/g, V));
/* de qué ejercicio sale */
const fte = s => `<span class="fuente">${s}</span>`;
const E21 = n => fte(`Ejercitario 2.1, ejercicio ${n}`);
const E22 = n => fte(`Ejercitario 2.2 de fijación, ejercicio ${n}`);
/* las afirmaciones I), II)… */
const af = (...xs) => `<span class="afirm">${xs.map(x => `<span>${x}</span>`).join('')}</span>`;

/* ── los dibujos, los de vectores.html ──
   dib({ vista:[x0, y0, x1, y1], u (px por unidad), ejes, flechas, guias, numeros, alt }).
   Una flecha: { de, a, rot, pos:[dx, dy] (dónde va el nombre) }. */
function dib(o){
  const [x0, y0, x1, y1] = o.vista, u = o.u || 36, m = o.margen ?? 26;
  const X = x => +(m + (x - x0) * u).toFixed(1), Y = y => +(m + (y1 - y) * u).toFixed(1);
  const ancho = X(x1) + m, alto = Y(y0) + m;
  let s = '';
  if (o.ejes){
    s += `<line class="v-eje" x1="${X(x0)}" y1="${Y(0)}" x2="${X(x1)}" y2="${Y(0)}"/><line class="v-eje" x1="${X(0)}" y1="${Y(y0)}" x2="${X(0)}" y2="${Y(y1)}"/>`;
    s += `<text class="v-num" x="${X(x1) - 6}" y="${Y(0) + 18}">X</text><text class="v-num" x="${X(0) + 12}" y="${Y(y1) + 10}">Y</text>`;
  }
  for (const [p, q] of o.guias || [])
    s += `<line class="v-guia" x1="${X(p[0])}" y1="${Y(p[1])}" x2="${X(q[0])}" y2="${Y(q[1])}"/>`;
  for (const [x, y, t] of o.numeros || []) s += `<text class="v-num" x="${X(x)}" y="${Y(y) + 5}">${t}</text>`;
  for (const f of o.flechas || []) s += flecha(f, X, Y);
  for (const p of o.puntos || [])
    s += `<text class="v-pto" x="${X(p[0]) + (p[3] ?? 0)}" y="${Y(p[1]) + (p[4] ?? 0)}">${p[2]}</text>`;
  return `<svg class="vdib" viewBox="0 0 ${ancho} ${alto}" width="${ancho}" role="img" aria-label="${o.alt}">${s}</svg>`;
}
function flecha(f, X, Y){
  const ax = X(f.de[0]), ay = Y(f.de[1]), bx = X(f.a[0]), by = Y(f.a[1]);
  const L = Math.hypot(bx - ax, by - ay), ux = (bx - ax) / L, uy = (by - ay) / L, h = 13, w = 5.5;
  const cx = bx - ux * h, cy = by - uy * h, r = n => n.toFixed(1);
  const punta = [[bx, by], [cx - uy * w, cy + ux * w], [cx + uy * w, cy - ux * w]].map(p => p.map(r).join(',')).join(' ');
  let rot = '';
  if (f.rot){
    const [ox, oy] = f.pos || [uy * 17, -ux * 17];
    const tx = (ax + bx) / 2 + ox, ty = (ay + by) / 2 + oy + 6;
    rot = `<text x="${r(tx)}" y="${r(ty)}" text-anchor="middle">${f.rot}</text>` +
      `<path class="v-mini" d="M${r(tx - 6)} ${r(ty - 18)}h11m-3.5 -3l3.5 3l-3.5 3"/>`;
  }
  return `<g class="fl"><line x1="${ax}" y1="${ay}" x2="${r(cx)}" y2="${r(cy)}"/><polygon points="${punta}"/>${rot}</g>`;
}
/* las figuras del ejercitario, redibujadas */
const CUADRADO = dib({ vista:[-0.6, -0.6, 3.6, 3.6], u:46, alt:'Un cuadrado con los vectores A, B, C, D sobre sus lados y E, F por el centro',
  guias:[[[1.5, 1.5], [3, 3]], [[1.5, 1.5], [3, 0]]],
  flechas:[{ de:[0, 0], a:[0, 3], rot:'A', pos:[-18, 0] }, { de:[0, 3], a:[3, 3], rot:'B', pos:[0, -14] },
           { de:[3, 3], a:[3, 0], rot:'C', pos:[18, 0] }, { de:[3, 0], a:[0, 0], rot:'D', pos:[0, 26] },
           { de:[0, 0], a:[1.5, 1.5], rot:'E', pos:[14, 16] }, { de:[1.5, 1.5], a:[0, 3], rot:'F', pos:[16, 4] }] });
const LADOS_PENTAGONO = [{ de:[0, 0], a:[-1, 2.6], rot:'A', pos:[-16, 4] }, { de:[-1, 2.6], a:[1.9, 4.4], rot:'B', pos:[-12, -12] },
           { de:[1.9, 4.4], a:[4.6, 2.6], rot:'C', pos:[14, -12] }, { de:[3.6, 0], a:[4.6, 2.6], rot:'D', pos:[18, 6] },
           { de:[0, 0], a:[3.6, 0], rot:'E', pos:[0, 26] }, { de:[4.6, 2.6], a:[0, 0], rot:'F', pos:[4, -12] }];
const PENTAGONO = dib({ vista:[-1.6, -0.7, 5.3, 5.1], u:34, alt:'Un pentágono con los vectores A, B, C, D, E sobre sus lados y F, G por adentro',
  flechas:[...LADOS_PENTAGONO, { de:[0, 0], a:[1.9, 4.4], rot:'G', pos:[-16, 10] }] });
const PENTAGONO_SIN_G = dib({ vista:[-1.6, -0.7, 5.3, 5.1], u:34, alt:'Un pentágono con los vectores A, B, C, D, E sobre sus lados y F por adentro',
  flechas:LADOS_PENTAGONO });
const TRIANGULO = dib({ vista:[-3.4, -0.5, 3.4, 2.6], u:46, alt:'El triángulo OAB, con O abajo, M en el medio de AB, y los vectores a, b, m que salen de O',
  guias:[[[-3, 2], [3, 2]]],
  puntos:[[-3, 2, 'A', -14, -6], [3, 2, 'B', 4, -6], [0, 2, 'M', -6, -10], [0, 0, 'O', -6, 22]],
  flechas:[{ de:[0, 0], a:[-3, 2], rot:'a', pos:[-14, 14] }, { de:[0, 0], a:[3, 2], rot:'b', pos:[14, 14] },
           { de:[0, 0], a:[0, 2], rot:'m', pos:[14, 6] }] });
const PLANO_UV = dib({ vista:[-1.4, -5, 5.6, 6], u:25, ejes:true, alt:'Los vectores u, hasta (4, 5), y v, hasta (3, −4)',
  guias:[[[4, 5], [4, 0]], [[4, 5], [0, 5]], [[3, -4], [3, 0]], [[3, -4], [0, -4]]],
  numeros:[[-0.6, 5, '5'], [-0.7, -4, '−4'], [3, 0.45, '3'], [4.3, -0.7, '4']],
  flechas:[{ de:[0, 0], a:[4, 5], rot:'u', pos:[-14, -4] }, { de:[0, 0], a:[3, -4], rot:'v', pos:[16, 4] }] });
const fig = d => `<span class="ej-fig">${d}</span>`;

const VECT = { categorias:[
{
  id:'simplificar', n:1, corto:'Simplificar', nombre:'Simplificar antes de calcular',
  idea:'Las operaciones con vectores tienen las mismas leyes que con números: se agrupan los términos de cada vector antes de reemplazar.',
  mide:['I1'],
  ejercicios:[
    { cod:'E21-1', ref:'2.1-1', dif:'A', titulo:'Operaciones con componentes',
      enun:`Dados los vectores ${W('~a = (−1, 3)')} y ${W('~b = (4, 8)')}, la suma de las componentes del vector ${W('~x = 3(~b − 2~a) + 6~a − 2~b')} es igual a:${E21(1)}`,
      opciones:[{ t:'8' }, { t:'12', ok:true }, { t:'10' }, { t:'7' }, { t:'24' }],
      pistas:['Antes de reemplazar, se simplifica: con vectores valen la distributiva y se agrupan los términos iguales.',
              '3(b − 2a) + 6a − 2b = 3b − 6a + 6a − 2b.',
              'Los −6a y +6a se cancelan: queda solo b. No hace falta calcular nada con a.'],
      letra:'B', res:'k(u + v) = ku + kv: x = 3b − 6a + 6a − 2b = b = (4, 8), y 4 + 8 = 12.' },
    { cod:'E22-1', ref:'2.2-1', dif:'A', titulo:'Operaciones con componentes', soloLamina:true,
      enun:`Dados los vectores ${W('~a = (−2, 4)')} y ${W('~b = (−4, 8)')}, la suma de las componentes del vector ${W('~x = 2(2~a − ~b) + 2~a − 3~b')} es igual a:${E22(1)}`,
      opciones:[{ t:'8' }, { t:'−8', ok:true }, { t:'16' }, { t:'−16' }, { t:'4' }],
      pistas:['Antes de reemplazar, se simplifica: con vectores valen la distributiva y se agrupan los términos iguales.',
              '2(2a − b) + 2a − 3b = 4a − 2b + 2a − 3b = 6a − 5b.',
              '6a − 5b = (−12, 24) − (−20, 40): cuidado con los signos al restar.'],
      letra:'B', res:'k(u + v) = ku + kv: x = 6a − 5b = (−12 + 20, 24 − 40) = (8, −16), y 8 − 16 = −8.' },
  ] },
{
  id:'igualar', n:2, corto:'Igualar', nombre:'Igualar componente a componente',
  idea:`Dos vectores son iguales si tienen las mismas componentes: una ecuación por componente. Y ${W('~ı = (1, 0)')}, ${W('~ȷ = (0, 1)')}.`,
  mide:['I2'],
  ejercicios:[
    { cod:'E21-2', ref:'2.1-2', dif:'B', titulo:'Una combinación de dos vectores',
      enun:`Sean los vectores ${W('~u = (−2, 1)')}, ${W('~v = (3, −2)')} y ${W('~w = 2~ı − 4~ȷ')}, tres vectores no colineales y ${W('~w = k ~u + m ~v')}. El valor de ${M('k + m')} es igual a:${E21(2)}`,
      opciones:[{ t:'6', error:'dio solo m' }, { t:'8', error:'dio solo k' }, { t:'10' }, { t:'2', error:'restó: k − m' }, { t:'14', ok:true }],
      pistas:['Primero, w en componentes: 2ı − 4ȷ = (2, −4). Después, una ecuación por componente.',
              '(2, −4) = k(−2, 1) + m(3, −2) da −2k + 3m = 2 y k − 2m = −4.',
              'Es un sistema de dos ecuaciones: despejen k de la segunda y reemplacen. Piden k + m, no cada uno.'],
      letra:'E', res:'(a, b) = (c, d) si a = c y b = d: −2k + 3m = 2 y k − 2m = −4 dan k = 8 y m = 6; k + m = 14.' },
    { cod:'E22-2', ref:'2.2-2', dif:'B', titulo:'Una combinación de dos vectores', soloLamina:true,
      enun:`Sean los vectores ${W('~u = (−2, 1)')}, ${W('~v = (3, −2)')} y ${W('~w = (2, m)')}, tres vectores no colineales y ${W('~w = k ~u + (k + 1) ~v')}. El valor de ${M('k + m')} es igual a:${E22(2)}`,
      opciones:[{ t:'2' }, { t:'0' }, { t:'−3' }, { t:'3' }, { t:'−2', ok:true }],
      pistas:['Una ecuación por componente: la primera tiene solo k, la segunda tiene k y m.',
              'k(−2, 1) + (k + 1)(3, −2) = (k + 3, −k − 2).',
              'k + 3 = 2 da k; después m = −k − 2. Piden k + m.'],
      letra:'E', res:'(a, b) = (c, d) si a = c y b = d: k + 3 = 2 da k = −1, y m = −k − 2 = −1; k + m = −2.' },
  ] },
{
  id:'flechas', n:3, corto:'Flechas', nombre:'Encadenar flechas',
  idea:'Las flechas se suman punta con cola: un camino cerrado suma 0, y dos caminos entre los mismos puntos dan el mismo vector.',
  mide:['I3'],
  ejercicios:[
    { cod:'E21-5', ref:'2.1-5', dif:'A', titulo:'El punto medio', largo:true,
      enun:`${fig(TRIANGULO)}En la figura de abajo OAB es un triángulo isósceles, los lados OA y OB son iguales y M es el punto medio del lado AB, entonces de las afirmaciones siguientes, la verdaderas es:${E21(5)}`,
      opciones:[{ t:W('~m = ~a + ~b'), error:'tomó la diagonal entera, sin la mitad' }, { t:W('2~m = ~a + ~b'), ok:true },
                { t:W('~a − ~b − ~m = ~0') }, { t:W('2~m = ~a − ~b') }, { t:W('~a + ~b + ~m = ~0') }],
      pistas:['Dos caminos de O a M: por a y la mitad de AB, o por b y la mitad de BA.',
              'De A a B la flecha es b − a: m = a + (b − a)/2.',
              'Sumen los dos caminos: 2m = a + b, porque las dos mitades se cancelan. Que sea isósceles no hace falta.'],
      letra:'B', res:'Dos caminos entre los mismos puntos dan el mismo vector: m = a + ½(b − a) = ½(a + b), o sea 2m = a + b.' },
    { cod:'E22-5', ref:'2.2-5', dif:'B', titulo:'El módulo con el punto medio', soloLamina:true, largo:true,
      enun:`${fig(TRIANGULO)}En la figura de abajo OAB es un triángulo isósceles, los lados OA y OB son iguales y M es el punto medio del lado AB. Si AB = 15u entonces el módulo del vector ${Q(1, 3)}${W('(2~a − ~b − ~m)')} es igual a:${E22(5)}`,
      opciones:[{ t:'10' }, { t:'7,5', ok:true }, { t:'15' }, { t:'8' }, { t:'5' }],
      pistas:['M es el punto medio: m = (a + b)/2.',
              '2a − b − m = 2a − b − a/2 − b/2 = 3/2 (a − b).',
              'a − b es la flecha de B a A: mide 15.'],
      letra:'B', res:'Dos caminos entre los mismos puntos dan el mismo vector: m = ½(a + b), así que ⅓(2a − b − m) = ½(a − b), que mide ½ · 15 = 7,5.' },
    { cod:'E21-3', ref:'2.1-3', dif:'B', titulo:'El cuadrado', largo:true,
      enun:`${fig(CUADRADO)}En la figura de abajo, ${VV('‖A‖ = ‖B‖ = ‖C‖ = ‖D‖')} y ${VV('‖E‖ = ‖F‖')}. El vector resultante de los vectores mostrados es igual a:${E21(3)}`,
      opciones:[{ t:VV('D') }, { t:VV('2A'), error:'no vio que A, B, C y D se cierran: los contó como A' }, { t:VV('3A') }, { t:VV('2D') }, { t:VV('A'), ok:true }],
      pistas:['Busquen caminos cerrados y caminos que llegan al mismo punto.',
              'A, B, C y D dan la vuelta al cuadrado: suman 0.',
              'E y F van del mismo vértice al mismo vértice que A: E + F = A.'],
      letra:'E', res:'Un camino cerrado suma 0: A + B + C + D = 0, y E + F = A. La resultante es A.' },
    { cod:'E22-3', ref:'2.2-3', dif:'B', titulo:'El cuadrado', soloLamina:true, largo:true,
      enun:`${fig(CUADRADO)}En la figura de abajo, el vector ${VV('2A + B + C + D + E + F')} es igual a:${E22(3)}`,
      opciones:[{ t:VV('D') }, { t:VV('2B') }, { t:VV('3B') }, { t:VV('2D') }, { t:VV('2A'), ok:true }],
      pistas:['Separen 2A en A + A, y busquen caminos cerrados.',
              'A + B + C + D da la vuelta al cuadrado: suma 0.',
              'Queda A + E + F, y E + F llega adonde llega A.'],
      letra:'E', res:'Un camino cerrado suma 0: 2A + B + C + D + E + F = A + (A + B + C + D) + (E + F) = A + 0 + A = 2A.' },
    { cod:'E21-4', ref:'2.1-4', dif:'C', titulo:'El pentágono', largo:true,
      enun:`${fig(PENTAGONO)}Dados los vectores de la figura de abajo, de las afirmaciones siguientes, la verdadera es:${E21(4)}`,
      opciones:[{ t:VV('A + B − F + C = 0'), error:'A + B + C llega al mismo punto que −F: suman el doble, no 0' },
                { t:VV('A + G + B = 0') }, { t:VV('E + F = D'), error:'E + F es −D: no miró el sentido de D' },
                { t:VV('G + C = D + E'), ok:true }, { t:VV('C + G = F'), error:'C + G es −F: no miró el sentido de F' }],
      pistas:['Cada afirmación compara dos caminos: miren de dónde salen y adónde llegan.',
              'G + C va del vértice de abajo a la izquierda al de la derecha, por arriba.',
              'E + D hace lo mismo por abajo. Ojo con el sentido de F: va al revés.'],
      letra:'D', res:'Dos caminos entre los mismos puntos dan el mismo vector: G + C y E + D salen del mismo vértice y llegan al mismo.' },
    { cod:'E22-4', ref:'2.2-4', dif:'C', titulo:'El pentágono', soloLamina:true, largo:true,
      enun:`${fig(PENTAGONO_SIN_G)}El vector resultante de los vectores de la figura de abajo, es igual a:${E22(4)}`,
      opciones:[{ t:VV('0') }, { t:VV('A') }, { t:VV('F') }, { t:VV('−F'), ok:true }, { t:VV('G') }],
      pistas:['Busquen un camino cerrado entre los seis.',
              'A, B, C y F dan la vuelta: suman 0.',
              'Quedan E + D, que va del vértice de abajo a la izquierda al de la derecha: es −F.'],
      letra:'D', res:'Un camino cerrado suma 0: A + B + C + F = 0, y E + D = −F. La figura no tiene G: la opción E nombra un vector que no está.' },
  ] },
{
  id:'extremo', n:4, corto:'Extremo menos origen', nombre:'Extremo menos origen',
  idea:'Las componentes de una flecha son el extremo menos el origen; en el plano se leen en los ejes.',
  mide:['I4'],
  ejercicios:[
    { cod:'E21-16', ref:'2.1-16', dif:'A', titulo:'Leer los vectores en el plano', largo:true,
      enun:`${fig(PLANO_UV)}En la figura de abajo, están representados los vectores ${W('~u')} y ${W('~v')}. De las afirmaciones siguientes:${af(
        `I) ${W('−~v = (−3, −4)')}`, `II) ${W('~u · ~v = −8')}`, `III) ${M(`${Q(1, 2)}${V('u')} = (2, 5)`)}`, `IV) ${W('~u − ~v = (1, 9)')}`)}La cantidad de opciones verdaderas es:${E21(16)}`,
      opciones:[{ t:'tres' }, { t:'dos', ok:true }, { t:'una' }, { t:'cuatro' }, { t:'cero' }],
      pistas:['Salen del origen: las componentes son las coordenadas de la punta, leídas en los ejes.',
              'u = (4, 5) y v = (3, −4). Con eso, cada afirmación es una cuenta.',
              'En la I y en la III se traban con los signos y con la mitad: −v cambia los dos signos, y ½u parte las dos componentes.'],
      letra:'B', res:'Extremo menos origen: u = (4, 5) y v = (3, −4). −v = (−3, 4): falsa; u · v = 12 − 20 = −8: verdadera; ½u = (2; 2,5): falsa; u − v = (1, 9): verdadera. Son dos.' },
    { cod:'E22-16', ref:'2.2-16', dif:'A', titulo:'Leer los vectores en el plano', soloLamina:true, largo:true,
      enun:`${fig(PLANO_UV)}En la figura de abajo, están representados los vectores ${W('~u')} y ${W('~v')}. De las afirmaciones siguientes:${af(
        `I) ${W('~v = (3, 4)')}`, `II) ${W('~u · ~v = −8')}`, `III) ${W('−~u = (−4, −5)')}`, `IV) ${W('~u − ~v = (−1, −9)')}`)}La cantidad de opciones verdaderas es:${E22(16)}`,
      opciones:[{ t:'tres' }, { t:'dos', ok:true }, { t:'una' }, { t:'cuatro' }, { t:'cero' }],
      pistas:['Salen del origen: las componentes son las coordenadas de la punta, leídas en los ejes.',
              'u = (4, 5) y v = (3, −4).',
              'La IV es v − u, no u − v: el orden de la resta cambia los signos.'],
      letra:'B', res:'Extremo menos origen: u = (4, 5) y v = (3, −4). La I es falsa (v baja); la II, verdadera; la III, verdadera; la IV, falsa (u − v = (1, 9)). Son dos.' },
  ] },
{
  id:'buscark', n:5, corto:'Buscar el k', nombre:'Buscar el k',
  idea:'Dos vectores tienen la misma dirección si uno es k veces el otro; el signo de k dice el sentido.',
  mide:['I5'],
  ejercicios:[
    { cod:'E21-12', ref:'2.1-12', dif:'B', titulo:'Dirección y sentido', largo:true,
      enun:`Dados los vectores ${W('~p = (3, 2)')}, ${W('~q = (2, −3)')} y ${W('~r = (4, 6)')}:${af(
        `I) ${W('~p − ~q')} y ${W('~q − ~r')} tienen la misma dirección.`, `II) ${W('~p + ~q + ~r')} y ${W('3~q')} no tiene la misma direción.`,
        `III) ${W('~p + ~q')} tiene sentido contrario al del vector (−10, 2).`)}De las proposiciones anteriores es(son) verdadera(s):${E21(12)}`,
      opciones:[{ t:'solo I' }, { t:'solo II' }, { t:'solo III' }, { t:'solo I y II' }, { t:'solo II y III', ok:true }],
      pistas:['Misma dirección: uno es k veces el otro. Con componentes, los cocientes son iguales.',
              'p − q = (1, 5), q − r = (−2, −9), p + q + r = (9, 5), 3q = (6, −9), p + q = (5, −1).',
              'En la III: (−10, 2) es −2 veces (5, −1). k negativo es sentido contrario.'],
      letra:'E', res:'v = k u: (1, 5) y (−2, −9) no son proporcionales, la I es falsa; (9, 5) y (6, −9) tampoco, la II es verdadera; (−10, 2) = −2(5, −1), la III es verdadera.' },
    { cod:'E22-12', ref:'2.2-12', dif:'B', titulo:'Dirección y sentido', soloLamina:true, largo:true,
      enun:`Dados los vectores ${W('~p = (−1, 1)')}, ${W('~q = (2, −3)')} y ${W('~r = (1, −1)')}:${af(
        `I) ${W('~p + ~q')} y ${W('~q − ~r')} son iguales.`, `II) ${W('~p + ~q + ~r')} y ${W('3~q')} tiene la misma dirección.`,
        `III) ${W('~p + ~q')} tiene sentido contrario al del vector (2, −4).`)}De las proposiciones anteriores es(son) verdadera(s):${E22(12)}`,
      opciones:[{ t:'solo I' }, { t:'solo II' }, { t:'solo III' }, { t:'solo I y III' }, { t:'solo I y II', ok:true }],
      pistas:['Misma dirección: uno es k veces el otro. El signo de k dice el sentido.',
              'p + q = (1, −2), q − r = (1, −2), p + q + r = (2, −3) = q.',
              'En la III: (2, −4) es 2 veces (1, −2). k positivo es el mismo sentido.'],
      letra:'E', res:'v = k u: p + q y q − r son los dos (1, −2), la I es verdadera; p + q + r = q, la II es verdadera; (2, −4) = 2(1, −2) tiene el mismo sentido, la III es falsa.' },
  ] },
{
  id:'modulo', n:6, corto:'Dividir por el módulo', nombre:'Dividir por el módulo',
  idea:`${Q(W('~v'), W('‖~v‖'))} mide 1 y apunta como ${W('~v')}: es el versor. Por el módulo que se quiera, da el vector con ese módulo y esa dirección.`,
  mide:['I6'],
  ejercicios:[
    { cod:'E21-6', ref:'2.1-6', dif:'A', titulo:'Un vector con módulo y dirección',
      enun:`Sabiendo que el módulo de un vector ${W('~a')} es igual a 5 y que tiene la misma dirección y sentido que el vector ${W('~b = (2, −1)')}, la suma de las componentes del vector ${W('~a')} es:${E21(6)}`,
      opciones:[{ t:'25' }, { t:M('−√5'), error:'se le fue el sentido: tomó −b' }, { t:M('√5'), ok:true }, { t:'5', error:'dio el módulo de a' }, { t:'−5' }],
      pistas:['Primero el versor de b: b dividido por su módulo. Después, por 5.',
              '‖b‖ = √5, así que a = 5 · (2, −1)/√5 = √5 (2, −1).',
              'a = (2√5, −√5): la suma es 2√5 − √5.'],
      letra:'C', res:'a = ‖a‖ · b/‖b‖: a = 5 · (2, −1)/√5 = (2√5, −√5), y la suma de sus componentes es √5.' },
    { cod:'E22-6', ref:'2.2-6', dif:'A', titulo:'Un vector con módulo y dirección', soloLamina:true,
      enun:`Sabiendo que el módulo de un vector ${W('~a')} es igual a 15 y que tiene la misma dirección y sentido que el vector ${W('~b = (3, −4)')}, la suma de las componentes del vector ${W('~a')} es:${E22(6)}`,
      opciones:[{ t:'3', error:'se le fue el signo: a es (9, −12), y 9 − 12 no es 12 − 9' }, { t:'12' }, { t:'−3', ok:true },
                { t:'5', error:'dio el módulo de b' }, { t:'−5' }],
      pistas:['Primero el versor de b: b dividido por su módulo. Después, por 15.',
              '‖b‖ = 5, así que a = 15 · (3, −4)/5 = 3(3, −4).',
              'a = (9, −12): la suma es 9 − 12.'],
      letra:'C', res:'a = ‖a‖ · b/‖b‖: a = 15 · (3, −4)/5 = (9, −12), y 9 − 12 = −3.' },
  ] },
{
  id:'cero', n:7, corto:'Producto cero', nombre:'Producto escalar cero',
  idea:`${W('~u · ~v = 0')} si y solo si ${W('~u')} y ${W('~v')} son perpendiculares (no nulos): el coseno es 0 y el ángulo, 90°.`,
  mide:['I7'],
  ejercicios:[
    { cod:'E21-10', ref:'2.1-10', dif:'B', titulo:'Perpendiculares', largo:true,
      enun:`Dados los vectores ${W('~u = (1, a)')} y ${W('~v = (−a, 1)')}, donde a pertenece al conjunto de los números enteros positivos:${af(
        `I) El producto escalar de ${W('~u')} por ${W('~v')} es a.`, `II) El coseno del ángulo que forman los vectores ${W('~u')} y ${W('~v')} es 0.`,
        `III) El módulo de ${W('~u')} es igual al módulo de ${W('~v')}.`, 'IV) Los vectores son paralelos.')}De las afirmaciones anteriores, es(son) falsa(s):${E21(10)}`,
      opciones:[{ t:'Una' }, { t:'Dos', ok:true }, { t:'Tres' }, { t:'Todas' }, { t:'Ninguna' }],
      pistas:['Empiecen por el producto escalar: con letras se calcula igual que con números.',
              'u · v = 1 · (−a) + a · 1 = 0: son perpendiculares, para cualquier a.',
              'Si son perpendiculares, no pueden ser paralelos. Y los dos módulos son √(1 + a²).'],
      letra:'B', res:'Con u = (x₁, y₁) y v = (x₂, y₂), u · v = x₁x₂ + y₁y₂: u · v = −a + a = 0. La I es falsa (da 0), la II verdadera, la III verdadera, la IV falsa. Son dos.' },
    { cod:'E22-10', ref:'2.2-10', dif:'B', titulo:'Perpendiculares', soloLamina:true, largo:true,
      dudoso:'la II dice que el coseno «es 90°»: el coseno es 0 y el ángulo, 90°. Leída como falsa, son tres falsas (la C, la del solucionario); leída como «el ángulo es 90°», son dos (la B).',
      enun:`Dados los vectores ${W('~u = (1, a)')} y ${W('~v = (−a, 1)')}, donde a pertenece al conjunto de los números enteros positivos:${af(
        `I) El producto escalar de ${W('~u')} por ${W('~v')} es −a.`, `II) El coseno del ángulo que forman los vectores ${W('~u')} y ${W('~v')} es 90°.`,
        `III) El módulo de ${W('~u')} es igual al módulo de ${W('~v')}.`, 'IV) Los vectores son paralelos.')}De las afirmaciones anteriores, es(son) falsa(s):${E22(10)}`,
      opciones:[{ t:'Una' }, { t:'Dos' }, { t:'Tres', ok:true }, { t:'Todas' }, { t:'Ninguna' }],
      pistas:['Empiecen por el producto escalar.',
              'u · v = −a + a = 0: son perpendiculares.',
              'Lean bien la II: ¿un coseno puede valer 90?'],
      letra:'C', res:'Con u = (x₁, y₁) y v = (x₂, y₂), u · v = x₁x₂ + y₁y₂: u · v = 0, así que la I es falsa y la IV también. La III es verdadera. La II dice «el coseno es 90°»: tal cual, es falsa (el coseno es 0). Son tres.' },
  ] },
{
  id:'cuadrado', n:8, corto:'Elevar al cuadrado', nombre:'Elevar al cuadrado el módulo',
  idea:`${W('‖~u ± ~v‖^2 = ‖~u‖^2 ± 2~u · ~v + ‖~v‖^2')}: el cuadrado del módulo es el producto escalar del vector por sí mismo. Sirve sin componentes.`,
  mide:['I8'],
  ejercicios:[
    { cod:'E21-9', ref:'2.1-9', dif:'A', titulo:'Con la suma y la resta',
      enun:`Dos vectores ${W('~u')} y ${W('~v')} son tales que ${W('‖~u + ~v‖ = 4')} y ${W('‖~u − ~v‖ = 3')}. El producto escalar ${W('~u · ~v')} es igual a:${E21(9)}`,
      opciones:[{ t:Q(7, 3) }, { t:Q(4, 3), error:'dividió los dos módulos' }, { t:Q(7, 2), error:'dividió entre 2 y no entre 4' },
                { t:Q(7, 4), ok:true }, { t:Q(3, 4) }],
      pistas:['Elevar al cuadrado los dos módulos: aparece u · v en los dos.',
              '16 = ‖u‖² + 2u · v + ‖v‖² y 9 = ‖u‖² − 2u · v + ‖v‖².',
              'Al restar, los ‖u‖² y ‖v‖² se van: queda 4u · v = 7.'],
      letra:'D', res:'‖u ± v‖² = ‖u‖² ± 2u · v + ‖v‖²: restando, 16 − 9 = 4u · v, así que u · v = 7/4.' },
    { cod:'E22-9', ref:'2.2-9', dif:'A', titulo:'Con la suma y la resta', soloLamina:true,
      enun:`Dos vectores ${W('~u')} y ${W('~v')} son tales que ${W('‖~u + ~v‖ = 5')} y ${W('‖~u − ~v‖ = 4')}. El producto escalar ${W('~u · ~v')} es igual a:${E22(9)}`,
      opciones:[{ t:'3' }, { t:Q(5, 3) }, { t:Q(9, 2) }, { t:Q(9, 4), ok:true }, { t:Q(3, 4) }],
      pistas:['Elevar al cuadrado los dos módulos: aparece u · v en los dos.',
              '25 = ‖u‖² + 2u · v + ‖v‖² y 16 = ‖u‖² − 2u · v + ‖v‖².',
              'Al restar queda 4u · v = 9.'],
      letra:'D', res:'‖u ± v‖² = ‖u‖² ± 2u · v + ‖v‖²: restando, 25 − 16 = 4u · v, así que u · v = 9/4.' },
    { cod:'E21-14', ref:'2.1-14', dif:'B', titulo:'La ley del paralelogramo',
      enun:`Si ${VV('A')} y ${VV('B')} son vectores cualesquiera, al simplificar ${VV('‖A + B‖^2 + ‖A − B‖^2')} se obtiene:${E21(14)}`,
      opciones:[{ t:VV('2‖A‖^2 + 2‖B‖^2'), ok:true }, { t:VV('‖A‖^2 + ‖B‖^2'), error:'se olvidó de que cada cuadrado aparece dos veces' },
                { t:VV('4A · B'), error:'restó en vez de sumar: eso es ‖A + B‖² − ‖A − B‖²' }, { t:VV('2A · B') }, { t:'0' }],
      pistas:['Desarrollen los dos cuadrados con la fórmula, como un binomio.',
              '‖A + B‖² = ‖A‖² + 2A · B + ‖B‖² y ‖A − B‖² = ‖A‖² − 2A · B + ‖B‖².',
              'Al sumar, los 2A · B se cancelan y los cuadrados quedan dos veces.'],
      letra:'A', res:'‖u ± v‖² = ‖u‖² ± 2u · v + ‖v‖²: la suma da 2‖A‖² + 2‖B‖².' },
    { cod:'E22-14', ref:'2.2-14', dif:'B', titulo:'La ley del paralelogramo', soloLamina:true,
      enun:`Si ${VV('A')} y ${VV('B')} son vectores cualesquiera, al simplificar ${Q(VV('‖A + B‖^2 + ‖A − B‖^2'), '2')} se obtiene:${E22(14)}`,
      opciones:[{ t:VV('‖A‖^2 + ‖B‖^2'), ok:true }, { t:VV('A · B') }, { t:VV('4A · B') }, { t:VV('2A · B') },
                { t:VV('2(‖A‖^2 + ‖B‖^2)'), error:'se olvidó de dividir por 2' }],
      pistas:['Desarrollen los dos cuadrados con la fórmula, como un binomio.',
              'La suma da 2‖A‖² + 2‖B‖²: los 2A · B se cancelan.',
              'No se olviden del 2 de abajo.'],
      letra:'A', res:'‖u ± v‖² = ‖u‖² ± 2u · v + ‖v‖²: la suma da 2‖A‖² + 2‖B‖², y la mitad, ‖A‖² + ‖B‖².' },
    { cod:'E21-8', ref:'2.1-8', dif:'B', titulo:'El coseno sin componentes',
      enun:`Dados los vectores ${W('~u')} y ${W('~v')} tales que ${W('‖~u‖ = 4')}, ${W('‖~v‖ = 6')} y ${W('‖~u + ~v‖ = 7')}. El coseno del ángulo que forman ${W('~u')} y ${W('~v')} es:${E21(8)}`,
      opciones:[{ t:'−3', error:'dio 2 u · v y no siguió' }, { t:Q(1, 16), error:'se le fue el signo' }, { t:`−${Q(1, 16)}`, ok:true },
                { t:Q(2, 3) }, { t:`−${Q(2, 3)}` }],
      pistas:['Elevar al cuadrado ‖u + v‖ da u · v; después, el coseno.',
              '49 = 16 + 2u · v + 36, así que 2u · v = −3.',
              'u · v = −3/2, y el coseno es u · v dividido por los dos módulos.'],
      letra:'C', res:'‖u + v‖² = ‖u‖² + 2u · v + ‖v‖² da u · v = −3/2; cos θ = u · v/(‖u‖ ‖v‖) = (−3/2)/24 = −1/16.' },
    { cod:'E22-8', ref:'2.2-8', dif:'B', titulo:'El coseno sin componentes', soloLamina:true,
      enun:`Dados los vectores ${W('~u')} y ${W('~v')} tales que ${W('‖~u‖ = 9')}, ${W('‖~v‖ = 12')} y ${W('‖~u + ~v‖ = 14')}. El coseno del ángulo que forman ${W('~u')} y ${W('~v')} es:${E22(8)}`,
      opciones:[{ t:`−${Q(13, 216)}` }, { t:Q(29, 216), error:'se le fue el signo' }, { t:`−${Q(29, 216)}`, ok:true },
                { t:Q(2, 3) }, { t:`−${Q(2, 3)}` }],
      pistas:['Elevar al cuadrado ‖u + v‖ da u · v; después, el coseno.',
              '196 = 81 + 2u · v + 144, así que 2u · v = −29.',
              'u · v = −29/2, y se divide por 9 · 12 = 108.'],
      letra:'C', res:'‖u + v‖² = ‖u‖² + 2u · v + ‖v‖² da u · v = −29/2; cos θ = (−29/2)/108 = −29/216.' },
  ] },
{
  id:'angulo', n:9, corto:'El ángulo', nombre:'El coseno dice el ángulo',
  idea:`${M('cos θ = ')}${Q(W('~u · ~v'), W('‖~u‖ ‖~v‖'))}: el signo de ${W('~u · ~v')} dice si el ángulo es agudo, recto u obtuso. Con sentidos contrarios, θ = 180° y cos θ = −1.`,
  mide:['I9'],
  ejercicios:[
    { cod:'E21-18', ref:'2.1-18', dif:'A', titulo:'Sentidos contrarios', largo:true,
      enun:`Dos vectores ${W('~a')} y ${W('~b')} tienen la misma dirección y el mismo módulo, pero tienen sentidos contrarios, entonces el producto escalar de dichos vectores es igual a:${E21(18)}`,
      opciones:[{ t:`El cuadrado del módulo de ${W('~a')}.`, error:'se olvidó de que cos 180° es −1' },
                { t:`El cuadrado del módulo de ${W('~b')}.`, error:'se olvidó de que cos 180° es −1' },
                { t:`El opuesto del cuadrado del módulo ${W('~b')}.`, ok:true },
                { t:`El cuadrado del opuesto del módulo de ${W('~a')}.`, error:'el cuadrado de un opuesto es positivo' },
                { t:`El semiproducto de los módulos de ${W('~a')} y ${W('~b')}.` }],
      pistas:['Sin componentes: u · v = ‖u‖ ‖v‖ cos θ. ¿Qué ángulo forman?',
              'Sentidos contrarios: θ = 180°, y cos 180° = −1.',
              'a · b = ‖a‖ ‖b‖ (−1), y los módulos son iguales: −‖b‖². Cuidado con la D: (−‖a‖)² es positivo.'],
      letra:'C', res:'u · v = ‖u‖ ‖v‖ cos θ: con θ = 180°, a · b = −‖a‖ ‖b‖ = −‖b‖².' },
    { cod:'E22-18', ref:'2.2-18', dif:'A', titulo:'Sentidos contrarios', soloLamina:true, largo:true,
      enun:`Dos vectores ${W('~a')} y ${W('~b')} tienen la misma dirección y el mismo módulo, pero tienen sentidos contrarios, entonces el producto escalar de dichos vectores es igual a:${E22(18)}`,
      opciones:[{ t:`Al módulo de ${W('~a')}.` }, { t:`Al cuadrado del módulo de ${W('~b')}.`, error:'se olvidó de que cos 180° es −1' },
                { t:`El opuesto del cuadrado del módulo ${W('~a')}.`, ok:true },
                { t:`El cuadrado del opuesto del módulo de ${W('~a')}.`, error:'el cuadrado de un opuesto es positivo' },
                { t:`Al módulo de ${W('~b')}.` }],
      pistas:['Sin componentes: u · v = ‖u‖ ‖v‖ cos θ.',
              'Sentidos contrarios: θ = 180°, y cos 180° = −1.',
              'El producto de dos módulos iguales es un cuadrado, no un módulo.'],
      letra:'C', res:'u · v = ‖u‖ ‖v‖ cos θ: con θ = 180°, a · b = −‖a‖².' },
    { cod:'E22-11', ref:'2.2-11', dif:'B', titulo:'El ángulo, con la calculadora',
      enun:`Dados los vectores ${W('~u = (3, 0)')} y ${W('~v = (1, −√2)')}, el ángulo formado por ${W('2~u')} y ${W('−3~v')} es de:${E22(11)}`,
      opciones:[{ t:'54° 44′ 8″', error:'dio el suplemento: se le fue el signo del coseno' }, { t:'35° 15′ 52″', error:'le restó 90° al ángulo' },
                { t:'125° 15′ 52″', ok:true }, { t:'55° 30′ 45″' }, { t:'124° 29′ 15″' }],
      pistas:['cos θ = u · v / (‖u‖ ‖v‖), con los vectores que dice el enunciado: 2u y −3v.',
              '2u = (6, 0) y −3v = (−3, 3√2): el producto es −18, y los módulos, 6 y 3√3.',
              'cos θ = −1/√3: negativo, así que el ángulo es obtuso. La calculadora en grados.'],
      letra:'C', res:'cos θ = u · v/(‖u‖ ‖v‖): −18/(6 · 3√3) = −1/√3, y θ = 125° 15′ 52″.' },
    { cod:'E21-11', ref:'2.1-11', dif:'B', titulo:'El ángulo y su suplemento', soloLamina:true,
      dudoso:'«el ángulo cuyo suplemento es de»: el ángulo entre −2u y 3v es 125° 15′ 52″, y su suplemento, 54° 44′ 8″ (la C). El solucionario marca el ángulo mismo (la E).',
      enun:`Dados los vectores ${W('~u = (3, 0)')} y ${W('~v = (1, −√2)')}, el ángulo formado por ${W('−2~u')} y ${W('3~v')} es el ángulo cuyo suplemento es de:${E21(11)}`,
      opciones:[{ t:'55° 30′ 45″' }, { t:'124° 29′ 15″' }, { t:'54° 44′ 8″', ok:true },
                { t:'35° 15′ 52″', error:'le restó 90° al ángulo, en vez de restarlo de 180°' },
                { t:'125° 15′ 52″', error:'dio el ángulo, y no su suplemento' }],
      pistas:['cos θ = u · v / (‖u‖ ‖v‖), con −2u y 3v.',
              '−2u = (−6, 0) y 3v = (3, −3√2): cos θ = −1/√3, y θ = 125° 15′ 52″.',
              'Lean qué piden: el suplemento de θ es 180° − θ.'],
      letra:'C', res:'cos θ = u · v/(‖u‖ ‖v‖): θ = 125° 15′ 52″, y su suplemento, 180° − θ = 54° 44′ 8″.' },
    { cod:'E21-17', ref:'2.1-17', dif:'C', titulo:'Una ecuación con el coseno',
      enun:`Los vectores ${W('~u')} y ${W('~v')} forman un ángulo α tal que ${M('cos α = ')}${Q(5, 8)}. Si además ${W('~u · ~v = 15')}, ${W('‖~u‖ = x')} y ${W('‖~v‖ = x + 2')}, entonces la suma de los módulos de los vectores ${W('~u')} y ${W('~v')} es:${E21(17)}`,
      opciones:[{ t:'4', error:'dio solo el módulo de u' }, { t:'6', error:'dio solo el módulo de v' }, { t:'−6' },
                { t:'−10', error:'tomó la solución negativa: un módulo no es negativo' }, { t:'10', ok:true }],
      pistas:['u · v = ‖u‖ ‖v‖ cos α: los tres datos van a una sola ecuación.',
              '15 = x(x + 2) · 5/8, o sea x(x + 2) = 24.',
              'La cuadrática da x = 4 o x = −6; un módulo no es negativo. Piden la suma de los dos módulos.'],
      letra:'E', res:'u · v = ‖u‖ ‖v‖ cos α: x(x + 2) = 24, x = 4. Los módulos son 4 y 6, y suman 10.' },
    { cod:'E22-17', ref:'2.2-17', dif:'C', titulo:'Una ecuación con el coseno', soloLamina:true,
      enun:`Los vectores ${W('~u')} y ${W('~v')} forman un ángulo α tal que ${M('cos α = ')}${Q(5, 7)}. Si además ${W('~u · ~v = 25')}, ${W('‖~u‖ = x − 1')} y ${W('‖~v‖ = x + 1')}, entonces la suma de los módulos de los vectores ${W('~u')} y ${W('~v')} es:${E22(17)}`,
      opciones:[{ t:'5', error:'dio solo el módulo de u' }, { t:'7', error:'dio solo el módulo de v' }, { t:'−6' },
                { t:'−12', error:'tomó la solución negativa: un módulo no es negativo' }, { t:'12', ok:true }],
      pistas:['u · v = ‖u‖ ‖v‖ cos α: los tres datos van a una sola ecuación.',
              '25 = (x − 1)(x + 1) · 5/7, o sea x² − 1 = 35.',
              'x = 6 o x = −6; con −6 los módulos serían negativos.'],
      letra:'E', res:'u · v = ‖u‖ ‖v‖ cos α: x² − 1 = 35, x = 6. Los módulos son 5 y 7, y suman 12.' },
  ] },
{
  id:'sombra', n:10, corto:'La sombra', nombre:'La sombra',
  idea:`La proyección de ${W('~u')} sobre ${W('~v')} es ${Q(W('~u · ~v'), W('‖~v‖^2'))}${W('~v')}: la sombra de ${W('~u')} sobre la recta de ${W('~v')}. Si ${W('~u · ~v')} es negativo, apunta al revés de ${W('~v')}.`,
  mide:['I10'],
  ejercicios:[
    { cod:'E21-19', ref:'2.1-19', dif:'B', titulo:'La proyección del versor',
      enun:`Dado el vector ${W('~u = (x, x)')}, siendo ${M('x > 0')}, entonces la proyección del versor de ${W('~u')} sobre el eje X, es:${E21(19)}`,
      opciones:[{ t:'(1, 0)' }, { t:`(${Q('√2', '2')}, ${Q('√2', '2')})`, error:'dio el versor, sin proyectarlo' }, { t:'(−1, 0)' },
                { t:`(${Q('√2', '2')}, 0)`, ok:true }, { t:`(−${Q('√2', '2')}, 0)` }],
      pistas:['Dos pasos: el versor de u (u dividido por su módulo) y su sombra sobre el eje X.',
              'El versor es (x, x)/(x√2) = (√2/2, √2/2): no depende de x.',
              'La sombra sobre el eje X se queda con la primera componente: la segunda pasa a 0.'],
      letra:'D', res:'proy_ı w = (w · ı) ı: el versor es (√2/2, √2/2), y su proyección sobre el eje X, (√2/2, 0).' },
    { cod:'E22-19', ref:'2.2-19', dif:'B', titulo:'La proyección del versor', soloLamina:true,
      enun:`Dado el vector ${W('~u = (−x, −x)')}, siendo ${M('x > 0')}, entonces la proyección del versor de ${W('~u')} sobre el eje X, es:${E22(19)}`,
      opciones:[{ t:'(1, 0)' }, { t:`(−${Q('√2', '2')}, −${Q('√2', '2')})`, error:'dio el versor, sin proyectarlo' }, { t:'(−1, 0)' },
                { t:`(−${Q('√2', '2')}, 0)`, ok:true }, { t:`(${Q('√2', '2')}, 0)`, error:'se le fue el signo: u apunta a la izquierda' }],
      pistas:['Dos pasos: el versor de u y su sombra sobre el eje X.',
              'El versor es (−x, −x)/(x√2) = (−√2/2, −√2/2).',
              'La sombra se queda con la primera componente, con su signo.'],
      letra:'D', res:'proy_ı w = (w · ı) ı: el versor es (−√2/2, −√2/2), y su proyección sobre el eje X, (−√2/2, 0).' },
    { cod:'E21-20', ref:'2.1-20', dif:'C', titulo:'El doble del ángulo',
      enun:`El ángulo formado por los vectores ${W('~u')} y ${W('~v')} es el doble del ángulo formado por ${W('~u')} y la proyección de ${W('~u')} sobre ${W('~v')}. Si ${W('~u ≠ ~v')} y ${W('‖~u‖ = ‖~v‖ = 4')}, el producto escalar ${W('~u · ~v')} es igual a:${E21(20)}`,
      opciones:[{ t:'−2' }, { t:'2' }, { t:'4' }, { t:'8', error:'usó el ángulo con la proyección, 60°, y no el de u con v' }, { t:'−8', ok:true }],
      pistas:['La proyección está sobre la recta de v: apunta como v si u · v es positivo, y al revés si es negativo.',
              'Si apuntara como v, el ángulo sería el mismo θ, y θ = 2θ solo da 0°: u sería igual a v.',
              'Apunta al revés: el ángulo con la proyección es 180° − θ, y θ = 2(180° − θ).'],
      letra:'E', res:'u · v = ‖u‖ ‖v‖ cos θ: θ = 2(180° − θ) da θ = 120°, y u · v = 16 cos 120° = −8.' },
    { cod:'E22-20', ref:'2.2-20', dif:'C', titulo:'El triple del ángulo', soloLamina:true,
      enun:`El ángulo formado por los vectores ${W('~u')} y ${W('~v')} es el triple del ángulo formado por ${W('~u')} y la proyección de ${W('~u')} sobre ${W('~v')}. Si ${W('~u ≠ ~v')} y ${W('‖~u‖ = ‖~v‖ = 4')}, el producto escalar ${W('~u · ~v')} es igual a:${E22(20)}`,
      opciones:[{ t:M('−2√2') }, { t:M('−√2') }, { t:'−2' }, { t:'−8' }, { t:M('−8√2'), ok:true }],
      pistas:['La proyección apunta como v si u · v es positivo, y al revés si es negativo.',
              'Si apuntara como v, θ = 3θ solo da 0°: u sería igual a v.',
              'Apunta al revés: θ = 3(180° − θ).'],
      letra:'E', res:'u · v = ‖u‖ ‖v‖ cos θ: θ = 3(180° − θ) da θ = 135°, y u · v = 16 cos 135° = −8√2.' },
  ] },
{
  id:'conceptuales', n:11, corto:'Conceptuales', nombre:'Conceptuales',
  idea:'Verdadero o falso sobre definiciones y propiedades generales: se resuelven en clase, entre todos, con un ejemplo o un contraejemplo.',
  mide:[],
  ejercicios:[
    { cod:'E21-7', ref:'2.1-7', dif:'', titulo:'Lo que dice el producto escalar', sinClave:true, largo:true,
      enun:`De las siguientes afirmaciones:${af(
        `I) Si los vectores no nulos ${W('~u')} y ${W('~v')} son opuestos, entonces ${W('~u · ~v = −‖~u‖^2')}`,
        'II) Si el producto escalar de dos vectores no nulos es negativo, entonces dichos vectores forman un ángulo obtuso.',
        'III) Todo vector unitario es versor de algún vector.',
        `IV) Si los vectores no nulos ${W('~u + ~v')} y ${W('~u − ~v')} son perpendiculares, entonces ${W('‖~u‖^2 = ‖~v‖^2')}`)}La cantidad de opciones falsas es:${E21(7)}`,
      opciones:[{ t:'Una' }, { t:'Cuatro' }, { t:'Cero' }, { t:'Dos' }, { t:'Tres' }] },
    { cod:'E22-7', ref:'2.2-7', dif:'', titulo:'Lo que dice el producto escalar', sinClave:true, soloLamina:true, largo:true,
      enun:`De las siguientes afirmaciones:${af(
        `I) Si los vectores no nulos ${W('~u')} y ${W('~v')} son opuestos, entonces ${W('~u · ~v = 0')}`,
        'II) Si el producto escalar de dos vectores no nulos es negativo, entonces dichos vectores forman un ángulo es obtuso o llano',
        'III) Todo vector unitario es versor de algún vector no nulo.',
        `IV) Si los vectores no nulos ${W('~u + ~v')} y ${W('~u − ~v')} son perpendiculares, entonces ${W('‖~u‖^2 = ‖~v‖^2')}`)}La cantidad de opciones falsas es:${E22(7)}`,
      opciones:[{ t:'Una' }, { t:'Cuatro' }, { t:'Cero' }, { t:'Dos' }, { t:'Tres' }] },
    { cod:'E21-13', ref:'2.1-13', dif:'', titulo:'¿Vector o escalar?', sinClave:true, largo:true,
      enun:`Dados ${W('~u')}, ${W('~v')} y ${W('~w')} vectores de ℝ² y un escalar k, entonces:${af(
        `I) ${W('~u + ~v')} es un vector.`, `II) ${W('~u · (~v + ~w)')} es un vector.`, `III) ${W('k(~u − ~v)')} es un escalar.`,
        `IV) ${M('cos θ = ')}${Q(W('~u · ~v'), W('‖~u‖ ‖~v‖'))}, donde ${W('~u · ~v')} es siempre positivo.`)}La cantidad de afirmaciones falsas es:${E21(13)}`,
      opciones:[{ t:'1' }, { t:'2' }, { t:'3' }, { t:'4' }, { t:'0' }] },
    { cod:'E22-13', ref:'2.2-13', dif:'', titulo:'¿Vector o escalar?', sinClave:true, soloLamina:true, largo:true,
      enun:`Dados ${W('~u')}, ${W('~v')} y ${W('~w')} vectores de ℝ² y un escalar k, entonces:${af(
        `I) ${W('‖~u + ~v‖')} es un vector.`, `II) ${W('~u · (~v + ~w)')} es un escalar.`, `III) ${W('k(~u − ~v)')} es un vector.`,
        `IV) ${M('cos θ = ')}${Q(W('~u · ~v'), W('‖~u‖ ‖~v‖'))}, donde ${W('~u · ~v')} es un número real negativo.`)}La cantidad de afirmaciones verdaderas es:${E22(13)}`,
      opciones:[{ t:'1' }, { t:'2' }, { t:'3' }, { t:'4' }, { t:'0' }] },
    { cod:'E21-15', ref:'2.1-15', dif:'', titulo:'Colineales, versor y proyección', sinClave:true, largo:true,
      enun:`De las siguientes afirmaciones, la falsa es:${E21(15)}`,
      opciones:[{ t:'Dos vectores no nulos que forman un ángulo de 0° son colineales.' },
                { t:'Dos vectores no nulos que forman un ángulo de 180° son colineales.' },
                { t:'Dos vectores colineales pueden tener sentidos opuestos.' },
                { t:'Si dos vectores no nulos tienen el mismo versor, dichos vectores son iguales.' },
                { t:`Dados los vectores ${W('~u ≠ ~0')} y ${W('~v ≠ ~0')}, el vector ${W('proy_~v ~u')} es el producto de un escalar por el vector ${W('~v')}.` }] },
    { cod:'E22-15', ref:'2.2-15', dif:'', titulo:'Colineales, versor y proyección', sinClave:true, soloLamina:true, largo:true,
      enun:`De las siguientes afirmaciones, la falsa es:${E22(15)}`,
      opciones:[{ t:'Dos vectores no nulos que forman un ángulo de 0° son colineales.' },
                { t:'Dos vectores no nulos que forman un ángulo de 180° son colineales.' },
                { t:'Dos vectores colineales pueden tener sentidos opuestos.' },
                { t:`Si ${W('~u')} es el versor del vector ${W('~v ≠ ~0')} entonces siempre se cumple que ${W('~u · ~v = 1')}.` },
                { t:`Dados los vectores ${W('~u ≠ ~0')} y ${W('~v ≠ ~0')}, el vector ${W('proy_~v ~u')} es el producto de un escalar por el vector ${W('~v')}.` }] },
  ] },
] };
