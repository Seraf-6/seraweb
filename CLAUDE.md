# SeraWeb

Sitio estático con el material de clase de Juan Serafini: Matemática del
Tercer Ciclo, Química y un módulo de preparación para la OMAPA.

**La marca es SeraWeb.** Juan ya no trabaja en el Albert Einstein School:
ni sus logos, ni su nombre, ni el de otros docentes de ahí van en el sitio.
El logo es `assets/img/seraweb.svg` (la onda sobre la cuadrícula); el acento
de color es el índigo de `--acento` en `base.css`.

Docente: Juan Serafini. Año lectivo 2026.

---

## Cómo se usa

No hay que compilar nada para verlo: son archivos HTML sueltos. Se puede
abrir `index.html` con doble clic, servirlo desde GitHub Pages, o descargar
la carpeta entera y usarla **sin conexión**.

**Dónde está publicado.** El repositorio es `Seraf-6/seraweb` y GitHub Pages
publica la rama `main` en **https://seraf-6.github.io/seraweb/**. Antes se
llamaba `aesweb`: la dirección vieja (`…/aesweb/`) ya no existe y GitHub no la
redirige. La carpeta local todavía se llama `aesweb`, y algunas claves del
navegador también (`aesweb-acceso`, `aesweb-proy`, `aesweb-valoraciones`):
no se cambian, porque son lo que cada computadora tiene guardado.
Se trabaja en la rama `cambios-locales` y se pasa a `main` para publicar.
La portada de los alumnos del cursillo es
https://seraf-6.github.io/seraweb/cursillo/alumnos/.

Para regenerar las páginas de índice después de tocar el contenido:

```bash
python build.py
```

No necesita instalar nada: solo Python 3. En Windows el comando es `python`;
en Linux y macOS suele ser `python3`.

---

## Estructura

```
index.html                  portada
matematica/
  index.html                los tres grados
  7mo|8vo|9no/index.html    las unidades de cada grado   ← los genera build.py
  7mo/ecuaciones.html       diapositivas                 ← escritas a mano
  7mo/angulos.html          diapositivas                 ← escritas a mano
  7mo/euclides-angulos.html diapositivas (geometría griega, bloque A) ← escritas a mano
  7mo/poligonos.html        diapositivas                 ← escritas a mano
  8vo/factoreo.html         diapositivas                 ← escritas a mano
  8vo/sistemas.html         diapositivas                 ← escritas a mano
  9no/cuadraticas.html      diapositivas                 ← escritas a mano
  elementos/                se mudó a omapa/elementos/: solo quedan redirecciones
fichas/
  index.html                listado                      ← lo genera build.py
  pdf/<grado>/Ficha_NN.pdf  los archivos
quimica/index.html          Química                      ← lo genera build.py
fisica/index.html           Física (por ahora vacía)     ← lo genera build.py
cursillo/index.html         Cursillo: la semana y los temas ← lo genera build.py
cursillo/alumnos/index.html la portada de los alumnos del cursillo ← lo genera build.py
cursillo/clases/<tema>.html clases del cursillo         ← escritas a mano
cursillo/clases/sistema-metrico.html  unidad 6 de Aritmética y Álgebra ← escrita a mano
cursillo/clases/operaciones.html      unidad 3 de Aritmética y Álgebra ← escrita a mano
cursillo/clases/divisibilidad.html    unidad 4 de Aritmética y Álgebra ← escrita a mano
cursillo/clases/divisibilidad-refuerzo.html  unidad 4, segunda clase ← escrita a mano
cursillo/clases/vectores.html         unidad 2 de Geometría Analítica y Cálculo ← escrita a mano
cursillo/clases/fracciones.html            unidad 5 de Aritmética y Álgebra, la clase de teoría ← escrita a mano
cursillo/clases/fracciones-ejercicios.html  clase de ejercicios, unidad 5 de Aritmética y Álgebra ← escrita a mano
cursillo/clases/fracciones-ejercicios.js    sus ejercicios por categoría (los lee también la lámina)
cursillo/clases/fracciones-lamina.html      la lámina para imprimir y repartir
cursillo/clases/divisibilidad-ejercicios.html  clase de ejercicios, unidad 4 de Aritmética y Álgebra ← escrita a mano
cursillo/clases/divisibilidad-ejercicios.js    sus ejercicios por categoría (los lee también la lámina)
cursillo/clases/divisibilidad-lamina.html      la lámina para imprimir y repartir
cursillo/clases/divisibilidad-niveles.html    divisibilidad: ejercicios por niveles (nivel 1 y 2) ← escrita a mano
cursillo/clases/divisibilidad-nivel2.js       los 45 Ejercicios Extra Nivel 2 por categoría (los lee también la lámina)
cursillo/clases/divisibilidad-niveles-lamina.html  la lámina de los niveles, para imprimir
cursillo/clases/divisibilidad-nivel1.js       los 39 del ejercitario en 6 categorías (los lee también la lámina)
cursillo/clases/divisibilidad-nivel1.html     redirección a divisibilidad-niveles.html
cursillo/clases/fracciones-niveles.html       fracciones y decimales: ejercicios por niveles (nivel 1 y 2) ← escrita a mano
cursillo/clases/fracciones-niveles.js         los 40 de Matemáticas esenciales en 6 categorías y el nivel 2 (los lee también la lámina)
cursillo/clases/fracciones-niveles-lamina.html  la lámina de los niveles, para imprimir
cursillo/clases/ecuaciones-niveles.html       ecuaciones: ejercicios por niveles (por ahora, el nivel 1) ← escrita a mano
cursillo/clases/ecuaciones-niveles.js         los 79 de Matemáticas esenciales en 6 categorías, las 14 ideas y la matriz (los lee también la lámina)
cursillo/clases/ecuaciones-niveles-lamina.html  la lámina, para imprimir
cursillo/clases/numeracion-niveles.html       numeración y operaciones: ejercicios por niveles (por ahora, el nivel 1) ← escrita a mano
cursillo/clases/numeracion-niveles.js         los 74 de Matemáticas esenciales (unidades 1 y 2) en 11 categorías (los lee también la lámina)
cursillo/clases/numeracion-niveles-lamina.html  la lámina, para imprimir
cursillo/clases/expresiones.html              introducción al álgebra: la presentación del cursillo y lo que la completa ← escrita a mano
cursillo/clases/expresiones-ejercicios.js     los 40 de Matemáticas esenciales (5.4) por tema, 16 proyectados (los lee también la lámina)
cursillo/clases/expresiones-lamina.html       la lámina, para imprimir
cursillo/clases/expresiones-niveles.html      expresiones algebraicas: ejercicios por niveles (nivel 1 y 2) ← escrita a mano
cursillo/clases/expresiones-niveles.js        las 7 categorías, las pistas de los 40 y los 15 del Poli del nivel 2 (los lee también la lámina)
cursillo/clases/expresiones-niveles-lamina.html  la lámina de los niveles, para imprimir
cursillo/clases/repaso-aritmetica.html        repaso general de Aritmética: las misceláneas (370 a 410) en seis categorías ← escrita a mano
cursillo/clases/repaso-aritmetica.js          los 40 ejercicios y las seis categorías (los lee también la lámina)
cursillo/clases/repaso-aritmetica-lamina.html  la lámina, para imprimir
cursillo/clases/vectores-ejercicios.html  clase de ejercicios, unidad 2 de Geometría Analítica y Cálculo ← escrita a mano
cursillo/clases/vectores-ejercicios.js    sus ejercicios por categoría, la notación y las figuras (los lee también la lámina)
cursillo/clases/vectores-lamina.html      la lámina para imprimir y repartir
cursillo/materiales…/        el material del Poli (zip): FUENTE, no se publica (.gitignore)
cursillo/Presentaciones…/    presentaciones y ejercitarios del cursillo: FUENTE, no se publica (.gitignore)
omapa/index.html            módulo de olimpiada          ← lo genera build.py
omapa/clases/bloque-N.html  clases por herramienta       ← escritas a mano
omapa/elementos/libro-1.html  Euclides, libro I (la página) ← lee libro1.js
omapa/elementos/libro1.js     Euclides, libro I (los datos, JSON tras el =)
omapa/fichas/               fichas de alumno OMAPA y Kanguro (sin claves)
progreso/index.html         progreso del tramo           ← escrita a mano
open-2026/                  Open House 2026: piezas, salas, QR  ← lo genera build.py
open2026/                   las piezas y las salas (la fuente), el generador, el verificador
herramientas/               cargar la lista de alumnos, preparar audios y fotos
valoraciones/               editor de valoraciones escritas (herramienta del docente, VACÍA) ← se entra por URL
  index.html                el editor y las vistas Fila A, Fila B y Clave  ← escrita a mano
  motor.js                  el motor exacto (BigInt): resolver, cuadrática, factorizar, valor numérico
  editor.css                pantalla e impresión (A4, blanco y negro)
  prueba_motor.js           verificador del motor
  prueba_pagina.js          verificador de la página
assets/
  base.css                  colores, tipografía, notación, panel de proyección
  clase.css                 los componentes de las páginas de clase
  sitio.css                 navegación y portadas
  proyeccion.js             el panel de proyección
  pizarra.js                el motor de las clases: la pizarra, los pasos, el movimiento
  clase.js                  los botones Observador y Notas de las clases
  timer.js                  el timer de pantalla completa, con música generada
  img/                      logos
citas.md                    las citas de las tapas, con su fuente
contenido.py                EL ÍNDICE DEL SITIO: la portada, grados, unidades, material
cursillo_datos.py           el Cursillo: el horario de cada semana y el banco de temas
cursillo_generar.py         arma cursillo/index.html (lo llama build.py)
build.py                    genera las páginas de índice desde contenido.py
verificacion/               un guion por página de clase, que comprueba sus cuentas
```

**Regla de oro de la estructura:** `contenido.py` es la única fuente de verdad
del índice. Para agregar una unidad o un material nuevo se edita ese archivo y
se corre `build.py`. Nunca se edita a mano una página de índice: el generador
la pisa.

**La portada** sale de `PORTADA` en `contenido.py`: tres secciones (Clases,
Para el docente, Archivo), una tarjeta por módulo. El rótulo de las materias
lo cuenta `build.py` (clases y fichas), y una materia sin clases sale punteada
«En preparación», sin enlace: no se escribe a mano. Una sección nueva del
sitio es una entrada ahí.

Las páginas de clase (las diapositivas) sí se escriben a mano, porque cada una
tiene su propio contenido y sus propios componentes. `build.py` las lista al
final para que se vea cuáles hay.

---

## Cómo es una clase

Esto salió de la revisión de la unidad 7 de 7.º, que es el modelo para todas
las demás: `matematica/7mo/ecuaciones.html`. Una página de clase no es un
resumen con comentarios al costado: **es una clase**. Las fichas van aparte,
impresas; la página es lo que se proyecta y se explica.

**Se sigue el libro.** Los temas de la clase son los del libro, en su orden y
con sus nombres, y como mínimo tiene que estar todo lo que trae cada página.
Antes de escribir una clase se lee la unidad entera del libro. Los PDF están
en `Proyecto OMAPA/06-planes semanales/Libros/`, escaneados sin texto: se
renderizan con PyMuPDF a imagen y se miran. Se cita siempre la página
impresa, y el PDF está corrido: en 7.º y 8.º, PDF = impresa + 1; en 9.º, +3
hasta la 74, +2 entre la 76 y la 222, y +1 de la 224 en adelante. Los
ejemplos de la clase son **propios**: los del libro quedan para que los
trabajen los alumnos.

**Cuando el libro salta, se tiende un puente.** Seguir el libro no quiere decir
copiar sus huecos. Si entre un tema y el siguiente hay un salto que un alumno
observador preguntaría ("¿de dónde salió la y?"), va un bloque puente entre
los dos, con la misma anatomía de un tema y marcado "no está en el libro".
En la unidad 7 de 7.º hay uno entre el tema 3 y el 4: arranca por
`y = 2x − 3` y por lo que pregunta —¿cuáles son todos los valores que puede
tomar `2x − 3`?—; la tabla se llena con x = 0, 1, 2, −1/2 y 5 mientras a la
derecha, en un plano vacío, aparece un punto por paso, y la recta aparece
recién con la respuesta. La pregunta del observador es "¿cómo pasamos de
tener puntos a una línea entera?". En los datos del guion es un tema con
`puente:true`, un `id` propio y `entre:'el tema 3 y el 4'`.

**Cada tema tiene dos partes en pantalla y dos en botones:**

1. **Concepto.** La fórmula o el vocabulario en grande (una `forma` o
   cajitas) y entre dos y cuatro líneas cortas. Nada de párrafos: lo que el
   docente dice en voz alta no se proyecta.
2. **Ejemplos resueltos.** Entre cuatro y cinco, cada uno con su control.
   Van **en secuencia**: cada ejemplo cambia una sola cosa respecto del
   anterior, el título dice cuál ("cambio el signo de la pendiente") y el
   enunciado la muestra **resaltada**. Dentro de un tema no se repite una
   respuesta: si se repite, el ejemplo nuevo no está mostrando nada. El
   verificador lo controla.
3. **Observador** (botón flotante). Las preguntas que haría un alumno que
   está mirando con cuidado, para cuando nadie pregunta: "veamos qué
   preguntaría alguien observador". Se muestran de a una, con la respuesta
   tapada hasta que se pide. Tienen la voz de un alumno y apuntan a **algo
   que se ve en los ejemplos**: "¿por qué cuando multiplicamos pusimos
   paréntesis y cuando sumamos no?", "las rectas 1 y 2 pasan las dos por
   (1, 1), ¿es casualidad?". Respuestas de una a tres líneas.
4. **Notas** (botón flotante). Todo el texto largo, para el docente: por qué
   el tema se da así, qué errores esperar, cómo usar el taller, qué
   preguntar antes de avanzar.

Si corresponde, un **taller** interactivo después de los ejemplos, y al final
de la unidad un **desafío** que junte todo. La unidad abre con una pregunta
para arrancar y el recorrido de los temas. La introducción y el desafío
también tienen sus notas y sus preguntas de observador.

**En el modo "una a la vez" cada parte en pantalla es una diapositiva**, y
cada ejemplo también:

```html
<body data-diapos=".intro, .concepto, .ejemplo-diapo, .taller-diapo, .desafio">
```

La unidad 7 de 7.º queda en 46 diapositivas.

**Los talleres dejan experimentar, y muestran el cambio.** Si algo se puede
variar, tiene botones + y − además del campo, y lo anterior queda a la vista:
en el taller de la recta, la recta de antes queda en punteado y un cartel
dice qué pasó ("la recta gira alrededor de (0, −1) y queda más empinada").
Donde el taller elige valores solo, hay también un modo manual para que el
docente pruebe los que surjan en clase.

**Los botones Observador, Timer y ☰** los pone `assets/clase.js`, en fila
arriba a la derecha. El ☰ abre un menú con la ruta para volver (el grado,
Matemática, el inicio: en «una a la vez» la barra del sitio no se ve) y las
Notas, que se usan menos. En una clase la barra del sitio no queda pegada
arriba: la que queda es la de los temas, y deja lugar para los botones.
El modo «una a la vez» queda guardado, pero solo se aplica en páginas con
diapositivas: un índice nunca pierde su barra. Observador y Notas Saben en qué tema está la clase —la diapositiva activa, o lo que
está en pantalla si se hace scroll— y abren ese tema; con las flechas se va a
los temas vecinos. Mientras no se usen las flechas, el panel abierto acompaña
a la clase cuando cambia de tema. Con zona libre para escribir, los paneles
se abren adentro de esa zona y no tapan la clase. La página les pasa el
contenido así:

