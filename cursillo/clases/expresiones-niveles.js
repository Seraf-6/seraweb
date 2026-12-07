/* SeraWeb · Cursillo · Expresiones algebraicas por niveles: los ejercicios.

   El nivel 1 son los 40 ejercicios propuestos de Introducción al Álgebra de
   Matemáticas esenciales (5.4, págs. 120 a 127); sus datos (el enunciado, las
   opciones, la letra, la resolución) están en expresiones-ejercicios.js, los mismos
   que usa la clase de teoría. 15 de ellos están también en el material del Poli
   (Ejercitario 6.1 y 6.2): van una sola vez, con las dos fuentes. Acá se agrega lo de
   esta clase: las siete categorías con su color, las tres pistas de cada ejercicio y
   los que van sin clave.

   El nivel 2 son los 15 del material del Poli que no están en Matemáticas esenciales
   (el 2, 7, 8, 9 y 10 del Ejercitario 6.2 y el Cuestionario entero), en cinco
   categorías: cuatro con el color de la del nivel 1 que les toca y una nueva, el
   valor numérico.

   Este archivo lo leen dos páginas:
     · expresiones-niveles.html, la clase por niveles;
     · expresiones-niveles-lamina.html, la lámina para imprimir.
   Se carga después de assets/pizarra.js y de expresiones-ejercicios.js (usa M, Q,
   MF, fte, af, refPoli, POLI_EN y EJ_ALG).
   Todo se recalcula en verificacion/cursillo_expresiones_niveles.py. */

/* las tres pistas de cada ejercicio del nivel 1: la idea, cómo plantearlo y el paso
   donde se traban */
