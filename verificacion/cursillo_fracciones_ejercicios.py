"""Cursillo · Números fraccionarios y decimales: la clase de ejercicios.

Fase 1: los 30 ejercicios de la unidad 5 de Aritmética y Álgebra
(Ejercitario 4.1, Ejercitario 4.2 y Cuestionario), transcriptos con sus cinco
opciones. Cada uno se resuelve por dos caminos:

  · el álgebra, con fracciones exactas (fractions.Fraction): la generatriz de
    cada periódico, la ecuación lineal despejada;
  · otro camino: los problemas, por fuerza bruta sobre los enteros, contando
    la historia hacia adelante (cada parte tiene que dar entera); las
    expresiones, con decimales de 60 cifras (decimal.Decimal), escribiendo
    cada periódico con sus cifras repetidas y no con su generatriz.

Después prueba las cinco opciones: tiene que haber exactamente una correcta,
y es la que se anota. Los conceptuales (verdadero o falso sobre una
definición) no se resuelven: van aparte, a la lámina.

Las letras de «Sus Solucionarios» se anotan a mano (se leyeron mirando el
escaneo) y se comparan con las calculadas: no se publican ni se citan.
"""
import sys
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
from math import gcd, isqrt

getcontext().prec = 60
errores = []


def error(msg):
    errores.append(msg)


# ── herramientas ─────────────────────────────────────────────────────
def gen(entera, antes, periodo=''):
    """La generatriz: entera, cifras no periódicas, período. 0,0333… = gen(0, '0', '3')."""
    n = len(antes)
    if not periodo:
        return F(entera) + (F(int(antes), 10 ** n) if antes else 0)
    p = len(periodo)
    todo = int((antes or '') + periodo)
    sin = int(antes) if antes else 0
    return F(entera) + F(todo - sin, 10 ** n * (10 ** p - 1))


def dec(entera, antes, periodo=''):
    """El mismo número escrito con sus cifras: el período repetido hasta 58 cifras."""
    cifras = antes + (periodo * 60)[:58 - len(antes)] if periodo else antes
    return D(f'{entera}.{cifras or 0}')


def cerca(d, f):
    return abs(d - D(f.numerator) / D(f.denominator)) < D('1e-40')


def lineal(f):
    """Despeja x en f(x) = 0, con f lineal: dos evaluaciones exactas."""
    a, b = f(F(0)), f(F(1))
    assert b != a, 'no es lineal en x'
    x = -a / (b - a)
    assert f(x) == 0 and f(F(2)) - f(F(1)) == b - a, 'no es lineal en x'
    return x


def entero(q):
    return q.denominator == 1


def cifras(n):
    return sum(int(c) for c in str(n))


def raiz_exacta(q):
    n, d = isqrt(q.numerator), isqrt(q.denominator)
    assert n * n == q.numerator and d * d == q.denominator, q
    return F(n, d)


def raiz5_exacta(q):
    n = round(q.numerator ** 0.2); d = round(q.denominator ** 0.2)
    assert n ** 5 == q.numerator and d ** 5 == q.denominator, q
    return F(n, d)


def es_primo(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n) + 1))


def bruto(simula, hasta=400000, paso=1):
    """Los enteros que hacen cierta la historia contada hacia adelante."""
    return [x for x in range(paso, hasta + 1, paso) if simula(x)]


EJ = []          # cada ejercicio: cod, fuente, enunciado, opciones, respuesta, otra, soluc
CONCEPTUALES = []


def ej(cod, fuente, enun, opciones, valor, otra, soluc, nota=''):
    """opciones: {'A': (texto, comprueba)}; comprueba es un valor (se compara
    con `valor`) o una función de `valor` que dice si la opción es cierta."""
    EJ.append(dict(cod=cod, fuente=fuente, enun=enun, opciones=opciones, valor=valor,
                   otra=otra, soluc=soluc, nota=nota))


# ══════════════════════════════════════════════════════════════════════
#  Ejercitario 4.1
# ══════════════════════════════════════════════════════════════════════

# 4.1·1 · el librero. x libros; vende 3/5; le piden 7/8 del resto; se le
# inutilizan 240 y con los útiles cubre 4/5 del pedido. «La cantidad total de
# libros que vende»: los 3/5 más los útiles que manda.
x = lineal(lambda x: (x - F(3, 5) * x - 240) - F(4, 5) * F(7, 8) * (x - F(3, 5) * x))
vende = F(3, 5) * x + (x - F(3, 5) * x - 240)


def s(n):
    if n % 5: return False
    resto = n - 3 * n // 5
    if (7 * resto) % 8: return False
    pedido = 7 * resto // 8
    return (resto - 240) * 5 == 4 * pedido and resto > 240
sol = bruto(s, 20000)
ej('4.1-1', ('Ejercitario 4.1', 1),
   'Un librero vende cierto número de libros de la siguiente manera: Vende los 3/5 del número '
   'total luego recibe un pedido de los 7/8 de lo que le queda, pero antes de atenderlo se le '
   'inutilizan 240 libros, por lo que enviando todos los libros útiles que le quedaban sólo pudo '
   'cubrir los 4/5 de la capacidad pedida. La cantidad total de libros que vende el librero es:',
   {'A': ('2100', 2100), 'B': ('2000', 2000), 'C': ('1760', 1760), 'D': ('2500', 2500), 'E': ('2300', 2300)},
   vende, sol == [2000] and 3 * 2000 // 5 + (800 - 240) == vende, 'C',
   nota='Ambiguo: el total de libros es 2000 (la B) y los que vende son 1760 (la C). '
        'La pregunta dice «que vende»: C, como el solucionario. La B es la trampa.')

# 4.1·2 · la gaseosa. Tomé t; la mitad de lo que quedó es la tercera parte de lo tomado.
t = lineal(lambda t: (1 - t) / 2 - t / 3)
total = t + F(1, 4) * (1 - t)
sol = [k for k in range(1, 60) if F(60 - k, 120) == F(k, 180)]      # en sexagésimos de botella
ej('4.1-2', ('Ejercitario 4.1', 2),
   'La mitad de lo que me quedó de gaseosa en la botella es igual a la tercera parte de lo que '
   'tome. Si vuelvo a tomar la cuarta parte de lo que me quedaba. La fracción de toda la '
   'gaseosa habré tomado es:',
   {'A': ('7/10', F(7, 10)), 'B': ('1/10', F(1, 10)), 'C': ('3/5', F(3, 5)), 'D': ('3/20', F(3, 20)), 'E': ('2/5', F(2, 5))},
   total, sol == [36] and F(36, 60) + F(1, 4) * F(24, 60) == total, 'A')

# 4.1·3 · el maratonista: 1/5 de lo recorrido = 3/5 de lo que falta; 12 horas en total.
h = lineal(lambda h: F(1, 5) * h - F(3, 5) * (12 - h))
sol = [m for m in range(0, 721) if 3 * m == 9 * (720 - m) / 1 and m * 1 == m] # en minutos: m/5 = 3(720 − m)/5
sol = [m for m in range(0, 721) if m == 3 * (720 - m)]
ej('4.1-3', ('Ejercitario 4.1', 3),
   'Un maratonista observa que 1/5 de lo que ha recorrido equivale a los 3/5 de lo que le falta '
   'por recorrer para llegar a la meta, si todo el trayecto debe hacerlo en 12 horas. Las horas '
   'que habrá empleado hasta el momento es:',
   {'A': ('7 hs', 7), 'B': ('8 hs', 8), 'C': ('9 hs', 9), 'D': ('10 hs', 10), 'E': ('11 hs', 11)},
   h, sol == [540], 'C')