```js
window.CLASE = { secciones: [
  { id:'3', titulo:'Tema 3 · Ecuaciones lineales', notas:'<p>…</p>',
    preguntas:[{ p:'…', r:'…' }] }, … ] };
```

y marca cada bloque con `data-tema="3"` (la introducción es `unidad`, el
desafío `desafio`).

**Todo ejemplo es una pizarra, haya o no un gráfico.** Es la regla más
importante de la clase, y salió de ver funcionar el puente. Como en los
videos de Khan Academy, la pantalla se parte en dos:

- **A la izquierda**, chicos: el enunciado, lo que queda fijo (la pregunta,
  la incógnita con su nombre: `fija: 1` deja escrito el primer paso) y lo
  que se dice en este paso. Lo que se dice **se borra y se reescribe en el
  mismo lugar**, como en el pizarrón: no se apila debajo del anterior.
- **A la derecha**, grande, **lo que se va acumulando**, más de la mitad de
  la pantalla (en proyección la diapositiva usa todo el ancho):
  - **el cuaderno**: la resolución entera, un renglón nuevo por paso y
    todos los `=` en una columna, como la escribe el alumno. Arranca con la
    ecuación (`inicio:`); los renglones del paso de ahora se escriben de a
    uno y los de antes quedan, más tenues. En el tema 2 el cuaderno son los
    valores que se prueban; en el 6, la traducción de palabras a letras;
  - **el plano**, si el ejemplo dibuja (`construye:`): vacío al principio,
    un punto por paso, con su renglón en la tabla chica de la izquierda; la
    recta aparece recién con la respuesta y el control es un punto más;
  - **el plano con varias rectas** (`lienzo:{ tipo:'plano' }`): las rectas,
    las parábolas, los ejes de simetría y los puntos aparecen por capas,
    paso a paso. Es el de los sistemas y el de la parábola de 9.º;
  - **una figura** (`lienzo:{ tipo:'figura' }`): un dibujo por capas, cada
    una con el paso en que aparece. El triángulo, sus alturas, la
    circunferencia; los cuadrados de Pitágoras; las piezas de un trinomio.
    Para dibujarla, el motor trae `Geo` (polígonos regulares, ángulos con su
    arco, escuadritas, rayitas de lados iguales, pies de perpendiculares).

Cuando la derecha es un dibujo (el plano o una figura), las cuentas del paso
van a la izquierda, debajo de lo que se dice: abajo del dibujo no entran, y
la izquierda tiene lugar de sobra. Un cuaderno largo (más de nueve
renglones) usa letra más chica desde el principio, para entrar entero.

En el guion, un paso que escribe en el cuaderno es
`P('Sumo 5 a los dos miembros.', '6x − 5 + 5 = 25 + 5', '6x = 30')`: el
texto va a la izquierda y los renglones al cuaderno. Un paso que es solo un
texto se escribe como texto. En un ejemplo con plano, la cuenta del punto
va a la izquierda, con `A()`, porque la derecha es el plano.

La respuesta reemplaza al último paso a la izquierda, y el control se
escribe **debajo** de la respuesta, que se queda: el control controla algo
que tiene que estar a la vista.

**Los pasos van y vuelven.** Cada ejemplo tiene "← Anterior", un contador
("paso 2 de 4") y "Siguiente →". Al llegar al final se puede volver: nunca
queda un botón muerto. Los botones van en la esquina de la caja de la
izquierda, la de lo que se dice en este paso, que no se mueve de lugar: no
hay que ir a buscarlos. Si quedan fuera de la pantalla, la página se corre
lo justo para mostrarlos, sin dejarlos debajo de los botones flotantes.

**El movimiento dice qué cambió y qué quedó igual**, a la manera de las
animaciones de 3Blue1Brown:

- Nada empuja nada de golpe: una caja que cambia de alto lo hace despacio,
  y la página se corre suave, lo justo.
- Lo que se dice en el paso anterior se borra en su lugar, y lo nuevo se
  escribe encima.
- En el cuaderno, lo anterior no desaparece: se apaga un poco. Los
  renglones nuevos se escriben de a uno, y lo resaltado con `N()` se
  enciende después, cuando ya se leyó el renglón.
- En el plano, el punto sube desde la x por sus guías, aparece con un pulso,
  y el renglón nuevo de la tabla se ilumina al mismo tiempo. La recta se
  traza de punta a punta, recién con la respuesta.
- Para atrás es el mismo movimiento al revés: lo que sobra se apaga y se va.
- Con "reducir movimiento" del sistema operativo no hay animaciones, solo el
  estado final.

**La pizarra, los botones y el movimiento son de la arquitectura, no de
cada página.** Viven en `assets/pizarra.js` (y sus estilos en
`assets/clase.css`). Una página de clase trae **solo sus datos** —los
temas, los ejemplos, las preguntas del observador, las notas, los
talleres— y termina con:

```js
Pizarra.unidad({ TEMAS, DESAFIO, PREGUNTA_INICIAL, UNIDAD, LABS, grado:'7mo', temasLibro:7 });
```

Si algo de la pizarra se cambia, se cambia en el motor y cambia en todas
las clases a la vez. Para escribir, el motor trae además: `x^2` para los
exponentes (dentro de `M()`, `A()` y `P()`; uno de varios términos va entre
paréntesis, que no se dibujan: `3^(m + 3)`), `S('x + y = 5', 'x − y = 1')`
para un sistema con su llave, y los ángulos con sombrero (Â, B̂) que se
escriben tal cual y se dibujan bien aunque la letra no exista armada.
Las raíces se escriben `√25`, `3√3` o `√(x^2 + 9)` y se dibujan como en el
pizarrón: la raya de arriba cubre todo lo de adentro (los paréntesis se
sacan). En una figura, una capa puede llegar deslizándose desde otro lugar
(`{ desde:[dx, dy] }`), como una pieza que se mueve a su lugar: así se arma
el cuadrado de x² + 6x + 9 con sus piezas sueltas. O puede llegar girando
alrededor de un punto (`{ gira:[grados, x, y] }`, positivo es el sentido del
reloj): así el lado de un ángulo gira desde el otro lado, y el opuesto por el
vértice aparece dando media vuelta. Si la capa trae un arco con `.traza`, el
arco se dibuja al mismo ritmo que el giro. El nombre de un ángulo con
sombrero (AÔB) no se corta entre dos renglones, y el sombrero se mide desde
la letra y no desde el renglón: con el interlineado grande de los
enunciados quedaba casi en el renglón de arriba.
Lo que se simplifica se tacha con `tacha('(x + 2)')`: en el cuaderno, una raya
roja que se dibuja después de escribir el renglón (las fracciones algebraicas de 8.º).
Un cambio de unidad con factores unitarios se escribe
`convierte('0,35 m³', ['1.000 dm³', '1 m³'], ['1 L', '1 dm³'], '350 L')`: la
medida por fracciones que valen 1, con las unidades que se cancelan ya tachadas.
Da un renglón para `P()` o `A()`, y el verificador de la página lee cada llamada
y rehace la cuenta. Si un renglón del cuaderno no entra a lo ancho, el motor lo
mide antes de escribirlo y usa la letra chica desde el principio, como con un
cuaderno largo.
**La práctica** (`practica:[{ enun, resp }, …]` en un tema, o en un ejemplo
para que vaya justo después) es una diapositiva con tres ejercicios a la vista
a la vez, sin pasos, cada uno con su «Ver respuesta»: el docente resuelve los
ejemplos y les deja esos tres. La página agrega `.practica-diapo` a
`data-diapos`. Lo pidió Juan para el cursillo.
Una diapositiva de teoría puede renombrar su cajón con `chip` sin cambiarle el color (en el cursillo, el cajón «lenguaje» se llama «Lenguaje» y no «El lenguaje de la geometría»). Cada página elige sus letras en cursiva con `Pizarra.letras`; si sus enunciados se arman en un archivo de datos, lo elige ese archivo, arriba de todo (si no, quedan armados con las de siempre: x, y, a, b, c, d). En una fracción apilada (`Q()`), los dos pisos tienen el ancho del más largo: la raya cubre todo, aunque el numerador sea más corto. Toda limpieza que espera el final de una animación
tiene además un temporizador de respaldo (`alTerminar`): con la ventana
oculta o el navegador ocupado el aviso de fin puede no llegar, y las cajas
viejas quedaban acumuladas.

**Las diapositivas de teoría** (`teoria-diapo`) son una idea por diapositiva:
una palabra nueva, un postulado, un teorema, una estrategia. Cada una dice en
qué cajón de la caja de herramientas va (`cajon`: definicion, postulado,
nocion, teorema, construccion, estrategia o lenguaje; el color sale de ahí),
con su enunciado, una o dos líneas más, una comparación (`como`), su dibujo
y la fuente. Aparecen por partes, como los pasos de un ejemplo. **Al
principio se ve solo el título y una pregunta** (`pregunta`, obligatoria: la
piensan ellos antes de ver nada); con «Siguiente», el enunciado con su dibujo
(el dibujo está desde el principio solo si la pregunta lo necesita:
`verFigura`), la caja, la respuesta (`revela`), cada línea más y la
comparación. El dibujo también puede armarse por partes: lo que lleva
`data-desde="k"` aparece con el paso k (su lugar está guardado desde el
principio, nada se corre) y lo que lleva `data-pinta="k"` se enciende con él.
Así se arman la tabla de los divisores de 12 o las filas de una tabla de
reglas. Van **justo antes del ejemplo donde la palabra aparece por
primera vez** (`ej.antes:[…]`), al final de un tema (`t.despues`, como la
caja llena al terminar la clase) o al principio de la unidad (`INICIO`, en
el lugar `#teoria-inicio` de la página). Si la página tiene
`#arranque-lugar`, la pregunta de arranque sale de la introducción y va en
su propia diapositiva. La página agrega `.arranque, .teoria-diapo` a
`data-diapos`. Lo pidió Juan: el lenguaje también se enseña, y nada de una
sola diapositiva cargada de recuadros.

**Los Elementos de Euclides** (`omapa/elementos/`) son el material de
referencia completo del libro I, pedido por Juan el 28/10: no es una clase,
es el libro. Viven dentro de OMAPA (lo pidió Juan el 20/11) y el índice de
OMAPA los enlaza desde `OMAPA['elementos']`; en `matematica/elementos/`
quedan dos páginas que redirigen, para no romper enlaces viejos. Cada entrada (definición, postulado, noción común, proposición)
trae **dos versiones**, como pidió Juan: la edición de Madrid de 1774 (sobre
el latín de Comandino, con las notas de Simson) y un dicho sencillo. **El
texto antiguo va con letra de imprenta vieja sobre papel envejecido**
(`elementos/antiguo.css`, fuente IM Fell English): Juan probó recortes del
escaneo y no le gustaron. Después, la figura del enunciado; **la demostración
paso a paso con «Siguiente», donde la figura se construye con regla y compás**
(`elementos/construcciones.js`: la regla se apoya y el lápiz traza, el compás
se abre de centro a radio, gira una vuelta y se retira; lo que el paso declara
igual se resalta y queda con su rayita; un dibujo por paso del texto).
**Cuando una proposición usa la construcción de otra anterior, sus pasos se
hacen uno por uno** como subpasos (2.1, 2.2…, `{ sub:true }`), sin volver a
demostrarlos, con sus trazos como ayudas tenues (`aux:N`) que se borran al
terminar: así lo pidió Juan, porque se ve lo que de verdad hace el compás
(en la I.3, el segmento copiado queda girado). Todo segmento lleva dos letras
aunque Euclides lo nombre con una («la recta C»): eso se cuenta en la
historia. **Los ángulos iguales se marcan con el mismo color, no con arcos
dobles o triples**: un arco y su cuña pintada (`color:1` a `4`), y los dos del
par con el mismo radio. Juan encontró confusos los arcos múltiples, y los
triples engañan a la vista porque se ven más grandes. Si un ángulo está
adentro de otro en el mismo vértice, el entero va solo con su arco
(`cuna:false`) y las partes pintadas adentro. Las proposiciones llevan color según su clase: **teoremas en rojo, problemas
(construcciones) en azul** (`cajonDe`, `[data-cajon="problema"]`), en el chip y en el
índice, que tiene su leyenda; lo pidió Juan. Una entrada puede tener un
**corolario** (`corolario`: el texto de 1774 y uno sencillo) y un **desafío**
(`desafio`: enunciado, qué explorar, comandos de GeoGebra, lo que hace falta
saber, pista y solución desplegables). El primero lo pidió Juan en la I.2:
AL forma siempre 120° con AB, algo que se demuestra recién con las I.13 y
I.32. Lo demás de la entrada: la
demostración de 1774 con sus citas clicables (`[[id|texto]]`); «¿Qué necesito
antes?» (lo que usa y toda la cadena) e historia. **Zamorano (Sevilla, 1576)
va en la historia**, con la misma letra antigua: sirve para enriquecerla.
`herramientas/recortes_elementos.py` saca las páginas del prólogo a
`elementos/img/`. Los prólogos van completos, cada uno en su página,
**por partes**: el texto antiguo, «en pocas palabras» y bloques «detrás de la
historia» que aparecen con Siguiente (`prologo-zamorano.html` es el modelo).
Lo que se afirma en la historia es lo seguro; lo dudoso se dice como dudoso. **La numeración es la de hoy** (23 definiciones, 5 postulados, 5
nociones comunes); al lado va el número de cada edición (en 1774, el
postulado 5 es el axioma XII). **El vínculo con las clases va y vuelve**: la
diapositiva lleva `elementos:[[id, nombre]]` y la entrada, `enClase`; el
verificador `elementos_libro1.py` falla si falta una de las dos puntas, si
una proposición usa algo posterior o si quedó un error del OCR de 1774 («reda»
por «recta»). Los escaneos están fuera del repo, en `../fuentes/`; Zamorano no
tiene texto reconocido (se transcribe mirando la página), 1774 sí (OCR de
Google Books, que hay que corregir). Transcripción con ortografía original;
en Zamorano la ſ larga va como s y las abreviaturas se desarrollan.

**El dibujo se puede tapar** desde Proyección → Dibujo → Ocultar, para que
los chicos lo hagan a partir del enunciado. Se tapa sin mover nada (queda el
lugar libre) y no se guarda: al pasar a otra diapositiva, vuelve.

**Lo nuevo va resaltado** con `N()`: lo que se agrega a los dos miembros (el
`+ 5`, el `· 2`, el m.c.m. adelante de cada término), el valor que se
reemplaza en la letra, la palabra que cambió respecto del ejemplo anterior.
Es un color con fondo, porque el proyector lava los colores y el fondo no.

**No se saltea ningún paso.** La operación se escribe en los dos miembros
antes de resolverla (`6x − 5 + 5 = 25 + 5`, y recién después `6x = 30`),
igual que en la balanza.

**El orden de un ejemplo es siempre: pasos, respuesta, control.** El
control no es un paso de la resolución: controla una respuesta, así que
no puede aparecer antes que ella. En el guion va en su propio campo
(`control:`), y la página lo muestra después de la respuesta, con su
marca ✓. Todo ejemplo que termina en un número tiene su control.

**Cuando una cuenta sigue, sigue en el renglón de abajo, con los `=`
alineados**, como en el cuaderno:

```
Reemplazo x por 1:
    3(1 + 2) = 3 · 1 + 6
           9 = 9
```