const PISTAS1 = {
  1:['Cada frase es una cuenta: gastar resta, recibir suma.', 'Los 5 lápices a d cada uno cuestan 5 · d.', 'Gasta a, recibe c y paga 5d: nada más.'],
  2:['Desde las edades de dentro de 8 años se vuelve a hoy restando 8.', 'Hoy José tiene m − 8 y Luis m − 10.', 'Hace 7 años: se resta 7 a cada uno, y después se suman las dos edades.'],
  4:['Hacia atrás: lo que tenía es todo lo que gastó más lo que le sobró.', 'Las camisas cuestan (m + 2) · x y las remeras (n + 2) · y.', 'Lo que sobró, z, se suma: no se resta.'],
  10:['Multiplicar por un número no cambia el grado.', 'A, 2B y 3C tienen grados 3, 2 y 4.', 'Al sumar, el grado es el mayor, y ningún otro sumando tiene grado 4: no se anula.'],
  11:['Al multiplicar, los grados se suman.', 'Se suman los tres: 3 + 2 + 4.', 'No es el mayor: eso es para la suma.'],
  12:['Primero el grado de A · B · C, como en el 11.', 'Al elevar al cuadrado, el grado se multiplica por 2.', 'Da 18, que no está entre las opciones.'],
  13:['Primero el grado de A + B + C: el mayor.', 'Al elevar al cubo, el grado se multiplica por 3.', 'Da 12, que no está entre las opciones.'],
  14:['Una por una, con un ejemplo chico de cada una.', 'I: x² + 1 y −x² + x suman x + 1, de grado 1. III: x · x = x².', 'Al multiplicar, los grados se suman: n + n = 2n, no n².'],
  15:['Se suman los términos semejantes.', 'Los de x⁴: 4x⁴ + 2x⁴ = 6x⁴.', 'El término de mayor grado no se anula: el grado es el suyo.'],
  31:['El grado de un término es la suma de los exponentes de sus letras.', 'I: 7xy³ tiene grado 1 + 3 = 4. II: los términos tienen grado 2n + 1 y 2n + 3.', 'III: semejantes quiere decir la misma parte literal, con los mismos exponentes.'],
  34:['Una por una, con un ejemplo.', 'A: 2x + 3 tiene término independiente. B: P(x) + 5 tiene el grado de P(x).', 'E: con n > 1, n² es mayor que n, y la resta tiene el grado del mayor.'],
  30:['Para clasificar se miran solo las letras.', 'La raíz de −√2 a está sobre el 2, no sobre la a; el 2 de 5x/2 es un número.', 'Ninguna letra está bajo una raíz ni abajo, y sus exponentes son naturales.'],
  32:['La suma de los coeficientes es −3 + 1 − 6 + 1.', 'El grado absoluto es el mayor exponente, 2n + 3: −7 = 2n + 3.', 'Con n = −5 los exponentes son negativos: las x quedan abajo.'],
  36:['Homogéneo: todos los términos tienen el mismo grado, 7.', 'Un término a la vez: m + 2 + n = 7, m + 1 + 2 = 7, 2p + q = 7, q − 1 + 5 = 7.', 'Pide m + n + p, no q.'],
  37:['Homogéneo: los tres términos tienen el mismo grado.', 'x² es de grado 2, así que y elevada a la n y z elevada a la n también: n = 2.', 'Al sumar los coeficientes, la a se va.'],
  38:['Primero se suman los tres polinomios: se juntan los semejantes.', 'Se mira qué términos se anulan y cuál queda con el mayor grado.', 'El grado absoluto es igual al coeficiente del término de menor grado: es una ecuación en a.'],
  3:['Antes de simplificar, mirar el dato de x e y.', 'x = y, así que el último factor, x − y, vale 0.', 'Algo por 0 es 0: no hace falta simplificar nada.'],
  5:['De adentro hacia afuera: primero los paréntesis.', '−(5 − n) = −5 + n y −(−3 + m²) = 3 − m².', 'Los dos menos de adelante, el de la llave y el del corchete, se anulan.'],
  6:['Se saca el paréntesis: el menos cambia los dos signos.', 'Se juntan las a por un lado y las b por el otro.', 'Las ⅔a se anulan; las b: −¾b − ¼b.'],
  7:['P − Q: a Q se le cambian todos los signos.', 'Se ordenan los dos por grado antes de restar.', '−(−7x) es +7x.'],
  8:['A + B − C: a C se le cambian todos los signos.', 'Se juntan los semejantes: los mn², los m²n y los n³.', 'Las mn²: −¼ + ⅛ − ⅛.'],
  21:['Primero la suma de los tres, después la resta.', 'La suma da 5x − 5y³ + 5xy.', 'Al restar 5x − 10y³ cambian los dos signos: −5x + 10y³.'],
  22:['Lo que hay que añadir es la suma menos lo que ya está.', '3x − (3x² − 5x + 6).', 'El menos cambia los tres signos.'],
  9:['Es una resta: minuendo menos sustraendo.', 'El cuadrado de un binomio tiene tres términos: el doble producto no se olvida.', 'a^k · a^(−k) = a⁰ = 1.'],
  20:['Pide la falsa.', 'Probar cada ley con números: 2³ · 2⁴.', '2³ · 2⁴ = 2⁷: la base se deja y se suman los exponentes.'],
  24:['Todo es potencia de 3: se escriben todas así.', 'Arriba se suman los exponentes; abajo, potencia de potencia multiplica.', 'Al dividir se restan: el de arriba menos el de abajo.'],
  25:['La distributiva adentro del corchete, término por término.', '10 · y/10 = y y 10 · 1/5 = 2.', 'Casi todo se anula.'],
  16:['Se completa el dividendo: falta el término en a.', '6a⁴ − a³ + 5a² + 0a − 14, entre 2a² − 3a + 7.', 'En cada resta se cambian los signos de lo que se resta.'],
  17:['Se ordena y se completa: a⁴ + 0a³ − a² − 2a − 1.', 'Primero entre primero: a⁴ entre a² es a².', 'Es la división de la diapositiva 22 de Principia.'],
  18:['Conviene dividir primero (a² + 9a + 20) entre (a + 5).', 'Da a + 4, exacta.', '(a + 4)(a − 4) es una diferencia de cuadrados.'],
  19:['Es una división con fracciones: igual que con enteros.', '⅓a³ entre ⅔a es ½a².', 'Control: el divisor por el cociente tiene que dar el dividendo.'],
  23:['Primero se juntan los semejantes y se ordena por x.', 'x⁴ + x³y + 3x²y² − 2xy³ + 2y⁴, entre x² − xy + y².', 'Se termina cuando lo que queda ya no tiene x.'],
  27:['Conviene llamar u a m + n.', '(u² − 6u + 12) entre (u − 3): Ruffini con 3.', 'C − R = u − 6: el −6 no tiene el grado de u.'],
  29:['Primero el cociente: es la división del 17.', 'El cociente es a² − a − 1; se le suma ½a² + 2a + ⅙.', 'El término independiente es −1 + ⅙: ¿qué clase de número es?'],
  35:['Primero la diferencia: el segundo polinomio cambia todos sus signos.', 'Queda x⁴ + 3x³ + 5x² − 2x + 3, entre x² − 2x + 1.', 'La suma de los coeficientes de un polinomio es su valor en x = 1.'],
  39:['Es una división de polinomios en a y b, ordenados por a.', 'a³ entre a² es a: el cociente empieza por a.', 'El opuesto de ½b − a es a − ½b.'],
  26:['Teorema del resto: el resto de dividir entre x − 12 es P(12).', '144k + 24m − 12 + 12 = 24m.', 'k = 0: ¿qué es el «módulo de la suma»?'],
  28:['Divisible quiere decir resto 0.', 'Se reemplaza m por −5, el número que anula m + 5.', 'k = 7/5: se lee cada opción con ese número.'],
  33:['Dos datos, dos teoremas del resto.', 'Divisible entre x + 1: P(−1) = 0. Entre x − 1, el resto es Q(1) = 2.', 'N = −5: un negativo no es natural.'],
  40:['2x + 3 se anula en x = −3/2.', 'P(−3/2) = 0 da una ecuación en k.', 'Pide de qué número es k el inverso aditivo.'],
};