# 4.1·4 · la apuesta: x − 2/7·x + 370 = x + 2·(1/2·3/8·x).
x = lineal(lambda x: x - F(2, 7) * x + 370 - (x + 2 * (F(1, 2) * F(3, 8) * x)))
sol = bruto(lambda n: n % 56 == 0 and n - 2 * n // 7 + 370 == n + 3 * n // 8, 100000)
ej('4.1-4', ('Ejercitario 4.1', 4),
   'En una apuesta pierdo 2/7 del dinero que tengo y luego recupero 370 $ en otro juego; '
   'entonces el dinero que tenía al principio queda aumentado en el doble de la mitad de sus '
   '3/8. En esas condiciones el dinero que tenía al principio es igual a:',
   {'A': ('500 $', 500), 'B': ('560 $', 560), 'C': ('600 $', 600), 'D': ('650 $', 650), 'E': ('700 $', 700)},
   x, sol == [560], 'B')

# 4.1·5 · los dos hermanos: la deuda es 2/5 de 55.000; menor = 2/9 del mayor.
deuda = F(2, 5) * 55000
M = lineal(lambda M: M + F(2, 9) * M - deuda)
menor = F(2, 9) * M
sol = [(m, deuda - m) for m in range(0, int(deuda) + 1) if 9 * m == 2 * (deuda - m)]
ej('4.1-5', ('Ejercitario 4.1', 5),
   'Dos hermanos pagan una deuda que asciende a los 2/5 de 55.000 $. La parte que pagó el '
   'hermano menor equivale a los 2/9 de la parte que pagó el hermano mayor. El hermano '
   'menor pagó en $:',
   {'A': ('18000', 18000), 'B': ('6000', 6000), 'C': ('4000', 4000), 'D': ('10000', 10000), 'E': ('8000', 8000)},
   menor, [m for m, _ in sol] == [4000], 'C')

# 4.1·6 · los viáticos: 1/5; 1/8 del resto; 5/3 del primer día; el doble del segundo; quedan 15.000.
def dias(x):
    d1 = x / 5; d2 = (x - d1) / 8; d3 = F(5, 3) * d1; d4 = 2 * d2
    return x - d1 - d2 - d3 - d4
x = lineal(lambda x: dias(x) - 15000)
sol = bruto(lambda n: n % 30 == 0 and dias(F(n)) == 15000, 400000, 30)
ej('4.1-6', ('Ejercitario 4.1', 6),
   'Una persona recibe viáticos para 4 días. El primer día gastó la quinta parte; el segundo día '
   'gastó 1/8 del resto; el tercer dia gastó los 5/3 del primer día; el cuarto día el doble del '
   'segundo día y aun le quedó 15.000 $. La cantidad entregada como viático fue en $.',
   {'A': ('50000', 50000), 'B': ('75000', 75000), 'C': ('150000', 150000), 'D': ('45000', 45000), 'E': ('90000', 90000)},
   x, sol == [90000], 'E')

# 4.1·7 · la deuda de 86.000: pago, recibo lo mismo que me queda, presto 20.000.
x = lineal(lambda x: 2 * (x - 86000) - 20000 - 232000)
sol = bruto(lambda n: 2 * (n - 86000) - 20000 == 232000, 400000, 1000)
ej('4.1-7', ('Ejercitario 4.1', 7),
   'Tenía cierta cantidad de dinero. Pagué una deuda de 86000 guaranies; entonces recibí una '
   'cantidad igual a la que me quedaba y después presté 20.000 guaranies a un amigo. Si '
   'ahora tengo 232.000 guaranies, ¿cuánto tenía al principio?',
   {'A': ('200000', 200000), 'B': ('225000', 225000), 'C': ('212000', 212000), 'D': ('200500', 200500), 'E': ('172000', 172000)},
   x, sol == [212000], 'C')

# 4.1·8 · la semana de juego: −40, +125, gano el doble de lo que tenía, pierdo la mitad: 465.
x = lineal(lambda x: 3 * (x - 40 + 125) / 2 - 465)
sol = bruto(lambda n: 3 * (n + 85) == 930, 2000)
ej('4.1-8', ('Ejercitario 4.1', 8),
   'El lunes perdí $ 40; el martes gané $ 125; el miércoles gané el doble de lo que tenía el '
   'martes, y el jueves, después de perder la mitad de lo que tenía, me quedan $ 465. '
   'Entonces el monto en $ antes de empezar a jugar es:',
   {'A': ('310', 310), 'B': ('200', 200), 'C': ('225', 225), 'D': ('250', 250), 'E': ('70', 70)},
   x, sol == [225], 'C',
   nota='«Lo que tenía el martes» es lo que tenía al terminar el martes (x + 85). '
        'Leído como lo de antes de ganar (x − 40), no da ninguna opción.')

# 4.1·9 · la expresión con 0,0333… y 0,777…: A, y el exceso de A sobre 1/2.
A = (3 * ((gen(0, '0', '3') + gen(0, '', '7')) / (8 + F(1, 9)))) / \
    (2 * ((F(125, 100) - F(9, 8)) * F(8, 10)))
Ad = (3 * ((dec(0, '0', '3') + dec(0, '', '7')) / (D(8) + D(1) / D(9)))) / \
     (2 * ((D('1.25') - D(9) / D(8)) * D('0.8')))
exceso = A - F(1, 2)
ej('4.1-9', ('Ejercitario 4.1', 9),
   'Si la forma simple de 3[(0,0333… + 0,777…) ÷ 8 1/9] / 2[(1,25 − 9/8) × 0,8] es A, entonces '
   'el exceso de A sobre 1/2 es:',
   {'A': ('Una fracción propia.', lambda v: not entero(v) and 0 < v < 1),
    'B': ('Un número entero positivo.', lambda v: entero(v) and v > 0),
    'C': ('Un número entero negativo.', lambda v: entero(v) and v < 0),
    'D': ('Una fracción cuya diferencia positiva de sus términos es 1.', lambda v: not entero(v) and abs(v.numerator - v.denominator) == 1),
    'E': ('Una fracción cuya suma de sus términos es 7.', lambda v: not entero(v) and v.numerator + v.denominator == 7)},
   exceso, cerca(Ad - D('0.5'), exceso), 'B',
   nota='A = 3/2; el exceso es 1. Ojo con la D y la E: miran la A (3/2) y no el exceso.')

# 4.1·10 · la expresión con 2,999…, 0,0033 y 0,333…: 200/11 = 18 2/11 = 18,1818…
num = (F(2, 100) / F(-3, 10)) / (F(5, 10) * F(-4, 5))
den = gen(2, '', '9') * F(33, 10000) * F(1, 3) * (gen(0, '', '3') - 2) ** 2
v10 = num / den
v10d = ((D('0.02') / D('-0.3')) / (D('0.5') * D(-4) / D(5))) / \
       (dec(2, '', '9') * D('0.0033') / D(3) * (dec(0, '', '3') - 2) ** 2)
# las cuatro afirmaciones, sobre 200/11
ent, frac = divmod(v10.numerator, v10.denominator)
def periodo(q):
    """El período de q, por división larga: las cifras entre la primera vez que se repite un resto."""
    r, vistos, cif = q.numerator % q.denominator, {}, ''
    while r and r not in vistos:
        vistos[r] = len(cif); r *= 10; cif += str(r // q.denominator); r %= q.denominator
    return cif[vistos[r]:] if r else ''
afirm = {'I': periodo(v10) == '90',            # «9 decenas»: el período tendría que ser 90
         'II': ent == 10,                    # la parte entera es 18, no «una decena»
         'III': v10.numerator - v10.denominator == 100,   # 200 − 11 = 189
         'IV': F(frac, v10.denominator) == F(2, 11)}
falsas = {k for k, ok in afirm.items() if not ok}
ej('4.1-10', ('Ejercitario 4.1', 10),
   'Al efectuar [0,02 ÷ (−0,3)] ÷ [0,5 × (−4/5)] / 2,9999… × 0,0033 × 1/3 × (0,333… − 2)², se '
   'obtiene una fracción: I) decimal periódica, cuyo período es 9 decenas; II) decimal '
   'periódica, cuya parte entera es una decena; III) común, cuya diferencia de términos es una '
   'centena; IV) mixta, donde la parte correspondiente la fracción común es 2/11, de las '
   'afirmaciones anteriores se deducen que es o son falsas:',
   {'A': ('I, II, III', lambda v: falsas == {'I', 'II', 'III'}),
    'B': ('sólo el III', lambda v: falsas == {'III'}),
    'C': ('I y II', lambda v: falsas == {'I', 'II'}),
    'D': ('sólo el IV', lambda v: falsas == {'IV'}),
    'E': ('III y IV', lambda v: falsas == {'III', 'IV'})},
   v10, cerca(v10d, v10) and periodo(v10) == '18', 'A',
   nota='Da 200/11 = 18 2/11 = 18,1818…, con 0,0033 exacto (sin puntos suspensivos, como '
        'en el solucionario; si fuera 0,00333… daría 18 entero y no habría opción). '
        'La redacción de I y II es rara: el período es 18 y la parte entera 18 (una decena y '
        'ocho unidades). Leídas al pie de la letra, las dos son falsas.')

# ══════════════════════════════════════════════════════════════════════
#  Ejercitario 4.2
# ══════════════════════════════════════════════════════════════════════

# 4.2·1 · el agricultor: vender 3/4 deja faltando 5.760; vender 6/7 cubre la deuda.
h = lineal(lambda h: F(6, 7) * h * 1280 - (F(3, 4) * h * 1280 + 5760))
sol = bruto(lambda n: n % 7 == 0 and 6 * n * 1280 // 7 == 3 * n * 1280 // 4 + 5760, 10000)
ej('4.2-1', ('Ejercitario 4.2', 1),
   'Un agricultor tiene un pago importante que hacer y decide vender parte de su cosecha a '
   '$ 1.280 la hectárea. Vendiendo los 3/4 de la cosecha le faltarían $ 5.760 para cancelar la '
   'deuda, mientras que vendiendo los 6/7, tendría la suma suficiente para cancelar toda la '
   'deuda. La cantidad de hectáreas que tiene la cosecha es:',
   {'A': ('4.200', 4200), 'B': ('3.600', 3600), 'C': ('72', 72), 'D': ('3.000', 3000), 'E': ('42', 42)},
   h, sol == [42], 'E')

# 4.2·2 · las vacas: vende 1/3, 1/7, 1/9 y 1/12 de lo que queda; le quedan 792. ¿Cuántas vendió?
def vacas(n):
    for d in (3, 7, 9, 12):
        if n % d: return None
        n -= n // d
    return n
x = lineal(lambda x: x * F(2, 3) * F(6, 7) * F(8, 9) * F(11, 12) - 792)
vendio = x - 792
sol = bruto(lambda n: vacas(n) == 792, 20000)
ej('4.2-2', ('Ejercitario 4.2', 2),
   'Un hacendado tenía cierta cantidad de vacas. Sucesivamente fue vendiendo una fracción de lo '
   'que le quedaba, así primero vendió los 1/3, luego los 1/7, posteriormente los 1/9 y por '
   'último los 1/12, quedándole al final 792 vacas. La cantidad de vacas que vendió es:',
   {'A': ('9.072', 9072), 'B': ('909', 909), 'C': ('720', 720), 'D': ('920', 920), 'E': ('1.701', 1701)},
   vendio, sol == [1701] and 1701 - 792 == vendio, 'B',
   nota='La E (1.701) es lo que tenía: pregunta cuántas vendió.')

# 4.2·3 · el postulante: la primera mitad en 2/3 del tiempo de la segunda; 2,5 horas en total.
t2 = lineal(lambda t: F(2, 3) * t + t - F(5, 2) * 60)
sol = [m for m in range(0, 151) if 3 * m == 2 * (150 - m)]
ej('4.2-3', ('Ejercitario 4.2', 3),
   'Un postulante termina la primera mitad de su examen de admisión en 2/3 del tiempo que '
   'demoró en terminar la segunda mitad. Si el examen completo terminó en 2,5 horas, la '
   'cantidad de minutos en la que terminó la primera mitad del examen es:',
   {'A': ('1,5', F(3, 2)), 'B': ('80', 80), 'C': ('90', 90), 'D': ('150', 150), 'E': ('60', 60)},
   F(2, 3) * t2, sol == [60], 'E',
   nota='La C (90) es la segunda mitad; la A (1,5) son las horas de la segunda mitad.')

# 4.2·4 · (0,7333… + 34/45 ÷ 0,333…) × 1,8 / (1,111… ÷ 5/3 + 7/30)
v = ((gen(0, '7', '3') + F(34, 45) / gen(0, '', '3')) * F(18, 10)) / \
    (gen(1, '', '1') / F(5, 3) + F(7, 30))
vd = ((dec(0, '7', '3') + D(34) / D(45) / dec(0, '', '3')) * D('1.8')) / \
     (dec(1, '', '1') / (D(5) / D(3)) + D(7) / D(30))
ej('4.2-4', ('Ejercitario 4.2', 4),
   'Al efectuar y simplificar (0,7333… + 34/45 ÷ 0,333…) × 1,8 / (1,111… ÷ 5/3 + 7/30), se obtiene:',
   {'A': ('una fracción común.', lambda v: not entero(v)),
    'B': ('un número entero negativo.', lambda v: entero(v) and v < 0),
    'C': ('un número primo mayor que 10.', lambda v: entero(v) and v > 10 and es_primo(int(v))),
    'D': ('un número par mayor que 20 y menor que 50.', lambda v: entero(v) and v % 2 == 0 and 20 < v < 50),
    'E': ('media docena.', lambda v: v == 6)},
   v, cerca(vd, v), 'E')

# 4.2·5 · el examen: se presentan 3/4, aprueban 3/5 de ellos, se aplazan 30.
x = lineal(lambda x: F(2, 5) * F(3, 4) * x - 30)
sol = bruto(lambda n: n % 4 == 0 and (3 * n // 4) % 5 == 0 and 3 * n // 4 - 3 * (3 * n // 4) // 5 == 30, 5000)
ej('4.2-5', ('Ejercitario 4.2', 5),
   'En un examen se presentaron los 3/4 de los alumnos inscriptos y de los que asistieron '
   'aprobaron los 3/5 y se aplazaron 30, entonces la suma de las cifras del números de alumnos '
   'inscriptos es:',
   {'A': ('12', 12), 'B': ('9', 9), 'C': ('8', 8), 'D': ('3', 3), 'E': ('1', 1)},
   cifras(int(x)), sol == [100], 'E')

# 4.2·6 · a/2 irreducible; a/2 − 13/6 = −2/a. Es una cuadrática: se recorren los a.
sol = [a for a in range(-200, 201) if a != 0 and gcd(a, 2) == 1 and F(a, 2) - F(13, 6) == -F(2, a)]
# por otro camino: 3a² − 13a + 12 = 0, discriminante 25, raíces 3 y 4/3
raices = [F(13 + 5, 6), F(13 - 5, 6)]
ej('4.2-6', ('Ejercitario 4.2', 6),
   'Si a una fracción irreducible, que tiene denominador 2, se le resta 13/6, se obtiene el '
   'opuesto de la fracción inversa, entonces el numerador de la fracción es:',
   {'A': ('5', 5), 'B': ('3', 3), 'C': ('1', 1), 'D': ('7', 7), 'E': ('9', 9)},
   sol[0] if len(sol) == 1 else None,
   sol == [3] and all(3 * r * r - 13 * r + 12 == 0 for r in raices) and [r for r in raices if entero(r)] == [3], 'B',
   nota='Lleva a una cuadrática (3a² − 13a + 12 = 0): la otra raíz, 4/3, no es entera.')

# 4.2·7 · conceptual
CONCEPTUALES.append(dict(
    cod='4.2-7', fuente=('Ejercitario 4.2', 7),
    enun='Al dividir el numerador y el denominador de una fracción por el mayor común divisor de '
         'ambos la fracción que resulta es:',
    opciones=['igual a la unidad', 'una fracción igual a la primitiva', 'un quebrado impropio',
              'una fracción propia', 'una fracción mixta'], soluc='B'))

# 4.2·8 · las naranjas: 2/5, la mitad del resto, 2/3 del nuevo resto; quedan 15.
x = lineal(lambda x: x * F(3, 5) * F(1, 2) * F(1, 3) - 15)
def naranjas(n):
    for num, den in ((2, 5), (1, 2), (2, 3)):
        if n % den: return None
        n -= num * n // den
    return n
sol = bruto(lambda n: naranjas(n) == 15, 5000)
ej('4.2-8', ('Ejercitario 4.2', 8),
   'Un comerciante ha vendido, sucesivamente, los 2/5 de las naranjas que tenía, luego la mitad '
   'del resto y finalmente los 2/3 del nuevo resto; si aún le quedan 15 naranjas, entonces la '
   'cantidad de naranjas que tenía al principio es igual a:',
   {'A': ('75', 75), 'B': ('150', 150), 'C': ('300', 300), 'D': ('80', 80), 'E': ('124', 124)},
   x, sol == [150], 'B')

# 4.2·9 · la fracción de fracciones: (1 2/3 + 2/5 − 1,2555…)/(3 ÷ 1,2) sobre (2 + 0,2444… + 0,222…)/(4 − 2,333…)
arriba = (1 + F(2, 3) + F(2, 5) - gen(1, '2', '5')) / (3 / F(12, 10))
abajo = (2 + gen(0, '2', '4') + gen(0, '', '2')) / (4 - gen(2, '', '3'))
v = arriba / abajo
vd = ((1 + D(2) / D(3) + D(2) / D(5) - dec(1, '2', '5')) / (3 / D('1.2'))) / \
     ((2 + dec(0, '2', '4') + dec(0, '', '2')) / (4 - dec(2, '', '3')))
ej('4.2-9', ('Ejercitario 4.2', 9),
   'La suma de los términos de la fracción simple que se obtiene al reducir la expresión '
   '[(1 2/3 + 2/5 − 1,2555…) / (3 ÷ 1,2)] / [(2 + 0,2444… + 0,222…) / (4 − 2,333…)] es igual a:',
   {'A': ('73', 73), 'B': ('406', 406), 'C': ('333', 333), 'D': ('812', 812), 'E': ('410', 410)},
   v.numerator + v.denominator, cerca(vd, v) and v == F(73, 333), 'B',
   nota='Da 73/333: la A y la C son cada término por separado; la D, el doble de la suma.')

# 4.2·10 · los cuatro ejercicios: 1/4, 3/8, 5/16 y dos alumnos; dos ausentes.
p = lineal(lambda p: p - (F(1, 4) + F(3, 8) + F(5, 16)) * p - 2)
sol = bruto(lambda n: n % 16 == 0 and n - n // 4 - 3 * n // 8 - 5 * n // 16 == 2, 5000)
ej('4.2-10', ('Ejercitario 4.2', 10),
   'Un profesor copia en el pizarrón cuatro ejercicios. A cada alumno presente le asigna un solo '
   'ejercicio, de modo que la cuarta parte de los alumnos hace el primer ejercicio, los 3/8 el '
   'segundo, los 5/16 el tercero y dos alumnos el cuarto ejercicio. Del total de alumnos del '
   'curso dos están ausentes. La suma de los dígitos del número que indica la cantidad total de '
   'alumnos del curso es:',
   {'A': ('10', 10), 'B': ('5', 5), 'C': ('11', 11), 'D': ('6', 6), 'E': ('7', 7)},
   cifras(int(p) + 2), sol == [32], 'E',
   nota='Los presentes son 32 (cifras 5, la B); el curso entero, 34 (cifras 7).')

# ══════════════════════════════════════════════════════════════════════
#  Cuestionario de la unidad V
# ══════════════════════════════════════════════════════════════════════

# Cu·1 · [1 + (1/3 + 1/5)⁻¹] / (2 − 30/4) ÷ 23/4 = −1/11 = −0,0909…
v = (1 + 1 / (F(1, 3) + F(1, 5))) / (2 - F(30, 4)) / F(23, 4)
vd = (1 + 1 / (D(1) / D(3) + D(1) / D(5))) / (2 - D(30) / D(4)) / (D(23) / D(4))


def periodo_de(q):
    """('puro' | 'mixto' | 'exacto'): por los factores del denominador."""
    d = q.denominator
    dos_cinco = 1
    while d % 2 == 0: d //= 2; dos_cinco *= 2
    while d % 5 == 0: d //= 5; dos_cinco *= 5
    if d == 1: return 'exacto'
    return 'puro' if dos_cinco == 1 else 'mixto'


ej('Cu-1', ('Cuestionario', 1),
   'Al calcular el resultado de la expresión [1 + (1/3 + 1/5)⁻¹] / (2 − 30/4) ÷ 23/4, se obtiene:',
   {'A': ('un decimal periódico puro', lambda v: periodo_de(v) == 'puro'),
    'B': ('un decimal periódico mixto', lambda v: periodo_de(v) == 'mixto'),
    'C': ('una fracción decimal', lambda v: periodo_de(v) == 'exacto' and not entero(v)),
    'D': ('un número entero', lambda v: entero(v)),
    'E': ('un número irracional', lambda v: False)},
   v, cerca(vd, v) and v == F(-1, 11) and str(vd)[:12] == '-0.090909090', 'A',
   nota='Da −1/11 = −0,0909…: puro. El solucionario escribe 0,0909… sin el signo, pero la letra es la misma.')

# Cu·2 · A = (0,2525… + 0,0909… + 2 14/33) ÷ 137/9 / (0,4444… + 5/9 + 1/11); P = 6A = 1.
A2 = ((gen(0, '', '25') + gen(0, '', '09') + 2 + F(14, 33)) / F(137, 9)) / \
     (gen(0, '', '4') + F(5, 9) + F(1, 11))
A2d = ((dec(0, '', '25') + dec(0, '', '09') + 2 + D(14) / D(33)) / (D(137) / D(9))) / \
      (dec(0, '', '4') + D(5) / D(9) + D(1) / D(11))
P = 6 * A2
af2 = {'I': entero(P) and es_primo(int(P)),
       'II': all(n % P == 0 for n in range(1, 500)) if entero(P) and P > 0 else False,
       'III': 0 < P < 1 and not entero(P),
       'IV': entero(P) and P > 0 and sum(1 for k in range(1, int(P) + 1) if P % k == 0) == 1}
nf = sum(1 for ok in af2.values() if not ok)
ej('Cu-2', ('Cuestionario', 2),
   'Si A = (0,252525… + 0,090909… + 2 14/33) ÷ 137/9 / (0,4444… + 5/9 + 1/11), y P representa el '
   'producto de 6 por A, entonces P es: I) Un número primo. II) Un número que es divisor de todos '
   'los números. III) Una fracción propia. IV) Un número que, posee un solo divisor. De las '
   'afirmaciones anteriores, la cantidad de opciones falsas son:',
   {'A': ('una', lambda v: nf == 1), 'B': ('dos', lambda v: nf == 2), 'C': ('tres', lambda v: nf == 3),
    'D': ('todos', lambda v: nf == 4), 'E': ('ninguna', lambda v: nf == 0)},
   P, cerca(A2d, A2) and A2 == F(1, 6), 'B')

# Cu·3 · 0,999… / √(0,09 × 0,81) + 1,5 − √25 / (0,25)⁻¹ = 427/108.
v = gen(0, '', '9') / raiz_exacta(F(9, 100) * F(81, 100)) + F(3, 2) - raiz_exacta(F(25)) / (1 / F(1, 4))
vd = dec(0, '', '9') / (D('0.09') * D('0.81')).sqrt() + D('1.5') - D(25).sqrt() / (1 / D('0.25'))
ej('Cu-3', ('Cuestionario', 3),
   'La diferencia entre el numerador y el denominador de la fracción generatriz de '
   '0,999… / √(0,09 × 0,81) + 1,5 − √25 / (0,25)⁻¹ es igual a',
   {'A': ('125', 125), 'B': ('319', 319), 'C': ('225', 225), 'D': ('298', 298), 'E': ('425', 425)},
   v.numerator - v.denominator, cerca(vd, v) and v == F(427, 108), 'B',
   nota='Hay que saber que 0,999… = 1.')

# Cu·4 · las vacas de los cuatro hijos: 1/2, 1/4, 1/5 y las 7 últimas.
x = lineal(lambda x: x - (F(1, 2) + F(1, 4) + F(1, 5)) * x - 7)
sol = bruto(lambda n: n % 20 == 0 and n - n // 2 - n // 4 - n // 5 == 7, 5000)
ej('Cu-4', ('Cuestionario', 4),
   'Un padre decide repartir todas las vacas de su estancia entre sus cuatro hijos. El primero '
   'recibió la mitad, el segundo la cuarta parte, el tercero la quinta parte y el último las siete '
   'últimas vacas. La cantidad de vacas que había en la estancia es:',
   {'A': ('100', 100), 'B': ('70', 70), 'C': ('140', 140), 'D': ('150', 150), 'E': ('160', 160)},
   x, sol == [140], 'C')

# Cu·5 · pagar 7/9 de la deuda: me faltan 16.000; pagar 2/5: me sobran 18.000.
deuda = lineal(lambda d: (F(7, 9) * d - 16000) - (F(2, 5) * d + 18000))
sol = bruto(lambda n: n % 45 == 0 and 7 * n // 9 - 16000 == 2 * n // 5 + 18000, 400000, 45)
ej('Cu-5', ('Cuestionario', 5),
   'Si quiero pagar los 7/9 de una deuda, me faltan 16.000 guaraníes de mi dinero; pero si pago '
   'sólo los 2/5, me sobran 18.000 guaraníes de mi dinero. Mi deuda es en guaraníes:',
   {'A': ('72.000', 72000), 'B': ('30.000', 30000), 'C': ('90.000', 90000), 'D': ('75.000', 75000), 'E': ('35.000', 35000)},
   deuda, sol == [90000], 'C')

# Cu·6 · el libro: 80; 4/7 de lo que falta; 6/11 de lo que queda; 3/5 del resto; 24.
def libro(n):
    n -= 80
    for num, den in ((4, 7), (6, 11), (3, 5)):
        if n % den or n < 0: return None
        n -= num * n // den
    return n
x = lineal(lambda x: (x - 80) * F(3, 7) * F(5, 11) * F(2, 5) - 24)
sol = bruto(lambda n: libro(n) == 24, 5000)
ej('Cu-6', ('Cuestionario', 6),
   'Un estudiante hizo todos los ejercicios de su libro en cinco días. El primer día hizo 80 '
   'ejercicios; el segundo día los 4/7 de lo que faltaba; el tercer día los 6/11 de lo que quedaba '
   'por hacer; el cuarto día los 3/5 del resto; y el último día 24 ejercicios, entonces la suma de '
   'las cifras del número de ejercicios que tenía el libro es:',
   {'A': ('13', 13), 'B': ('17', 17), 'C': ('10', 10), 'D': ('12', 12), 'E': ('19', 19)},
   cifras(int(x)), sol == [388], 'E')

# Cu·7 · A = (0,231231… ÷ 77/111 − 1/2 × 0,5)⁻¹ = 12; B = [(1,6363… − 2/11) ÷ 23,2727… / (√(1/4) × ⁵√(1/32) × 4)]⁻¹ = 16.
A7 = 1 / (gen(0, '', '231') / F(77, 111) - F(1, 2) * F(1, 2))
B7 = 1 / (((gen(1, '', '63') - F(2, 11)) / gen(23, '', '27')) /
          (raiz_exacta(F(1, 4)) * raiz5_exacta(F(1, 32)) * 4))
A7d = 1 / (dec(0, '', '231') / (D(77) / D(111)) - D('0.25'))
B7d = 1 / (((dec(1, '', '63') - D(2) / D(11)) / dec(23, '', '27')) / (D('0.5') * D('0.5') * 4))
mcd = gcd(int(A7), int(B7)); mcm = int(A7) * int(B7) // mcd
ej('Cu-7', ('Cuestionario', 7),
   'A = (0,231231… ÷ 77/111 − 1/2 × 0,5)⁻¹ y B = [(1,6363… − 2/11) ÷ (23,2727…) / (√(1/4) × ⁵√(1/32) × 4)]⁻¹ '
   'la diferencia entre el MCM y el MCD de A y B es:',
   {'A': ('2', 2), 'B': ('4', 4), 'C': ('61', 61), 'D': ('18', 18), 'E': ('44', 44)},
   mcm - mcd, cerca(A7d, A7) and cerca(B7d, B7) and (A7, B7) == (12, 16)
   and [k for k in range(1, 200) if k % 12 == 0 and k % 16 == 0][0] == 48, 'E',
   nota='A = 12, B = 16: MCM 48, MCD 4. El original escribe «1.6363…» con punto: va con coma. '
        'El cuestionario no trae marcada la respuesta de este tema.')

# Cu·8 · la conferencia: 158 alumnos, 57 de Álgebra; 3/14 de las mujeres y 3/5 de los varones.
m = lineal(lambda m: F(3, 14) * m + F(3, 5) * (158 - m) - 57)
sol = [k for k in range(0, 159) if k % 14 == 0 and (158 - k) % 5 == 0 and 3 * k // 14 + 3 * (158 - k) // 5 == 57]
ej('Cu-8', ('Cuestionario', 8),
   'Se realizó una conferencia a la cual asistieron 158 alumnos de los cuales 57 cursan Álgebra. '
   'Si se sabe que de las mujeres que asistieron, 3/14 cursan álgebra y de los varones los 3/5, '
   'entonces la suma de las cifras del número de mujeres que asistieron a la conferencia es:',
   {'A': ('9', 9), 'B': ('11', 11), 'C': ('10', 10), 'D': ('17', 17), 'E': ('3', 3)},
   cifras(int(m)), sol == [98], 'D',
   nota='Las mujeres son 98 y los varones 60. Dos repartos que dan dos ecuaciones.')

# Cu·9 · los votos: A 2/5, B 1/4, el resto 14.000. Las opciones nombran 40.000 con palabras.
x = lineal(lambda x: x - (F(2, 5) + F(1, 4)) * x - 14000)
sol = bruto(lambda n: n % 20 == 0 and n - 2 * n // 5 - n // 4 == 14000, 400000, 20)
ej('Cu-9', ('Cuestionario', 9),
   'En una ciudad, el candidato A obtuvo los votos de 2/5 del electorado y el candidato B consiguió '
   'los votos de 1/4 del electorado. Se sabe que el resto del electorado (votos blancos, votos '
   'nulos) corresponde a 14.000 personas. La cantidad de electores de esa ciudad es:',
   {'A': ('cuarenta milésimas.', F(40, 1000)),
    'B': ('cuatro decenas de milésima.', 4 * 10 * F(1, 1000)),
    'C': ('2 decenas de 2 millar.', 2 * 10 * 2 * 1000),
    'D': ('Es un número que representa, una unidad seguida de 5 ceros.', 100000),
    'E': ('Es un número, cuya cifra que representa al sexto orden es 6.', lambda v: len(str(int(v))) >= 6 and str(int(v))[-6] == '6')},
   x, sol == [40000], 'C',
   nota='La A y la B valen lo mismo (0,04): dos distractores iguales. Da 40.000. La C dice «2 decenas de 2 millar»: 20 veces 2.000. La redacción es rara '
        '(se esperaría «2 decenas de 2 millares», o «4 decenas de millar»), pero es la única que da 40.000.')

# Cu·10 · los huevos: 2/5, 1/3 del resto, la mitad; +34 es 1/3 más que lo de la mañana.
x = lineal(lambda x: x * F(3, 5) * F(2, 3) * F(1, 2) + 34 - F(4, 3) * x)
def huevos(n):
    if n % 5: return None
    r = n - 2 * n // 5
    if r % 3: return None
    r -= r // 3
    if r % 2: return None
    return r // 2 + 34
sol = bruto(lambda n: n % 3 == 0 and huevos(n) == 4 * n // 3, 5000)
ej('Cu-10', ('Cuestionario', 10),
   'Una vendedora de huevos en el transcurso de la mañana vende 2/5 de su canasto, luego vende 1/3 '
   'del resto y por último la mitad de lo que le quedaba. Al inicio de la tarde agrega a lo que le '
   'había sobrado 34 huevos, siendo la cantidad de huevos disponible para la venta a la tarde 1/3 '
   'más de lo que tenía para la venta a la mañana. La suma de los dígitos de la cantidad de huevos '
   'que tenía al inicio de la mañana es:',
   {'A': ('2', 2), 'B': ('3', 3), 'C': ('4', 4), 'D': ('5', 5), 'E': ('12', 12)},
   cifras(int(x)), sol == [30], 'B',
   nota='Tenía 30; a la tarde, 6 + 34 = 40, que es 30 más su tercio.')

# las letras que el Cuestionario trae resaltadas en amarillo (el Cu·7 no trae ninguna)
RESALTADAS = {'Cu-1': 'A', 'Cu-2': 'B', 'Cu-3': 'B', 'Cu-4': 'C', 'Cu-5': 'C',
              'Cu-6': 'E', 'Cu-8': 'D', 'Cu-9': 'C', 'Cu-10': 'B'}


# ══════════════════════════════════════════════════════════════════════
#  Las categorías (fase 2, con los nombres de Juan) y la dificultad (fase 3)
#  La categoría es la idea que resuelve el ejercicio, no el tema del enunciado.
#  A: base, una idea · B: tipo examen · C: desafío (junta ideas o tiene trampa)
# ══════════════════════════════════════════════════════════════════════
CATEGORIAS = [
    ('generatriz', 'Generatriz dentro de una expresión',
     'Cada periódico pasa a su generatriz antes de operar; después es una cuenta con fracciones.',
     [('4.2-4', 'A'), ('4.1-9', 'B'), ('4.2-9', 'B'), ('Cu-3', 'C'), ('Cu-7', 'C')]),
    ('leer', 'Distintas formas de leer una fracción',
     'Se simplifica y se lee: por el denominador, si es exacta, periódica pura o mixta; '
     'y sus partes, la entera, el período, la fracción de la mixta.',
     [('Cu-1', 'A'), ('Cu-2', 'B'), ('4.1-10', 'C')]),
    ('total', 'Fracciones del total',
     'Si todas las partes son del mismo total, se suman: lo que falta para 1 es el dato.',
     [('Cu-4', 'A'), ('Cu-9', 'B'), ('4.2-10', 'B'), ('4.1-6', 'C')]),
    ('queda', 'De lo que queda: 1 − fracción',
     'Si sacan una fracción de lo que queda, queda 1 − fracción: en cada paso se multiplica por eso.',
     [('4.2-8', 'A'), ('4.2-5', 'B'), ('4.2-2', 'B'), ('Cu-6', 'B'), ('Cu-10', 'C'), ('4.1-1', 'C')]),
    ('resuelto', 'Imaginar el problema resuelto',
     'Se parte del final y se deshace cada paso con la operación inversa, del último al primero.',
     [('4.1-7', 'A'), ('4.1-8', 'B')]),
    ('variable', 'Plantear en función a una variable',
     'Una parte es x; la otra es el total menos x, o una fracción de x; el total da la ecuación.',
     [('4.1-5', 'A'), ('4.1-3', 'A'), ('4.2-3', 'B'), ('4.1-2', 'C')]),
    ('sistema', 'Sistema de ecuaciones',
     'Dos incógnitas y dos datos: se iguala o se reemplaza para quedarse con una.',
     [('Cu-5', 'B'), ('4.2-1', 'B'), ('Cu-8', 'C')]),
    ('castellano', 'Castellano en Matemática',
     'Se traduce cada frase por separado («el doble de la mitad de sus 3/8», «el opuesto de la inversa») y recién después se resuelve.',
     [('4.1-4', 'B'), ('4.2-6', 'C')]),
]


# ══════════════════════════════════════════════════════════════════════
#  Las pistas (fase 3): tres por ejercicio, para las Notas de su tema.
#  1, la idea o la fórmula; 2, cómo plantearlo; 3, el paso donde se traban.
#  Después, la letra y la resolución corta. La letra se compara con la calculada.
# ══════════════════════════════════════════════════════════════════════
PISTAS = {
    # 1 · Generatriz dentro de una expresión
    '4.2-4': ('Primero las generatrices: 0,7333… = 11/15, 0,333… = 1/3, 1,111… = 10/9; y 1,8 = 9/5.',
              'Arriba, (11/15 + 34/45 ÷ 1/3) · 9/5; abajo, 10/9 ÷ 5/3 + 7/30. Cada piso por separado.',
              'La división va antes que la suma: 34/45 ÷ 1/3 = 34/15, y recién después se suma 11/15.',
              'E', 'Arriba, 3 · 9/5 = 27/5; abajo, 2/3 + 7/30 = 9/10; 27/5 ÷ 9/10 = 6, media docena.'),
    '4.1-9': ('0,0333… es periódico mixto: 1/30. Y 0,777… = 7/9; 8 1/9 = 73/9.',
              'Arriba, 3[(1/30 + 7/9) ÷ 73/9]; abajo, 2[(5/4 − 9/8) · 4/5]. Cada corchete por separado.',
              'A da 3/2, pero pregunta el exceso de A sobre 1/2: A − 1/2.',
              'B', '1/30 + 7/9 = 73/90, entre 73/9 da 1/10, por 3 da 3/10; abajo, 2 · 1/8 · 4/5 = 1/5. '
                   'A = 3/2 y 3/2 − 1/2 = 1, un entero positivo.'),
    '4.2-9': ('Las generatrices: 1,2555… = 113/90, 0,2444… = 11/45, 0,222… = 2/9, 2,333… = 7/3; 1,2 = 6/5.',
              'Es una fracción de fracciones: se resuelve la de arriba, después la de abajo, y se dividen.',
              'En 1,2555… el 2 no se repite: es mixto, (125 − 12)/90.',
              'B', 'Arriba, 73/90 ÷ 5/2 = 73/225; abajo, 37/15 ÷ 5/3 = 37/25; 73/225 ÷ 37/25 = 73/333, '
                   'y 73 + 333 = 406.'),
    'Cu-3': ('0,999… = 1, y √(0,09 · 0,81) = 0,3 · 0,9 = 0,27.',
             '1 ÷ 0,27 = 100/27; (0,25)⁻¹ = 4, así que √25 ÷ 4 = 5/4.',
             '0,999… no es «casi 1»: es 1. Su generatriz es 9/9.',
             'B', '100/27 + 3/2 − 5/4 = 100/27 + 1/4 = 427/108, y 427 − 108 = 319.'),
    'Cu-7': ('Las generatrices: 0,231231… = 77/333, 1,6363… = 18/11 y 23,2727… = 256/11.',
             'A = (77/333 ÷ 77/111 − 1/4)⁻¹. En B, √(1/4) = 1/2 y la raíz quinta de 1/32 es 1/2.',
             'El exponente −1 pide la inversa al final: A = 12 y B = 16. Recién ahí, el MCM y el MCD.',
             'E', 'A = (1/3 − 1/4)⁻¹ = 12; B: 16/11 ÷ 256/11 = 1/16, entre 1 da 1/16, y su inversa es 16. '
                  'MCM 48 y MCD 4: 48 − 4 = 44.'),
    # 2 · Distintas formas de leer una fracción
    'Cu-1': ('Se calcula, se simplifica y se mira el denominador.',
             '(1/3 + 1/5)⁻¹ = 15/8: arriba queda 23/8 y abajo 2 − 15/2 = −11/2.',
             'Denominador 11, sin 2 ni 5: periódico puro. El signo no cambia el tipo.',
             'A', '23/8 ÷ (−11/2) = −23/44; entre 23/4 da −1/11 = −0,0909…, periódico puro.'),
    'Cu-2': ('Las generatrices: 0,2525… = 25/99, 0,0909… = 1/11, 0,444… = 4/9.',
             'Arriba, (25/99 + 1/11 + 80/33) ÷ 137/9 = 2/11; abajo, 4/9 + 5/9 + 1/11 = 12/11. A = 1/6.',
             'P = 6 · 1/6 = 1, y lo que traba son las propiedades del 1: no es primo, tiene un solo '
             'divisor y divide a todos los números.',
             'B', 'P = 1: I falsa, II verdadera, III falsa, IV verdadera. Son dos las falsas.'),
    '4.1-10': ('2,999… = 3 y 0,333… = 1/3; el 0,0033 va como está, sin período.',
               'Arriba, (−1/15) ÷ (−2/5) = 1/6; abajo, 3 · 0,0033 · 1/3 · 25/9 = 11/1200.',
               '200/11 se lee de varias formas: 18 2/11 (mixta), 18,1818… (período 18, parte entera 18), '
               'y sus términos difieren en 189.',
               'A', '1/6 ÷ 11/1200 = 200/11. I, II y III son falsas; IV es verdadera.'),
    # 3 · Fracciones del total
    'Cu-4': ('Las tres fracciones son del mismo total: se suman.',
             '1/2 + 1/4 + 1/5 = 19/20: las 7 vacas son el 1/20 que falta.',
             'Si 1/20 del total son 7, el total es 20 veces 7.',
             'C', '7 · 20 = 140.'),
    'Cu-9': ('2/5 + 1/4 = 13/20 votó por un candidato.',
             'Lo que falta, 7/20, son las 14.000 personas.',
             'La respuesta, 40.000, está escrita con palabras: hay que leer cada opción como un número.',
             'C', '14.000 : 7 · 20 = 40.000, que es 2 decenas de 2 millar: 20 · 2.000.'),
    '4.2-10': ('Las fracciones son de los presentes: 1/4 + 3/8 + 5/16 = 15/16.',
               'El 1/16 que falta son los dos alumnos del cuarto ejercicio.',
               'Los 32 son los presentes: el curso tiene además los dos ausentes.',
               'E', 'Presentes, 32; el curso, 34; 3 + 4 = 7. La B (5) son las cifras de 32.'),
    '4.1-6': ('Hay que escribir cada gasto como fracción del total x.',
              'Día 1, x/5; día 2, 1/8 de 4x/5 = x/10; día 3, 5/3 de x/5 = x/3; día 4, 2 · x/10 = x/5.',
              '«Del resto» y «del primer día» no son del total: primero se pasan a fracciones de x, después se suman.',
              'E', '1/5 + 1/10 + 1/3 + 1/5 = 5/6; queda x/6 = 15.000, así que x = 90.000.'),
    # 4 · De lo que queda: 1 − fracción
    '4.2-8': ('«De lo que queda»: en cada paso queda 1 − la fracción de lo que había.',
              'Queda x · 3/5 · 1/2 · 1/3, y eso son 15 naranjas.',
              'Vender los 2/3 del nuevo resto deja 1/3, no 2/3: lo que queda es 1 − 2/3.',
              'B', 'x · 3/5 · 1/2 · 1/3 = x/10 = 15, así que x = 150.'),
    '4.2-5': ('Es una fracción de una fracción: los que asistieron son 3/4 de los inscriptos, y se trabaja sobre ellos.',
              'Si aprobaron 3/5 de los presentes, se aplazaron 2/5 de los presentes: 2/5 · 3/4 · x = 30.',
              'Los 30 son los aplazados, no los aprobados: la fracción es 2/5. Y pide la suma de las cifras.',
              'E', '3/10 · x = 30, así que x = 100, y 1 + 0 + 0 = 1.'),
    '4.2-2': ('Cada venta es de lo que le quedaba: lo que queda se multiplica por 1 − la fracción cada vez.',
              'x · 2/3 · 6/7 · 8/9 · 11/12 = 792.',
              'Conviene simplificar antes de multiplicar: el producto es 88/189. Y pide las vendidas, no las que tenía.',
              'B', 'x = 1.701, y vendió 1.701 − 792 = 909. La E (1.701) es la trampa.'),
    'Cu-6': ('Después del primer día falta x − 80, y desde ahí todo es «de lo que queda».',
             '(x − 80) · 3/7 · 5/11 · 2/5 = 24.',
             'El 80 se resta antes de multiplicar por las fracciones, no al final.',
             'E', '6/77 · (x − 80) = 24, así que x − 80 = 308 y x = 388; 3 + 8 + 8 = 19.'),
    'Cu-10': ('La mañana es «de lo que queda»: queda x · 3/5 · 2/3 · 1/2.',
              'Lo que sobra más 34 es «1/3 más» que lo de la mañana: x/5 + 34 = x + x/3.',
              '«1/3 más que x» son 4/3 de x, no 1/3 de x.',
              'B', '34 = 4/3 x − 1/5 x = 17/15 x, así que x = 30, y 3 + 0 = 3.'),
    '4.1-1': ('Después de vender los 3/5 le quedan 2/5 de x, y el pedido es 7/8 de eso.',
              'Los útiles son 2/5 x − 240 y cubren 4/5 del pedido: 2/5 x − 240 = 4/5 · 7/8 · 2/5 x.',
              'x = 2.000 son los libros que tenía, pero pregunta los que vende: 3/5 de x más los útiles que envía.',
              'C', '3/25 x = 240, así que x = 2.000, y vende 1.200 + 560 = 1.760. La B (2.000) es la trampa.'),
    # 5 · Imaginar el problema resuelto
    '4.1-7': ('Se empieza por el final: ahora tengo 232.000.',
              'Antes de prestar tenía 232.000 + 20.000 = 252.000, y eso es el doble de lo que me quedaba.',
              '«Recibí una cantidad igual a la que me quedaba» duplica: para volver, se divide por 2.',
              'C', '252.000 : 2 = 126.000, y antes de la deuda, 126.000 + 86.000 = 212.000.'),
    '4.1-8': ('Del final hacia atrás: el jueves perdí la mitad y me quedan 465.',
              'Antes de perder la mitad tenía 930.',
              '«Gané el doble de lo que tenía» es terminar con el triple: 930 : 3, no 930 : 2.',
              'C', '930 : 3 = 310 al terminar el martes; antes de ganar 125, 185; antes de perder 40, 225.'),
    # 6 · Plantear en función a una variable
    '4.1-5': ('La deuda es 2/5 de 55.000 = 22.000.',
              'El mayor pagó x y el menor 2/9 x: x + 2/9 x = 22.000.',
              '18.000 es lo del mayor: pregunta lo del menor.',
              'C', '11/9 x = 22.000, así que x = 18.000, y el menor pagó 2/9 · 18.000 = 4.000.'),
    '4.1-3': ('Lo recorrido son x horas; lo que falta, 12 − x.',
              '1/5 x = 3/5 (12 − x).',
              'Multiplicando los dos miembros por 5 se van los denominadores: x = 3(12 − x).',
              'C', 'x = 36 − 3x, 4x = 36, x = 9.'),
    '4.2-3': ('La segunda mitad dura t; la primera, 2/3 de t.',
              '2/3 t + t = 150 minutos, porque 2,5 horas son 150 minutos.',
              'Pide los minutos de la primera mitad: 2/3 de t, no t.',
              'E', '5/3 t = 150, así que t = 90, y 2/3 · 90 = 60.'),
    '4.1-2': ('Toda la gaseosa es 1: tomé t y quedó 1 − t.',
              '(1 − t)/2 = t/3.',
              'Al final hay un paso «de lo que queda»: vuelve a tomar 1/4 de lo que quedaba, y se suma a lo que ya tomó.',
              'A', '3 − 3t = 2t, t = 3/5; quedan 2/5 y toma 1/4 de eso, 1/10; 3/5 + 1/10 = 7/10.'),
    # 7 · Sistema de ecuaciones
    'Cu-5': ('Dos incógnitas: la deuda D y mi dinero m.',
             '7/9 D = m + 16.000 y 2/5 D = m − 18.000.',
             'Restando las dos se va m: 7/9 D − 2/5 D = 34.000.',
             'C', '17/45 D = 34.000, así que D = 90.000.'),
    '4.2-1': ('La deuda D y las hectáreas h; cada hectárea vale 1.280.',
              '3/4 h · 1.280 + 5.760 = D y 6/7 h · 1.280 = D.',
              'Igualando: (6/7 − 3/4) h · 1.280 = 5.760, y 6/7 − 3/4 = 3/28.',
              'E', '3/28 · h · 1.280 = 5.760, así que h = 42.'),
    'Cu-8': ('Mujeres m y varones v: m + v = 158.',
             '3/14 m + 3/5 v = 57.',
             'Se reemplaza v = 158 − m y se multiplica todo por 70 para sacar los denominadores.',
             'D', '15m + 42(158 − m) = 3.990, 27m = 2.646, m = 98; 9 + 8 = 17.'),
    # 8 · Castellano en Matemática
    '4.1-4': ('Se traduce por partes: «pierdo 2/7» es x − 2/7 x; «recupero 370», + 370.',
              '«Queda aumentado en el doble de la mitad de sus 3/8» es x + 2 · 1/2 · 3/8 x.',
              'El doble de la mitad es el mismo número: el aumento es 3/8 x.',
              'B', '5/7 x + 370 = 11/8 x, 37/56 x = 370, x = 560.'),
    '4.2-6': ('La fracción es a/2; su inversa, 2/a; el opuesto de la inversa, −2/a.',
              'a/2 − 13/6 = −2/a.',
              'Queda una cuadrática, 3a² − 13a + 12 = 0. Como la fracción es irreducible con denominador 2, '
              'a es impar: probar 1, 3, 5… también sirve.',
              'B', 'a = 3; la otra raíz, 4/3, no es entera.'),
}


# ══════════════════════════════════════════════════════════════════════
#  Los diagnósticos (fase 4)
#  Ítems propios y cortos, uno por idea. Cada opción incorrecta sale de un
#  error, y se calcula con su función: el error anotado es el que la produce.
#  El final repite los errores de su par del inicial, con otros números.
# ══════════════════════════════════════════════════════════════════════
def gs(q):
    """Un número como se escribe en la opción: entero con punto de miles, o fracción."""
    if q.denominator == 1:
        return f'{int(q):,}'.replace(',', '.')
    return f'{q.numerator}/{q.denominator}'


def plata(q):
    return '₲ ' + gs(q)


def periodico(q, digitos=12):
    """La expansión de q, con el período escrito una vez y «…»: 7/12 → 0,58333…"""
    ent, r = divmod(q.numerator, q.denominator)
    cif, vistos = '', {}
    while r and r not in vistos:
        vistos[r] = len(cif); r *= 10; cif += str(r // q.denominator); r %= q.denominator
    if not r:
        return f'{ent},{cif}' if cif else str(ent)
    i = vistos[r]; per = cif[i:]
    return f'{ent},{cif[:i]}{per * (3 if len(per) == 1 else 2 if len(per) < 4 else 1)}…'


DIAG = []


def item(cod, cat, letra, enun, correcta, errores, fmt=gs, otra=True, par=None):
    """errores: [(clave del error, cómo se dice, valor)]. letra: dónde va la correcta."""
    DIAG.append(dict(cod=cod, cat=cat, letra=letra, enun=enun, correcta=correcta,
                     errores=errores, fmt=fmt, otra=otra, par=par))


# ── las funciones de error, compartidas por cada par ──
def gen_mixto(ent, antes, per):
    todo = int(antes + per)
    return [('puro', 'la tomó como periódico pura: todo el número sobre 99', F(todo, 99)),
            ('no-resta', 'no restó la parte no periódica', F(todo, 90)),
            ('99', 'restó la parte no periódica pero dividió por 99', F(todo - int(antes), 99)),
            ('corta', 'cortó el decimal: lo tomó exacto con cuatro cifras', F(int(antes + per * 3), 10 ** (len(antes) + 3)))]


def err_total(a, b, R):
    t = R / (1 - a - b)
    return [('suma', 'respondió la parte que suman las dos fracciones', t * (a + b)),
            ('olvida-b', f'se olvidó de los {b}', R / (1 - a)),
            ('numden', 'sumó numeradores con numeradores y denominadores con denominadores',
             R / (1 - F(a.numerator + b.numerator, a.denominator + b.denominator))),
            ('olvida-a', f'se olvidó de los {a}', R / (1 - b))]


def err_queda(a, b, R):
    return [('del-total', 'tomó las dos fracciones del total, no de lo que queda', R / (1 - a - b)),
            ('sin-complemento', 'multiplicó por las fracciones gastadas, no por lo que queda', R / (a * b)),
            ('un-complemento', 'usó lo que queda en el primer paso, pero la fracción gastada en el segundo', R / ((1 - a) * b)),
            ('olvida-2', 'se olvidó del segundo gasto', R / (1 - a))]


def err_resuelto(P1, P2, Fn):
    return [('doble', '«el doble de lo que me quedaba» lo tomó como que se duplica, no que se triplica', F(Fn + P2, 2) + P1),
            ('sin-P2', f'no deshizo el gasto de {gs(F(P2))}', F(Fn, 3) + P1),
            ('resta-P1', f'al final restó el pago de {gs(F(P1))} en vez de sumarlo', F(Fn + P2, 3) - P1),
            ('resta-P2', f'restó el gasto de {gs(F(P2))} en vez de sumarlo', F(Fn - P2, 3) + P1)]


def err_variable(r, T):
    M = T / (1 + r)
    return [('mayor', 'respondió la parte más grande', M),
            ('del-total', f'calculó los {r} del total', r * T),
            ('mitad', f'repartió por la mitad y tomó los {r} de una mitad', r * T / 2),
            ('resta', 'restó las dos partes en vez de sumarlas', r * T / (1 - r))]


def err_sistema(a, b, L, S):
    D_ = (L + S) / (a - b)
    return [('resta-montos', 'restó lo que falta y lo que sobra, en vez de sumarlos', abs(S - L) / (a - b)),
            ('dinero', 'respondió el dinero que tengo, no la deuda', a * D_ - L),
            ('multiplica', 'multiplicó por la diferencia de fracciones en vez de dividir', (L + S) * (a - b)),
            ('resta-frac', 'restó numeradores y denominadores por separado',
             (L + S) / F(a.numerator - b.numerator, a.denominator - b.denominator))]


# ── el inicial: diez ítems ──
item('I1', 'generatriz', 'C', 'La fracción generatriz de 0,4777… es:',
     F(43, 90), gen_mixto(0, '4', '7'), otra=gen(0, '4', '7') == F(43, 90) and cerca(dec(0, '4', '7'), F(43, 90)), par='F1')
item('I2', 'generatriz', 'A', 'El resultado de 0,333… · 0,6 + 1,8 es:',
     gen(0, '', '3') * F(6, 10) + F(18, 10),
     [('suma-antes', 'sumó antes de multiplicar', gen(0, '', '3') * (F(6, 10) + F(18, 10))),
      ('corta', 'tomó 0,333… como 3/10', F(3, 10) * F(6, 10) + F(18, 10)),
      ('cien', 'tomó 1,8 como 18/100', gen(0, '', '3') * F(6, 10) + F(18, 100)),
      ('periodico', 'tomó 1,8 como si fuera 1,888…', gen(0, '', '3') * F(6, 10) + gen(1, '', '8'))],
     otra=cerca(dec(0, '', '3') * D('0.6') + D('1.8'), F(2)))
item('I3', 'leer', 'B', 'Al simplificar 14/24 y escribirlo como número decimal se obtiene:',
     F(14, 24),
     [('corta', 'cortó la división en dos cifras', F(58, 100)),
      ('periodo-2', 'tomó 58 como período', F(58, 99)),
      ('periodo-3', 'creyó que es periódico puro y tomó 583 como período', F(583, 999)),
      ('al-reves', 'dividió 24 entre 14', F(24, 14))],
     fmt=periodico, otra=periodico(F(7, 12)) == '0,58333…' and 12 % 2 == 0 and 12 % 3 == 0)
item('I4', 'total', 'D', 'De los alumnos de un grupo, 1/2 viene en colectivo, 1/3 caminando y los 6 restantes '
     'en moto. ¿Cuántos alumnos tiene el grupo?',
     6 / (1 - F(1, 2) - F(1, 3)), err_total(F(1, 2), F(1, 3), F(6)),
     otra=bruto(lambda n: n % 6 == 0 and n - n // 2 - n // 3 == 6, 500) == [36], par='F2')
item('I5', 'queda', 'E', 'Gasté 1/3 de mi dinero y después 1/4 de lo que me quedaba. Si me quedan ₲ 30.000, '
     '¿cuánto tenía?',
     F(30000) / (F(2, 3) * F(3, 4)), err_queda(F(1, 3), F(1, 4), F(30000)), fmt=plata,
     otra=bruto(lambda n: n % 12 == 0 and (n - n // 3) - (n - n // 3) // 4 == 30000, 400000, 12) == [60000], par='F3')
item('I6', 'queda', 'B', 'De los inscriptos a un examen se presentaron los 3/4, y de los presentes aprobaron '
     'los 3/5. Si aprobaron 18, ¿cuántos inscriptos había?',
     F(18) / (F(3, 4) * F(3, 5)),
     [('presentes', 'respondió los presentes', F(18) / F(3, 5)),
      ('desaprobados', 'tomó los 2/5 que no aprobaron', F(18) / (F(3, 4) * F(2, 5))),
      ('ausentes', 'tomó el 1/4 que no se presentó', F(18) / (F(1, 4) * F(3, 5))),
      ('complementos', 'tomó las dos partes de afuera: 1/4 y 2/5', F(18) / (F(1, 4) * F(2, 5)))],
     otra=bruto(lambda n: n % 4 == 0 and (3 * n // 4) % 5 == 0 and 3 * (3 * n // 4) // 5 == 18, 1000) == [40])
item('I7', 'resuelto', 'A', 'Tenía cierta cantidad de dinero. Pagué ₲ 7.000 de una deuda; después mi papá me dio '
     'el doble de lo que me quedaba, y gasté ₲ 6.000 en la cantina. Si me quedan ₲ 36.000, ¿cuánto tenía al principio?',
     F(36000 + 6000, 3) + 7000, err_resuelto(7000, 6000, 36000), fmt=plata,
     otra=bruto(lambda n: 3 * (n - 7000) - 6000 == 36000, 100000, 1000) == [21000], par='F4')
item('I8', 'variable', 'C', 'Dos hermanos se reparten ₲ 40.000 de modo que lo del menor es los 3/5 de lo del '
     'mayor. ¿Cuánto recibe el menor?',
     F(3, 5) * (F(40000) / (1 + F(3, 5))), err_variable(F(3, 5), F(40000)), fmt=plata,
     otra=[m for m in range(0, 40001, 500) if 5 * m == 3 * (40000 - m)] == [15000], par='F5')
item('I9', 'sistema', 'E', 'Si pago los 3/4 de una deuda me faltan ₲ 10.000; si pago la mitad, me sobran '
     '₲ 15.000. ¿Cuál es la deuda?',
     F(25000) / (F(3, 4) - F(1, 2)), err_sistema(F(3, 4), F(1, 2), F(10000), F(15000)), fmt=plata,
     otra=[d for d in range(4, 400001, 4) if 3 * d // 4 - 10000 == d // 2 + 15000] == [100000], par='F6')
item('I10', 'castellano', 'D', 'Si a un número le sumo los 2/3 de su mitad, obtengo 140. ¿Cuál es el número?',
     lineal(lambda x: x + F(2, 3) * (x / 2) - 140),
     [('sin-mitad', 'no tomó «de su mitad»: le sumó los 2/3 del número', lineal(lambda x: x + F(2, 3) * x - 140)),
      ('divide', 'tomó «los 2/3 de su mitad» como 2/3 dividido 1/2', lineal(lambda x: x + F(2, 3) / F(1, 2) * x - 140)),
      ('sin-numero', 'se olvidó del número: igualó a 140 solo los 2/3 de su mitad', lineal(lambda x: F(2, 3) * (x / 2) - 140)),
      ('parte', 'respondió los 2/3 de la mitad, no el número', F(2, 3) * F(105, 2))],
     otra=[x for x in range(1, 500) if 3 * x + x == 420] == [105])

# ── el final: seis ítems, uno por cada categoría que más pesa, con los errores de su par ──
item('F1', 'generatriz', 'B', 'La fracción generatriz de 0,5222… es:',
     F(47, 90), gen_mixto(0, '5', '2'), otra=gen(0, '5', '2') == F(47, 90) and cerca(dec(0, '5', '2'), F(47, 90)), par='I1')
item('F2', 'total', 'E', 'En una escuela, 1/5 de los alumnos llega caminando, 3/5 en colectivo y los 12 restantes '
     'en auto. ¿Cuántos alumnos tiene la escuela?',
     12 / (1 - F(1, 5) - F(3, 5)), err_total(F(1, 5), F(3, 5), F(12)),
     otra=bruto(lambda n: n % 5 == 0 and n - n // 5 - 3 * n // 5 == 12, 500) == [60], par='I4')
item('F3', 'queda', 'A', 'Gasté 2/5 de mi sueldo y después 1/3 de lo que me quedaba. Si me quedan ₲ 12.000, '
     '¿cuánto era el sueldo?',
     F(12000) / (F(3, 5) * F(2, 3)), err_queda(F(2, 5), F(1, 3), F(12000)), fmt=plata,
     otra=bruto(lambda n: n % 15 == 0 and (n - 2 * n // 5) - (n - 2 * n // 5) // 3 == 12000, 400000, 15) == [30000], par='I5')
item('F4', 'resuelto', 'D', 'Tenía cierta cantidad de dinero. Pagué ₲ 20.000 de una deuda; después mi abuela me dio '
     'el doble de lo que me quedaba, y gasté ₲ 30.000 en útiles. Si me quedan ₲ 210.000, ¿cuánto tenía al principio?',
     F(210000 + 30000, 3) + 20000, err_resuelto(20000, 30000, 210000), fmt=plata,
     otra=bruto(lambda n: 3 * (n - 20000) - 30000 == 210000, 400000, 1000) == [100000], par='I7')
item('F5', 'variable', 'B', 'Dos socias se reparten ₲ 35.000 de modo que lo de una es los 3/7 de lo de la otra. '
     '¿Cuánto recibe la que cobra menos?',
     F(3, 7) * (F(35000) / (1 + F(3, 7))), err_variable(F(3, 7), F(35000)), fmt=plata,
     otra=[m for m in range(0, 35001, 500) if 7 * m == 3 * (35000 - m)] == [10500], par='I8')
item('F6', 'sistema', 'A', 'Si pago los 2/3 de una deuda me faltan ₲ 5.000; si pago la mitad, me sobran '
     '₲ 10.000. ¿Cuál es la deuda?',
     F(15000) / (F(2, 3) - F(1, 2)), err_sistema(F(2, 3), F(1, 2), F(5000), F(10000)), fmt=plata,
     otra=[d for d in range(6, 400001, 6) if 2 * d // 3 - 5000 == d // 2 + 10000] == [90000], par='I9')


# ══════════════════════════════════════════════════════════════════════
#  Las comprobaciones
# ══════════════════════════════════════════════════════════════════════
todos = [c for *_, ejs in CATEGORIAS for c, _ in ejs]
for c in sorted(set(todos)):
    if todos.count(c) > 1:
        error(f'{c}: está en {todos.count(c)} categorías')
for e in EJ:
    if e['cod'] not in todos:
        error(f'{e["cod"]}: no está en ninguna categoría')
for c in todos:
    if c not in {e['cod'] for e in EJ}:
        error(f'{c}: está en una categoría y no es un ejercicio resuelto')
for cid, nombre, idea, ejs in CATEGORIAS:
    difs = [d for _, d in ejs]
    if difs != sorted(difs) or not set(difs) <= set('ABC'):
        error(f'categoría {cid}: los ejercicios no van de A a C ({" ".join(difs)})')
    if '—' in nombre + idea:
        error(f'categoría {cid}: tiene una raya')
def correctas(e):
    out = []
    for letra, (txt, comp) in e['opciones'].items():
        ok = comp(e['valor']) if callable(comp) else (e['valor'] is not None and F(comp) == F(e['valor']))
        if ok:
            out.append(letra)
    return out


filas = []
for e in EJ:
    if sorted(e['opciones']) != list('ABCDE'):
        error(f'{e["cod"]}: no tiene las cinco opciones A a E')
    ok = correctas(e)
    valores = [F(c) for l, (_, c) in e['opciones'].items() if not callable(c)]
    if len(set(valores)) != len(valores) and any(F(e['opciones'][l][1]) == v for l in ok
                                                for v in valores if not callable(e['opciones'][l][1])
                                                if valores.count(v) > 1):
        error(f'{e["cod"]}: la correcta comparte su valor con otra opción')
    if not e['otra']:
        error(f'{e["cod"]}: el segundo camino no confirma el resultado ({e["valor"]})')
    if len(ok) != 1:
        error(f'{e["cod"]}: {len(ok)} opciones correctas ({", ".join(ok) or "ninguna"})')
    letra = ok[0] if len(ok) == 1 else '?'
    if letra != e['soluc']:
        error(f'{e["cod"]}: da {letra} y el solucionario dice {e["soluc"]}')
    if e['cod'] in RESALTADAS and RESALTADAS[e['cod']] != letra:
        error(f'{e["cod"]}: da {letra} y el Cuestionario resalta {RESALTADAS[e["cod"]]}')
    filas.append((e['cod'], letra, e['opciones'][letra][0] if letra != '?' else '?',
                  'sí' if e['otra'] and len(ok) == 1 else 'NO', e['soluc'],
                  'sí' if letra == e['soluc'] else 'NO', e['nota']))

for c in CONCEPTUALES:
    if len(c['opciones']) != 5:
        error(f'{c["cod"]}: no tiene las cinco opciones')

# ── las pistas ──
letra_de = {f[0]: f[1] for f in filas}
for cod in letra_de:
    if cod not in PISTAS:
        error(f'{cod}: no tiene sus pistas')
for cod, (p1, p2, p3, letra, res) in PISTAS.items():
    if cod not in letra_de:
        error(f'pistas de {cod}: no es un ejercicio resuelto')
    elif letra != letra_de[cod]:
        error(f'pistas de {cod}: dicen {letra} y la respuesta es {letra_de[cod]}')
    if '—' in p1 + p2 + p3 + res:
        error(f'pistas de {cod}: tienen una raya')

# ── los diagnósticos ──
cat_ids = [c[0] for c in CATEGORIAS]
por_cod = {i['cod']: i for i in DIAG}
for i in DIAG:
    vals = [i['correcta']] + [v for *_, v in i['errores']]
    if len(i['errores']) != 4:
        error(f'{i["cod"]}: tiene {len(i["errores"])} errores, no 4')
    if len(set(vals)) != len(vals):
        error(f'{i["cod"]}: dos opciones iguales ({", ".join(i["fmt"](v) for v in vals)})')
    if len({i['fmt'](v) for v in vals}) != len(vals):
        error(f'{i["cod"]}: dos opciones se escriben igual')
    if any(v <= 0 for v in vals):
        error(f'{i["cod"]}: una opción no es positiva')
    if not i['otra']:
        error(f'{i["cod"]}: el segundo camino no confirma {i["fmt"](i["correcta"])}')
    if i['cat'] not in cat_ids:
        error(f'{i["cod"]}: la categoría {i["cat"]} no existe')
    if '—' in i['enun'] + ''.join(t for _, t, _ in i['errores']):
        error(f'{i["cod"]}: tiene una raya')
    if i['par']:
        p = por_cod.get(i['par'])
        if not p:
            error(f'{i["cod"]}: su par {i["par"]} no existe')
        else:
            if p['par'] != i['cod'] or p['cat'] != i['cat']:
                error(f'{i["cod"]} y {i["par"]}: el par no es mutuo o no miden la misma categoría')
            if [k for k, *_ in p['errores']] != [k for k, *_ in i['errores']]:
                error(f'{i["cod"]} y {i["par"]}: no tienen los mismos errores')
            if p['letra'] == i['letra']:
                error(f'{i["cod"]} y {i["par"]}: la correcta está en la misma letra')
            if p['correcta'] == i['correcta']:
                error(f'{i["cod"]} y {i["par"]}: tienen la misma respuesta')
ini = [i for i in DIAG if i['cod'].startswith('I')]
fin = [i for i in DIAG if i['cod'].startswith('F')]
if not 8 <= len(ini) <= 10:
    error(f'el diagnóstico inicial tiene {len(ini)} ítems, no de 8 a 10')
if not 5 <= len(fin) <= 6:
    error(f'el diagnóstico final tiene {len(fin)} ítems, no 5 o 6')
if any(not f['par'] for f in fin):
    error('hay un ítem final sin su par del inicial')
faltan = set(cat_ids) - {i['cat'] for i in ini}
if faltan:
    error(f'el inicial no mide: {", ".join(sorted(faltan))}')
for diag in (ini, fin):
    letras = [i['letra'] for i in diag]
    if max(letras.count(l) for l in 'ABCDE') > 3:
        error('la letra correcta se repite demasiado en un diagnóstico: ' + ' '.join(letras))


def opciones(i):
    """Las cinco opciones, con la correcta en su letra y los errores en orden en las demás."""
    out, errs = {}, list(i['errores'])
    for l in 'ABCDE':
        if l == i['letra']:
            out[l] = (i['fmt'](i['correcta']), None)
        else:
            k, t, v = errs.pop(0)
            out[l] = (i['fmt'](v), t)
    return out


if '--diag' in sys.argv:
    for i in DIAG:
        print(f'\n{i["cod"]} · {i["cat"]}{"  (par " + i["par"] + ")" if i["par"] else ""}\n  {i["enun"]}')
        for l, (t, e) in opciones(i).items():
            print(f'  {l}) {t}' + ('  ✓' if e is None else f'   [{e}]'))

# ══════════════════════════════════════════════════════════════════════
#  La página (fase 5): la clase, su archivo de datos y la lámina
#  El archivo de datos (cursillo/clases/fracciones-ejercicios.js) lo leen la
#  clase y la lámina; acá se lee como texto y se compara con lo de arriba.
# ══════════════════════════════════════════════════════════════════════
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / 'cursillo' / 'clases' / 'fracciones-ejercicios.js'
CLASE = RAIZ / 'cursillo' / 'clases' / 'fracciones-ejercicios.html'
LAMINA = RAIZ / 'cursillo' / 'clases' / 'fracciones-lamina.html'
FTE = {'Ejercitario 4.1': 'E41', 'Ejercitario 4.2': 'E42', 'Cuestionario': 'CU'}
# los de expresión: el enunciado se compara por sus números, no letra por letra
EXPRESION = {'4.1-9', '4.1-10', '4.2-4', '4.2-9', 'Cu-1', 'Cu-2', 'Cu-3', 'Cu-7'}
# las opciones del material que llevan su error: el valor que da cada error
COD = lambda ref: ref if ref.startswith('Cu') else 'E' + ref.replace('.', '').replace('-', '-')


def norm(t, sep=''):
    """El texto como se lee: ${Q(3, 5)} es 3/5; sin la fuente; los espacios, uno.
    Con sep=' ', la fracción queda aparte: en 1 2/3, el 1 no se pega al 2."""
    t = re.sub(r'\$\{Q\((\d+), (\d+)\)\}', sep + r'\1/\2' + sep, t)
    t = re.sub(r'\$\{(?:E41|E42|CU)\(\d+\)\}', '', t)
    return re.sub(r'\s+', ' ', t).strip()


def opciones_de(bloque):
    out = []
    for m in re.finditer(r"\{ t:(['`])(.*?)\1(, ok:true)?(?:, error:'([^']*)')? \}", bloque):
        out.append((norm(m[2]), bool(m[3]), m[4]))
    return out


ERR_MAT = {   # cod: {letra: (el valor que da ese error, el número que dice la opción)}
    '4.1-1': {'B': (lineal(lambda x: (x - F(3, 5) * x - 240) - F(4, 5) * F(7, 8) * (x - F(3, 5) * x)), 2000)},
    '4.1-2': {'B': (F(1, 4) * F(2, 5), F(1, 10)), 'C': (F(3, 5), F(3, 5)), 'E': (1 - F(3, 5), F(2, 5))},
    '4.1-5': {'A': (F(2, 5) * 55000 / (1 + F(2, 9)), 18000)},
    '4.1-8': {'A': (F(465 * 2, 3), 310)},
    '4.2-2': {'E': (F(792) / (F(2, 3) * F(6, 7) * F(8, 9) * F(11, 12)), 1701)},
    '4.2-3': {'A': (F(90, 60), F(3, 2)), 'C': (F(150) / (1 + F(2, 3)), 90), 'D': (F(150), 150)},
    '4.2-8': {'A': (F(15) / (F(3, 5) * F(1, 2) * F(2, 3)), 75)},
    '4.2-9': {'A': (F(F(73, 333).numerator), 73), 'C': (F(F(73, 333).denominator), 333)},
    '4.2-10': {'B': (F(cifras(32)), 5)},
    'Cu-7': {'B': (F(gcd(12, 16)), 4)},
}
# las que son afirmaciones: el error anotado tiene que hacerla cierta
_A9 = (3 * ((gen(0, '0', '3') + gen(0, '', '7')) / (8 + F(1, 9)))) / (2 * ((F(5, 4) - F(9, 8)) * F(4, 5)))
ERR_PRED = {
    '4.1-9': {'D': _A9 == F(3, 2) and abs(_A9.numerator - _A9.denominator) == 1},  # miró A y no el exceso
    'Cu-2': {'C': sum(1 for k, ok in af2.items() if not ok or k == 'IV') == 3},     # tomó por falsa la IV
}

if DATOS.is_file() and CLASE.is_file():
    js = DATOS.read_text(encoding='utf-8')
    html_ = CLASE.read_text(encoding='utf-8')
    lam = LAMINA.read_text(encoding='utf-8') if LAMINA.is_file() else ''

    # ── las categorías, en el orden y con lo de la fase 2 ──
    cats_js = re.findall(r"id:'(\w+)', n:(\d+), corto:'[^']*', nombre:'([^']*)',\n  idea:'([^']*)',\n  mide:\[([^\]]*)\]", js)
    esperado = [(cid, nombre, idea) for cid, nombre, idea, _ in CATEGORIAS] + [('conceptuales',)]
    if [c[0] for c in cats_js] != [e[0] for e in esperado]:
        error(f'datos: las categorías no son las de la fase 2: {[c[0] for c in cats_js]}')
    mide_cat = {i['cat']: [] for i in DIAG}
    for i in DIAG:
        if i['cod'].startswith('I'):
            mide_cat[i['cat']].append(i['cod'])
    for cid, n, nombre, idea, mide in cats_js:
        fila = next((c for c in CATEGORIAS if c[0] == cid), None)
        if fila and (fila[1], fila[2]) != (nombre, idea):
            error(f'datos: la categoría {cid} no tiene el nombre o la idea del verificador')
        if fila and re.findall(r"'(I\d+)'", mide) != mide_cat.get(cid, []):
            error(f'datos: la categoría {cid} dice que la mide {mide} y son {mide_cat.get(cid)}')

    # ── cada ejercicio ──
    bloques = re.split(r"\n    \{ cod:'", js)[1:]
    vistos = []
    por_ref = {e['cod']: e for e in EJ}
    for b in bloques:
        cod = b[:b.index("'")]
        ref = re.search(r"ref:'([^']*)'", b)[1]
        dif = re.search(r"dif:'([^']*)'", b)[1]
        vistos.append((ref, dif))
        ops = opciones_de(b[b.index('opciones:['):])
        enun = b[b.index('enun:`') + 6:]
        enun = enun[:re.search(r'`,\n      (?:largo|opciones)', enun).start()]
        fuente = re.search(r'\$\{(E41|E42|CU)\((\d+)\)\}', enun)
        if ref == '4.2-7':
            c = CONCEPTUALES[0]
            if [o[0] for o in ops] != c['opciones'] or any(o[1] for o in ops) or 'sinClave:true' not in b:
                error('4.2-7: el conceptual no tiene sus opciones tal cual, o tiene clave')
            continue
        e = por_ref.get(ref)
        if not e:
            error(f'datos: {ref} no es un ejercicio resuelto')
            continue
        if cod != COD(ref):
            error(f'{ref}: el código de la página es {cod}, no {COD(ref)}')
        if not fuente or (FTE[e['fuente'][0]], int(fuente[2])) != (fuente[1], e['fuente'][1]):
            error(f'{ref}: la fuente no es {e["fuente"]}')
        textos = [norm(e['opciones'][l][0]) for l in 'ABCDE']
        if [o[0] for o in ops] != textos:
            error(f'{ref}: las opciones no son las del material: {[o[0] for o in ops]}')
        oks = [l for l, o in zip('ABCDE', ops) if o[1]]
        if oks != [letra_de[ref]]:
            error(f'{ref}: la página marca {oks} y la correcta es {letra_de[ref]}')
        if ref in EXPRESION:
            nums = set(re.findall(r'\d+(?:,\d+)?', e['enun']))
            falta = nums - set(re.findall(r'\d+(?:,\d+)?', re.sub(r'<[^>]+>', ' ', norm(enun, ' '))))
            if falta:
                error(f'{ref}: al enunciado le faltan {sorted(falta)}')
        elif norm(enun) != e['enun']:
            error(f'{ref}: el enunciado no está tal cual:\n      página:     {norm(enun)}\n      verificado: {e["enun"]}')
        # las opciones que dicen de qué error salen
        for l, (t, ok, err) in zip('ABCDE', ops):
            if err and not (l in ERR_MAT.get(ref, {}) or ERR_PRED.get(ref, {}).get(l)):
                error(f'{ref}: la {l} anota un error que el verificador no recalcula')
        for l, (val, num) in ERR_MAT.get(ref, {}).items():
            k = 'ABCDE'.index(l)
            if not ops[k][2]:
                error(f'{ref}: a la {l} le falta su error')
            if F(val) != F(num) or F(e['opciones'][l][1]) != F(num):
                error(f'{ref}: la {l} no sale del error anotado ({val} ≠ {num})')
        # las pistas, la letra y la resolución
        pis = re.search(r"pistas:\[(.*?)\],\n      letra:'(\w)', res:'([^']*)'", b, re.S)
        if not pis:
            error(f'{ref}: no tiene sus pistas')
        else:
            tres = re.findall(r"'([^']*)'", pis[1])
            p1, p2, p3, letra, res = PISTAS[ref]
            if tres != [p1, p2, p3] or pis[2] != letra or pis[3] != res:
                error(f'{ref}: las pistas de la página no son las verificadas')
    if [r for r, _ in vistos[:-1]] != [c for *_, ejs in CATEGORIAS for c, _ in ejs] or \
       [d for _, d in vistos[:-1]] != [d for *_, ejs in CATEGORIAS for _, d in ejs]:
        error('datos: los ejercicios no van en el orden de las categorías, de A a C')

    # ── los diagnósticos de la página ──
    for i in DIAG:
        m = re.search(r"\{ cod:'" + i['cod'] + r"', tema:'(\w+)'(?:, par:'(\w+)')?, enun:`([^`]*)`, opciones:\[(.*?)\] \}", html_, re.S)
        if not m:
            error(f'{i["cod"]}: no está en la página')
            continue
        if m[1] != i['cat']:
            error(f'{i["cod"]}: en la página es de {m[1]}, no de {i["cat"]}')
        if i['cod'].startswith('F') and m[2] != i['par']:
            error(f'{i["cod"]}: en la página su par es {m[2]}, no {i["par"]}')
        if norm(m[3]) != i['enun']:
            error(f'{i["cod"]}: el enunciado no es el verificado: {norm(m[3])}')
        ops = opciones_de(m[4])
        for l, (t, ok, err) in zip('ABCDE', ops):
            tv, ev = opciones(i)[l]
            if t != tv or ok != (ev is None) or (err or None) != ev:
                error(f'{i["cod"]}: la {l} de la página ({t}, {err}) no es la verificada ({tv}, {ev})')
    if html_.count("porHoja:3") != 1 or 'clave:true, porHoja:5' not in html_:
        error('el inicial va de a 5 por diapositiva y el final de a 3')

    # ── las ideas de cada categoría: las cuentas de sus respuestas ──
    ideas = {
        'generatriz': (gen(0, '2', '3') == F(21, 90) == F(7, 30) and F(233, 1000) != F(7, 30),
                       'vale (23 − 2)/90 = 21/90 = 7/30'),
        'leer': (F(7, 40) == F('0.175') and 40 == 2 * 2 * 2 * 5, '7/40 = 0,175'),
        'total': (1 - F(1, 2) - F(1, 3) == F(1, 6) and 5 / F(1, 6) == 30, 'el grupo tiene 30'),
        'queda': (F(3, 4) * F(2, 3) == F(1, 2) and F(1, 4) + F(1, 3) == F(7, 12) and 1 - F(7, 12) == F(5, 12),
                  'quedarían 5/12'),
        'resuelto': ((31 - 5) // 2 == 13 and 13 * 2 + 5 == 31, '26 : 2 = 13'),
        'variable': (lineal(lambda x: 4 * x - 48) == 12 and 3 * 12 == 36, 'Bea tiene 12 y Ana 36'),
        'sistema': ((lambda D_, m_: m_ - D_ / 2 == 10 and D_ - m_ == 20)(F(60), F(40)), 'la deuda es 60. Tengo 40'),
        'castellano': (2 * (F(7) / 2) == 7, 'el doble y la mitad se cancelan'),
    }
    for cid, (ok, frase) in ideas.items():
        if not ok:
            error(f'la idea de {cid}: la cuenta de su respuesta no da')
        if frase not in html_:
            error(f'la idea de {cid}: la página no dice «{frase}»')
    if any(f"{c[0]}:{{ pregunta:" not in html_ for c in CATEGORIAS):
        error('a una categoría le falta su diapositiva de la idea')

    # ── el reparto de las cuatro horas ──
    reparto = re.search(r'Diagnóstico inicial, (\d+) minutos\. Corrección, (\d+)\.\s+Trabajo libre, (\d+)\. '
                        r'<b>Pausa</b>, (\d+)\. Trabajo libre, (\d+)\. Diagnóstico final, (\d+)\.', html_)
    if not reparto or [int(x) for x in reparto.groups()] != [30, 40, 60, 15, 70, 25]:
        error('las Notas de la unidad no traen el reparto 30, 40, 60, 15, 70 y 25')
    elif sum(int(x) for x in reparto.groups()) != 240:
        error('el reparto no suma cuatro horas')

    # ── lo de la página y la lámina ──
    for nombre, txt in (('la clase', html_), ('los datos', js), ('la lámina', lam)):
        if '—' in txt:
            error(f'{nombre}: tiene una raya (—)')
    for nombre, txt in (('la clase', html_), ('la lámina', lam)):
        if 'connect-src \'none\'' not in txt or 'assets/acceso.js' not in txt:
            error(f'{nombre}: falta la CSP o la pantalla de acceso')
        if txt.index('<script src="../../assets/pizarra.js">') > txt.index('<script src="fracciones-ejercicios.js">'):
            error(f'{nombre}: carga los datos antes que el motor')
    if not lam:
        error('falta la lámina, cursillo/clases/fracciones-lamina.html')
    elif re.search(r'\.ok\b|\.letra\b|\.pistas\b|\.res\b', lam.split('<script>')[-1]):
        error('la lámina muestra algo de la clave: es para los alumnos')
    if 'INICIO' not in html_ or "cinta:'<b>Corrección</b>" not in html_:
        error('faltan las diapositivas de la corrección')
    if not all(s in html_ for s in ('.intro', '.diagnostico-diapo', '.teoria-diapo', '.problema-diapo')):
        error('data-diapos no trae todas las diapositivas')
else:
    error('falta la página o su archivo de datos')

if '--tabla' in sys.argv:
    for f in filas:
        print(' | '.join(map(str, f[:6])) + (f'   ({f[6]})' if f[6] else ''))
    print('Conceptuales:', ', '.join(c['cod'] for c in CONCEPTUALES))

print(f'Fracciones (ejercicios): {len(EJ)} resueltos, {len(CONCEPTUALES)} conceptual(es), '
      f'{len(PISTAS)} con pistas; diagnóstico {len(ini)} + {len(fin)} ítems.')
if errores:
    print('\n'.join('  ✗ ' + m for m in errores))
    sys.exit(1)
print('Todo en orden.')