Nunca se encadenan dos igualdades en el mismo renglón con un punto, una
coma, "o sea" o "queda": el punto se confunde con el de multiplicar y la
cadena no se lee. En el guion de la página eso lo hace `A()`: cada
argumento es una igualdad, una continuación (`' = −1'`) o un par
`['izquierda', '3(1 + 2) = 9']` para cuando se calcula cada miembro por
separado. Si los dos miembros no coinciden se usa `≠`, nunca un `=` falso.
Los renglones del cuaderno (los de `P()`) siguen la misma regla: cada uno
es una igualdad, una continuación o un par con rótulo. El verificador
rechaza la página si encuentra una cadena en un renglón.

**La notación es la del libro.** `·` para multiplicar, `:` para dividir,
fracciones apiladas (`Q(numerador, denominador)` en el guion de la página) y
`₲` para los guaraníes. Los contextos, locales: tapitas para reciclar,
cuadernos en guaraníes, San Lorenzo antes que Nueva York.

**Tamaños en proyección.** El enunciado del ejemplo es lo más grande de la
pantalla y la respuesta final lo segundo. Lo único que puede ser chico es la
cinta de arriba, que dice dónde estamos ("Tema 3 · ejemplo 2 de 5").

**Cómo se habla de los errores.** Se nombra al alumno: "la mayoría de los
alumnos de 7.º se traba acá", "muchos chicos reparten a medias". Nunca "hay
una trampa que casi nadie ve". Y no se inventan estadísticas: "6 de cada 10"
solo si hay de dónde sacarlo.

**Las respuestas finales se escriben en el archivo**, no se arman en tiempo de
ejecución con una función: el verificador lee el HTML, no la página
renderizada, y una respuesta que no está escrita no se puede controlar.

**El `·` nunca separa.** Acaban de aprender que multiplica. Para separar
elementos se usan cajitas; si hace falta un separador en línea, una barra.

**Las citas de la tapa** salen de `citas.md` (ver más abajo).

---

## Verificar las cuentas de una página

Cada página de clase tiene su guion en `verificacion/`, que se corre solo:

```bash
python verificacion/ecuaciones_7mo.py
```

El guion calcula con `sympy`, comprueba **por un camino distinto** (sustituir
con `Fraction`, probar en puntos al azar, volver a la situación del enunciado)
y al final abre el HTML y exige que cada respuesta verificada esté escrita tal
cual. Así una respuesta no puede quedar mal tipeada en la página aunque la
cuenta esté bien. Después de tocar una página de clase hay que volver a
correrlo.

Hay uno por cada página de clase (ecuaciones, ángulos, polígonos y el bloque A de la geometría griega de 7.º,
factoreo, expresiones racionales y sistemas de 8.º, ecuaciones de segundo grado de 9.º), uno para
las siete clases de OMAPA, uno por clase del cursillo y uno para el módulo de progreso. El Open House
tiene el suyo: `open2026/verificar.py`.

Las páginas de clase cargan `assets/pizarra.js` (sin `defer`, antes de su
propio guion) y enlazan `assets/clase.css`, que tiene los componentes
compartidos: la tapa, el concepto, la pizarra, el cuaderno, el plano, los
laboratorios. En su `<style>` propio va solo lo que es de esa página, como
los controles de un taller.

---

## Dos nombres reservados

- **`data-paso` en un botón es del panel de proyección**: mueve de diapositiva.
  Una página de clase que quiera sus propios botones tiene que usar otro
  nombre (`data-bloque`, por ejemplo) o el clic va a saltar de lámina.
- **`.ec` no corta la línea** (`white-space:nowrap`). Es para notación, no para
  frases: una oración entera adentro de un `.ec` desborda la pantalla del
  teléfono.

---

## El panel de proyección

Toda página de clase incluye:

```html
<link rel="stylesheet" href="../../assets/base.css">
<body data-diapos=".intro, .caso, .cierre">
<script src="../../assets/proyeccion.js" defer></script>
```

`data-diapos` es el selector de los bloques que funcionan como diapositivas en
el modo "una a la vez". Si no se declara, ese modo no se ofrece.

El panel da: contraste (6 paletas), color de letra (dos juegos, uno para fondo
claro y otro para oscuro), tamaño (80 % a 200 %), cuadrícula (dos pasos o sin),
una diapositiva a la vez, y zona libre para escribir en la pizarra. Todo queda
guardado en `localStorage` de esa computadora.

**El control remoto del proyector.** En «una a la vez», Av Pág y → (lo que
mandan los controles de presentación) avanzan primero los pasos de lo que está
en pantalla —el ejemplo, la teoría, la próxima respuesta de la práctica— y,
cuando no queda ninguno, pasan a la diapositiva siguiente; Re Pág y ← vuelven
igual. ↓ y ↑ cambian de diapositiva sin mirar los pasos. Con un control de dos
botones alcanza. Las ayudas (`[data-ayuda]`) no están en el camino: el recorrido
las saltea, y desde adentro de una, al pasar su borde, se vuelve a la diapositiva
de su `data-vuelve`. La clave de una puerta no la muestra el control: se pide con
su botón. `proyeccion.js` le pregunta a `Pizarra.avanza(diapo, dir)` si
hay un paso para dar: una página sin la pizarra solo cambia de diapositiva.

**El valor por defecto es el fondo crema.** No es capricho: se probó proyectando
sobre la pizarra blanca del aula y es el que mejor aguanta el tinte verdoso del
proyector. No cambiarlo sin volver a probar en el aula.

---

## El módulo de progreso

`progreso/index.html` es una herramienta del docente para el tramo final
del año, con tres pestañas:

- **Calibrar**: cuántos puntos tiene el tramo (clases, fichas, proyectos) y
  dónde cae cada nota según la escala del MEC. Una tabla de perfiles de
  alumno controla la calibración: si el que viene a todas las clases y
  entrega todas las fichas no llega al 2, avisa. Los valores viajan en la
  dirección de la página, así que se guardan copiando el enlace.
- **Para dictar**: las reglas y los cuatro números que van al cuaderno.
- **La carrera**: se pegan del Excel dos columnas —nombre y puntos— y se
  proyecta una carrera con las líneas de cada nota. Hay modos para no
  mostrar nombres completos (iniciales, códigos).

**Los nombres de los alumnos no salen de la computadora**: se pegan, se
dibujan y se pierden al cerrar. No viajan en la dirección, no se guardan en
el navegador y la página no hace ningún pedido de red. Se escriben como
texto, nunca como HTML. El verificador controla las tres cosas.

Usa `base.css`, el panel de Proyección y el timer como el resto del sitio:
el contraste y la cuadrícula se eligen desde Proyección, con el crema medido
en el aula. Es una página escrita a mano, como las de clase: `build.py` no la
toca, solo la enlaza desde la portada.

Las cuentas se verifican con `verificacion/progreso.py`, que lee los valores
sugeridos de la página y recalcula todo en Python con enteros.

---

## El módulo de OMAPA

`omapa/index.html` (lo genera `build.py` desde `OMAPA` en `contenido.py`)
tiene tres partes:

- **Las herramientas**: una clase por bloque del cuadernillo de herramientas,
  en `omapa/clases/bloque-1.html` a `bloque-7.html`. Son páginas de clase
  como las de Matemática, sobre el mismo motor de la pizarra. Cada una tiene
  dos temas: la herramienta de la Olimpiada Infantil (3.º a 6.º) y la de la
  Juvenil (7.º a 9.º). Cada tema empieza con el problema "para explicar en
  clase" del cuadernillo, sigue con los "para entrenar" y con otros del banco
  que se resuelven con la misma idea.
- **Las fichas**: las de alumno de OMAPA (por grado) y de Kanguro (por
  nivel), en `omapa/fichas/`, y los dos cuadernillos.
- El criterio: agrupado por idea, no por unidad.

**Los problemas son reales**, de las olimpiadas de OMAPA y del Kanguro, y
cada uno dice de qué ronda, año y grado es (`fte()` en el guion de la
página). Las resoluciones y las explicaciones son propias. Juan decidió
publicar las fichas de alumno (septiembre de 2026); **las claves no se
publican nunca**: el verificador falla si encuentra un archivo con
RESPUESTAS o CLAVE en el nombre dentro de `omapa/`.

Todo sale del proyecto hermano `Proyecto OMAPA` (fuera del repositorio): el
banco de problemas, las figuras recortadas, el generador de fichas y el
análisis de arquetipos (`03-curricula`). Para publicar una tanda nueva de
fichas se copian solo los PDF de alumno a `omapa/fichas/olimpiada/` o
`omapa/fichas/kanguro/`, se agrega la tanda en `OMAPA['fichas_olimpiada']`
o `OMAPA['fichas_kanguro']` y se corre `build.py`.

Las páginas de las clases se generaron con un script, pero se mantienen a
mano como el resto: cada una trae sus datos y llama a `Pizarra.unidad()`.
Algunas diferencias con las de Matemática:

- No hay letras en cursiva (`Pizarra.letras = /(?!)/g`): los problemas son de
  números y los renglones del cuaderno tienen palabras.
- En el cuaderno los renglones pueden cortar (la última columna es flexible).
- Los problemas con figura usan la imagen recortada del examen
  (`omapa/clases/img/`) o una figura redibujada con `Geo`.
- Si el enunciado es ambiguo o el banco no trae clave, la respuesta se cuenta
  por computadora y la ambigüedad se dice en el observador o en las notas.

Las cuentas se verifican con `verificacion/omapa_bloques.py`, por fuerza
bruta: recorre todos los casos de cada problema.

---

## El módulo Open House 2026

La muestra del sábado 24 de octubre de 2026 es un pasillo con una hoja A4
por alumno, de 2.º a 9.º grado: cada uno inventó un problema de olimpiada, lo
ilustró a mano y grabó treinta segundos contando cómo se le ocurrió. Cada
hoja lleva impreso un QR que lleva a **su** pieza: el padre está parado
frente a la hoja de su hijo, con una mano ocupada, y no puede ponerse a
buscar entre doscientos nombres.

```
open-2026/index.html          portada: qué es la obra, cómo recorrerla, buscador
open-2026/p/<codigo>/         una página por pieza            ← su QR, en la hoja
open-2026/sala/<n>/           el texto de sala de cada grado   ← su QR, en el panel
open-2026/qr/                 la hoja de etiquetas QR, A4
open-2026/paneles/            los nueve paneles de sala, A3
open-2026/mapa/               qué pieza va en qué pared
open-2026/audio/  img/        los .m4a y .jpg ya preparados
open-2026/qr/svg/             los QR, commiteados
open-2026/qr/manifest.json    codigo → url → archivo, para el verificador
open2026/piezas.py            LA FUENTE: una entrada por pieza
open2026/salas.py             los textos de sala y el panel de entrada
open2026/generar.py           el generador (lo llama build.py)
open2026/verificar.py         el verificador
herramientas/                 cargar la lista, preparar audios y fotos
```

**`open2026/piezas.py` y `open2026/salas.py` son la única fuente de verdad
del módulo.** `build.py` genera todo `open-2026/` con `open2026/generar.py`
y nada de ahí adentro se edita a mano: los audios y las fotos los dejan las
herramientas. El módulo no está en `contenido.py`: la portada del sitio lo
enlaza directo.

**El código de una pieza no cambia nunca.** Es `<grado><sección>-<nn>`
(`3a-07`), no lleva el nombre, y la dirección de la pieza depende solo de él:
`https://seraf-6.github.io/aesweb/open-2026/p/3a-07/`. Si cambia el audio, el
título o la foto, la dirección sigue igual. Reimprimir doscientas etiquetas
porque se movió un archivo es el error caro de este módulo.

**Los QR impresos ya no funcionan, y es a propósito.** Llevan la dirección del
repositorio viejo (`…/aesweb/open-2026/`), que dejó de existir al renombrarlo
`seraweb`. Juan decidió (26/11/2026) que se queden así, después de la muestra:
no se arman redirecciones ni otro repositorio `aesweb`. Las páginas siguen en
`https://seraf-6.github.io/seraweb/open-2026/`. `URL_BASE` en `generar.py` y el
verificador siguen con `aesweb` porque es lo que dicen los QR commiteados; si
algún día se hicieran QR nuevos, se cambian las dos y se borran los SVG.
Mientras el módulo estuvo en uso valía esto:

- Los QR se hacen con `segno` **una sola vez**, cuando falta el SVG, y quedan
  commiteados. Con los SVG en el repositorio el sitio se construye sin segno.
- Una pieza que sale de `piezas.py` deja su página: su QR puede seguir
  pegado en una pared. `build.py` avisa cuáles quedaron así.
- La dirección base (`URL_BASE` en `generar.py`) está impresa en todos los
  QR. El verificador la tiene escrita aparte, a propósito.

**Los nombres.** En los datos (piezas.py, las páginas, las etiquetas) va
solo el nombre y la inicial del apellido («Ana G.»); las fotos de las hojas
se publican como las escribieron los chicos, y los audios enteros, sin cortar. La planilla con los nombres completos vive en la
computadora del docente; `cargar_piezas.py` se niega a leerla si está
adentro del repositorio, y `.gitignore` rechaza las planillas y los audios y
fotos crudos. No hay analítica ni nada que registre quién escanea.

### Cómo se carga

1. **La lista**, una vez: `python herramientas/cargar_piezas.py <planilla>`.
   Lee un CSV o XLSX con grado, sección y nombre y apellido (o una columna
   «alumno» con «Apellido, Nombre»); título, dificultad y pared/fila/orden
   son opcionales. Asigna los códigos y devuelve la planilla como
   `<planilla>_con_codigos.csv`, al lado de la original: esa es la que se
   guarda. Recargarla no cambia ningún código ni pierde audios ni fotos; si
   se le pasa la vieja, sin códigos, se niega.
2. `python build.py` e imprimir `open-2026/qr/` en A4 al 100 %. Las
   etiquetas dependen solo de los códigos: se imprimen el primer día y no se
   vuelven a tocar. Para reponer una que se despegó, la misma hoja deja
   imprimir solo esa.
3. **Los audios**, a medida que llegan:
   `python herramientas/preparar_audio.py <archivo> 3a-07`. Necesita ffmpeg
   (`winget install Gyan.FFmpeg`). Mide el volumen, recorta el silencio del
   principio y del final con un umbral 20 dB por debajo de la voz (con un
   umbral fijo, al susurro normalizado no se le iba el silencio), normaliza
   con `loudnorm` en dos pasadas a −16 LUFS y codifica AAC mono a 40 kbps
   (32 si pasa de 400 kB), en `.m4a`: Opus en `.ogg` no suena en iPhones
   viejos. Una grabación muda la rechaza. Los audios llegan con nombres
   como «Doctor Moises Santiago Bertoni 33» (el nombre que les pone el
   iPhone según la calle donde se grabó) y con varias tomas por alumno:
   para saber de quién es cada uno y cuál es la buena, en 4.º se
   transcribieron todos en la computadora con faster-whisper (modelo
   `small`, el audio decodificado con ffmpeg). Nada de eso va al
   repositorio.
4. **Las fotos**: `python herramientas/preparar_imagen.py <foto> 3a-07 problema`
   (o `solucion`). Necesita Pillow. La endereza según el EXIF del celular,
   la achica a 1600 px de ancho, JPEG calidad 82, y la guarda **sin EXIF**,
   que trae la ubicación GPS de dónde se sacó. Las hojas escaneadas de
   costado se enderezan con `--girar 90|180|270` (sentido horario). Las fotos
   **se publican tal cual**, con el nombre y apellido que el chico escribió en
   la hoja: lo decidió Juan (octubre de 2026). `--tapar` queda para algo puntual.
   Un alumno con dos problemas (en 2.º hubo dos tandas, V1 y V2) los tiene los
   dos en su página: `--numero 2` en las dos herramientas.