/* Los que en Matemáticas esenciales están mal impresos y en el Poli no: van sin
   clave (lo decidió Juan), con el texto del libro. Su respuesta, la que sale con el
   texto del Poli, va a las Notas. */
const SIN_CLAVE1 = {
  27:'la C (tres falsas), leyendo el dividendo entre paréntesis, como en el Poli',
  35:'la D (20), leyendo «7 y», como en el Poli',
  38:'la B (−3/2), con los términos sin la y, como en el Poli; tal cual da −9/2, que no está',
  39:'la D (2a), con el dividendo como en el Poli',
};
/* lo que dice el solucionario del Poli cuando no coincide */
const AVISO_POLI = {
  29:'El solucionario del Poli (6.1-4) marca la E, «ninguna»: copia ⅕ en lugar de ⅙ y da las cuatro por falsas. Con el ⅙ del enunciado el término independiente es −5/6 = −0,8333…, periódico mixto y fracción propia: la B.',
  30:'El solucionario del Poli (6.1-5) marca la D: lee la a debajo de la raíz, √(2a). Como está impreso, la raíz cubre solo el 2, y los tres son enteros: la C.',
};

/* el nivel 1, como se proyecta: cada ejercicio con su fuente del Poli, sus pistas y,
   los mal impresos, sin clave */
const N1 = Object.fromEntries(EJ_ALG.map(e => {
  const sc = SIN_CLAVE1[e.n];
  return [e.n, { ...e, poli:POLI_EN[e.n], pistas:PISTAS1[e.n], avisoPoli:AVISO_POLI[e.n],
    ...(sc ? { sinClave:true, conceptual:sc, letra:'', opciones:e.opciones.map(o => ({ t:o.t })) } : {}) }];
}));

/* ══════════════ el nivel 2: los 15 del Poli que no están en el nivel 1 ══════════════
   Cada uno: cod (E62-7 es el 7 del Ejercitario 6.2; Cu-3, el 3 del Cuestionario), su
   fuente, el enunciado y las opciones tal cual, la letra, las tres pistas y la
   resolución. dudoso: lo que hay que avisar de la clave. */
