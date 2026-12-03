/* SeraWeb · Cursillo · Divisibilidad, nivel 1: los 39 ejercicios del ejercitario
   del cursillo (Matemáticas esenciales), en seis categorías.

   Lo leen divisibilidad-niveles.html y su lámina. Va después de
   divisibilidad-ejercicios.js (de ahí salen los ejercicios, ya transcriptos y
   verificados) y de divisibilidad-nivel2.js (de ahí salen los colores que el nivel 1
   comparte con el 2). El verificador es verificacion/cursillo_divisibilidad_nivel1.py.

   Cada ejercicio va en una sola categoría: la de la idea más avanzada que usa de la
   matriz de las 14 ideas, sin contar «leer qué se pide», que está en ejercicios de
   todas. Dos excepciones, decididas por Juan (3/12/2026): el 11 y el 28 son
   afirmaciones y van a Lenguaje y principios, aunque usen MCD · MCM = A · B. */

/* el número del ejercitario del cursillo y su código en divisibilidad-ejercicios.js;
   el 35 es el 26 y van juntos */
const ORDEN = { 1:'E31-1', 2:'E31-2', 3:'EC-3', 4:'EC-4', 5:'EC-5', 6:'EC-6', 7:'EC-7', 8:'EC-8', 9:'EC-9', 10:'EC-10',
  11:'EC-11', 12:'EC-12', 13:'EC-13', 14:'EC-14', 15:'EC-15', 16:'EC-16', 17:'EC-17', 18:'EC-18', 19:'EC-19', 20:'EC-20',
  21:'EC-21', 22:'EC-22', 23:'EC-23', 24:'E31-4', 25:'E31-6', 26:'E31-9', 27:'E32-1', 28:'E32-2', 29:'E32-3', 30:'E32-8',
  31:'E32-6', 32:'Cu-2', 33:'E31-7', 34:'E31-8', 36:'E32-10', 37:'EC-37', 38:'EC-38', 39:'EC-39' };

/* la respuesta de los conceptuales, que en pantalla van sin clave (la calcula el verificador
   de la clase de ejercicios) */
const CONCEPTUALES = { 'E31-1':'C', 'E32-2':'B', 'EC-4':'E', 'EC-6':'E', 'EC-7':'E', 'EC-11':'A', 'EC-13':'B' };

/* las 14 ideas de la matriz: siguen en las Notas, para el docente */
const IDEAS14 = { 1:'Vocabulario', 2:'Los casos especiales: el 0, el 1 y el 2', 3:'Principios y división entera',
  4:'Criterios', 5:'Descomposición única', 6:'Factor común en potencias', 7:'Cantidad de divisores',
  8:'Contar con condición', 9:'Suma y producto de los divisores', 10:'MCD y MCM por exponentes',
  11:'MCD · MCM = A · B', 12:'¿Reparto o coincidencia?', 13:'Mismo resto o falta lo mismo', 14:'Leer qué se pide' };

/* la matriz: cada ejercicio con todas las ideas que usa */
const MATRIZ = { 1:[1, 2, 3], 2:[1, 2, 5, 7], 3:[5], 4:[1, 2, 4], 5:[5], 6:[1, 2, 3], 7:[1, 4], 8:[5, 7],
  9:[5, 10, 14], 10:[10, 12, 14], 11:[1, 2, 11], 12:[1, 2, 3, 5], 13:[3], 14:[10, 12, 14], 15:[10, 12, 14],
  16:[4, 10], 17:[4], 18:[10, 14], 19:[10, 12, 14], 20:[10, 13, 14], 21:[5, 10], 22:[10, 11, 13], 23:[10, 13],
  24:[5, 6, 7, 8], 25:[5, 6, 7, 8], 26:[5, 10, 11], 27:[5, 7, 8], 28:[3, 5, 7, 11], 29:[5, 6, 7, 9], 30:[10, 13],
  31:[5, 7, 10], 32:[1, 2, 5, 7], 33:[5, 7, 8, 9], 34:[5, 7, 10, 11], 36:[5, 7, 8], 37:[4, 14], 38:[10, 14],
  39:[10, 12, 14] };

const POR_COD_DIVI = Object.fromEntries(DIVI.categorias.flatMap(c => c.ejercicios).map(e => [e.cod, e]));
const colorN2 = id => NIVEL2.categorias.find(c => c.id === id).color;
const numeroN1 = n => n === 26 ? '26 y 35' : String(n);

/* las seis categorías: las cuatro que son la misma idea que una del nivel 2 llevan su
   color; Lenguaje y principios (gris) y Criterios (amarillo) son solo del nivel 1 */
const NIVEL1 = { categorias:[
  { id:'lenguaje', nav:'Lenguaje', n:1, color:'#5B6770', nombreColor:'gris', corto:'Lenguaje y principios', nombre:'Lenguaje y principios',
    ideas:[1, 2, 3], nums:[1, 6, 11, 13, 28],
    idea:'Las palabras dicen cuentas: «a divide a b» quiere decir b = a · k. Y lo que ya es múltiplo se ignora: si un número divide a dos, divide a su suma y a su resta.' },
  { id:'criterios', nav:'Criterios', n:2, color:'#D9A400', nombreColor:'amarillo', corto:'Criterios', nombre:'Criterios de divisibilidad',
    ideas:[4], nums:[4, 7, 17, 37],
    idea:'Para dividir por un compuesto, se parte en dos factores primos entre sí y se miran los dos criterios: por 12, el del 3 y el del 4; nunca el del 2 y el del 6.' },
  { id:'primos', nav:'Primos', n:3, color:colorN2('primos'), nombreColor:'naranja', corto:'Llevar a primos', nombre:'Llevar a primos',
    ideas:[5, 6], nums:[3, 5, 12],
    idea:'Todo número se escribe de una sola manera como producto de primos. Hay que llegar hasta los primos: 72 = 8 · 9 todavía no es la descomposición.' },
  { id:'contar', nav:'Contar', n:4, color:colorN2('contar'), nombreColor:'verde', corto:'Contar divisores', nombre:'Contar divisores',
    ideas:[7, 8, 9], nums:[2, 8, 24, 25, 27, 29, 32, 33, 36],
    idea:'Con la descomposición, los divisores se cuentan sin escribirlos: a cada exponente se le suma 1 y se multiplica.' },
  { id:'mcd', nav:'MCD y MCM', n:5, color:colorN2('entresi'), nombreColor:'violeta', corto:'MCD y MCM', nombre:'MCD y MCM',
    ideas:[10, 11], nums:[9, 16, 18, 21, 26, 31, 34, 38],
    idea:'Con los exponentes: el MCD toma los primos comunes con el menor exponente; el MCM, todos los primos con el mayor. Y MCD · MCM = A · B.' },
  { id:'problemas', nav:'Problemas', n:6, color:colorN2('problemas'), nombreColor:'rosa', corto:'MCD y MCM en problemas', nombre:'MCD y MCM en problemas',
    ideas:[12, 13, 14], nums:[10, 14, 15, 19, 20, 22, 23, 30, 39],
    idea:'Antes de calcular, decidir: si se reparte o se corta en partes iguales, es el MCD; si se espera a que coincidan, es el MCM. Si sobra lo mismo, se resta antes.' },
].map(c => ({ ...c, ejercicios:c.nums.map(n => ({ ...POR_COD_DIVI[ORDEN[n]], n, num:numeroN1(n) })) })) };