5. Las herramientas anotan el archivo en `piezas.py`; después, `build.py` y
   el verificador.
6. **Los paneles se imprimen al final**, cuando cada sala tenga su párrafo
   de `encontramos`. Sus QR ya existen desde el primer día.

### La página de una pieza

Se usa de pie, con una mano, con poca luz y a veces con mala señal. Arriba
van el grado, el nombre y el título; enseguida el `<audio controls
preload="none">` nativo; después la foto del problema y la solución detrás
de un `<details>` («Ver cómo se resuelve»), que no se descarga hasta que se
abre; al pie, la pieza anterior y la siguiente, la sala y la portada. Letra
de 18 px, áreas táctiles de 52 px, modo oscuro del sistema. Usa `base.css` y
no lleva la barra del sitio, el panel de proyección, el timer ni las fuentes
de Google: con mala señal, una hoja de estilos externa demora el primer
dibujo.

Si `audio` es None la página existe igual y dice «Ana todavía está grabando
su explicación»: el QR ya está pegado. El campo `respuesta` está reservado
para un audio de la familia: si algún día tiene valor, sale un segundo
reproductor rotulado «lo que le respondió su familia». Recibir esos audios
necesitaría un servicio aparte: GitHub Pages no recibe archivos.

El buscador de la portada encuentra por código (`3a7`, `3A-07`) o por
nombre, sin tildes. Como en el repositorio solo está la inicial, un apellido
escrito entero coincide con su inicial.

### Las salas y los paneles

Un texto por grado más el panel de entrada. `encontramos` arranca en None y
se escribe después de leer los problemas (ver `Textos_de_sala.md`, «Cómo
escribir el punto 4»): mientras sea None, la sección no sale ni en la web
ni en el panel. **Nunca se rellena.** Cada panel tiene como máximo 150
palabras, contando el título y todas sus secciones; el verificador dice
cuántas le quedan a cada sala.

Los paneles: A3 vertical con 18 mm de margen, título de 66 pt, subtítulos de
28, cuerpo de 24 (nunca menos: se lee a un metro, parado), interlineado 1,35
y renglones de entre 45 y 55 caracteres. Texto oscuro sobre blanco y el QR
de la sala abajo a la derecha, a 35 mm. Se imprimen desde Chrome o Edge al
100 %, sin encabezados.

### Verificar

```bash
python open2026/verificar.py
```

Falla si hay códigos repetidos o mal formados, un nombre que no termina en
la inicial del apellido, un archivo que no existe, un audio de más de 400 kB,
de menos de 3 s, que no es AAC o que no es mono, una foto de más de 1600 px
o con EXIF, un QR que falta, dos piezas en el mismo lugar de la pared, una
página sin `noindex`, un panel de más de 150 palabras o sin su QR, un grado
con piezas y sin sala o una sala sin piezas. Lo hace por caminos distintos
de los que produjeron cada cosa: **los QR se leen** (un lector de QR en
Python puro, sin segno, que decodifica cada SVG y compara la dirección con
la esperada y con el manifiesto), la duración de los audios sale del
encabezado del `.m4a` y no de ffmpeg, y las fotos se leen como JPEG. Lo que
falta y no es un error (audios sin grabar, fotos sin subir, el párrafo de
`encontramos`) lo lista aparte.

Antes de imprimir las etiquetas por primera vez se probó además la hoja
impresa a PDF: OpenCV leyó todos sus QR, y medían 40 mm.

---

## El módulo del Cursillo

El cursillo de ingreso (Politécnica, FIUNA, FCQ, Colegios Técnicos, UPTP) no
se recorre de principio a fin. Cada jueves Juan carga su disponibilidad; el fin
de semana le llega la grilla de la semana siguiente (turno mañana 8 a 12, tarde
14 a 18; grupos como `POLI INT 3` = Politécnica, intensivo 3) y las clases se
arman **según lo que toque**: si mañana se da divisibilidad, se hace esa.

**La fuente es `cursillo_datos.py`**, no `contenido.py`:

- `TEMAS`, el banco: cada tema (una unidad) con su materia y bloque, **sus dos
  clases** (`clases:[('Teoría', url), ('Ejercicios', url)]`, lo pidió Juan el
  28/11/2026; una que todavía no existe va con None y sale punteada, «por
  hacer»; divisibilidad suma una tercera, el Refuerzo; un repaso, como el de Aritmética,
  lleva `'repaso': True` y solo su clase de Ejercicios), la unidad del
  material del Poli de donde sale (`fuente`) y los ejercitarios que los alumnos
  ya tienen (solo la referencia: «Ejercitario 5.1 y 5.2»).
- `UNIDADES`, el programa de Matemática 1 (lo pasó Juan el 8/12/2026, once unidades): cada
  tema lleva su `unidad` y la página dice «U3 · Números fraccionarios». No es la numeración del
  material del Poli, que queda en `fuente` (divisibilidad es la unidad 2 del programa y la 4 del
  material). Numeración y operaciones son las dos la unidad 1.
- `SEMANAS`, el horario: una entrada por semana, identificada por su lunes, con
  **solo las clases de Juan** (las que dicen «Serafini»). Ni un nombre de otro
  docente. La consigna va tal como la manda la coordinación; `temas` la enlaza
  al banco. Una clase que no lleva material (un test ya hecho) va con `'temas': []` y
  `'sinMaterial': True`: sale solo la consigna. La segunda clase de un tema puede llamarse
  distinto si empieza con «Ejercicios» (la de expresiones es «Ejercicios por niveles»).

`cursillo/index.html` es público y abre con **la semana**: lunes a sábado,
mañana y tarde, cada clase con su grupo, su consigna y su material. Cada semana
es plegable (un `<details>`): un guion chico pliega las que ya pasaron, deja
abiertas la de hoy (el domingo ya cuenta la que viene) y las siguientes, las
rotula («esta semana», «la que viene», «ya pasó»), marca el día y avisa los
jueves que hay que cargar la disponibilidad (y viernes o sábado, si la grilla
de la que viene no está). Una semana con `'clases': []` es una grilla que
todavía no llegó: sale con sus días y cada turno «por llegar», y para el aviso
cuenta como no cargada. Sin JavaScript quedan abiertas la última semana con
clases y las siguientes. Para probar otra fecha:
`cursillo/index.html?hoy=2026-11-26`. Debajo va el banco de temas, con dónde
se dio cada uno.

**Cómo se carga una semana:** Juan pasa las capturas de la grilla, se agrega la
semana en `SEMANAS` (solo sus clases) y los temas nuevos en `TEMAS`, y se corre
`python build.py` y `python verificacion/cursillo.py`. Las clases del cursillo
son páginas de clase como las demás (el motor de la pizarra, su verificador
`verificacion/cursillo_<tema>.py`) y se escriben a pedido. La primera es
`cursillo/clases/sistema-metrico.html` (verificador
`verificacion/cursillo_sistema_metrico.py`, que convierte por dos caminos: la tabla
de equivalencias y la escalera de prefijos, y controla cada `convierte()` de la
página). **Se enseña con el factor unitario**: nunca «: 100», siempre «por 1 m
sobre 100 cm», con las unidades tachadas; el verificador rechaza un cambio de
unidad dividiendo. En el cursillo, **el litro se escribe
«L»** (kL, daL, mL): proyectada, la «l» se confunde con un 1. El observador lo
explica, porque el material del Poli usa la minúscula.

**El material del Poli no se publica tal cual: es la fuente.** Juan lo baja del Drive
del cursillo (zip por materia: Aritmética y Álgebra, Geometría Analítica y
Cálculo, Física, Geometría y Trigonometría; cada unidad con su teoría, sus
ejercitarios, su cuestionario y «Sus Solucionarios») a `cursillo/materiales…/`,
que `.gitignore` rechaza. Lo que se proyecta del Poli tal cual, Juan lo
proyecta desde el Drive. Lo que va al sitio es **la versión propia de cada
clase**, con su estilo y sobre el motor de la pizarra: el material del Poli
dice qué temas entran y en qué orden, como el libro en Matemática. **Los
ejemplos que se proyectan son los problemas del material** (la lectura, los
ejercitarios, el cuestionario) **con otros números**, y cada uno dice de dónde
sale (`fte()`, como en OMAPA); los ejemplos chicos son las piezas del problema
grande del tema. Lo pidió Juan (22/11/2026): en el cursillo, a diferencia de
Matemática, los ejemplos siguen los del material. Los números se cambian igual:
el material no se publica tal cual pero si se puede subir partes si Juan lo pide.

**Los ejercicios salen siempre de las dos fuentes** (regla de Juan, 29/11/2026): el
material del Poli (ejercitarios y cuestionario de la unidad) y el libro del cursillo,
*Matemáticas esenciales* (Cursillo Principia; sus ejercitarios están en
`cursillo/Presentaciones…/` como `Ejercitario_Principia_<tema>.pdf`, o Juan pasa las
páginas del capítulo). Se superponen: cada ejercicio va una sola vez, con todas sus
fuentes en `fte()`, como en la clase de ejercicios de divisibilidad. Si del tema no hay
capítulo de *Matemáticas esenciales* a mano, se le pide a Juan antes de armar la clase.
Hoy lo cumplen operaciones, divisibilidad, fracciones por niveles (`Ejercitario_Principia_Fracciones.pdf`,
el capítulo de fracciones escaneado) y ecuaciones por niveles (`Ejercitario_Principia_Ecuaciones.pdf`) y numeración y operaciones por niveles
(`Ejercitario_matematicas_esenciales_Sistema_de_Numeración.pdf` y `Ejercitario_Matematicas_Esenciales_Operaciones_Fundamentales.pdf`) y expresiones por niveles; sistema métrico (el ejercitario está en la carpeta), vectores
y las otras dos clases de fracciones usan solo el material del Poli. El repaso general de Aritmética
usa solo Misceláneas de Aritmética (lo decidió Juan).

**Sistema métrico es una clase lineal, sin saltear nada** (lo pidió Juan el
23/11/2026, después de probar el formato de niveles). El recorrido: un
**diagnóstico** de opción múltiple (8 ítems) que hacen todos para entrar en
calor, con «Ver clave»; **el factor unitario** y **los números complejos**
(teoría; los ejemplos los hace Juan en el pizarrón, sacados del diagnóstico); y
por cada magnitud, **su tabla y un ejercicio del material**: longitud, masa,
superficie (el salto de 10² = 100 y, alineada debajo, la fila de las medidas
agrarias), las **medidas anglosajonas** (pulgada, pie y yarda, con un dibujo
propio y la historia) y capacidad y volumen (con la fila del volumen y la del
agua alineadas). Al final, el desafío. La tabla es la del material (múltiplos,
unidad, submúltiplos y la potencia de 10), con el salto dibujado entre cada par
de columnas: `tablaUnidades()` en `pizarra.js`. **Los ejercicios del material
van tal cual, con sus opciones** (lo pidió Juan: es una excepción a «los
números se cambian», solo para esos cinco), con su fuente; el único cambio es
el litro en «L». En los datos, un tema así no tiene `concepto`: trae
`teoria:[…]` (diapositivas de teoría en el recorrido) y `problemas:[…]` (uno por
diapositiva, `.problema-diapo`). Una opción del material puede no tener `error`
cuando no sale de un error claro. El verificador calcula cada respuesta por dos
caminos, compara las opciones con las del material y controla que el enunciado
traiga sus datos. Los ejemplos resueltos de antes (con otros números) quedaron
como **ayuda** (`ayudaAparte:true`), fuera del recorrido: el ejercicio de cada
tema lleva a ellos, y Av Pág vuelve al ejercicio al terminar. El grabado de
Köbel (`cursillo/clases/img/kobel-1535.png`, dominio público, de Wikimedia
Commons) se agrega a mano: si no está, la diapositiva se arma sin él.

**Operaciones fundamentales es teoría, ejercicio, teoría, ejercicio** (lo pidió
Juan el 23/11/2026, sobre la presentación y el ejercitario que pasa el cursillo,
en `cursillo/Presentaciones…/`). Cinco temas (adición, sustracción,
multiplicación, división entera y operaciones combinadas); cada tema es una
serie de diapositivas de teoría (la definición con los nombres de sus términos,
las leyes, las propiedades) y, **después de cada una, los ejercicios del
ejercitario que la usan**, tal cual y con sus opciones: en los datos, el
ejercicio lleva `tras:'<id de la teoría>'` (sin `tras`, va al final del tema).
No se inventan problemas: son 20 de los 40 del ejercitario (código `E` + su
número), y el desafío es el 39 resuelto en la pizarra. Las leyes y
propiedades van en una tabla a la derecha (`figura:reglas(…)`, nombre y
fórmula). El 14 y el 17 del ejercitario quedaron afuera porque su clave es
dudosa (en el 17, la B y la C son verdaderas). El verificador
(`verificacion/cursillo_operaciones.py`) prueba cada afirmación por fuerza
bruta sobre muchos números y resuelve cada problema numérico por fuerza bruta
y despejando: de ahí sale cuál opción es la correcta, no se escribe a mano.
**Primero las leyes, después las propiedades** (lo pidió Juan el 24/11/2026):
en la resta, que no sea conmutativa ni asociativa (las filas `noVale(…)`,
resaltadas) es lo que explica sus siete propiedades. Las leyes de la
multiplicación dicen que la monotonía es solo con positivos (con el
contraejemplo −5 < −1, −3 < 2), y la distributiva, el neutro, el absorbente y
el inverso van en su propia diapositiva. Después de «por exceso», la división
entera en la recta (37 entre 3, `recta()`: por defecto, al múltiplo de abajo;
por exceso, al de arriba) y dos ejemplos en la pizarra, pedidos por Juan
aunque no son del ejercitario: la demostración de r + r′ = d y 58 entre 7, con
r′ por los dos caminos. Un ejemplo con `tras:'<id de una teoría>'` va justo
después de esa teoría y antes de sus ejercicios (`ejemplosTras` en el motor).

**Divisibilidad tiene el mismo formato** (lo pidió Juan el 24/11/2026, sobre la
presentación y el ejercitario de `cursillo/Presentaciones…/`): cinco temas en el
orden de la presentación (múltiplos y divisores, criterios, primos y
compuestos, factores primos y divisores, MCD y MCM), 16 de los 39 ejercicios
proyectados y el 39 como desafío (un MCM: pisar la raya), que va de tarea y se
corrige la clase siguiente. **En una clase de cuatro horas entran unos 16
ejercicios** (lo midió Juan en la de operaciones, 26/11/2026): otros 8 del
ejercitario (4, 5, 24, 33, 21, 14, 11 y 22) van de tarea, con su resolución en
las Notas de su tema, y las Notas de la unidad dan el reparto del tiempo, con
una pausa antes del tema 4. **«Divide a» se escribe n ∣ A** (∣, U+2223; «no
divide», ∤), con espacios y el divisor primero, nunca con la barra del teclado:
proyectada se confunde con un 1. `M()` los escribe siempre derechos, aunque la
frase vaya en cursiva. Los enunciados del ejercitario no la usan: van tal cual.
La cantidad, la suma y el producto de los divisores salen de una tabla de los
divisores de 12 (filas, las potencias de 2; columnas, las de 3), y el MCD, el
MCM y sus propiedades, de una tabla de exponentes de 12 y 18 con una sola
regla: d ∣ n cuando cada exponente de d es menor o igual que el de n (el MCD
toma el menor de cada columna; el MCM, el mayor). Las baldosas ayudan a
recordar cuál es cuál. La presentación lleva
los nombres de sus autores: no van en el sitio. Quedaron afuera el 12 (la V
habla de un «suborden»), el 15 (ambiguo: el total de billetes o el rollo más
grande) y el 18 (la C y la E son las dos 12). Los criterios del 4, 6, 9, 10 y
11 no están en la presentación: los pide el ejercicio 16. Las letras en
cursiva son solo las sueltas (`Pizarra.letras` con lookarounds): MCD, MCM, cm
y la m de un metro quedan derechas. El verificador
(`verificacion/cursillo_divisibilidad.py`) cuenta los divisores uno por uno,
busca el MCD y el MCM recorriendo, y no usa las fórmulas de la clase: las
fórmulas las prueba contra eso. Además rehace dividiendo cada afirmación con
números escrita con ∣ o ∤, rechaza la barra del teclado, exige que se
proyecten exactamente los 16 y que cada uno de tarea tenga en las Notas su
resolución con la letra correcta, y recalcula las dos tablas y las baldosas.