const fteC = n => fte(`Cuestionario de la unidad 7, ejercicio ${n}`);
const fteR = cod => fte(refPoli(cod));
const NIVEL2 = [
  { cod:'E62-2', ref:'6.2-2', titulo:'El valor numérico con M, N y K',
    enun:`Al hallar el valor numérico de ${Q('M^(−2)N', '3')}${M(' + (M^3N^(−2) ÷ K^(−1)) ÷ ')}${Q('M + N^(−1)', '5')}${M(' − ')}${Q(1, 4)}, para ${M('M = 2')}, ${M('N = 3')} y ${M('K = 0,2')}, se obtiene:${fteR('E62-2')}`,
    opciones:[{ t:'Una fracción cuya suma de términos es 30.' }, { t:'Una fracción impropia.' },
              { t:'Una fracción cuya diferencia positiva de términos es 13.', ok:true }, { t:'Un número par.' }, { t:'Un número impar.' }],
    pistas:['Se reemplaza cada letra por su número, entre paréntesis.', 'M^(−2) = 1/4, N^(−2) = 1/9, K^(−1) = 5 y N^(−1) = 1/3.', 'El primer término, 1/4, se anula con el − 1/4 del final.'],
    letra:'C', res:'1/4 + (8/9 ÷ 5) ÷ (7/15) − 1/4 = 8/45 · 15/7 = 8/21, y 21 − 8 = 13.' },
  { cod:'E62-7', ref:'6.2-7', titulo:'El resto es 7',
    enun:`El resto de dividir ${M('4x^3 − x^2 + mx + 3')} por ${M('x + 2')} es igual a 7, entonces el valor de ${M('(2m + 5)')} es:${fteR('E62-7')}`,
    opciones:[{ t:'−20', error:'dio m, no 2m + 5' }, { t:'−30' }, { t:'−35', ok:true }, { t:'40' }, { t:'45' }],
    pistas:['Teorema del resto: el resto de dividir entre x + 2 es P(−2).', '4(−2)³ − (−2)² + m(−2) + 3 = 7.', 'm = −20, pero pide 2m + 5.'],
    letra:'C', res:'−32 − 4 − 2m + 3 = 7, así que m = −20 y 2m + 5 = −35.' },
  { cod:'E62-8', ref:'6.2-8', titulo:'Los exponentes con x',
    enun:`Al dividir ${M('(3a^(x + 5) − 10a^(x + 4) + 19a^(x + 3) − 8a^(x + 2) + 5a^(x + 1)) ÷ (a^2 − 3a + 5)')} se obtiene como cociente un polinomio ${M('P(a)')}. El cociente entre los coeficientes de los términos de grado ${M('(x + 1)')} y ${M('(x + 3)')}, de ${M('P(a)')}, es igual a:${fteR('E62-8')}`,
    opciones:[{ t:Q(1, 2) }, { t:Q(1, 3), ok:true }, { t:Q(1, 5) }, { t:'4' }, { t:'−2' }],
    pistas:['Están ordenados por las potencias de a, de la mayor a la menor: la x es parte del exponente.', 'Primero entre primero: 3a^(x + 5) entre a² es 3a^(x + 3).', 'Se comparan los coeficientes de a^(x + 1) y de a^(x + 3), en ese orden.'],
    letra:'B', res:'El cociente es 3a^(x + 3) − a^(x + 2) + a^(x + 1), exacto: el coeficiente de grado x + 1 es 1 y el de grado x + 3, 3. 1 entre 3 es 1/3.' },
  { cod:'E62-9', ref:'6.2-9', titulo:'Dividido por √3 x − 1',
    enun:`Dividiéndose un polinomio ${M('P(x)')} por ${M('(3x + 5)')} se obtiene como cociente ${M('(x − 2)')} y como resto ${M('(x + 5)')}, el resto de dividir ${M('P(x)')} por ${M('√3 x − 1')} es:${fteR('E62-9')}`,
    opciones:[{ t:'2' }, { t:'−2', error:'reemplazó x por 1: la raíz de √3 x − 1 es 1/√3' }, { t:'−4', ok:true }, { t:'10' }, { t:'−12' }],
    pistas:['Dividendo = divisor · cociente + resto.', 'P(x) = (3x + 5)(x − 2) + x + 5 = 3x² − 5.', '√3 x − 1 se anula en x = 1/√3, y (1/√3)² = 1/3.'],
    letra:'C', res:'P(x) = 3x² − 5, y P(1/√3) = 3 · 1/3 − 5 = −4.' },
  { cod:'E62-10', ref:'6.2-10', titulo:'Dos restos iguales',
    enun:`El resto de dividir ${M('x^2 + 4x − 2k')} entre ${M('x + 1')} es el mismo resto que resulta de dividir ${M('x^2 − 2x + 3k')} entre ${M('x − 1')}. Por lo tanto, el valor del opuesto de ${M('k')} es un número:${fteR('E62-10')}`,
    opciones:[{ t:'Primo' }, { t:'Natural' }, { t:'Decimal Periódico' }, { t:'Compuesto' }, { t:'Decimal Exacto', ok:true }],
    pistas:['Dos teoremas del resto: uno en x = −1 y otro en x = 1.', '1 − 4 − 2k = 1 − 2 + 3k.', 'k = −2/5, pero pide el opuesto.'],
    letra:'E', res:'−3 − 2k = −1 + 3k, así que k = −2/5; su opuesto, 2/5 = 0,4, es un decimal exacto.' },
  { cod:'Cu-1', ref:'Cuestionario 1', titulo:'Divisible entre x − y',
    enun:`El valor de ${M('k')} para que ${M('x^4 + ky^4 − (x + y)^4')} sea divisible entre ${M('(x − y)')} es:${fteC(1)}`,
    opciones:[{ t:'14' }, { t:'16', error:'se olvidó del x⁴: k − 16 = 0' }, { t:'15', ok:true }, { t:'17', error:'pasó el 1 sumando: k = 16 + 1' }, { t:'20' }],
    pistas:['Divisible entre x − y: se reemplaza x por y, y tiene que dar 0.', 'y⁴ + ky⁴ − (2y)⁴ = 0.', '(2y)⁴ = 16y⁴, no 2y⁴.'],
    letra:'C', res:'y⁴ + ky⁴ − 16y⁴ = 0: 1 + k − 16 = 0, k = 15.' },
  { cod:'Cu-2', ref:'Cuestionario 2', titulo:'x⁴ − 16',
    enun:`La expresión ${M('x^4 − 16')} NO es divisible por:${fteC(2)}`,
    opciones:[{ t:M('x^2 + 4') }, { t:M('x^2 − 1'), ok:true }, { t:M('x + 2') }, { t:M('x − 2') }, { t:'1' }],
    pistas:['x⁴ − 16 es una diferencia de cuadrados.', 'x⁴ − 16 = (x² − 4)(x² + 4) = (x − 2)(x + 2)(x² + 4).', 'Con el teorema del resto: x² − 1 se anula en x = 1, y 1 − 16 no es 0.'],
    letra:'B', res:'x⁴ − 16 = (x − 2)(x + 2)(x² + 4): no es divisible por x² − 1 (y todo es divisible por 1).' },
  { cod:'Cu-3', ref:'Cuestionario 3', titulo:'Llaves, corchetes y paréntesis',
    enun:`Al resolver la expresión ${M('a − {2b + [3c − 3a − (a + b)] + 2a − (b + 3c)}')} se obtiene:${fteC(3)}`,
    opciones:[{ t:'Un binomio cuya suma de coeficientes es − 2' }, { t:'Un monomio cuyo coeficiente numérico es un número primo', ok:true },
              { t:'Un binomio cuyos coeficientes suman 1' }, { t:`Un monomio que indica el triple del valor de ${M('−a')}.` },
              { t:'Un binomio cuyos coeficientes son números opuestos' }],
    pistas:['De adentro hacia afuera: primero el (a + b).', 'El corchete da 3c − 4a − b.', 'Dentro de la llave todo se anula menos −2a.'],
    letra:'B', res:'La llave da 2b + 3c − 4a − b + 2a − b − 3c = −2a, y a − (−2a) = 3a: un monomio de coeficiente 3, primo. No es el triple de −a, que sería −3a.' },
  { cod:'Cu-4', ref:'Cuestionario 4', titulo:'a⁶ − b⁶', sinClave:true, conceptual:'Una, la A: solo la III',
    enun:`La expresión ${M('a^6 − b^6')} NO es divisible por:${af(`I) ${M('a^2 − b^2')}`, `II) ${M('a^3 + b^3')}`, `III) ${M('a^2 + b^2')}`, `IV) ${M('a^3 − b^3')}`)}Es/son correcta/s${fteC(4)}`,
    opciones:[{ t:'Una' }, { t:'Dos' }, { t:'Tres' }, { t:'Todas' }, { t:'Ninguna' }],
    pistas:['a⁶ − b⁶ = (a³ − b³)(a³ + b³).', 'Y también (a² − b²)(a⁴ + a²b² + b⁴).', 'Probar con números: a = 2 y b = 1 dan 63, y a² + b² = 5 no divide a 63.'],
    letra:'', res:'Es divisible por a² − b², a³ + b³ y a³ − b³, y no por a² + b² (con a = 2 y b = 1, 63 no es múltiplo de 5): una sola de las cuatro es correcta.',
    dudoso:'El Poli marca la C (Tres): cuenta las tres por las que sí es divisible. Como está escrito, la única por la que a⁶ − b⁶ NO es divisible es a² + b²: una sola, la A. Va sin clave, para discutirlo en clase.' },
  { cod:'Cu-5', ref:'Cuestionario 5', titulo:'El cociente por aˣ',
    enun:`El resultado de multiplicar, el cociente entre ${M('a^(x + 3) + a^x')} y ${M('a + 1')}, por ${M('a^x')} es:${fteC(5)}`,
    opciones:[{ t:M('a^(x + 2) − a^(x + 1) + a^x'), error:'no multiplicó por aˣ' }, { t:M('a^(x + 3) + a^(x + 2) + a^(x + 1)') },
              { t:M('a^(2x + 2) + a^(2x + 1) + a^(2x)'), error:'factorizó a³ + 1 como (a + 1)(a² + a + 1)' },
              { t:M('a^(2x + 2) − a^(2x + 1) + a^(2x)'), ok:true }, { t:M('a^(2x + 2) − 3a^(2x + 1) + a^(2x)') }],
    pistas:['Se saca factor común: a^(x + 3) + a^x = a^x(a³ + 1).', 'a³ + 1 = (a + 1)(a² − a + 1): la división es exacta.', 'Al multiplicar por a^x se suman los exponentes: a^x · a^x = a^(2x).'],
    letra:'D', res:'El cociente es a^x(a² − a + 1); por a^x: a^(2x + 2) − a^(2x + 1) + a^(2x).' },
  { cod:'Cu-6', ref:'Cuestionario 6', titulo:'El resto es 3',
    enun:`El polinomio ${M('P(x) = x^4 + px^3 − 2px^2 − 18x + 12')} al ser dividido por ${M('x − 3')} deja resto igual a 3 unidades, entonces el valor de ${M('p^3')} es igual a:${fteC(6)}`,
    opciones:[{ t:'16' }, { t:'−16' }, { t:'−81' }, { t:'−64', ok:true }, { t:'−27' }],
    pistas:['Teorema del resto: P(3) = 3.', '81 + 27p − 18p − 54 + 12 = 3.', 'p = −4, pero pide p³.'],
    letra:'D', res:'39 + 9p = 3, p = −4 y p³ = −64.' },
  { cod:'Cu-7', ref:'Cuestionario 7', titulo:'Cuatro proposiciones', largo:true,
    enun:`Con respecto a las siguientes proposiciones, indica la correcta:${af(
      `I) Si ${M('P(x)')} es un polinomio de 1º grado, entonces ${M('√(P(x))')} también es de 1º grado`,
      `II) Si ${M('P(x)')} es un polinomio completo, entonces es un polinomio de más de un término.`,
      `III) Si ${M('P(x)')} es un polinomio de 2º grado, entonces ${M('5 × P(x)')} tiene el mismo grado`,
      `IV) Si ${M('P(x) × Q(x)')} es de 6º grado, entonces ${M('Q(x)')} y ${M('P(x)')} son de 3° grado`)}La cantidad de proposiciones verdaderas es:${fteC(7)}`,
    opciones:[{ t:'Una' }, { t:'Dos', ok:true }, { t:'Tres' }, { t:'Todas' }, { t:'Ninguna' }],
    pistas:['Una por una, con un ejemplo.', 'I: √(x + 1) no es un polinomio. III: el 5 no cambia el grado.', 'IV: x² · x⁴ tiene grado 6.'],
    letra:'B', res:'I falsa, II verdadera, III verdadera, IV falsa: dos.',
    dudoso:'La II es verdadera si completo quiere decir «con todos los grados, desde el mayor hasta el 0» y el polinomio tiene grado 1 o más. Un número solo (grado 0) es completo y tiene un término: si se lo cuenta, la II es falsa y queda una, la A.' },
  { cod:'Cu-8', ref:'Cuestionario 8', titulo:'Restar, sumar y dividir', largo:true,
    enun:`El cociente del polinomio que resulta de restar ${M('3x − (5y + [−2x + {y − 7 + x} − (−x + y)]) + 5y')}; de la suma de ${M('−3x^4 + 7x^2 − x + 5')} con ${M('4x^4 + 2x^3 − 9x^2 + 7x − 4')} entre el binomio ${M('x + 3')} es un:${af('I) Un cuatrinomio cubo perfecto', 'II) Un trinomio cuadrado perfecto', 'III) Un polinomio cuyo término independiente es el módulo de la adición', 'IV) Un polinomio entero, homogéneo y completo')}Es(son) falsa(s):${fteC(8)}`,
    opciones:[{ t:'Una' }, { t:'Dos' }, { t:'Tres', ok:true }, { t:'Todas' }, { t:'Ninguna' }],
    pistas:['Primero la expresión con signos: de adentro hacia afuera da 3x + 7.', 'La suma da x⁴ + 2x³ − 2x² + 6x + 1, y se le resta 3x + 7.', 'x⁴ + 2x³ − 2x² + 3x − 6 entre x + 3: Ruffini con −3.'],
    letra:'C', res:'El cociente es x³ − x² + x (con resto −6). I, II y IV son falsas; la III es verdadera: el término independiente es 0, el módulo de la adición. Tres falsas.' },
  { cod:'Cu-9', ref:'Cuestionario 9', titulo:'x²ⁿ + 1 entre x + 1',
    enun:`El resto de la división del polinomio ${M('x^(2n) + 1')} (${M('n')} un número natural distinto de cero) entre el binomio ${M('x + 1')}, es:${fteC(9)}`,
    opciones:[{ t:'Siempre 0' }, { t:`0, si y solamente si, ${M('n')} es un número impar` }, { t:`2, si y solamente si, ${M('n')} es un número par` },
              { t:'Siempre 2', ok:true }, { t:`− 2, si y solamente si, ${M('n')} es un número impar` }],
    pistas:['Teorema del resto: se reemplaza x por −1.', '(−1)^(2n): el exponente es par, sea n par o impar.', 'Cualquier potencia par de −1 es 1.'],
    letra:'D', res:'(−1)^(2n) + 1 = 1 + 1 = 2, para todo n.' },
  { cod:'Cu-10', ref:'Cuestionario 10', titulo:'A(x) y B(x)', largo:true,
    enun:`Dadas las siguientes proposiciones:${af(
      `I) Dos polinomios ${M('A(x)')} y ${M('B(x)')} son homogéneos, entonces ${M('A(x)')} y ${M('B(x)')} tienen el mismo grado absoluto`,
      `II) Si el polinomio ${M('B(x)')} es de segundo grado y es completo, entonces ${M('B(x)')} es un trinomio`,
      `III) ${M('A(x) + B(x)')} tiene el mismo grado de ${M('A(x)')} sólo si ${M('A(x)')} tiene mayor grado que ${M('B(x)')}`,
      `IV) ${M('A(x) + B(x)')} puede tener menor grado que ${M('A(x)')}`)}La cantidad de enunciados verdaderos es:${fteC(10)}`,
    opciones:[{ t:'Una' }, { t:'Dos', ok:true }, { t:'Tres' }, { t:'Todos' }, { t:'Ninguno' }],
    pistas:['Una por una, con un ejemplo.', 'I: x² y x³ son homogéneos, y de distinto grado. II: completo de grado 2 es ax² + bx + c.', 'III y IV: x² + 1 y −x² + x suman x + 1; x² y x² suman 2x².'],
    letra:'B', res:'I falsa; II verdadera; III falsa (x² + x², del mismo grado, da 2x², de grado 2); IV verdadera (x² + 1 más −x² + x da x + 1). Dos.' },
];
const N2_POR_COD = Object.fromEntries(NIVEL2.map(e => [e.cod, e]));