**Divisibilidad: refuerzo y profundización** (`divisibilidad-refuerzo.html`,
pedida por Juan el 26/11/2026) es la segunda clase de la unidad 4: casi todo
sale de dos ideas, **A** (lo que ya es múltiplo se ignora: los principios) y
**B** (un número es su tabla de exponentes), y cada teoría lo dice en su chip
(«Idea A · Teorema»). Cinco bloques: el lenguaje, por qué funcionan los
criterios, los divisores de un producto, la tabla de exponentes, MCD y MCM.
Las demostraciones son ejemplos paso a paso, como «¿Por qué los restos suman
el divisor?» de operaciones: cada paso nombra la ley que usa. Los ejercicios
salen del Ejercitario 3.1, el 3.2 y el Cuestionario de la unidad 4, tal cual,
más algunos propios (`fte('Propio')`); se proyectan entre 10 y 12 (las
demostraciones llevan tiempo) y el resto va de tarea, resuelto en las Notas.
No se proyecta ninguno que ya esté en la primera clase (3.1·1, 3.1·2, 3.1·9,
3.2·2 y 3.2·8). El 3.2·4 es ambiguo (a = 2 es par y primo: la B y la D) y va
de tarea con el aviso. Un número escrito con sus cifras lleva la raya arriba
(`cif('abc')`). Verificador: `verificacion/cursillo_divisibilidad_refuerzo.py`
(cada renglón de las demostraciones se evalúa, el de abc con los 900 números).
Por ahora tiene el bloque 2; los demás se agregan de a uno.

**Vectores** (`vectores.html`, pedida por Juan el 26/11/2026, corregida el
27/11) es la unidad 2 de Geometría Analítica y Cálculo en el orden del material
de lectura: qué es un vector, módulo y tipos, operaciones, producto escalar,
ángulo y proyección. Cada tema tiene su teoría, un ejemplo propio en la pizarra
y, enseguida, **los ejercicios del Ejercitario 2.1 y del 2.2 de fijación que
usan ese tema** (`tras:` la última teoría del tema), de menor a mayor: 1 después
del tema 2, 5 después del 3, 3 después del 4 y 6 después del 5. Son quince, tal
cual y con sus opciones, y el 20 del 2.1 es el desafío, de tarea. El 2.2 es el
2.1 con otros números: de cada par va uno solo (el 7 del 2.1 dice «obtuso» a
secas y es falso por el llano; el 10 del 2.2 dice que un coseno «es 90°»). **Fijo
y libre son los del material** (fijo, el que sale del origen; libre, el que sale
de otro punto); las Notas aclaran que en otros libros fijo es la flecha AB,
libre la familia de equipolentes y el del origen, el vector posición. Cada
fórmula con subíndices dice qué son (con A = (x₁, y₁) y B = (x₂, y₂), o con
u = (x₁, y₁) y v = (x₂, y₂)). La notación: el vector con su flecha arriba
(`V('u')`; en `W()` y `R()`, `~u`), el módulo con dos rayas (‖v‖), y los versores
de los ejes sin punto, `~ı` y `~ȷ`, para que la flecha no choque con el punto.
Las figuras del ejercitario están redibujadas con `dib()`. **La fórmula del
coseno se demuestra** (pedido de Juan, 27/11): «De dónde sale el coseno», antes
de «El ángulo», acuesta v sobre el eje x y baja la perpendicular desde la punta
de u; la sombra, ‖u‖ cos θ, da u · v = ‖u‖ ‖v‖ cos θ por componentes, y «La
proyección» es esa misma sombra convertida en vector (mismo dibujo, mismo
verde). El seno se escribe «sen». Las Notas del tema 5 dicen el supuesto
escondido (girar no cambia el producto escalar) y la demostración con el
teorema del coseno. Con eso el tema 5 dura 75 minutos y la clase, cinco más que
las cuatro horas: Juan prefirió eso a sacar ejercicios. Verificador:
`verificacion/cursillo_vectores.py` (las afirmaciones generales, sobre vectores
al azar; las figuras, con coordenadas al azar; dónde va cada ejercicio y su
resolución en las Notas de su tema; la notación y las condiciones).

**Números fraccionarios y decimales** (`fracciones.html`, pedida por Juan el
28/11/2026, con divisibilidad como modelo) es la clase de teoría de la unidad 5;
la de ejercicios es `fracciones-ejercicios.html`. **No tiene diapositiva de
introducción** (Juan la sacó: no va dirigida a los alumnos); la página deja
solo un `#recorrido` vacío y oculto, que el motor necesita, y arranca con el
diagnóstico. Los temas son los del material de lectura (fracciones y su
clasificación, equivalentes e irreducibles, decimales, conversión, generatriz)
y un **puente** que no está en el material (`puente:true`, `id:'6'`): la
fracción de lo que queda y el trabajo hacia atrás, que es lo que piden casi
todos los problemas. Cinco **ideas madre**, cada una en el chip de su teoría:
A, una fracción es una división; B, la generatriz es una ecuación (correr la
coma y restar borra la cola); C, el denominador irreducible dice qué decimal da
(la tabla de exponentes de la unidad 4: solo 2 y 5, exacto; ni 2 ni 5, puro;
las dos, mixto, con tantas cifras no periódicas como el mayor exponente); D, los
restos son menores que el divisor (por eso una fracción da exacto o
periódico); E, «de» multiplica y lo que queda es 1 − f. **Se demuestra** lo que
el material da sin demostrar, en ejemplos paso a paso donde cada paso dice su
ley: el número mixto desde la división entera, los productos cruzados, que
dividir por el MCD deja una irreducible (por el absurdo), 7 entre 13 con los
restos, por qué solo 2 y 5 da exacto, y la generatriz del puro y del mixto con
la ecuación. **El período va con la raya arriba** (`per('0,41', '6')`, que el
verificador lee con su valor exacto); los enunciados del ejercitario, con «…».
Juan eligió proyectar **solo los de nivel A y algunos B** (8: 4.2-7, Cu-1,
4.2-4, 4.2-9, Cu-4, 4.2-8, 4.1-7 y 4.2-2), tal cual y con el mismo texto fuente
que en `fracciones-ejercicios.js`; los C quedan enteros para la clase de
ejercicios. De tarea, resueltos en las Notas de su tema: Cu-2, 4.1-9, 4.2-5 y
Cu-6, y el desafío (propio: generatriz, lo que queda y el denominador). Las
Notas precisan lo que el material dice mal, sin decir que está mal (253/99 da
2,555…; la «parte periódica» del mixto es la no periódica; «dos casos» de
generatriz son tres; 0,0692692… es 692/9990; 7/13 sin su raya; las claves de
sus ejemplos 2 y 4 son la C; su ejemplo 1 es dudoso y no se proyecta).
Verificador: `verificacion/cursillo_fracciones.py`. Cada renglón con números se
calcula con fracciones exactas; cada renglón con letras se prueba con valores
que cumplen la hipótesis de su demostración (40 al azar, o la x que sale de
rehacer la historia del problema por fuerza bruta, nunca de la ecuación); cada
ejercicio, el proyectado y el de tarea, se resuelve por fuerza bruta o por las
generatrices sacadas del decimal, y su resolución tiene que estar en las Notas
de su tema con la letra; el diagnóstico de la página es el del verificador; el
reparto suma 240 minutos con su pausa.

**Toda clase del cursillo abre y cierra con un diagnóstico de cinco ítems**
(lo pidió Juan el 25/11/2026, para tener una prueba de antes y después): cinco
al empezar (I1 a I5) y cinco al terminar, después del desafío (F1 a F5), de
opción múltiple como el examen, uno por tema y **propios** (no del
ejercitario). Van de a pares: I1 y F1 miden lo mismo con otros números, y cada
opción incorrecta sale de un error anotado en `error`, igual en los dos. En los
datos es `DIAGNOSTICO:{ clave:true, porHoja:5, consigna, notas, items,
final:{ consigna, notas, items } }`: el motor pone el inicial en
`#diagnostico-lugar` y el final después del desafío (`data-tema="final"`, con
su clave y la tabla de pares en las Notas). Con `porHoja:5` los cinco van en
una sola diapositiva, apretados como una puerta; las opciones tienen que ser
cortas («se divide por 2», no «queda dividido por 2»). La página agrega
`.diagnostico-diapo` a `data-diapos`. El verificador de la clase resuelve
cada ítem y rehace cada opción desde su error. Lo tienen operaciones,
divisibilidad, fracciones e introducción al álgebra; sistema métrico tiene el de 8 ítems de antes, sin final.

**La clase de ejercicios** (pedida por Juan el 27/11/2026, como piloto con la
unidad 5, `fracciones-ejercicios.html`): cada unidad va a tener dos clases, la de
teoría y una de ejercicios, en la que durante cuatro horas cada alumno trabaja a
su ritmo. El recorrido: un diagnóstico inicial de 8 a 10 ítems; la corrección,
una diapositiva de teoría por ítem («I3: ¿a qué ejercicio se parece?», con el
ítem a la vista; al avanzar, su categoría y sus ejercicios; la resolución la
hace Juan en el pizarrón); el mapa; un tema por categoría; los conceptuales; y
un diagnóstico final de 5 o 6 ítems. El manejo de la sala lo improvisa Juan: no
se planifica. **La categoría es la idea que resuelve el ejercicio, no el tema
del enunciado**, con los nombres de Juan («De lo que queda: 1 − fracción»,
«Imaginar el problema resuelto», «Castellano en Matemática»…). Cada categoría
abre con una sola teoría (su idea, con pregunta, regla a la derecha y
`revela`) y sigue con sus ejercicios **de A a C** (A base, una idea; B tipo
examen; C desafío, junta ideas o tiene trampa), uno por diapositiva, tal cual
y con sus opciones; el título lleva la dificultad. **Todos** los ejercicios de
la unidad van (el 4.1, el 4.2 y el Cuestionario), menos los conceptuales
(verdadero o falso sobre una definición), que van en su propio tema al final,
**sin clave** (`sinClave:true`): se resuelven en clase. Las Notas de cada tema
traen, por ejercicio, **tres pistas escalonadas** (la idea; cómo plantearlo; el
paso donde se traban), la letra y la resolución corta. El mapa es una teoría
con una tabla de reglas: la categoría a la izquierda y, a la derecha, su idea,
sus ejercicios de A a C y el ítem que la mide; no usa el formato por niveles.
Los ítems del final dicen su par (`par:'I4'`): no van en el orden del inicial.
**Los ejercicios viven en un archivo de datos** (`fracciones-ejercicios.js`,
después de `pizarra.js`) que leen dos páginas: la clase y **la lámina**
(`fracciones-lamina.html`), que los imprime agrupados por categoría, con su
código y su dificultad y sin la clave, en A4 a dos columnas (Juan la eligió como
página aparte). Las INICIO de esta clase llevan su propia cinta (`td.cinta`).
Las letras de los solucionarios solo se comparan en el verificador
(`verificacion/cursillo_fracciones_ejercicios.py`): ahí cada ejercicio se
resuelve por dos caminos (fracciones exactas; fuerza bruta o decimales de 60
cifras), se prueban las cinco opciones, se compara con el solucionario, y se
controlan las categorías, las pistas, los dos diagnósticos (cada opción desde su
error, y los pares con los mismos errores), la página contra los datos (el
enunciado tal cual, las opciones, la letra), el reparto (30, 40, 60, 15, 70 y
25 minutos) y que la lámina no muestre nada de la clave. Lo raro del material
(el 4.1-1 pide los libros que vende, el 0,0033 sin período del 4.1-10, la
redacción del Cu-9) está en las Notas de la unidad.

**La clase de ejercicios de divisibilidad** (`divisibilidad-ejercicios.html`, pedida
por Juan el 29/11/2026) tiene el mismo formato. Junta dos fuentes que se superponen:
el material del Poli (3.1, 3.2 y el Cuestionario, que trae su clave resaltada) y el
ejercitario de 39 del cursillo; cada ejercicio va **una sola vez, con todas sus
fuentes** en un rótulo («Ejercitario 3.1, ejercicio 9 · Ejercitario del cursillo,
ejercicios 26 y 35»), con el código del Poli si está ahí (`E31-9`) y si no `EC-n`.
Son 54. **La clase es para un grupo que no hizo las dos de teoría** (lo aclaró Juan):
se proyectan todos, también los 27 que se usaron en ellas, sin ninguna marca de «visto»,
cada uno con sus tres pistas; los conceptuales, sin clave en pantalla y con su respuesta
en las Notas de su categoría. Las claves dudosas llevan
`dudoso:'…'` y su aviso en las Notas de la unidad (3.2-4, Cu-10, EC-18, que se proyectan
para discutir; EC-15 y EC-12, con `soloLamina:true`). Nueve categorías (cada una dice en
su chip si sale de la idea A o de la B del refuerzo) y los conceptuales; diagnóstico de 9
ítems, uno por categoría, y final de 6 con su par. En los enunciados, el punto de miles
y la redacción del Poli, tal cual. Verificador:
`verificacion/cursillo_divisibilidad_ejercicios.py` (cada ejercicio por fuerza bruta y por
la tabla de exponentes, las cinco opciones, la letra del solucionario o de la primera
clase; que no quede ninguna marca de «visto»; cada error con una cuenta,
recalculado; cada ítem del diagnóstico por la idea y por fuerza bruta).

**Divisibilidad: ejercicios por niveles** (`divisibilidad-niveles.html`, pedida por Juan el
1/12/2026) es una sola página con los niveles: abre con «Elegí tu nivel» (una tarjeta por nivel,
el 3 «por venir») y cada nivel tiene su portada, su autodiagnóstico, sus ejercicios y su
autodiagnóstico final. `divisibilidad-nivel1.html` quedó como redirección. Los temas de la
página llevan el nivel en su nombre corto («N1 · Los 39», «N2 · Llevar a primos»). Para eso el
motor acepta **un diagnóstico por tema**: `t.diagnostico` (al principio del tema, o justo
después de la teoría `tras:'<id>'`) y `t.diagnosticoFinal` (al final del tema), con `nombre`,
`porHoja` y `clave` como el `DIAGNOSTICO` de la unidad; su clave va a las Notas del tema. La
lámina es `divisibilidad-niveles-lamina.html`: una sección por nivel, cada una en hoja nueva, y en
las dos los ejercicios por categoría, con su color.
**La barra de temas va en un renglón por nivel**: un tema con `fila:'Nivel 1'` abre su renglón,
con `cortoNav` el botón lleva un nombre más corto que la cinta (el renglón ya dice el nivel) y con
`color` la franja de su categoría. En las demás páginas la barra se corre de costado, como siempre:
bajar a otro renglón le quitaría alto a la clase. `clase.js` vuelve a medir los botones de arriba
cada vez que cambian de tamaño (el tamaño de Proyección, las fuentes), y ningún tema visible queda
debajo de ellos (probado en las 27 páginas de clase, al 100, 150 y 200 %). **Las columnas de las
opciones de un ejercicio salen de su largo** (`Pizarra.columnas()`, después de `Pizarra.unidad()`):
hasta 16 letras, las cinco en fila; hasta 26, tres columnas; hasta 45, dos; más, una. Nada de listas
de códigos a mano. Un ejercicio con `num` lleva ese número en la cinta («ejercicio 36», «ejercicios
26 y 35») en lugar de su lugar en el tema. El autodiagnóstico del nivel 2 va con las tres tarjetas
en fila.

**El nivel 1** son **los 39 ejercicios del ejercitario del cursillo** (Matemáticas esenciales), con
el formato del nivel 2 (lo pidió Juan el 3/12/2026): **seis categorías con su color**, cada una con su
diapositiva de idea y sus ejercicios en el orden de sus números, cada uno llamado por su número
(«Ejercicio 9», «Ejercicios 26 y 35»), sin títulos (el 9 se llamaba «Todas dicen lo mismo» y la
respuesta era «todas»). Los datos están en `divisibilidad-nivel1.js` (lo leen la página y la lámina):
el orden, las respuestas de los conceptuales, las 14 ideas, la matriz y las categorías. Las
categorías juntan las 14 ideas de la matriz (cada ejercicio con todas las ideas que usa): Lenguaje y
principios (vocabulario, los casos especiales del 0, el 1 y el 2, principios y división entera;
gris), Criterios (amarillo), Llevar a primos (descomposición única, factor común en potencias;
naranja), Contar divisores (la cantidad, con condición, la suma y el producto; verde), MCD y MCM (por
exponentes, MCD · MCM = A · B; violeta) y MCD y MCM en problemas (reparto o coincidencia, mismo
resto, leer qué se pide; rosa). **Las cuatro que son la misma idea que una del nivel 2 llevan su
color** (`colorN2()`), para que el alumno la reconozca al pasar de nivel; el gris y el amarillo son
solo del nivel 1. Cada ejercicio va a la categoría de **la idea más avanzada que usa, sin contar
«leer qué se pide»** (que está en ejercicios de todas); el 11 y el 28 son afirmaciones y van a
Lenguaje y principios (decisión de Juan). **Autodiagnóstico inicial de 6 ítems** (`D1-I1` a `I6`,
uno por categoría, de a 3 por diapositiva, de dos minutos como máximo; cinco son el N3, N4, N5, N7 y
N10 de antes) y **final de 6 con su par**, en otro orden, con los mismos errores. Después del
inicial, el mapa «¿Qué categoría se cayó?»: cada categoría con su ítem y los ejercicios que se
traban si falla (los que usan alguna de sus ideas en la matriz). **Los 14 ítems de antes, uno por
idea, siguen en las Notas** de su categoría (`ITEMS_IDEAS`), con su clave, igual que las ideas de
cada ejercicio, sus pistas y su resolución. En la barra, el nivel 1 usa nombres cortos (`nav`).
Verificador: `verificacion/cursillo_divisibilidad_nivel1.py` (los 12 ítems por fuerza bruta y por
la regla, cada opción desde su error y los pares con los mismos errores; los 14 de antes; el reparto
contra la matriz, las ideas de cada categoría y los colores, con la diferencia de color perceptual,
ΔE en CIELAB, de 25 o más entre los nuevos y los del nivel 2; la página y la lámina contra los datos,
sin títulos en pantalla y sin nada de la clave en la lámina).

**El nivel 2** son los 45 «Ejercicios de aplicación» de Aritmética y Álgebra, que en el sitio se
llaman **Ejercicios Extra Nivel 2** (así, en cada `fte`), en `divisibilidad-nivel2.js` (lo leen la
página y la lámina). **Seis categorías, grupos de problemas parecidos** (no ideas sueltas, a
pedido de Juan: menos categorías, diagnósticos más cortos): la división entera, llevar a primos,
contar divisores con parámetro, MCD y MCM entre sí, MCD y MCM en problemas, números y
expresiones. No se agregan más. **Cada categoría tiene su color** (azul, naranja, verde, violeta, rosa y marrón,
bien distintos entre sí, a pedido de Juan: con pares del mismo tono se confundían; `color` en el
archivo de datos). El fondo es el color aclarado con blanco (un color claro iría entero:
`fondoCat`) y el borde, el color fuerte. Pinta sus tarjetas, su idea, el ítem del autodiagnóstico que la mide y su bloque en la lámina; **no hay
A, B y C** ni títulos: cada ejercicio se llama por su número («Ejercicio 45»), y dentro de la
categoría van en el orden de sus números, no por dificultad (lo pidió Juan el 2/12/2026: el sistema anterior le
parecía cargado). Cada categoría abre con su idea y sigue con sus ejercicios, tal cual y con sus
opciones; cada uno trae en las Notas sus tres pistas, la letra y la resolución, que empieza por la
fórmula que usa. Autodiagnóstico inicial de 6 ítems propios (uno
por categoría, de a 3 por diapositiva) y final de 6 con su par, en otro orden. El 3 es el 8 del
ejercitario del cursillo: va en los dos niveles, y su fuente lo dice. Claves: la del material
dice D en el 22 y es la B (la III es falsa); el 24, el 33 y el 39 llevan `dudoso`.
Verificador: `verificacion/cursillo_divisibilidad_nivel2.py` (cada ejercicio por fuerza bruta y
por la regla, contra la tabla del material; el archivo de datos contra eso, con las opciones tal
cual, la letra, las tres pistas, la fuente, los avisos y cada error recalculado; los ítems de la
página contra los del verificador, cada opción desde su error; que la lámina no lea nada de la
clave).

**Fracciones y decimales: ejercicios por niveles** (`fracciones-niveles.html`, pedida por Juan el
2/12/2026) es lo mismo que divisibilidad por niveles, con el mismo formato en los dos niveles: cada
ejercicio se llama por su número («Ejercicio 14»), sin A, B y C ni títulos. **El nivel 1 son los 40
ejercicios propuestos de fracciones de *Matemáticas esenciales*** (págs. 80 a 88, escaneados en
`cursillo/Presentaciones…/Ejercitario_Principia_Fracciones.pdf`), **en seis categorías con su color**
(3/12/2026, como el nivel 1 de divisibilidad; `CATS1` en `fracciones-niveles.js`, que lee también la
lámina): Leer una fracción (vocabulario, sumar a los dos términos; naranja), La generatriz (la
generatriz, qué decimal da; azul), Operar (potencias negativas y raíces, el orden de las operaciones;
violeta), Fracción de un total («de» multiplica, las partes de un mismo total; rosa), De lo que queda
(de lo que queda, hacia atrás; verde) y Plantear (una variable, dos incógnitas, traducir las frases,
leer qué se pide; marrón). Las tres que están también en el nivel 2 llevan su color (`colorN2f()`).
Cada ejercicio va a la categoría de la idea más avanzada que usa en la matriz de 14 ideas, y a
Plantear solo si no usa otra; entre la generatriz y operar decide dónde se traba el alumno: el 2, el
4, el 8, el 14 y el 16 giran alrededor del decimal y van a la generatriz; el 1, el 5, el 7 y el 18, a
operar (lo decidió Juan). El 37 y el 40 quedan en Fracción de un total. Autodiagnóstico inicial de 6
ítems (`D1-I1` a `I6`: el N2, N3, N5, N8, N9 y N11 de antes) y final de 6 con su par, en otro orden,
y el mapa «¿Qué categoría se cayó?». Los 14 ítems de antes y las ideas de cada ejercicio siguen en
las Notas. 25 de los 40 están también en el material del Poli: van una sola vez, con las dos fuentes
(`poli:` y `fteP(n, …)`). Los conceptuales (3, 6, 9, 15, 21 y 31) van sin clave, todos en Leer una
fracción. **El nivel 2 son solo los 5 del Poli que no están en el nivel 1** (4.1-1, 4.1-9, 4.2-9,
Cu-2 y Cu-7; lo eligió Juan), con sus datos de `fracciones-ejercicios.js`, en las 3 categorías de la
clase de ejercicios del Poli que les tocan (generatriz, azul; leer una fracción, naranja; de lo que
queda, verde) y un autodiagnóstico de 3 ítems al empezar y 3 al terminar. **El nivel 2 no se toca**
hasta que Juan decida si le suma ejercicios más difíciles o si esos 5 pasan al nivel 1. La clase de
ejercicios del Poli (`fracciones-ejercicios.html`) sigue publicada aparte, como estaba. Lo raro de
*Matemáticas esenciales*, en las Notas de la unidad: en el 8 el segundo signo es + (en el Poli, ÷), y
da 164/45, la A, no media docena; el 21 y el 38 tienen dos verdaderas (en el 38 la B dice «de
millar», en el Poli «de milésima»); el 7 pide la parte entera de −5/3 (−1 como mixto, la B; −2 con el
piso). Las expresiones con raíces anidadas se escriben con `I()` (la raíz de adentro ya dibujada) y
la cúbica con `cubica()`. Verificador: `verificacion/cursillo_fracciones_niveles.py` (cada uno de los
40 con fracciones exactas y con decimales de 80 cifras, o por fuerza bruta; las afirmaciones sobre
muchas fracciones; las opciones tal cual, la letra, las de la letra del Poli en los compartidos, las
tres pistas, cada error recalculado, los avisos; los 32 ítems de los autodiagnósticos y los de antes,
cada opción desde su error y los pares con los mismos errores; el reparto en categorías contra la
matriz, las ideas de cada una y los colores, con ΔE de 25 o más entre todos; que el nivel 2 sean
justo los del Poli que faltan, en orden y con su color; que la lámina no lea la clave).

**Ecuaciones: ejercicios por niveles** (`ecuaciones-niveles.html`, pedida por Juan el 3/12/2026 para
la clase del 4/12, unidad 9 de Aritmética y Álgebra) tiene el formato de fracciones por niveles. **Por
ahora tiene solo el nivel 1** (el 2 y el 3, «por venir»): **los 79 ejercicios propuestos de ecuaciones
de *Matemáticas esenciales*** (págs. 197 a 208; el PDF escaneado es
`cursillo/Presentaciones…/Ejercitario_Principia_Ecuaciones.pdf`): lineales (1 a 30), de segundo grado
(31 a 59) y sistemas (60 a 79). Se proyectan los 79 (lo decidió Juan). **Siete categorías con su
color** (`CATS1` en `ecuaciones-niveles.js`; las reordenó Juan el 3/12/2026, la víspera de la clase):
Despejar (el menos reparte, sacar los denominadores, despejar con letras; azul, 15), Soluciones que
no sirven (la x en un denominador y las raíces que se elevan al cuadrado: pueden aparecer soluciones
falsas y se verifica al final; naranja, 11), Segundo grado (resolver; verde, 8), Suma y producto de
las raíces (Vieta y las condiciones sobre las raíces; violeta, 8), Sistemas (resolver y plantear con
dos incógnitas; rosa, 15), **¿Cuántas soluciones?** (el discriminante y clasificar un sistema: la
misma pregunta, decidir cuántas soluciones hay sin resolver; turquesa, 7) y Plantear (con una
incógnita; marrón, 15). Cada ejercicio va a la categoría de la idea más avanzada que usa en la
matriz de 14 ideas (`IDEAS` y `MATRIZ`), en ese orden, sin contar «leer qué se pide» ni el
vocabulario de los números; si no le queda ninguna, a Despejar. El discriminante (7) y clasificar
(11) son de «¿Cuántas soluciones?». El 38 va a Suma y producto, y los problemas que se plantean con
dos incógnitas (22, 50, 51 y 78) a Sistemas (lo decidió Juan). **Las excepciones a la regla** están
en `EXCEPCIONES`, con su motivo, y salen en las Notas del mapa: el 8 y el 54 a Despejar (despejar con
letras: los valores prohibidos del 54 no salen nunca) y el 58 a Segundo grado (usa el
discriminante, pero es leer la gráfica). Autodiagnóstico inicial de 7 ítems propios y final de 7 con
su par, en otro orden, con los mismos errores (escritos sin números, para que sirvan a los dos), de
a cuatro y tres por hoja (`porHoja:4`; con cuatro en fila, la letra un poco más chica). En la barra,
Segundo grado se llama «2.º grado»: con ocho botones, si no, bajaba a otro renglón. **El escaneo y las claves tienen muchos problemas**, y cada
uno va con su `dudoso` (en las Notas del ejercicio y en las de la unidad): el borde cortado (21, 24,
26, la E del 57, del 72 y del 73), opciones repetidas (31, 42, 59; en el 49, cuatro opciones valen
80/3), erratas (18, 34, 54, 65), lecturas (3, 28, 29, 37, 55, 77), un sistema que no da lo que
suponen sus afirmaciones (62) y el 56, que solo da 2 con la cuenta formal. El 19, el 49 y el 72 no
tienen una opción correcta impresa: van sin clave (`sinClave`), con la respuesta en `conceptual`. El
58 trae la gráfica redibujada (`grafica58()`, la parábola y = (x − 2)² − 3). Verificador:
`verificacion/cursillo_ecuaciones_niveles.py` (cada ejercicio con sympy y por otro camino: una lineal,
por dos puntos con fracciones; una de segundo grado, por la resolvente; un problema o un sistema, por
fuerza bruta; las afirmaciones, una por una; las opciones tal cual, leídas con un lector de los
literales de la página; la letra, los dudosos, las tres pistas; el reparto contra la matriz y los
colores, con ΔE de 25 o más; cuántos van en cada categoría y las excepciones, escritas aparte; los 14
ítems con cada opción desde su error y los pares, y las hojas de a cuatro; que la lámina no lea la
clave).