/* el fondo de las tarjetas de una categoría (como en fracciones-niveles.js): los
   colores claros van enteros; los oscuros, aclarados con blanco y con el borde fuerte */
const fondoCat = color => {
  const [r, g, b] = [1, 3, 5].map(i => parseInt(color.slice(i, i + 2), 16) / 255)
    .map(c => c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
  return 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.35 ? color : `color-mix(in srgb, ${color} 30%, #fff)`;
};

/* ══════════════ las categorías ══════════════
   La categoría es la idea que resuelve el ejercicio. Las siete del nivel 1 (Juan las
   aprobó el 7/12/2026), cada una con su color y sus ejercicios en el orden de sus
   números; las del nivel 2 son cuatro de esas, con el mismo color, y una nueva, el
   valor numérico. Lo controla verificacion/cursillo_expresiones_niveles.py. */
const CATS1 = { categorias:[
  { id:'traducir', nav:'Traducir', n:1, color:'#1F6FD1', nombreColor:'azul', nombre:'Traducir al lenguaje algebraico',
    nums:[1, 2, 4],
    idea:'Cada frase es una operación: gastar resta, recibir suma, «n cosas a a cada una» es n · a. Hacia atrás, lo que tenía es lo que gastó más lo que le sobró.' },
  { id:'grado', nav:'El grado', n:2, color:'#F07C00', nombreColor:'naranja', nombre:'El grado después de operar',
    nums:[10, 11, 12, 13, 14, 15, 31, 34],
    idea:'Al sumar o restar, el grado es el del mayor (o menos, si los términos de mayor grado se anulan); al multiplicar, los grados se suman; al elevar a una potencia, se multiplica por ella.' },
  { id:'clasificar', nav:'Clasificar', n:3, color:'#2E9E44', nombreColor:'verde', nombre:'Clasificar y homogéneo',
    nums:[30, 32, 36, 37, 38],
    idea:'Para clasificar se miran solo las letras: entero si ninguna está abajo ni tiene exponente negativo; racional si ninguna está bajo una raíz. Homogéneo: todos los términos del mismo grado.' },
  { id:'signos', nav:'Signos', n:4, color:'#7B3FB5', nombreColor:'violeta', nombre:'Signos de agrupación',
    nums:[3, 5, 6, 7, 8, 21, 22],
    idea:'Se sacan de adentro hacia afuera. Un menos adelante cambia el signo de todos los términos de adentro; un más no cambia nada. Después se juntan los semejantes.' },
  { id:'exponentes', nav:'Exponentes', n:5, color:'#E0408A', nombreColor:'rosa', nombre:'Leyes de los exponentes',
    nums:[9, 20, 24, 25],
    idea:'Con la misma base: al multiplicar se suman los exponentes, al dividir se restan, y en la potencia de una potencia se multiplican. Un exponente negativo es el inverso.' },
  { id:'dividir', nav:'Dividir', n:6, color:'#0097A7', nombreColor:'turquesa', nombre:'Dividir polinomios',
    nums:[16, 17, 18, 19, 23, 27, 29, 35, 39],
    idea:'Se ordenan los dos por la misma letra, se completa el dividendo con ceros y se repite: el primero entre el primero va al cociente, se multiplica y se resta. Si el divisor es x − a, sirve Ruffini.' },
  { id:'resto', nav:'Resto', n:7, color:'#8D5524', nombreColor:'marrón', nombre:'Teorema del resto',
    nums:[26, 28, 33, 40],
    idea:'El resto de dividir P(x) entre x − a es P(a): se reemplaza la x por el número que anula el divisor. Divisible quiere decir resto 0.' },
].map(c => ({ ...c, corto:c.nombre, ejercicios:c.nums.map(n => N1[n]) })) };

const NIVEL2_CATS = { categorias:[
  { id:'valor', nav:'Valor numérico', n:1, color:'#6B6B6B', nombreColor:'gris', nombre:'Valor numérico',
    cods:['E62-2'],
    idea:'Se reemplaza cada letra por su número, entre paréntesis, y se respeta el orden de las operaciones. Un exponente negativo invierte.' },
  { id:'signos', n:2, cods:['Cu-3'] },
  { id:'grado', n:3, cods:['Cu-7', 'Cu-10'] },
  { id:'dividir', n:4, cods:['E62-8', 'Cu-5', 'Cu-8'] },
  { id:'resto', n:5, cods:['E62-7', 'E62-9', 'E62-10', 'Cu-1', 'Cu-2', 'Cu-4', 'Cu-6', 'Cu-9'] },
].map(c => {
  const de = CATS1.categorias.find(k => k.id === c.id) || {};
  return { nav:de.nav, color:de.color, nombreColor:de.nombreColor, nombre:de.nombre, idea:de.idea, ...c,
    corto:c.nombre || de.nombre, ejercicios:c.cods.map(cod => N2_POR_COD[cod]) };
}) };