**Numeración y operaciones: ejercicios por niveles** (`numeracion-niveles.html`, pedida por Juan el
3/12/2026 para el viernes 4/12, POLI INT 9) junta en una sola clase la unidad 1 (sistema de
numeración y números reales) y la de operaciones fundamentales, con el formato de ecuaciones por
niveles; está registrada como la clase de Ejercicios de los dos temas. **Por ahora tiene solo el
nivel 1**: los ejercicios propuestos de *Matemáticas esenciales*, los 38 del 1.2.1 (págs. 21 a 30)
y los 40 del 1.3.1 (págs. 39 a 46), escaneados con las marcas en birome de Juan (no son la clave).
Los códigos dicen la unidad: N-5 es el 5 de numeración; O-5, el 5 de operaciones. **El 14 y el 15
de numeración van en una diapositiva** (el 15 es la pregunta del 14), y **los repetidos del libro
no se proyectan** (`REPETIDOS`: el 29 y el 37 son el 20; el 38 es el 12; las Notas y la lámina
dicen que se tachen): se proyectan 74. **Once categorías, las de Juan**, cada una con su color (el
par más parecido, ΔE 35) y el chip «Numeración · Categoría 3»: unidades compuestas (azul), operar con
unidades (verde), el orden de cada cifra (naranja), cambiar una cifra (amarillo), ¿siempre? (gris)
y los conjuntos (violeta); leyes y orden (turquesa), S + D = M (rosa), si un término cambia (lima),
D = dq + r (rojo) y exceso y resto máximo (marrón). La barra de temas va en un renglón por tema (numeración y operaciones, las dos de la unidad 1).
El fondo de las tarjetas es siempre el color aclarado (`fondoCat`; con el amarillo entero no se
leía). **Los 21 que ya proyecta operaciones.html** (los 20 de sus temas y el 39, su desafío) llevan
`visto:true` y «ya visto en la teoría» en la cinta: es el mismo ejercitario. Autodiagnóstico
inicial de 11 ítems propios, uno por categoría, de a 4, 4 y 3 por hoja, y final de 11 con su par:
primero los de numeración y después los de operaciones, mezclados, y **cada uno hace solo los de
las categorías en las que trabajó** (lo dicen la portada, la consigna y las Notas). El mapa son
dos tablas lado a lado, una por unidad. Dudosos (en las Notas del ejercicio y en las de la unidad):
N-1 (suma y adición), N-6 y N-10 («tres clases»), N-9 (la marca dice C; son dos falsas), N-17 (el 0),
N-20 (cifras pares de orden o de valor), N-21 (qué es una fracción), N-25 (cifra auxiliar y «forma
una clase»), N-35 («aumenta mil veces»), N-36 (la C y la E repetidas); O-2 (la C se puede
defender), O-5 (la V supone el 0 natural), O-14, O-15 (con a = 0), O-17 (la B también es verdadera),
O-18 (la B es un caso) y O-37 (2.228 no se divide entre 3). Verificador:
`verificacion/cursillo_numeracion_niveles.py` (las unidades compuestas leídas de la frase palabra
por palabra y por los exponentes; las cuentas con fracciones; los problemas de división por fuerza
bruta y despejando; las afirmaciones «siempre» sobre muchos números; las verbales, con su tabla de
verdad escrita; las opciones tal cual, la letra, las tres pistas, los dudosos; las categorías y sus
colores; los repetidos; los ya vistos contra operaciones.html; los 22 ítems con cada opción desde su
error, los pares, el orden del final y las hojas; que la lámina no lea la clave).

**Introducción al álgebra** (`expresiones.html`, pedida por Juan el 7/12/2026, la clase de teoría
del tema expresiones algebraicas) se arma **sobre la presentación del cursillo** (Principia, 25
diapositivas, en `cursillo/Presentaciones…/`), que Juan proyecta tal cual: **cada tema abre con un
puente**, una diapositiva gris (`cajon:'puente'`, chip «Principia») que dice qué diapositivas de
la presentación se proyectan («Diapositivas 7 a 9 y 12») y deja una pregunta para mirarlas.
Después va lo de la página: la **auxiliar** (lo que la presentación no dice o dice mal, una idea
por diapositiva de teoría), los ejemplos de la presentación resueltos paso a paso (y algunos
propios) y los ejercicios. Ocho temas: expresión algebraica (traducir frases), término y grado (el
absoluto, el relativo y el grado después de operar: sumar, el mayor o menos; multiplicar, se suman;
elevar, se multiplica), clasificar («se miran solo las letras»: −√2 a y 5x/2 son enteros),
valor numérico (sin auxiliar ni ejercicios), suma y resta (de adentro hacia afuera), multiplicación
(todas las leyes de los exponentes), división (ordenar, completar con ceros, repetir; en el
cuaderno, cada vuelta son tres renglones: «va al cociente», «se resta» y «queda») y el **teorema del
resto**, que no está en la presentación. Las Notas dicen, sin decir que está mal, lo que hay que
precisar al proyectar: en la 8, racional pide las dos condiciones (exponentes enteros **y** ninguna
letra bajo raíz); la 9 lleva el título de la racional y describe la irracional; en la 10, n es un
entero no negativo; en la 23 el «22a²» es 22a²b⁴ (así está en el ejemplo resuelto). Los ejercicios
son los **40 de Matemáticas esenciales** (5.4, págs. 120 a 127; el PDF es
`Introduccion_a_Algebra_Ejercicios_Matematicas_Esenciales.pdf`), en `expresiones-ejercicios.js`: se
proyectan **16**, dos o tres por tema (el típico y el de la trampa), después de la última teoría del
tema; los otros 24 son «para practicar», en la lámina (`expresiones-lamina.html`, por tema, con los
de clase marcados) y resueltos en las Notas de su tema. Del material del Poli no hay ejercicios en
esta clase. El 12 y el 13 no tienen la respuesta entre sus opciones (18 y 12): `sinClave`. Llevan
`dudoso` el 7, 30 y 31 (opciones repetidas), 26 («el módulo de la suma» es el 0), 27 (falta el
paréntesis del dividendo), 28 (7/5 también es fracción común: tres correctas), 35 (el «7y» es «7
y»), 38 (la B sale solo si el último término lleva y; tal cual da −9/2) y 39 (mal impreso). Los
diagnósticos, de 5 ítems propios uno por tema con ejercicios (el 2, 3, 5, 7 y 8), van de a tres por
hoja. Las letras en cursiva son todas las sueltas (`/(?<![A-Z])[A-Za-z](?![A-Z])/g`): en álgebra ab
es a por b; GA, GR y NDA quedan derechas. Verificador: `verificacion/cursillo_expresiones.py`
(cada ejercicio con sympy y por otro camino: puntos al azar con Fraction, fuerza bruta, la división
sintética, polinomios al azar del grado del enunciado; la letra contra el archivo y contra la tabla
de Juan; cada opción con error rehecha; cada renglón de los ejemplos, con un lector de la notación
de la página, y cada división vuelta por vuelta; los 10 ítems con cada opción desde su error y los
pares; los 16 y dónde van; el reparto de 240 minutos; que la lámina no lea la clave).

**Expresiones algebraicas: ejercicios por niveles** (`expresiones-niveles.html`, pedida por Juan el
7/12/2026) es la clase de Ejercicios del tema, con el formato de fracciones por niveles (sin la
matriz de ideas). **El nivel 1 son los 40 de Matemáticas esenciales**, los mismos datos que la
teoría (`EJ_ALG` de `expresiones-ejercicios.js`), todos y **sin marca de «visto»** (lo decidió
Juan), en **siete categorías con su color** (`CATS1` en `expresiones-niveles.js`, las aprobó Juan):
Traducir al lenguaje algebraico (azul, 3), El grado después de operar (naranja, 8), Clasificar y
homogéneo (verde, 5), Signos de agrupación (violeta, 7), Leyes de los exponentes (rosa, 4), Dividir
polinomios (turquesa, 9) y Teorema del resto (marrón, 4). **15 de los 40 están en el material del
Poli** (el 6.1 entero es el 26 al 35; el 1, 3, 4, 5 y 6 del 6.2 son el 36 al 40): `POLI_EN` en
`expresiones-ejercicios.js` pone las dos fuentes en el `fte`, también en la teoría. **Los mal impresos
en el libro y bien en el Poli (27, 35, 38 y 39) van con el texto del libro y sin clave** (lo decidió
Juan; `SIN_CLAVE1`, con la respuesta que da el texto del Poli en las Notas); el 12 y el 13 ya iban sin
clave. Donde el solucionario del Poli no coincide va su aviso (`AVISO_POLI`): el 29 (copia ⅕ por ⅙
y marca la E) y el 30 (lee √(2a) y marca la D). **El nivel 2 son los 15 del Poli que no están en el
libro** (el 2, 7, 8, 9 y 10 del 6.2 y el Cuestionario entero), en cinco categorías: valor numérico
(gris, la única nueva), signos, el grado, dividir y teorema del resto, con el color de la del nivel 1.
El 4 del Cuestionario va sin clave: pregunta por lo que NO divide a a⁶ − b⁶ (una, a² + b²) y la
clave del Poli cuenta las tres que sí; el 7 lleva su aviso (un número solo es completo y tiene un
término). Autodiagnósticos propios: 7 + 7 en el nivel 1 y 5 + 5 en el 2, de a tres por hoja, cada
final con su par y en otro orden. Cada ejercicio trae en las Notas sus tres pistas, la letra y la
resolución. Verificador: `verificacion/cursillo_expresiones_niveles.py` (corre la parte de los
ejercicios del verificador de la teoría y usa lo que da; la letra del solucionario del Poli en los
compartidos; los 15 del nivel 2 por dos caminos, con las opciones tal cual; las categorías escritas
aparte y los colores con ΔE de 25 o más; los 24 ítems con cada opción desde su error y los pares;
que la lámina no lea la clave).

**Repaso general de Aritmética** (`repaso-aritmetica.html`, pedida por Juan el 7/12/2026 para el
miércoles 9/12, POLI INT 6, «Repaso general de Aritmética. Miscelánea de ejercicios») es una clase
de ejercicios sin clase de teoría (en `TEMAS`, `'repaso': True`). Sale **solo de Misceláneas de
Aritmética**, la sección «Varios» (ejercicios 370 a 410; el PDF es `00 7 ARIT - MISELÁNEAS.pdf`), y
cada ejercicio lo dice en su `fte` («Misceláneas de Aritmética, ejercicio 384»); los nombres de los
autores no van. Tiene el formato de las clases por niveles en un solo nivel: la portada, el
autodiagnóstico inicial de 6 ítems propios (uno por categoría, de a tres por hoja), el mapa «¿Qué
categoría se cayó?», **seis categorías con su color** (las aprobó Juan; `CATS` en
`repaso-aritmetica.js`): Propiedades y definiciones (turquesa, 6), Probar con letras (gris, 5),
División entera (rojo, el de D = dq + r de numeración, 8), Divisibilidad y primos (naranja, 7),
Operar y leer el resultado (violeta, 4) y Plantear (marrón, el de ecuaciones, 10); y el final de 6
con su par, en otro orden. Cada ejercicio, llamado por su número, con sus tres pistas, la letra y la
resolución en las Notas. **El 401 es el 383 escrito con fracciones** (da lo mismo, 33/8): no se
proyecta (`REPETIDOS`); se proyectan 40. **«Factores simples» y «divisores simples» son el 1 y los
primos**: con esa lectura salen las claves del material del 374 y del 377. **Las claves del material
que no coinciden van con la letra de la cuenta y su aviso** (lo decidió Juan): 384 (marca 48, el
número invertido; es 84), 392 (marca la B; 906 = 11 · 82 + 4, es la A), 406 (marca la C y la E; es
la E), 383 (marca la A; 33/8 da un decimal exacto: la B), 397 (marca la A; la II y la III: la B),
399 (marca la D; la IV es verdadera: la C), 403 (marca la B; la I, la III y la IV: la C) y 405 (sin
clave; con el 1 o sin él, tres falsas: la C). El 380 se contradice (el residuo por defecto sería 6
y 5): se lee «residuo por exceso» y da la B del material. Verificador:
`verificacion/cursillo_repaso_aritmetica.py` (cada ejercicio por fuerza bruta y por otro camino;
las afirmaciones «siempre» sobre muchos números y las verbales con su tabla escrita; la letra
contra la del archivo y contra la tabla de la clave del material, con el aviso que la nombre; las
categorías escritas aparte, los colores con ΔE de 25 o más y los que vienen de otras clases; los 12
ítems con cada opción desde su error y los pares; que la lámina no lea la clave; que el cursillo
la enlace).

**La clase de ejercicios de vectores** (`vectores-ejercicios.html`, pedida por Juan el
29/11/2026 para el lunes 30) tiene el mismo formato, con los 40 ejercicios de la unidad 2 de
Geometría Analítica y Cálculo: el 2.1 y el 2.2 de fijación (no hay cuestionario ni capítulo de
*Matemáticas esenciales* para este tema). **El 2.2 es el 2.1 con otros números: de cada par se
proyecta uno** (el del 2.1, salvo el par 11) y el otro va a la lámina con `soloLamina:true`,
como práctica del mismo tipo; se proyectan 20. Diez categorías (simplificar, igualar componente
a componente, encadenar flechas, extremo menos origen, buscar el k, dividir por el módulo,
producto escalar cero, elevar al cuadrado el módulo, el coseno dice el ángulo, la sombra) y los
conceptuales; diagnóstico de 10 ítems y final de 6. Claves dudosas: el 2.1-11 («el ángulo
cuyo suplemento es de»: la C; el solucionario marca la E, el ángulo mismo) y el 2.2-10 (un
coseno que «es 90°»). La notación, las figuras (`dib()`, con un pentágono sin G para el 2.2-4
y el triángulo OAB) y `Pizarra.letras` son los de vectores.html, copiados al archivo de datos.
Cada resolución de las Notas empieza por la fórmula general que usa. Verificador:
`verificacion/cursillo_vectores_ejercicios.py` (cada ejercicio con componentes y sin ellas, las
figuras con puntos al azar, la letra resaltada del solucionario leída del PDF; los datos y la
página con un lector de las expresiones de la notación; cada ítem del diagnóstico por la fórmula
y por otro camino).

El formato por niveles (diagnóstico que ubica, mapa de rutas, franjas A, B y C
con los ejercicios del libro, puertas de 5 ítems) sigue en el motor (`rutas()`,
`practicaDe`, `PUERTA_REGLA`) para otra clase que lo quiera; sistema métrico
ya no lo usa. **Todo lo nuevo es de opción múltiple, como el examen**: cada
opción incorrecta sale de un error que los alumnos cometen de verdad, anotado
en `error`; no se proyecta, arma la clave de las Notas, y el verificador
recalcula cada opción desde su error. En el texto de la página no van rayas (—). Los solucionarios son claves y las «Clases síncronas»
llevan el nombre de otra docente: ninguno de los dos sirve ni de cita.
El verificador falla si en `cursillo/` hay un archivo con CLAVE o RESPUESTA en
el nombre.

El verificador falla además si un lunes no es lunes o se repite, si hay dos
clases en el mismo día y turno, si un grupo no tiene la forma
`INSTITUCIÓN INT|EXT N`, si una clase apunta a un tema que no existe, si falta
un archivo enlazado, si aparece el nombre de otro docente o si la página
generada no trae lo que dicen los datos.

---

## Las citas de las tapas

Cada página de clase abre con una cita en vez de una explicación. La lista
está en `citas.md`, con la fuente de cada una, cuáles son atribuidas y cuáles
se le cuelgan a Einstein sin serlo. **La firma dice la verdad sobre la
fuente**: `Albert Einstein` si está documentada, `atribuida a Albert Einstein`
si no.

Ahí también está qué cita va en cada unidad, para no repetir.

---

## El timer del aula

`assets/timer.js` pone un botón **Timer** arriba a la derecha de **todas** las
páginas, generadas y escritas a mano. Se elige de cuántos minutos y la cuenta
regresiva toma la pantalla entera, con los colores de la paleta que esté
puesta. Espacio pausa, Escape cierra.

**La música se genera en el navegador**, con Web Audio: notas sueltas de una
escala pentatónica, sin melodía, a volumen bajo. No hay ningún archivo de
sonido en el repositorio y no debería haberlo: subir una canción sería
publicarla. Si alguna vez se quiere usar un archivo propio, va en
`assets/audio/` y solo si se tienen los derechos.

El aviso del final suena aunque la música esté apagada.

Los atributos del timer empiezan todos con `data-tmr` a propósito: ver la
sección "Dos nombres reservados".

---

## El editor de valoraciones

`valoraciones/index.html` es la herramienta para armar, editar e imprimir las
valoraciones escritas de unidad. No está en `contenido.py` ni en la portada:
no es material de alumno, se entra por la dirección
(`…/seraweb/valoraciones/`). Se abre con doble clic, anda sin conexión y no
tiene dependencias: la matemática la dibuja el motor en HTML y CSS, sin KaTeX.

**Ningún contenido de valoración entra al repositorio**, ni como ejemplo. Lo
que se versiona es la herramienta vacía. Lo que Juan escribe queda en el
`localStorage` de su navegador (clave `aesweb-valoraciones`, guardado
automático después de cada cambio) y se respalda con «Exportar esta» o
«Respaldo completo», que bajan un `.json` que él guarda fuera del repo. Con
«Importar…» se abre uno, para pasar de una computadora a otra o editar una
vieja. `.gitignore` rechaza `valoraciones/*.json` y `valoraciones/respaldos/`.
La página abre con un ítem de muestra evidentemente ficticio (`2x + 1 = 7`).

**El modelo.** `{ grados: [valoración, …] }`. Una valoración tiene `nombre`
(«7.º grado»), `unidad` («Unidad 7»), `numero` (el del título), `titulo`,
`anio`, `docentes`, `capacidades`, `consignas` e `items`. Un ítem: `tema`,
`indicador`, `tipo`, `enunciado`, `formulas`, `respuesta` (solo en
`redactado`), `clave` (el desarrollo), `pts`, `espacio` (cm) y, en las
cuadráticas, `pide` (qué datos entran en la respuesta). El enunciado es prosa
con marcadores `{1}`, `{2}`… que se reemplazan por las fórmulas: el lenguaje y
las ecuaciones se editan por separado. Además, `**negrita**`, `*cursiva*` y
`` `x^2` `` para una fórmula suelta; un renglón con solo marcadores sale
aparte y con sangría.

**Los tipos.** `resolver`, `cuadratica`, `factorizar` y `valor`: la respuesta
la calcula el motor y se verifica por otro camino (sustituir en la ecuación
tal como está escrita; en la cuadrática, raíces, vértice y ordenada
sustituidos en la función, y Δ, suma y producto cruzados; en la
factorización, desarrollar las dos; en el valor numérico, desarrollar el
polinomio y sumar término a término). `redactado`: la respuesta la escribe
Juan y queda marcada «sin verificación automática», en otro color. Los
errores del motor se muestran tal cual, al lado del campo.

**Los avisos** son errores que ya pasaron: dos ítems con la misma respuesta
final, una fórmula que no parsea o no verifica, un «justificá» o «explicá»
con un número pelado como respuesta, la respuesta escrita en el propio
enunciado, una fórmula que no se usa, un ítem sin indicador.

**Las filas y la hoja.** La B rota de a tres ((a, b, c) → (c, a, b), y si
sobran dos se intercambian); con 3k + 1 ítems el último no se mueve, y el
editor lo avisa. La hoja sigue el formato de la valoración de noviembre de
`Proyecto OMAPA/04-valoraciones` (ver su CLAUDE.md, «Formato institucional»):
membrete con los dos logos, título en rojo (el único color), «Fila», T. P.
como suma de los pts, capacidades e indicadores en un recuadro de línea a
6,6 pt con el número de ítem de cada fila, consignas, ítems con su puntaje al
margen y su espacio, y la rejilla de 3 × 5 sin rótulos al pie, pegada al
último ítem para que no quede sola. **Nada lleva fondo**: lo que pinta fondos
en `editor.css` está dentro de `@media screen`. Se imprime con Ctrl+P (A4,
márgenes predeterminados, sin los encabezados del navegador); el pie
«Dpto. de Evaluación · n · Coordinación» lo ponen las cajas de margen de
`@page`, que Chrome y Edge respetan. Si se imprime desde el editor, sale la
fila A. El nombre que propone el PDF es el de siempre: «Valoración U7 - 7mo
grado - Fila A», «Clave de corrección U7 - 7mo grado».

**El código.** La lógica pura (respuestas, avisos, las hojas como HTML) está
en `<script id="nucleo">` y no toca el DOM; el bloque siguiente es la
interfaz. `motor.js` no se toca salvo por un error real, y primero se agrega
el caso a `prueba_motor.js`; tampoco se extiende fuera del programa del ciclo
(nada de trigonometría, logaritmos, sistemas ni grado 3). La alineación de
las fracciones se corrige en `editor.css` (`vertical-align: middle`), no en
el `CSS_MATEMATICA` del motor.

**Verificar.** Con Node, sin dependencias:

```bash
node valoraciones/prueba_motor.js
node valoraciones/prueba_pagina.js
node valoraciones/prueba_pagina.js "C:/…/Respaldo valoraciones 2026-10-30.json"
```

`prueba_pagina.js` levanta el bloque `nucleo` del HTML, arma las hojas de
una valoración ficticia generada y controla que las dos filas tengan los
mismos ítems en distinto lugar, que ninguna respuesta esté en su enunciado,
que la hoja del alumno no traiga nada de la clave, que el total sea la suma
de los pts, que la rejilla sea de 3 × 5 y que no haya fondos fuera de
`@media screen`. Con un respaldo como argumento hace lo mismo con las
valoraciones de verdad, sin que entren al repositorio. En esta computadora no
hay Node instalado: se puede usar el de VS Code,
`ELECTRON_RUN_AS_NODE=1 "$LOCALAPPDATA/Programs/Microsoft VS Code/Code.exe" valoraciones/prueba_pagina.js`.

---

## Lo que NO va en este repositorio

**Las claves de corrección.** Se decidió a propósito. En un repositorio público
cualquier contraseña de JavaScript se esquiva leyendo el código, así que una
"sección secreta" daría una falsa sensación de seguridad. Las claves quedan como
PDF en la computadora del docente.

Si alguna vez hace falta publicarlas, la única opción honesta es cifrado real
del lado del cliente (AES-GCM con clave derivada por PBKDF2), no un `if
(password === "...")`.

**Los nombres completos de los alumnos.** Ni en el módulo de progreso ni
en el Open House: ahí va solo el nombre y la inicial del apellido. La
planilla del docente, los audios y las fotos crudas tampoco (`.gitignore`
rechaza `.csv`, `.xlsx`, `.opus`, `.ogg` y `.heic`).

**Material con derechos de autor.** Nada de escanear ni reproducir páginas de
libros de texto. Los problemas de olimpiada son la excepción decidida por Juan:
se publican con su fuente (ver "El módulo de OMAPA"), nunca sus claves. El material
del cursillo tampoco se publica (ver "El módulo del Cursillo"). Si hace falta ejercitación al estilo de un libro, se generan
series originales propias.

---

## Cómo agregar cosas

### Una ficha nueva

1. Poner el PDF en `fichas/pdf/<grado>/Ficha_NN.pdf`.
2. Agregar `(NN, 'Título')` a `FICHAS[<grado>]` en `contenido.py`.
3. `python build.py`.

### Diapositivas nuevas

1. Leer la unidad en el libro, entera (ver "Cómo es una clase").
2. Copiar `matematica/7mo/ecuaciones.html` como punto de partida. La página
   es solo datos: se reemplazan `TEMAS`, `DESAFIO`, `PREGUNTA_INICIAL`,
   `UNIDAD` y los talleres. La plantilla, los pasos y el movimiento están
   en `assets/pizarra.js` y no se copian: si hace falta algo nuevo para
   todas las clases (un tipo de dibujo, un comportamiento), va ahí.
3. Escribir primero el verificador (`verificacion/<tema>_<grado>.py`) con
   todos los ejemplos, correrlo, y recién después escribir la página con los
   números que dio.
4. Agregar la entrada en `contenido.py`, dentro del `material` de la unidad
   que corresponda, con `'tipo': 'diapositiva'` y su `url`.
5. `python build.py` y el verificador otra vez.

Las seis clases que hay (ecuaciones, ángulos y polígonos de 7.º, factoreo
y sistemas de 8.º, ecuaciones de segundo grado de 9.º) siguen esta anatomía
y usan el mismo motor.

Una página de clase no puede declarar arriba de todo un nombre que ya usa
`pizarra.js` (`lee`, `paso`, `suma`, `caja`, `bloque`…): el navegador corta
el guion entero con "Identifier has already been declared" y la página queda
en blanco. Pasó con `lee` en ángulos.

### Una unidad nueva

Se agrega el dict a `GRADOS[...]['unidades']` en `contenido.py` y se corre el
generador. Una unidad que no sigue el libro (la geometría griega de 7.º) no
tiene páginas: lleva `'eyebrow'` con su propio rótulo y `build.py` lo usa en
lugar de «Unidad N · págs.». Mientras no haya material, se ponen entradas con
`'tipo': 'pendiente'` y sin `url`: salen como tarjetas punteadas, que es la
forma honesta de decir "todavía no está".

---

## Reglas de contenido matemático

Estas vienen de cómo se viene trabajando y conviene no aflojarlas:

- **Ninguna respuesta se escribe a mano.** Todo resultado que aparezca en una
  ficha, una clave o una diapositiva se calcula con `sympy` y se verifica por un
  camino distinto del que lo produjo: sustituir la raíz en la ecuación original,
  evaluar en puntos al azar con `fractions.Fraction`, re-multiplicar la
  factorización. Nunca `float` para aritmética exacta.
- **La consigna no delata la respuesta ni el método.** Si el enunciado dice
  "escribí la fila correcta", ya avisó que la del alumno está mal.
- **Citar la página impresa del libro**, no la del PDF escaneado.
- Terminología de la casa: "control de cuaderno", nunca "control de carpeta".

---

## Tipografía y modo sin conexión

Las fuentes (Alegreya, Alegreya Sans, IBM Plex Mono) están en
`assets/fuentes/`, con su licencia (SIL OFL 1.1, se pueden redistribuir), y
las reglas `@font-face` al principio de `base.css`. Se bajaron de Google
Fonts con los subconjuntos latin, latin-ext y greek (las letras griegas hacen
falta en física). Ninguna página le pide nada a Google: el sitio no avisa
quién lo visita, y la tipografía anda también sin conexión.

**La cursiva negrita de Alegreya hace falta**: los rótulos de las figuras
(`.g-rot`, los puntos de las construcciones) son cursiva 700. Las reglas de
`base.css` la traen (es el mismo archivo variable que la cursiva 400 y 500).
Sin ella, el navegador la fabrica a partir de la cursiva 500, y con el halo
de los rótulos algunas letras (la A, la E) salían con el relleno gris.

La letra antigua de los Elementos (IM Fell English, también OFL) está en la
misma carpeta, con sus reglas al principio de `omapa/elementos/antiguo.css`.

---

## La política de seguridad (CSP)

Toda página lleva, en el `<head>`, la línea
`<meta http-equiv="Content-Security-Policy" ...>` que está en `CSP` de
`build.py` (y repetida en `open2026/generar.py`). Le dice al navegador que
solo cargue archivos del propio sitio o de la carpeta (`file:`, para el uso
sin conexión), y que no haga ningún pedido de red (`connect-src 'none'`).
Una página nueva escrita a mano copia esa línea tal cual. Si algún día hace
falta algo de afuera (un video, una biblioteca), se agrega el dominio a la
CSP: si no, el navegador lo bloquea en silencio y aparece en la consola.

---

## La pantalla de acceso

Todas las páginas, menos las del Open House, cargan `assets/acceso.js`
(sin `defer`, justo después de la CSP), que tapa la página y pide usuario y
contraseña. **No es seguridad, y no se presenta como tal**: el contenido
está en el HTML de un repositorio público. Desalienta el uso sin permiso, nada
más. Lo que sí cuida es que la contraseña no esté escrita en ningún lado: en
`acceso.js` queda solo una huella (SHA-256 repetido 100 000 veces, con una sal
por cuenta), en JavaScript puro porque `crypto.subtle` no existe fuera de
https ni con doble clic.

Las cuentas se manejan con `python herramientas/clave.py` (sin argumentos las
lista; `clave.py <usuario>` crea o cambia; `--quitar <usuario>`). Pide la
contraseña sin mostrarla, exige al menos 10 caracteres y reescribe el bloque
`CUENTAS` de `acceso.js`. «Mostrar la contraseña» deja ver cómo se escribió. «Recordar en esta computadora» la guarda en
`localStorage`; si no, dura hasta cerrar el navegador. Al cambiar una
contraseña, las computadoras que la tenían recordada la vuelven a pedir.

**Cuentas con alcance.** Una cuenta puede tener un tercer dato en `CUENTAS`,
su alcance (`clave.py <usuario> --alcance cursillo`; `--alcance ninguno` se lo
saca, y cambiar la contraseña lo conserva). El alcance está en `ALCANCES` de
`acceso.js`: qué páginas puede ver y cuál es su portada. Con alcance `cursillo`
(la cuenta `poli-int-1`, de los alumnos del cursillo, pedida por Juan el
26/11/2026) se ven solo las clases de `cursillo/clases/` y la portada
`cursillo/alumnos/index.html`: cualquier otra página manda a la portada, igual
que cualquier enlace que salga de ahí; el menú ☰ de las clases vuelve solo a
la portada y no muestra las Notas del docente; y cada clase abre siempre en
«una a la vez», aunque antes se haya cambiado. La portada la genera
`build.py` (`pagina_alumnos` en `cursillo_generar.py`) con los temas de
`cursillo_datos.py` que tienen clase: sin la barra del sitio ni otros enlaces,
con un botón «Salir». Como todo lo de esta pantalla, es una puerta y no una
cerradura.

Las páginas del Open House no la llevan a propósito: se abren desde los QR
de la muestra, en el celular de los padres. Una regla de contraseña según la
hora se descartó: tendría que estar escrita en el JavaScript para que el
navegador la compruebe, y ahí se lee.

---

## Estado actual

Hecho: portada, índices de los tres grados, listado de fichas con 28 PDF,
las diapositivas de 7.º (ecuaciones lineales, ángulos y polígonos, y el bloque A de la
geometría a la manera de los griegos, todavía sin ficha) y las tres de 8.º
(factoreo, expresiones racionales y sistemas), la de ecuaciones de segundo grado de 9.º
(unidades 5 y 6), todas sobre el motor de la pizarra, con su
verificador; el panel de proyección, el timer de aula y el módulo de
progreso; y en OMAPA, las siete clases del cuadernillo de herramientas y las
fichas de alumno de OMAPA y Kanguro; y el módulo del Open House 2026, con
sus herramientas y su verificador, esperando la lista de alumnos; y el Cursillo,
con la semana del 23 al 28 de noviembre cargada, las clases de sistema métrico y
de operaciones fundamentales, de divisibilidad y de vectores, y las dos de la
unidad 5 (números fraccionarios y decimales): la de teoría y la primera clase de
ejercicios, con su lámina; y las clases de ejercicios de divisibilidad y de vectores, con las suyas, y la de
divisibilidad por niveles y la de fracciones por niveles (nivel 1 y 2, cada una con su lámina), la de
ecuaciones por niveles (por ahora el nivel 1, con su lámina), la de numeración y operaciones por
niveles (unidades 1 y 2, por ahora el nivel 1, con su lámina), y las dos de expresiones algebraicas: la
de teoría (introducción al álgebra, sobre la presentación del cursillo) y la de ejercicios por niveles
(nivel 1 y 2), cada una con su lámina; y el repaso general de Aritmética (las misceláneas, con su
lámina).

Pendiente: los bloques B (construcciones) y C (triángulos) de la geometría griega de 7.º
(la currícula está en `Curricula_Geometria_7mo.md`, fuera del repositorio), el proyecto de estadística compartido por los tres grados (falta
definir el tema), las diapositivas de cuerpos geométricos de 9.º, el
material de circunferencia de 8.º,
las clases de OMAPA para los 25 arquetipos (hoy están los 7 bloques del
cuadernillo) y el etiquetado de los problemas que quedaron sin clasificar.
