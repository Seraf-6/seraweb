"""SeraWeb · Cursillo · Fracciones y decimales por niveles.

El nivel 1: los 40 ejercicios propuestos de fracciones de Matemáticas esenciales
(Cursillo Principia, págs. 80 a 88) y un autodiagnóstico de 14 ítems, uno por
idea. El nivel 2: los 5 del material del Poli que no están en el nivel 1, en 3
categorías con su color, y un autodiagnóstico de 3 ítems al empezar y 3 al terminar.

Cada ejercicio se resuelve por dos caminos: con fracciones exactas (las
generatrices sacadas con la regla) y por otro lado (decimales de 80 cifras
escritos como en el enunciado, o fuerza bruta: se recorre la historia del
problema con cada valor posible). Las afirmaciones se prueban sobre muchas
fracciones. De ahí sale la letra correcta, que tiene que ser la del archivo de
datos; cada opción incorrecta que dice de qué error sale se rehace desde ese error.
Los ítems de los autodiagnósticos, lo mismo: la correcta por dos caminos y cada
opción desde su error, y la página tiene que traer exactamente esas opciones.
"""
import re
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

getcontext().prec = 90
RAIZ = Path(__file__).resolve().parent.parent
CLASES = RAIZ / 'cursillo' / 'clases'
DATOS = CLASES / 'fracciones-niveles.js'
PAGINA = CLASES / 'fracciones-niveles.html'
LAMINA = CLASES / 'fracciones-niveles-lamina.html'
POLI = CLASES / 'fracciones-ejercicios.js'
LETRAS = 'ABCDE'
fallos = []


def mal(m):
    fallos.append(m)
    print('   FALLA:', m)


# ══════════════ las herramientas, por dos caminos ══════════════
def gen(entero, nop, per):
    """la generatriz por la regla: todo menos lo que no se repite, sobre nueves y ceros"""
    return F(int(entero + nop + per) - int(entero + nop), int('9' * len(per) + '0' * len(nop)))


def dec(entero, nop, per, cifras=80):
    """el mismo número escrito con muchas cifras, como en el enunciado"""
    return Decimal(entero + '.' + nop + per * (cifras // len(per) + 1))


def raiz(f):
    a, b = f.numerator, f.denominator
    ra, rb = isqrt(a), isqrt(b)
    assert ra * ra == a and rb * rb == b, f
    return F(ra, rb)


def cubica(f):
    s, f = (-1 if f < 0 else 1), abs(f)
    a, b = f.numerator, f.denominator
    ra, rb = round(a ** (1 / 3)), round(b ** (1 / 3))
    assert ra ** 3 == a and rb ** 3 == b, f
    return s * F(ra, rb)


def dcub(x):
    return -((-x) ** (Decimal(1) / 3)) if x < 0 else x ** (Decimal(1) / 3)


def cerca(fr, d):
    return abs(Decimal(fr.numerator) / Decimal(fr.denominator) - d) < Decimal('1e-30')


def tipo(fr):
    """qué decimal da, por el denominador irreducible"""
    q = fr.denominator
    e2 = e5 = 0
    while q % 2 == 0:
        q //= 2
        e2 += 1
    while q % 5 == 0:
        q //= 5
        e5 += 1
    if fr.denominator == 1:
        return 'entero'
    if q == 1:
        return 'exacta'
    k = max(e2, e5)
    return 'periódica pura' if k == 0 else f'mixta, con {k} cifra{"s" if k > 1 else ""} no periódica{"s" if k > 1 else ""}'


def tipo_division(fr):
    """lo mismo, dividiendo: cuántas cifras pasan antes de que un resto se repita"""
    a, b = abs(fr.numerator) % fr.denominator, fr.denominator
    if b == 1:
        return 'entero'
    vistos, i = {}, 0
    while a and a not in vistos:
        vistos[a] = i
        a = a * 10 % b
        i += 1
    if not a:
        return 'exacta'
    k = vistos[a]
    return 'periódica pura' if k == 0 else f'mixta, con {k} cifra{"s" if k > 1 else ""} no periódica{"s" if k > 1 else ""}'


def propias(hasta=30):
    return [F(a, b) for b in range(2, hasta) for a in range(1, b) if gcd(a, b) == 1]


def impropias(hasta=30):
    return [F(a, b) for b in range(1, hasta) for a in range(b + 1, 2 * hasta) if gcd(a, b) == 1]


def miles(n):
    return f'{n:,}'.replace(',', '.')


def cifras(n):
    return sum(map(int, str(n)))


# ══════════════ el nivel 1: los 40 ══════════════
# Cada uno: resuelve() → (letras verdaderas, detalle). Las letras salen de comparar
# las cinco opciones con la respuesta, calculada por los dos caminos.
EJ = {}


def ej(n, opciones):
    def deco(fn):
        EJ[n] = dict(opciones=opciones, resuelve=fn)
        return fn
    return deco


def por_valor(opciones, v):
    return {LETRAS[k] for k, t in enumerate(opciones) if t == v}


@ej(1, ['1', '0', '2', '1/2', '−1'])
def _():
    # A = √√((1 − 65/81)⁻¹) − √2/5 · (0,0355…)^(−1/2); el segundo término, al cuadrado: 2/25 · (0,0355…)⁻¹
    x = gen('0', '03', '5')
    t2 = F(2, 25) / x
    A = raiz(raiz(1 / (1 - F(65, 81)))) - raiz(t2)
    d = (1 / (1 - Decimal(65) / 81)).sqrt().sqrt() - Decimal(2).sqrt() / 5 / dec('0', '03', '5').sqrt()
    assert cerca(A, d)
    return {'A'} if 1 - A == 1 else set(), f'A = {A}, 1 − A = {1 - A}'


@ej(2, ['12', '69', '16', '9', '11'])
def _():
    v = raiz(gen('0', '24', '9')) / gen('0', '', '3') * (gen('0', '2', '5') / gen('0', '3', '6')) / gen('0', '', '24')
    d = dec('0', '24', '9').sqrt() / dec('0', '', '3') * (dec('0', '2', '5') / dec('0', '3', '6')) / dec('0', '', '24')
    assert cerca(v, d)
    return por_valor(EJ[2]['opciones'], str(v.numerator)), f'{v}'


@ej(4, ['125', '319', '225', '298', '425'])
def _():
    v = gen('0', '', '9') / raiz(F(9, 100) * F(81, 100)) + F(3, 2) - 5 / (1 / F(1, 4))
    d = dec('0', '', '9') / (Decimal('0.09') * Decimal('0.81')).sqrt() + Decimal('1.5') - 5 / (1 / Decimal('0.25'))
    assert cerca(v, d)
    return por_valor(EJ[4]['opciones'], str(v.numerator - v.denominator)), f'{v}'


@ej(5, ['11; 17 y 46', '25; 15 y 31', '1; 13 y 45', '49; 11 y 17', '5; 11 y 23'])
def _():
    v = 1 / ((F(3, 4) / 2 * gen('0', '7', '6')) / (cubica(F(27, 64)) * gen('7', '', '6')))
    d = 1 / ((Decimal(3) / 4 / 2 * dec('0', '7', '6')) / (dcub(Decimal(27) / 64) * dec('7', '', '6')))
    assert cerca(v, d) and v.denominator == 1
    n = v.numerator
    ok = set()
    for k, t in enumerate(EJ[5]['opciones']):
        xs = [n] + [int(x) for x in re.findall(r'\d+', t)]
        if all(gcd(a, b) == 1 for i, a in enumerate(xs) for b in xs[i + 1:]):
            ok.add(LETRAS[k])
    return ok, f'{n}'


@ej(7, ['0', '-1', '2/3', '-1,66…', '-2'])
def _():
    p = (F(2, 3) + F(3, 2) ** -2) * cubica(F(-1) + F(7, 8)) / (F(1, 10) ** -1 * (F(3, 5) ** -1 + (-1 + F(5, 6))))
    q = (F(1, 5) / F(-1, 100)) / (1 / (-(F(-1, 2) ** 2) - 1))
    v = cubica(p) * raiz(q)
    d = dcub((Decimal(2) / 3 + Decimal(4) / 9) * dcub(Decimal(-1) / 8) / (10 * (Decimal(5) / 3 - Decimal(1) / 6))) \
        * ((Decimal(1) / 5 / (Decimal(-1) / 100)) / (1 / (-Decimal(1) / 4 - 1))).sqrt()
    assert cerca(v, d)
    trunca = -((-v.numerator) // v.denominator)     # la parte entera del mixto, −1 2/3
    return por_valor(EJ[7]['opciones'], str(trunca).replace('-', '-')), f'{v}: mixto {trunca}; el piso, {v.numerator // v.denominator}'


@ej(8, ['una fracción común.', 'un número entero negativo.', 'un número primo mayor que 10.',
        'un número par mayor que 20 y menor que 50.', 'media docena.'])
def _():
    v = (gen('0', '7', '3') + F(34, 45) + gen('0', '', '3')) * F(9, 5) / (gen('1', '', '1') / F(5, 3) + F(7, 30))
    d = (dec('0', '7', '3') + Decimal(34) / 45 + dec('0', '', '3')) * Decimal('1.8') / (dec('1', '', '1') / (Decimal(5) / 3) + Decimal(7) / 30)
    assert cerca(v, d)
    entero = v.denominator == 1
    vale = [not entero, entero and v < 0, entero and v > 10 and all(v.numerator % k for k in range(2, v.numerator)),
            entero and v.numerator % 2 == 0 and 20 < v < 50, v == 6]
    return {LETRAS[k] for k, b in enumerate(vale) if b}, f'{v}'


@ej(10, ['7 hs', '8 hs', '9 hs', '10 hs', '11 hs'])
def _():
    x = [F(k, 4) for k in range(0, 49) if F(k, 4) / 5 == F(3, 5) * (12 - F(k, 4))]
    assert x == [9]
    return por_valor(EJ[10]['opciones'], f'{x[0]} hs'), '9 horas'


@ej(11, ['500 $', '560 $', '600 $', '650 $', '700 $'])
def _():
    x = [k for k in range(1, 3000) if k - F(2, 7) * k + 370 == k + 2 * F(1, 2) * F(3, 8) * k]
    return por_valor(EJ[11]['opciones'], f'{x[0]} $') if len(x) == 1 else set(), f'{x}'


@ej(12, ['18000', '6000', '4000', '10000', 'N. d. a.'])
def _():
    deuda = F(2, 5) * 55000
    x = [m for m in range(0, int(deuda) + 1) if m == F(2, 9) * (deuda - m)]
    return por_valor(EJ[12]['opciones'], str(x[0])), f'el menor {x}'


@ej(13, ['7/10', '1/10', '3/5', '3/20', '2/5'])
def _():
    t = [F(k, 1000) for k in range(1001) if (1 - F(k, 1000)) / 2 == F(k, 1000) / 3]
    total = t[0] + (1 - t[0]) / 4
    return por_valor(EJ[13]['opciones'], f'{total.numerator}/{total.denominator}'), f'{total}'


@ej(14, ['I, II, III', 'sólo el III', 'I y II', 'sólo el IV', 'III y IV'])
def _():
    v = (F(2, 100) / F(-3, 10)) / (F(1, 2) * F(-4, 5)) / (gen('2', '', '9') * F(33, 10000) * F(1, 3) * (gen('0', '', '3') - 2) ** 2)
    d = (Decimal('0.02') / Decimal('-0.3')) / (Decimal('0.5') * Decimal('-0.8')) / (dec('2', '', '9') * Decimal('0.0033') / 3 * (dec('0', '', '3') - 2) ** 2)
    assert cerca(v, d)
    # 200/11 = 18,1818…: período 18, parte entera 18, términos 200 y 11, mixto 18 2/11
    ent, resto = divmod(v.numerator, v.denominator)
    periodo = int(str(Decimal(resto) / Decimal(v.denominator))[2:4])
    falsas = set()
    if periodo != 90:
        falsas.add('I')
    if ent != 10:
        falsas.add('II')
    if v.numerator - v.denominator != 100:
        falsas.add('III')
    if F(resto, v.denominator) != F(2, 11):
        falsas.add('IV')
    textos = {'I, II, III': {'I', 'II', 'III'}, 'sólo el III': {'III'}, 'I y II': {'I', 'II'}, 'sólo el IV': {'IV'}, 'III y IV': {'III', 'IV'}}
    return {LETRAS[k] for k, t in enumerate(EJ[14]['opciones']) if textos[t] == falsas}, f'{v}, falsas {sorted(falsas)}'


@ej(16, ['un decimal periódico puro', 'un decimal periódico mixto', 'una fracción decimal', 'un número entero', 'un número irracional'])
def _():
    v = (1 + 1 / (F(1, 3) + F(1, 5))) / (2 - F(30, 4)) / F(23, 4)
    assert tipo(v) == tipo_division(v) == 'periódica pura'
    return {'A'}, f'{v}, {tipo(v)}'


@ej(17, ['disminuye 7/120', 'aumenta 7/120', 'disminuye 17/24', 'aumenta 17/24', 'no se modifica'])
def _():
    dif = F(13 + 4, 20 + 4) - F(13, 20)
    d = Decimal(17) / 24 - Decimal(13) / 20
    assert cerca(dif, d)
    t = f'{"aumenta" if dif > 0 else "disminuye"} {abs(dif).numerator}/{abs(dif).denominator}'
    return por_valor(EJ[17]['opciones'], t), t


@ej(18, ['Tanto «m» como «n» son números enteros, primos y naturales', 'Sólo «n» es un número primo absoluto, en tanto «m» es un número compuesto',
         '«m» es un número compuesto y es divisible por dos números primos', '«m» y «n» son números enteros consecutivos', 'Dos opciones son correctas'])
def _():
    v = raiz(1 / gen('0', '', '231') * F(385, 1332) + cubica(F(-125, 729)) / gen('0', '49', '571') * F(24761, 49950))
    d = (1 / dec('0', '', '231') * Decimal(385) / 1332 + dcub(Decimal(-125) / 729) / dec('0', '49', '571') * Decimal(24761) / 49950).sqrt()
    assert cerca(v, d)
    m, n = v.numerator, v.denominator
    primo = lambda k: k > 1 and all(k % j for j in range(2, k))
    vale = [primo(m) and primo(n), primo(n) and not primo(m) and m > 1, m > 1 and not primo(m) and len([p for p in range(2, m + 1) if m % p == 0 and primo(p)]) >= 2,
            abs(m - n) == 1]
    vale.append(sum(vale) == 2)
    return {LETRAS[k] for k, b in enumerate(vale) if b}, f'm/n = {v}'


@ej(19, ['52', '60', '72', '44', '50'])
def _():
    L = [k for k in range(1, 2000) if F(k, 3) + 4 == F(k, 2) - 12 - 8]
    return por_valor(EJ[19]['opciones'], str(L[0] // 2 - 12)), f'rollo {L}'


@ej(20, ['50.000', '75.000', '150.000', '45.000', '90.000'])
def _():
    for x in range(1000, 300001, 1000):
        d1 = F(x, 5)
        d2 = (x - d1) / 8
        d3 = F(5, 3) * d1
        d4 = 2 * d2
        if x - d1 - d2 - d3 - d4 == 15000:
            return por_valor(EJ[20]['opciones'], miles(x)), f'{x}'
    return set(), ''


@ej(22, ['200.000', '225.000', '212.000', '200.500', '172.000'])
def _():
    x = [k for k in range(0, 600001, 500) if (k - 86000) * 2 - 20000 == 232000]
    return por_valor(EJ[22]['opciones'], miles(x[0])), f'{x}'


@ej(23, ['18', '17', '19', '20', '21'])
def _():
    n = [k for k in range(0, 200) if 2 * k + 1 == F(k, 4) + F(5, 3) * (k + 1)]
    return por_valor(EJ[23]['opciones'], str(2 * n[0] + 1 + 1)), f'{n}'


@ej(24, ['1/3', '½', '3/5', '¾', 'otro valor'])
def _():
    c1, c2 = 100 / F(3, 5), 100 / F(3, 4)
    f = 100 / (c1 + c2)
    assert f == 1 / (F(5, 3) + F(4, 3))
    return por_valor(EJ[24]['opciones'], f'{f.numerator}/{f.denominator}'), f'{f}'


@ej(25, ['310', '200', '225', '250', 'NDA'])
def _():
    x = [k for k in range(0, 2000) if (3 * (k - 40 + 125)) / 2 == 465]
    return por_valor(EJ[25]['opciones'], str(x[0])), f'{x}'


@ej(26, ['4.200', '3.600', '72', '3.000', '42'])
def _():
    h = [k for k in range(1, 10001) if F(6, 7) * k * 1280 - F(3, 4) * k * 1280 == 5760]
    return por_valor(EJ[26]['opciones'], miles(h[0])), f'{h}'


@ej(27, ['9.072', '909', '720', '920', '1.701'])
def _():
    for x in range(1, 30000):
        q = F(x)
        for f in (F(1, 3), F(1, 7), F(1, 9), F(1, 12)):
            q -= f * q
        if q == 792:
            return por_valor(EJ[27]['opciones'], miles(x - 792)), f'tenía {x}'
    return set(), ''


@ej(28, ['1,5', '80', '90', '150', '60'])
def _():
    t = [k for k in range(0, 151) if k == F(2, 3) * (150 - k)]
    return por_valor(EJ[28]['opciones'], str(t[0])), f'{t}'


@ej(29, ['12', '9', '8', '3', '1'])
def _():
    x = [k for k in range(1, 5000) if F(2, 5) * F(3, 4) * k == 30]
    return por_valor(EJ[29]['opciones'], str(cifras(x[0]))), f'{x}'


@ej(30, ['5', '3', '1', '7', '9'])
def _():
    a = [k for k in range(-60, 61) if k and k % 2 and F(k, 2) - F(13, 6) == -F(2, k)]
    return por_valor(EJ[30]['opciones'], str(a[0])), f'{a}'


@ej(32, ['75', '150', '300', '80', '124'])
def _():
    x = [k for k in range(1, 3000) if F(k) * F(3, 5) * F(1, 2) * F(1, 3) == 15]
    return por_valor(EJ[32]['opciones'], str(x[0])), f'{x}'


@ej(33, ['10', '5', '11', '6', '7'])
def _():
    p = [k for k in range(1, 1000) if k - F(k, 4) - F(3, 8) * k - F(5, 16) * k == 2]
    return por_valor(EJ[33]['opciones'], str(cifras(p[0] + 2))), f'presentes {p}'


@ej(34, ['100', '70', '140', '150', '160'])
def _():
    x = [k for k in range(1, 2000) if k - F(k, 2) - F(k, 4) - F(k, 5) == 7]
    return por_valor(EJ[34]['opciones'], str(x[0])), f'{x}'


@ej(35, ['72.000', '30.000', '90.000', '75.000', '35000'])
def _():
    D = [k for k in range(1000, 500001, 1000) if F(7, 9) * k - 16000 == F(2, 5) * k + 18000]
    return por_valor(EJ[35]['opciones'], miles(D[0])), f'{D}'


@ej(36, ['13', '17', '10', '12', '19'])
def _():
    for x in range(81, 5000):
        q = F(x - 80)
        for f in (F(4, 7), F(6, 11), F(3, 5)):
            q -= f * q
        if q == 24:
            return por_valor(EJ[36]['opciones'], str(cifras(x))), f'{x}'
    return set(), ''


@ej(37, ['9', '11', '10', '17', '3'])
def _():
    m = [k for k in range(0, 159) if F(3, 14) * k + F(3, 5) * (158 - k) == 57]
    return por_valor(EJ[37]['opciones'], str(cifras(m[0]))), f'{m}'


@ej(38, ['cuarenta milésimas', 'cuatro decenas de millar', '2 decenas de 2 millar',
         'Es un número que representa, una unidad seguida de 5 ceros.', 'Es un número, cuya cifra que representa al sexto orden es 6.'])
def _():
    x = [k for k in range(1, 200001) if k - F(2, 5) * k - F(1, 4) * k == 14000]
    n = x[0]
    sexto = (n // 10 ** 5) % 10
    vale = [F(40, 1000) == n, 4 * 10 ** 4 == n, (2 * 10) * (2 * 1000) == n, 10 ** 5 == n, sexto == 6]
    return {LETRAS[k] for k, b in enumerate(vale) if b}, f'{n}'


@ej(39, ['2', '3', '4', '5', '12'])
def _():
    x = [k for k in range(1, 3000) if F(k) * F(3, 5) * F(2, 3) * F(1, 2) + 34 == k + F(k, 3)]
    return por_valor(EJ[39]['opciones'], str(cifras(x[0]))), f'{x}'


@ej(40, ['El jornal del obrero es 20 veces menor que su gasto de otras atenciones.', 'El jornal del obrero es el séxtuplo de su gasto de manutención.',
         'El jornal del obrero por 28 días es 5.100.000 guaraníes.', 'El jornal del obrero por 30 días es 4.760.000 guaraníes.',
         'El obrero perdió en los días que ha dejado de trabajar lo mismo que ha economizado en el mes.'])
def _():
    j = [k for k in range(1000, 1000001, 1000) if 28 * k - 30 * (F(2, 3) + F(1, 5)) * k == 340000]
    j = j[0]
    vale = [F(j, 5) == 20 * j, j == 6 * F(2, 3) * j, 28 * j == 5100000, 30 * j == 4760000, 2 * j == 340000]
    return {LETRAS[k] for k, b in enumerate(vale) if b}, f'jornal {j}'


# los conceptuales: afirmaciones generales, probadas sobre muchas fracciones
@ej(3, ['sólo II', 'I y II', 'II, III y IV', 'II y IV', 'sólo IV'])
def _():
    I = all(f > 1 for f in propias())
    II = all(F(f.numerator + k, f.denominator + k) > f for f in propias() for k in range(1, 10))
    III = all(F(a, b) * b == a for a in range(-20, 21) for b in range(1, 20))     # a/b es el cociente exacto de a : b
    IV = all(gcd(f.numerator ** k, f.denominator ** k) == 1 for f in propias() + impropias(15) for k in range(1, 5))
    v = {n for n, b in zip(('I', 'II', 'III', 'IV'), (I, II, III, IV)) if b}
    textos = {'sólo II': {'II'}, 'I y II': {'I', 'II'}, 'II, III y IV': {'II', 'III', 'IV'}, 'II y IV': {'II', 'IV'}, 'sólo IV': {'IV'}}
    return {LETRAS[k] for k, t in enumerate(EJ[3]['opciones']) if textos[t] == v}, f'verdaderas {sorted(v)}'


@ej(6, ['Un quebrado es impropio cuando el numerador es menor que el denominador.', 'Un número mixto es una forma de expresar la suma de dos enteros.',
        'Un quebrado es propio cuando el numerador es menor con respecto al denominador.', 'Un decimal se altera porque se añaden ceros a su derecha.',
        'Un número mixto es una forma de expresar el producto de un entero y un quebrado propio.'])
def _():
    mixtos = [(e, f) for e in range(1, 6) for f in propias(8)]
    vale = [all(F(a, b) > 1 for a in range(1, 10) for b in range(a + 1, 12)),     # «impropio» = mayor que 1: con a < b no lo es
            all(e + f == e + int(f) for e, f in mixtos),                         # sería la suma de dos enteros: f no es entero
            all(F(a, b) < 1 for a in range(1, 10) for b in range(a + 1, 12)),
            any(Decimal('0.5') != Decimal('0.50') for _ in [0]),
            all(e + f == e * f for e, f in mixtos)]
    return {LETRAS[k] for k, b in enumerate(vale) if b}, ''


@ej(9, ['mayor que el primero', 'divisor del primero', 'menor que el primero', 'igual que el primero', 'múltiplo del primero'])
def _():
    casos = [(f, F(f.numerator - k, f.denominator - k)) for f in propias() for k in range(1, f.numerator)]
    vale = [all(g > f for f, g in casos), all((f / g).denominator == 1 for f, g in casos), all(g < f for f, g in casos),
            all(g == f for f, g in casos), all((g / f).denominator == 1 for f, g in casos)]
    return {LETRAS[k] for k, b in enumerate(vale) if b}, f'{len(casos)} casos'


@ej(15, ['Un quebrado es irreducible cuando el numerador y el denominador son primos entre sí.', 'Número mixto es el que consta de un entero y un quebrado propio.',
         'Unidades secundarias son cada una de las partes iguales en que se divide la unidad principal.', 'Un quebrado es propio cuando el numerador es mayor que el denominador.',
         'El modo más sencillo de reducir un entero a quebrado es ponerlo por denominador la unidad.'])
def _():
    vale = [all((F(a, b).numerator == a) == (gcd(a, b) == 1) for a in range(1, 30) for b in range(1, 30)),
            True,                                                    # la definición de número mixto
            all(b * F(1, b) == 1 for b in range(1, 30)),             # 1/b, b veces, es la unidad
            all(F(a, b) < 1 for a in range(2, 20) for b in range(1, a)),
            all(F(n, 1) == n for n in range(-20, 21))]
    falsas = {LETRAS[k] for k, b in enumerate(vale) if not b}
    return falsas, 'pide la falsa'


@ej(21, ['Si a los términos de un quebrado propio se resta un mismo número, el quebrado que resulta es mayor que el primero.',
         'Si a los términos de un quebrado propio se suma un mismo número, el quebrado que resulta es menor que el primero.',
         'Si el numerador de un quebrado se multiplica por un número sin variar el denominador, el quebrado que resulta queda dividido por dicho número.',
         'Si a los dos términos de un quebrado impropio se resta un mismo número, el quebrado que resulta es mayor que el primero.',
         'Si a los dos términos de un quebrado impropio se suma un mismo número, el quebrado que resulta es menor que el primero.'])
def _():
    p, i = propias(), impropias(15)
    vale = [all(F(f.numerator - k, f.denominator - k) > f for f in p for k in range(1, f.numerator)),
            all(F(f.numerator + k, f.denominator + k) < f for f in p for k in range(1, 10)),
            all(F(f.numerator * k, f.denominator) == f / k for f in p for k in range(2, 6)),
            all(F(f.numerator - k, f.denominator - k) > f for f in i for k in range(1, f.denominator)),
            all(F(f.numerator + k, f.denominator + k) < f for f in i for k in range(1, 10))]
    return {LETRAS[k] for k, b in enumerate(vale) if b}, 'dos verdaderas'


@ej(31, ['igual a la unidad', 'una fracción igual a la primitiva', 'un quebrado impropio', 'una fracción propia', 'una fracción mixta'])
def _():
    casos = [(a, b) for a in range(1, 40) for b in range(1, 40)]
    vale = [all(F(a // gcd(a, b), b // gcd(a, b)) == 1 for a, b in casos), all(F(a // gcd(a, b), b // gcd(a, b)) == F(a, b) for a, b in casos),
            all(a // gcd(a, b) > b // gcd(a, b) for a, b in casos), all(a // gcd(a, b) < b // gcd(a, b) for a, b in casos), False]
    return {LETRAS[k] for k, b in enumerate(vale) if b}, ''


CONCEPTUALES = {3, 6, 9, 15, 21, 31}
# las claves que hay que avisar: (lo que da la cuenta, la letra que va en los datos)
DUDOSOS = {7: 'B', 8: 'A', 21: None, 38: 'B'}

# las opciones que dicen de qué error salen, rehechas desde ese error
ERRORES = {
    1: {'0': F(0), '−1': F(0) - 1},
    2: {'16': 16},
    7: {'2/3': F(2, 3), '-1,66…': F(-5, 3)},
    8: {'media docena.': (gen('0', '7', '3') + F(34, 45) / gen('0', '', '3')) * F(9, 5) / (gen('1', '', '1') / F(5, 3) + F(7, 30))},
    12: {'18000': 22000 - 4000},
    13: {'1/10': F(2, 5) / 4, '3/5': F(3, 5), '2/5': 1 - F(3, 5)},
    17: {'disminuye 7/120': F(13, 20) - F(17, 24), 'disminuye 17/24': F(17, 24), 'aumenta 17/24': F(17, 24), 'no se modifica': F(0)},
    19: {'52': F(144, 3) + 4, '72': F(144, 2)},
    23: {'17': 8 + 9},
    25: {'310': 930 // 3},
    27: {'1.701': 792 / (F(2, 3) * F(6, 7) * F(8, 9) * F(11, 12))},
    28: {'1,5': F(90, 60), '90': 150 - 60, '150': 150},
    32: {'75': 15 / (F(3, 5) * F(1, 2) * F(2, 3))},
    33: {'5': cifras(32)},
    39: {'12': cifras([k for k in range(1, 3000) if F(k, 5) + 34 == F(k, 3)][0])},
    40: {'El jornal del obrero por 28 días es 5.100.000 guaraníes.': 30 * 170000,
         'El jornal del obrero por 30 días es 4.760.000 guaraníes.': 28 * 170000},
}
# y el número que cada texto de opción dice
LEE = {
    '0': F(0), '−1': F(-1), '16': 16, '2/3': F(2, 3), '-1,66…': F(-5, 3), 'media docena.': 6, '18000': 18000,
    '1/10': F(1, 10), '3/5': F(3, 5), '2/5': F(2, 5), 'disminuye 7/120': F(-7, 120), 'disminuye 17/24': F(17, 24),
    'aumenta 17/24': F(17, 24), 'no se modifica': 0, '52': 52, '72': 72, '17': 17, '310': 310, '1.701': 1701,
    '1,5': F(3, 2), '90': 90, '150': 150, '75': 75, '5': 5, '12': 12,
    'El jornal del obrero por 28 días es 5.100.000 guaraníes.': 5100000,
    'El jornal del obrero por 30 días es 4.760.000 guaraníes.': 4760000,
}


# ══════════════ el autodiagnóstico del nivel 1: un ítem por idea ══════════════
IDEAS = {1: 'Vocabulario', 2: 'Sumar o restar lo mismo a los dos términos', 3: 'La generatriz', 4: 'Potencias negativas y raíces',
         5: 'El orden de las operaciones', 6: 'Qué decimal da una fracción', 7: '«De» multiplica', 8: 'Las partes de un mismo total',
         9: 'De lo que queda: 1 − fracción', 10: 'Hacia atrás', 11: 'Plantear con una variable', 12: 'Dos incógnitas',
         13: 'Traducir las frases', 14: 'Leer qué se pide'}
MATRIZ = {1: [3, 4, 13], 2: [3, 4, 5, 14], 3: [1, 2], 4: [3, 4], 5: [3, 4, 5, 14], 6: [1], 7: [4, 5, 14], 8: [3, 5, 14], 9: [2],
          10: [11], 11: [11, 13], 12: [7, 11], 13: [9, 11], 14: [3, 4, 5, 6, 14], 15: [1], 16: [4, 5, 6], 17: [2, 14],
          18: [3, 4, 5, 14], 19: [11, 14], 20: [7, 8, 9], 21: [2], 22: [10], 23: [11, 13, 14], 24: [7, 11], 25: [10, 13],
          26: [12], 27: [9, 14], 28: [11, 14], 29: [7, 9, 14], 30: [11, 13], 31: [1], 32: [9], 33: [8, 14], 34: [8],
          35: [12], 36: [9, 14], 37: [7, 12, 14], 38: [8, 14], 39: [9, 13, 14], 40: [8, 12, 14]}


def ejercicios_de(i):
    return [e for e, ids in MATRIZ.items() if i in ids]


# Cada ítem: (idea, enunciado, [(texto, error o None)], valor de cada opción por su error,
# la correcta por dos caminos). Los textos son como los escribe la página, sin el marcado.
ITEMS = {}


def item(cod, idea, enun, opciones):
    def deco(fn):
        ITEMS[cod] = dict(idea=idea, enun=enun, opciones=opciones, resuelve=fn)
        return fn
    return deco


def num(t):
    """el número que dice el texto de una opción: 13/30, 60 1/3, ₲ 49.000, 72 L, 0,324, −2/3"""
    t = t.replace('₲', '').replace(' L', '').strip()
    neg = t.startswith('−')
    t = t.lstrip('−').strip()
    m = re.fullmatch(r'(\d+) (\d+)/(\d+)', t)
    if m:
        v = int(m.group(1)) + F(int(m.group(2)), int(m.group(3)))
    elif '/' in t:
        a, b = t.split('/')
        v = F(int(a), int(b))
    elif ',' in t:
        v = F(Decimal(t.replace('.', '').replace(',', '.')))
    else:
        v = F(int(t.replace('.', '')))
    return -v if neg else v


@item('N1', 1, 'De las afirmaciones siguientes, la verdadera es:', [
    ('3/7 es impropia.', 'confundió propia con impropia'),
    ('2 1/3 es igual a 2 · 1/3.', 'creyó que el número mixto es un producto'),
    ('6/9 es irreducible.', 'no buscó un divisor común'),
    ('7/4 es impropia.', None),
    ('5/5 es propia.', 'creyó que propia incluye los términos iguales')])
def _():
    # por la definición (propia: numerador menor) y comparando con la unidad
    def1 = [3 >= 7, 2 + F(1, 3) == 2 * F(1, 3), gcd(6, 9) == 1, 7 >= 4, 5 < 5]
    def2 = [F(3, 7) >= 1, F(7, 3) == F(2, 3), F(6, 9).numerator == 6, F(7, 4) >= 1, F(5, 5) < 1]
    return def1, def2


@item('N2', 2, 'A los dos términos de 3/5 se les suma 1. La fracción que resulta es:', [
    ('mayor que 3/5', None),
    ('menor que 3/5', 'creyó que sumar a los dos términos la achica'),
    ('igual a 3/5', 'creyó que sumar lo mismo no la cambia, como multiplicar'),
    ('4/5', 'le sumó solo al numerador'),
    ('3/6', 'le sumó solo al denominador')])
def _():
    g = F(3 + 1, 5 + 1)
    d = Decimal(4) / 6 - Decimal(3) / 5
    return [g > F(3, 5), g < F(3, 5), g == F(3, 5), g == F(4, 5), g == F(3, 6)], [d > 0, d < 0, d == 0, False, False]


@item('N3', 3, 'La fracción generatriz de 0,2555… es:', [
    ('25/99', 'lo tomó como periódico puro de período 25'),
    ('255/900', 'no restó la parte no periódica'),
    ('23/90', None),
    ('23/99', 'restó bien y puso 99, como en el puro'),
    ('5/9', 'tomó solo el período')])
def _():
    v = gen('0', '2', '5')
    assert cerca(v, dec('0', '2', '5'))
    return v, {'25/99': gen('0', '', '25'), '255/900': F(255, 900), '23/99': F(25 - 2, 99), '5/9': gen('0', '', '5')}


@item('N4', 4, '(4/9)^(−1/2) es igual a:', [
    ('2/3', 'sacó la raíz y no invirtió'),
    ('3/2', None),
    ('−2/3', 'tomó el exponente negativo como un signo menos'),
    ('9/4', 'invirtió y no sacó la raíz'),
    ('−2/9', 'multiplicó la base por el exponente')])
def _():
    v = 1 / raiz(F(4, 9))
    assert cerca(v, (Decimal(4) / 9) ** Decimal('-0.5'))
    return v, {'2/3': raiz(F(4, 9)), '−2/3': -raiz(F(4, 9)), '9/4': 1 / F(4, 9), '−2/9': F(4, 9) * F(-1, 2)}


@item('N5', 5, '2/3 ÷ 2 × 3/5 es igual a:', [
    ('5/9', 'hizo primero la multiplicación'),
    ('4/5', 'multiplicó por 2 en vez de dividir'),
    ('9/5', 'dividió al revés: 2 entre la fracción'),
    ('2/5', 'dividió por 2 los dos términos'),
    ('1/5', None)])
def _():
    v = F(2, 3) / 2 * F(3, 5)
    assert cerca(v, Decimal(2) / 3 / 2 * Decimal(3) / 5)
    return v, {'5/9': F(2, 3) / (2 * F(3, 5)), '4/5': F(2, 3) * 2 * F(3, 5), '9/5': 2 / F(2, 3) * F(3, 5), '2/5': F(2 // 2) / F(3, 2) * F(3, 5)}


@item('N6', 6, '7/12, escrita como decimal, es:', [
    ('exacta', 'miró solo el 2 del denominador'),
    ('periódica pura', 'miró solo el 3'),
    ('mixta, con 1 cifra no periódica', 'no miró el exponente del 2'),
    ('mixta, con 2 cifras no periódicas', None),
    ('irracional', 'creyó que un decimal que no termina no es una fracción')])
def _():
    v = F(7, 12)
    return tipo(v), tipo_division(v), {'exacta': tipo(F(1, 4)), 'periódica pura': tipo(F(1, 3)), 'mixta, con 1 cifra no periódica': tipo(F(1, 6)),
                                       'irracional': 'irracional'}


@item('N7', 7, 'Los 2/3 de los 3/4 de 60 son:', [
    ('85', 'sumó las fracciones'), ('30', None), ('45', 'hizo solo los 3/4'), ('40', 'hizo solo los 2/3'), ('5', 'restó las fracciones')])
def _():
    v = F(2, 3) * (F(3, 4) * 60)
    bruta = sum(1 for k in range(60) if k < 45 and k % 3 < 2)        # de 60 cosas, las 45 primeras; de esas, 2 de cada 3
    return v, {'85': (F(2, 3) + F(3, 4)) * 60, '45': F(3, 4) * 60, '40': F(2, 3) * 60, '5': (F(3, 4) - F(2, 3)) * 60}, bruta


@item('N8', 8, 'En un club, 1/3 de los chicos juega al fútbol, 1/4 al vóley y los 10 restantes al básquet. ¿Cuántos chicos tiene el club?', [
    ('24', None), ('14', 'sumó 1/3 + 1/4 como 2/7'), ('120', 'tomó los 10 como la doceava parte'), ('15', 'se olvidó del 1/4'),
    ('8', 'dio los que juegan al fútbol')])
def _():
    v = 10 / (1 - F(1, 3) - F(1, 4))
    bruta = [k for k in range(1, 500) if k % 12 == 0 and k - k // 3 - k // 4 == 10]
    return v, {'14': 10 / (1 - F(2, 7)), '120': 10 * 12, '15': 10 / (1 - F(1, 3)), '8': v / 3}, bruta[0]


@item('N9', 9, 'Vendí 1/6 de las entradas y después 2/5 de las que quedaban. ¿Qué fracción de las entradas queda?', [
    ('13/30', 'tomó el 2/5 del total, no de lo que quedaba'), ('1/15', 'multiplicó las fracciones vendidas'), ('1/2', None),
    ('17/30', 'sumó las fracciones vendidas: dio lo vendido'), ('1/3', 'dio lo vendido la segunda vez')])
def _():
    v = (1 - F(1, 6)) * (1 - F(2, 5))
    x = 30                                                           # con 30 entradas
    quedan = x - x // 6
    quedan -= quedan * 2 // 5
    return v, {'13/30': 1 - F(1, 6) - F(2, 5), '1/15': F(1, 6) * F(2, 5), '17/30': F(1, 6) + F(2, 5), '1/3': (1 - F(1, 6)) * F(2, 5)}, F(quedan, x)


@item('N10', 10, 'Pensé un número, le resté 4, multipliqué el resultado por 2 y obtuve 18. ¿Qué número pensé?', [
    ('5', 'deshizo la resta restando'), ('11', 'deshizo los pasos en el orden de ida'), ('40', 'deshizo la multiplicación multiplicando'),
    ('9', 'se olvidó de deshacer la resta'), ('13', None)])
def _():
    v = F(18, 2) + 4
    bruta = [k for k in range(-100, 100) if (k - 4) * 2 == 18]
    return v, {'5': F(18, 2) - 4, '11': F(18 + 4, 2), '40': 18 * 2 + 4, '9': F(18, 2)}, bruta[0]


@item('N11', 11, 'Lo de Beto es los 2/7 de lo de Ana, y entre los dos tienen ₲ 63.000. ¿Cuánto tiene Beto?', [
    ('₲ 49.000', 'dio lo de Ana'), ('₲ 14.000', None), ('₲ 18.000', 'tomó los 2/7 del total, no de lo de Ana'),
    ('₲ 9.000', 'dividió el total por 7'), ('₲ 45.000', 'le restó al total sus 2/7')])
def _():
    ana = 63000 / (1 + F(2, 7))
    v = F(2, 7) * ana
    bruta = [b for b in range(0, 63001, 1000) if b == F(2, 7) * (63000 - b)]
    return v, {'₲ 49.000': ana, '₲ 18.000': F(2, 7) * 63000, '₲ 9.000': F(63000, 7), '₲ 45.000': 63000 - F(2, 7) * 63000}, bruta[0]


@item('N12', 12, 'En una caja hay 20 monedas de ₲ 500 y de ₲ 1.000, que suman ₲ 14.000. ¿Cuántas son de ₲ 1.000?', [
    ('12', 'dio las de ₲ 500'), ('14', 'dividió el total por 1.000'), ('28', 'dividió el total por 500'), ('8', None),
    ('10', 'repartió las monedas por la mitad')])
def _():
    v = F(14000 - 500 * 20, 1000 - 500)
    bruta = [y for y in range(21) if 500 * (20 - y) + 1000 * y == 14000]
    return v, {'12': 20 - v, '14': F(14000, 1000), '28': F(14000, 500), '10': F(20, 2)}, bruta[0]


@item('N13', 13, '«Un tercio más que 60» es:', [
    ('80', None), ('20', 'tomó un tercio de 60'), ('60 1/3', 'le sumó 1/3 al número'), ('40', 'restó un tercio'), ('180', 'multiplicó por 3')])
def _():
    v = 60 + F(60, 3)
    return v, {'20': F(60, 3), '60 1/3': 60 + F(1, 3), '40': 60 - F(60, 3), '180': 60 * 3}, F(4, 3) * 60


@item('N14', 14, 'Un tanque lleno tiene 120 L. Se sacan los 3/5. ¿Cuántos litros quedan?', [
    ('72 L', 'dio lo que se sacó'), ('120 L', 'dio el total'), ('48 L', None), ('2/5', 'dio la fracción que queda, no los litros'),
    ('200 L', 'dividió por 3/5')])
def _():
    v = 120 - F(3, 5) * 120
    return v, {'72 L': F(3, 5) * 120, '120 L': 120, '2/5': 1 - F(3, 5), '200 L': 120 / F(3, 5)}, (1 - F(3, 5)) * 120


# ══════════════ los autodiagnósticos del nivel 1: un ítem por categoría ══════════════
# Los iniciales son seis de los catorce de antes (N2, N3, N5, N8, N9 y N11); cada final
# tiene los mismos errores que su par, con otros números.
@item('D1-I1', 'leer', 'A los dos términos de 3/5 se les suma 1. La fracción que resulta es:', [
    ('mayor que 3/5', None),
    ('menor que 3/5', 'creyó que sumar a los dos términos la achica'),
    ('igual a 3/5', 'creyó que sumar lo mismo no la cambia, como multiplicar'),
    ('4/5', 'le sumó solo al numerador'),
    ('3/6', 'le sumó solo al denominador')])
def _():
    g = F(3 + 1, 5 + 1)
    d = Decimal(4) / 6 - Decimal(3) / 5
    return [g > F(3, 5), g < F(3, 5), g == F(3, 5), g == F(4, 5), g == F(3, 6)], [d > 0, d < 0, d == 0, False, False]


@item('D1-F4', 'leer', 'A los dos términos de 2/7 se les suma 2. La fracción que resulta es:', [
    ('4/7', 'le sumó solo al numerador'),
    ('menor que 2/7', 'creyó que sumar a los dos términos la achica'),
    ('2/9', 'le sumó solo al denominador'),
    ('mayor que 2/7', None),
    ('igual a 2/7', 'creyó que sumar lo mismo no la cambia, como multiplicar')])
def _():
    g = F(2 + 2, 7 + 2)
    d = Decimal(4) / 9 - Decimal(2) / 7
    return [g == F(4, 7), g < F(2, 7), g == F(2, 9), g > F(2, 7), g == F(2, 7)], [False, d < 0, False, d > 0, d == 0]


@item('D1-I2', 'generatriz', 'La fracción generatriz de 0,2555… es:', [
    ('25/99', 'lo tomó como periódico puro de período 25'), ('255/900', 'no restó la parte no periódica'), ('23/90', None),
    ('23/99', 'restó bien y puso 99, como en el puro'), ('5/9', 'tomó solo el período')])
def _():
    v = gen('0', '2', '5')
    assert cerca(v, dec('0', '2', '5'))
    return v, {'25/99': gen('0', '', '25'), '255/900': F(255, 900), '23/99': F(25 - 2, 99), '5/9': gen('0', '', '5')}


@item('D1-F6', 'generatriz', 'La fracción generatriz de 0,3444… es:', [
    ('34/99', 'lo tomó como periódico puro de período 34'), ('31/90', None), ('344/900', 'no restó la parte no periódica'),
    ('31/99', 'restó bien y puso 99, como en el puro'), ('4/9', 'tomó solo el período')])
def _():
    v = gen('0', '3', '4')
    assert cerca(v, dec('0', '3', '4'))
    return v, {'34/99': gen('0', '', '34'), '344/900': F(344, 900), '31/99': F(34 - 3, 99), '4/9': gen('0', '', '4')}


@item('D1-I3', 'operar', '2/3 ÷ 2 × 3/5 es igual a:', [
    ('5/9', 'hizo primero la multiplicación'), ('4/5', 'multiplicó por 2 en vez de dividir'),
    ('9/5', 'dividió al revés: 2 entre la fracción'), ('2/5', 'dividió por 2 los dos términos'), ('1/5', None)])
def _():
    v = F(2, 3) / 2 * F(3, 5)
    assert cerca(v, Decimal(2) / 3 / 2 * Decimal(3) / 5)
    return v, {'5/9': F(2, 3) / (2 * F(3, 5)), '4/5': F(2, 3) * 2 * F(3, 5), '9/5': 2 / F(2, 3) * F(3, 5), '2/5': F(2 // 2) / F(3, 2) * F(3, 5)}


@item('D1-F2', 'operar', '3/4 ÷ 3 × 2/5 es igual a:', [
    ('5/8', 'hizo primero la multiplicación'), ('1/10', None), ('9/10', 'multiplicó por 3 en vez de dividir'),
    ('8/5', 'dividió al revés: 3 entre la fracción'), ('3/10', 'dividió por 3 los dos términos')])
def _():
    v = F(3, 4) / 3 * F(2, 5)
    assert cerca(v, Decimal(3) / 4 / 3 * Decimal(2) / 5)
    return v, {'5/8': F(3, 4) / (3 * F(2, 5)), '9/10': F(3, 4) * 3 * F(2, 5), '8/5': 3 / F(3, 4) * F(2, 5), '3/10': F(3 // 3) / F(4, 3) * F(2, 5)}


@item('D1-I4', 'total', 'En un club, 1/3 de los chicos juega al fútbol, 1/4 al vóley y los 10 restantes al básquet. ¿Cuántos chicos tiene el club?', [
    ('24', None), ('14', 'sumó 1/3 + 1/4 como 2/7'), ('120', 'tomó los 10 como la doceava parte'), ('15', 'se olvidó del 1/4'),
    ('8', 'dio los que juegan al fútbol')])
def _():
    v = 10 / (1 - F(1, 3) - F(1, 4))
    bruta = [k for k in range(1, 500) if k % 12 == 0 and k - k // 3 - k // 4 == 10]
    return v, {'14': 10 / (1 - F(2, 7)), '120': 10 * 12, '15': 10 / (1 - F(1, 3)), '8': v / 3}, bruta[0]


@item('D1-F5', 'total', 'En un club, 1/2 de los chicos juega al fútbol, 1/5 al vóley y los 15 restantes al básquet. ¿Cuántos chicos tiene el club?', [
    ('21', 'sumó 1/2 + 1/5 como 2/7'), ('150', 'tomó los 15 como la décima parte'), ('50', None), ('30', 'se olvidó del 1/5'),
    ('25', 'dio los que juegan al fútbol')])
def _():
    v = 15 / (1 - F(1, 2) - F(1, 5))
    bruta = [k for k in range(1, 500) if k % 10 == 0 and k - k // 2 - k // 5 == 15]
    return v, {'21': 15 / (1 - F(2, 7)), '150': 15 * 10, '30': 15 / (1 - F(1, 2)), '25': v / 2}, bruta[0]


@item('D1-I5', 'queda', 'Vendí 1/6 de las entradas y después 2/5 de las que quedaban. ¿Qué fracción de las entradas queda?', [
    ('13/30', 'tomó el 2/5 del total, no de lo que quedaba'), ('1/15', 'multiplicó las fracciones vendidas'), ('1/2', None),
    ('17/30', 'sumó las fracciones vendidas: dio lo vendido'), ('1/3', 'dio lo vendido la segunda vez')])
def _():
    v = (1 - F(1, 6)) * (1 - F(2, 5))
    quedan = 30 - 30 // 6
    quedan -= quedan * 2 // 5
    return v, {'13/30': 1 - F(1, 6) - F(2, 5), '1/15': F(1, 6) * F(2, 5), '17/30': F(1, 6) + F(2, 5), '1/3': (1 - F(1, 6)) * F(2, 5)}, F(quedan, 30)


@item('D1-F1', 'queda', 'Vendí 1/5 de las entradas y después 1/4 de las que quedaban. ¿Qué fracción de las entradas queda?', [
    ('11/20', 'tomó el 1/4 del total, no de lo que quedaba'), ('1/20', 'multiplicó las fracciones vendidas'),
    ('9/20', 'sumó las fracciones vendidas: dio lo vendido'), ('3/5', None), ('1/5', 'dio lo vendido la segunda vez')])
def _():
    v = (1 - F(1, 5)) * (1 - F(1, 4))
    quedan = 20 - 20 // 5                                            # con 20 entradas
    quedan -= quedan // 4
    return v, {'11/20': 1 - F(1, 5) - F(1, 4), '1/20': F(1, 5) * F(1, 4), '9/20': F(1, 5) + F(1, 4), '1/5': (1 - F(1, 5)) * F(1, 4)}, F(quedan, 20)


@item('D1-I6', 'plantear', 'Lo de Beto es los 2/7 de lo de Ana, y entre los dos tienen ₲ 63.000. ¿Cuánto tiene Beto?', [
    ('₲ 49.000', 'dio lo de Ana'), ('₲ 14.000', None), ('₲ 18.000', 'tomó los 2/7 del total, no de lo de Ana'),
    ('₲ 9.000', 'dividió el total por 7'), ('₲ 45.000', 'le restó al total sus 2/7')])
def _():
    ana = 63000 / (1 + F(2, 7))
    v = F(2, 7) * ana
    bruta = [b for b in range(0, 63001, 1000) if b == F(2, 7) * (63000 - b)]
    return v, {'₲ 49.000': ana, '₲ 18.000': F(2, 7) * 63000, '₲ 9.000': F(63000, 7), '₲ 45.000': 63000 - F(2, 7) * 63000}, bruta[0]


@item('D1-F3', 'plantear', 'Lo de Beto es los 3/5 de lo de Ana, y entre los dos tienen ₲ 40.000. ¿Cuánto tiene Beto?', [
    ('₲ 25.000', 'dio lo de Ana'), ('₲ 24.000', 'tomó los 3/5 del total, no de lo de Ana'), ('₲ 8.000', 'dividió el total por 5'),
    ('₲ 16.000', 'le restó al total sus 3/5'), ('₲ 15.000', None)])
def _():
    ana = 40000 / (1 + F(3, 5))
    v = F(3, 5) * ana
    bruta = [b for b in range(0, 40001, 1000) if b == F(3, 5) * (40000 - b)]
    return v, {'₲ 25.000': ana, '₲ 24.000': F(3, 5) * 40000, '₲ 8.000': F(40000, 5), '₲ 16.000': 40000 - F(3, 5) * 40000}, bruta[0]


# ══════════════ el autodiagnóstico del nivel 2 ══════════════
@item('D2-I1', 'generatriz', '0,2777… × 1,2 es igual a:', [
    ('18/55', 'tomó 0,2777… como periódico puro de período 27'), ('1/3', None), ('277/750', 'no restó la parte no periódica'),
    ('10/33', 'restó bien y puso 99, como en el puro'), ('0,324', 'cortó el período: usó 0,27')])
def _():
    v = gen('0', '2', '7') * F(6, 5)
    assert cerca(v, dec('0', '2', '7') * Decimal('1.2'))
    return v, {'18/55': gen('0', '', '27') * F(6, 5), '277/750': F(277, 900) * F(6, 5), '10/33': F(27 - 2, 99) * F(6, 5), '0,324': F(27, 100) * F(6, 5)}


@item('D2-F2', 'generatriz', '0,1444… × 1,8 es igual a:', [
    ('14/55', 'tomó 0,1444… como periódico puro de período 14'), ('36/125', 'no restó la parte no periódica'),
    ('13/55', 'restó bien y puso 99, como en el puro'), ('13/50', None), ('0,252', 'cortó el período: usó 0,14')])
def _():
    v = gen('0', '1', '4') * F(9, 5)
    assert cerca(v, dec('0', '1', '4') * Decimal('1.8'))
    return v, {'14/55': gen('0', '', '14') * F(9, 5), '36/125': F(144, 900) * F(9, 5), '13/55': F(14 - 1, 99) * F(9, 5), '0,252': F(14, 100) * F(9, 5)}


@item('D2-I2', 'leer', '10/24, simplificada y escrita como decimal, es:', [
    ('exacta', 'miró solo el 2 del denominador'), ('mixta, con 3 cifras no periódicas', 'no simplificó: 24 = 2³ · 3'),
    ('periódica pura', 'miró solo el 3'), ('mixta, con 1 cifra no periódica', 'no miró el exponente del 2'),
    ('mixta, con 2 cifras no periódicas', None)])
def _():
    v = F(10, 24)
    return tipo(v), tipo_division(v), {'exacta': tipo(F(1, 2 ** 2)), 'mixta, con 3 cifras no periódicas': tipo(F(1, 24)),
                                       'periódica pura': tipo(F(1, 3)), 'mixta, con 1 cifra no periódica': tipo(F(1, 2 * 3))}


@item('D2-F3', 'leer', '10/48, simplificada y escrita como decimal, es:', [
    ('exacta', 'miró solo el 2 del denominador'), ('mixta, con 3 cifras no periódicas', None), ('periódica pura', 'miró solo el 3'),
    ('mixta, con 1 cifra no periódica', 'no miró el exponente del 2'), ('mixta, con 4 cifras no periódicas', 'no simplificó: 48 = 2⁴ · 3')])
def _():
    v = F(10, 48)
    return tipo(v), tipo_division(v), {'exacta': tipo(F(1, 2 ** 3)), 'periódica pura': tipo(F(1, 3)), 'mixta, con 1 cifra no periódica': tipo(F(1, 2 * 3)),
                                       'mixta, con 4 cifras no periódicas': tipo(F(1, 48))}


@item('D2-I3', 'queda', 'Vendí 1/4 de las naranjas y después 2/3 de las que me quedaban. Si me quedan 10, ¿cuántas tenía?', [
    ('40', None), ('20', 'tomó que quedan 2/3, cuando queda 1/3'), ('60', 'multiplicó por las fracciones vendidas'),
    ('30', 'dio las que vendió'), ('120', 'tomó los 2/3 del total')])
def _():
    a, b, R = F(1, 4), F(2, 3), 10
    v = R / ((1 - a) * (1 - b))
    bruta = [x for x in range(1, 1000) if F(x) * (1 - a) * (1 - b) == R]
    return v, {'20': R / ((1 - a) * b), '60': R / (a * b), '30': v - R, '120': R / (1 - a - b)}, bruta[0]


@item('D2-F1', 'queda', 'Gasté 1/3 de mi sueldo y después 1/6 de lo que me quedaba. Si me quedan ₲ 10.000, ¿cuánto era el sueldo?', [
    ('₲ 90.000', 'tomó que queda 1/6, cuando quedan 5/6'), ('₲ 180.000', 'multiplicó por las fracciones gastadas'), ('₲ 18.000', None),
    ('₲ 8.000', 'dio lo que gastó'), ('₲ 20.000', 'tomó el 1/6 del total')])
def _():
    a, b, R = F(1, 3), F(1, 6), 10000
    v = R / ((1 - a) * (1 - b))
    bruta = [x for x in range(100, 300000, 100) if F(x) * (1 - a) * (1 - b) == R]
    return v, {'₲ 90.000': R / ((1 - a) * b), '₲ 180.000': R / (a * b), '₲ 8.000': v - R, '₲ 20.000': R / (1 - a - b)}, bruta[0]


# los pares del final: mismos errores que su ítem del inicial
PARES = {'D2-F1': 'D2-I3', 'D2-F2': 'D2-I1', 'D2-F3': 'D2-I2',
         'D1-F1': 'D1-I5', 'D1-F2': 'D1-I3', 'D1-F3': 'D1-I6', 'D1-F4': 'D1-I1', 'D1-F5': 'D1-I4', 'D1-F6': 'D1-I2'}
COMPARA = {'N2', 'D1-I1', 'D1-F4'}        # las que comparan dos fracciones


def molde(error):
    """el error sin sus números ni lo que cambia de un contexto al otro (naranjas o sueldo)"""
    x = re.sub(r'0,\d+…|[\d²³⁴]+(?:/\d+)?', '#', error)
    for a, b in (('vendidas', 'gastadas'), ('las que vendió', 'lo que gastó'), ('los #', 'el #'), ('quedan', 'queda'),
                 ('la décima parte', 'la doceava parte')):
        x = x.replace(a, b)
    return x


def controla_items():
    print('Los autodiagnósticos')
    for cod, it in ITEMS.items():
        textos = [t for t, _ in it['opciones']]
        correcta = textos[[e for _, e in it['opciones']].index(None)]
        if len(set(textos)) != 5 or sum(e is None for _, e in it['opciones']) != 1:
            mal(f'{cod}: opciones repetidas o no hay una sola correcta')
        r = it['resuelve']()
        if cod == 'N1':
            if r[0] != r[1] or sum(r[0]) != 1 or textos[r[0].index(True)] != correcta:
                mal(f'{cod}: la verdadera no es la de la clave')
        elif cod in COMPARA:
            if r[0] != r[1] or sum(r[0]) != 1 or textos[r[0].index(True)] != correcta:
                mal(f'{cod}: la verdadera no es la de la clave')
        elif cod in ('N6', 'D2-I2', 'D2-F3'):
            t1, t2, err = r
            if t1 != t2 or t1 != correcta:
                mal(f'{cod}: da «{t1}» y «{t2}», y la clave dice «{correcta}»')
            for t, e in it['opciones']:
                if e and err.get(t) != t:
                    mal(f'{cod}: el error «{e}» no da «{t}» sino «{err.get(t)}»')
        else:
            v, err = r[0], r[1]
            if len(r) > 2 and r[2] != v:
                mal(f'{cod}: por la cuenta da {v} y por el otro camino {r[2]}')
            if num(correcta) != v:
                mal(f'{cod}: la correcta dice {correcta} y la cuenta da {v}')
            for t, e in it['opciones']:
                if e is None:
                    continue
                if t not in err or num(t) != err[t]:
                    mal(f'{cod}: el error «{e}» no da {t} (da {err.get(t)})')
                if num(t) == v:
                    mal(f'{cod}: la opción {t} es también la respuesta')
        if cod in PARES:
            a = sorted(e for _, e in it['opciones'] if e)
            b = sorted(e for _, e in ITEMS[PARES[cod]]['opciones'] if e)
            if sorted(molde(x) for x in a) != sorted(molde(x) for x in b):
                mal(f'{cod}: sus errores no son los de su par {PARES[cod]}')
    n1 = [c for c in ITEMS if c.startswith('N')]
    if sorted(ITEMS[c]['idea'] for c in n1) != sorted(IDEAS):
        mal('no hay un ítem por idea')
    if sorted(MATRIZ) != list(range(1, 41)) or any(not ejercicios_de(i) for i in IDEAS):
        mal('la matriz no tiene los 40 ejercicios, o hay una idea sin ejercicios')
    d1 = [c for c in ITEMS if c.startswith('D1-')]
    print(f'  {len(d1)} de los autodiagnósticos del nivel 1, {len(n1)} de antes (en las Notas) y '
          f'{len(ITEMS) - len(n1) - len(d1)} del nivel 2, cada uno con sus cinco opciones rehechas')


# ══════════════ el archivo de datos ══════════════
def plano(t):
    """el texto de una opción o un enunciado, sin el marcado: Q(a, b) es a/b"""
    t = re.sub(r"\$\{Q\(([^,()]+), ([^()]+)\)\}", r' \1/\2 ', t)
    t = re.sub(r"^Q\(([^,()]+), ([^()]+)\)$", r'\1/\2', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r'^− ', '−', t)
    return t.replace(' .', '.').replace(' ,', ',')


def cadena(s):
    s = s.strip()
    return s[1:-1] if s[:1] in "'`" else s


def bloques_nivel1(js):
    cuerpo = js[js.index('const NIVEL1 = ['):js.index('const fondoCat')]
    return [b for b in re.split(r'\n  \{ n:', cuerpo)[1:]]


def opciones_de(b):
    ops = b[b.index('opciones:[') + 10:]
    ops = ops[:re.search(r'\],\s*\n\s*pistas', ops).start()]
    out = []
    for o in re.finditer(r"\{ t:(`[^`]*`|'[^']*')(?:, (ok:true|error:'([^']*)'))? \}", ops):
        out.append((plano(cadena(o.group(1))), o.group(2) == 'ok:true', o.group(3)))
    return out


def poli():
    s = POLI.read_text(encoding='utf-8')
    out = {}
    for b in re.split(r"\n    \{ cod:'", s)[1:]:
        cod = b[:b.index("'")]
        m = re.search(r"letra:'([A-E])'", b)
        out[cod] = dict(ref=re.search(r"ref:'([^']+)'", b).group(1), letra=m.group(1) if m else None)
    return out


FUENTE_POLI = {'4.1': 'Ejercitario 4.1, ejercicio {}', '4.2': 'Ejercitario 4.2, ejercicio {}', 'Cu': 'Cuestionario, tema {}'}


def controla_datos():
    print('\nEl nivel 1: los 40 de Matemáticas esenciales')
    js = DATOS.read_text(encoding='utf-8')
    if '—' in js:
        mal('el archivo de datos tiene una raya (—)')
    P = poli()
    bloques = bloques_nivel1(js)
    vistos = []
    for b in bloques:
        n = int(b[:b.index(',')])
        vistos.append(n)
        cod = re.search(r"cod:'([^']+)'", b).group(1)
        if cod != f'P-{n}':
            mal(f'{n}: el código es {cod}')
        if n not in EJ:
            mal(f'{n}: no está en el verificador')
            continue
        ops = opciones_de(b)
        textos = [t for t, _, _ in ops]
        if textos != EJ[n]['opciones']:
            mal(f'{n}: las opciones no son las del libro: {textos}')
        verdaderas, detalle = EJ[n]['resuelve']()
        ok = {LETRAS[k] for k, (_, o, _) in enumerate(ops) if o}
        conceptual = 'sinClave:true' in b
        if (n in CONCEPTUALES) != conceptual:
            mal(f'{n}: {"es" if n in CONCEPTUALES else "no es"} conceptual y el archivo dice lo contrario')
        if conceptual:
            dice = re.search(r"conceptual:'([^']+)'", b)
            quiero = ' y '.join(sorted(verdaderas))
            if not dice or dice.group(1) != quiero or ok:
                mal(f'{n}: conceptual, la respuesta es {quiero} y el archivo dice {dice.group(1) if dice else "nada"}')
            if len(verdaderas) != 1 and 'dudoso:' not in b:
                mal(f'{n}: tiene {len(verdaderas)} respuestas y no lo avisa')
        else:
            letra = re.search(r"letra:'([A-E])'", b)
            letra = letra.group(1) if letra else None
            quiero = DUDOSOS.get(n) or (min(verdaderas) if len(verdaderas) == 1 else None)
            if quiero is None:
                mal(f'{n}: la cuenta da {sorted(verdaderas)} ({detalle})')
            elif ok != {quiero} or letra != quiero:
                mal(f'{n}: la cuenta da la {quiero} ({detalle}) y el archivo marca {sorted(ok)}, letra {letra}')
            if n == 38 and verdaderas != {'B', 'C'}:
                mal(f'38: tendrían que valer la B y la C, y valen {sorted(verdaderas)}')
            if n == 8 and verdaderas != {'A'}:
                mal(f'8: tendría que valer la A, y vale {sorted(verdaderas)}')
        if (n in DUDOSOS) != ('dudoso:' in b):
            mal(f'{n}: el aviso de clave dudosa {"falta" if n in DUDOSOS else "sobra"}')
        # las tres pistas y la resolución
        pistas = b[b.index('pistas:[') + 8:]
        pistas = pistas[:pistas.index(']')]
        if len(re.findall(r"'(?:[^'\\]|\\.)*'", pistas)) != 3:
            mal(f'{n}: no tiene tres pistas')
        if not re.search(r"res:'[^']{5,}", b):
            mal(f'{n}: no tiene resolución')
        # cada error, rehecho
        for t, _, e in ops:
            if e:
                if t not in ERRORES.get(n, {}) or LEE.get(t) != ERRORES[n][t]:
                    mal(f'{n}: el error «{e}» no da «{t}» ({ERRORES.get(n, {}).get(t)})')
        # la fuente: el número y, si está en el Poli, su ejercicio
        p = re.search(r"poli:'([^']+)'", b)
        f = re.search(r'fteP\((\d+)(?:, \'([^\']+)\')?\)', b)
        if not f or int(f.group(1)) != n:
            mal(f'{n}: la fuente no dice su número')
        if p:
            cp = p.group(1)
            if cp not in P:
                mal(f'{n}: {cp} no está en fracciones-ejercicios.js')
                continue
            ref = P[cp]['ref']
            serie, k = ref.split('-')
            if not f.group(2) or f.group(2) != FUENTE_POLI[serie].format(k):
                mal(f'{n}: la fuente no dice que es el {ref} del Poli')
            if not conceptual and n not in (8, 38) and P[cp]['letra'] != quiero:
                mal(f'{n}: en el Poli ({ref}) la letra es {P[cp]["letra"]} y acá {quiero}')
        elif f and f.group(2):
            mal(f'{n}: cita el Poli y no tiene poli:')
        print(f'  {n:2} {",".join(sorted(verdaderas)) or "-":5} {detalle}')
    if vistos != list(range(1, 41)):
        mal(f'los 40 no están todos y en orden: {vistos}')
    if set(vistos) != set(EJ):
        mal('el verificador y el archivo no tienen los mismos ejercicios')
    # el nivel 2: los del Poli que no están en el nivel 1, con su categoría, su color y en orden
    compartidos = set(re.findall(r"poli:'([^']+)'", js))
    print(f'\nEl nivel 2: {len(P) - len(compartidos)} del Poli que no están en el nivel 1')
    n2 = re.search(r"const NIVEL2 = \{ categorias:\[(.*?)\]\.map", js, re.S).group(1)
    cats = re.findall(r"\{ id:'(\w+)', color:'(#[0-9A-F]{6})', nombreColor:'(\w+)', n:(\d), cods:\[([^\]]*)\] \}", n2)
    cods = [c for *_, cs in cats for c in re.findall(r"'([^']+)'", cs)]
    if sorted(cods) != sorted(set(P) - compartidos):
        mal(f'el nivel 2 no son los del Poli que faltan: {sorted(cods)} y faltan {sorted(set(P) - compartidos)}')
    if len({c[1] for c in cats}) != len(cats) or [int(c[3]) for c in cats] != list(range(1, len(cats) + 1)):
        mal('las categorías del nivel 2 no tienen cada una su color, o no están numeradas en orden')
    orden = {'4.1': 1, '4.2': 2, 'Cu': 3}
    for c in cats:
        cs = re.findall(r"'([^']+)'", c[4])
        refs = [P[x]['ref'] for x in cs]
        if refs != sorted(refs, key=lambda r: (orden[r.split('-')[0]], int(r.split('-')[1]))):
            mal(f'{c[0]}: sus ejercicios no van en el orden de sus números: {refs}')
        js_poli = POLI.read_text(encoding='utf-8')
        for x in cs:
            if not re.search(rf"\{{\s*id:'{c[0]}'.*?cod:'{re.escape(x)}'", js_poli, re.S):
                mal(f'{x}: no es de la categoría {c[0]} en fracciones-ejercicios.js')
    print(f'  {", ".join(f"{c[0]} ({c[2]}): {c[4]}" for c in cats)}')


# ══════════════ las categorías del nivel 1 ══════════════
CATEGORIA_DE_IDEA = {1: 'leer', 2: 'leer', 3: 'generatriz', 6: 'generatriz', 4: 'operar', 5: 'operar', 7: 'total', 8: 'total',
                     9: 'queda', 10: 'queda', 11: 'plantear', 12: 'plantear', 13: 'plantear', 14: 'plantear'}
ORDEN_CAT = ['leer', 'generatriz', 'operar', 'total', 'queda', 'plantear']
# entre la generatriz y operar decide dónde se traba el alumno: estos giran alrededor del
# decimal (lo decidió Juan, 3/12/2026)
A_GENERATRIZ = {2: 'generatriz', 4: 'generatriz', 8: 'generatriz', 14: 'generatriz', 16: 'generatriz'}
DEL_NIVEL2 = {'leer': 'leer', 'generatriz': 'generatriz', 'queda': 'queda'}


def categoria_de(n):
    """la de la idea más avanzada que usa; las de plantear, solo si no hay otra"""
    if n in A_GENERATRIZ:
        return A_GENERATRIZ[n]
    cs = [CATEGORIA_DE_IDEA[i] for i in MATRIZ[n] if CATEGORIA_DE_IDEA[i] != 'plantear'] or ['plantear']
    return max(cs, key=ORDEN_CAT.index)


def lab(c):
    """el color en CIELAB (D65)"""
    lin = lambda x: x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(int(c[i:i + 2], 16) / 255) for i in (1, 3, 5))
    X = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    Y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    Z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 216 / 24389 else (24389 / 27 * t + 16) / 116
    return 116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z))


def delta_e(c1, c2):
    return sum((a - b) ** 2 for a, b in zip(lab(c1), lab(c2))) ** .5


def controla_categorias():
    print('\nLas categorías del nivel 1')
    js = DATOS.read_text(encoding='utf-8')
    n2 = dict(re.findall(r"\{ id:'(\w+)', color:'(#[0-9A-F]{6})'", js[js.index('const NIVEL2'):js.index('const colorN2f')]))
    cats = re.findall(r"\{ id:'(\w+)', nav:'[^']*', n:(\d), color:(?:'(#[0-9A-Fa-f]{6})'|colorN2f\('(\w+)'\)), "
                      r".*?ideas:\[([\d, ]+)\], nums:\[([\d, ]+)\]", js[js.index('const CATS1'):], re.S)
    if [c[0] for c in cats] != ORDEN_CAT or [int(c[1]) for c in cats] != list(range(1, 7)):
        mal(f'las categorías no son las seis, en orden: {[c[0] for c in cats]}')
    todos, colores = [], {}
    for cid, n, propio, de2, ids, nums in cats:
        ids, nums = [int(x) for x in ids.split(',')], [int(x) for x in nums.split(',')]
        if ids != sorted(i for i, c in CATEGORIA_DE_IDEA.items() if c == cid):
            mal(f'{cid}: sus ideas son {ids}')
        if nums != sorted(nums):
            mal(f'{cid}: los ejercicios no van en el orden de sus números')
        for x in nums:
            if categoria_de(x) != cid:
                mal(f'el {x} está en {cid} y por la matriz va en {categoria_de(x)}')
            if x in CONCEPTUALES and cid != 'leer':
                mal(f'el {x} es conceptual y no está en Leer una fracción')
        todos += nums
        if cid in DEL_NIVEL2:
            if de2 != DEL_NIVEL2[cid]:
                mal(f'{cid}: tiene que llevar el color de «{DEL_NIVEL2[cid]}» del nivel 2')
            colores[cid] = n2.get(de2)
        else:
            if not propio or propio.upper() in {c.upper() for c in n2.values()}:
                mal(f'{cid}: su color tiene que ser nuevo, distinto de los del nivel 2')
            colores[cid] = propio
        print(f'  {n}. {cid} ({colores[cid]}): {", ".join(map(str, nums))}')
    if sorted(todos) != list(range(1, 41)):
        mal(f'los 40 no están una sola vez cada uno: {sorted(todos)}')
    # los colores se ven distintos: diferencia perceptual (ΔE en CIELAB) de 25 o más entre todos
    for a in colores:
        for b in colores:
            if a < b and colores[a] and colores[b] and delta_e(colores[a], colores[b]) < 25:
                mal(f'{a} ({colores[a]}) y {b} ({colores[b]}) se parecen demasiado: ΔE {delta_e(colores[a], colores[b]):.0f}')
    nuevos = [c for c in colores if c not in DEL_NIVEL2]
    print('  ΔE mínimo de los nuevos contra los demás: ' + ', '.join(
        f'{c} {min(delta_e(colores[c], colores[o]) for o in colores if o != c):.0f}' for c in nuevos))


# ══════════════ la página ══════════════
def items_de(html, desde, hasta):
    g = html[html.index(desde):html.index(hasta)]
    out = {}
    for m in re.finditer(r"\{ cod:'([\w-]+)',(?: tema:'\w+',)?(?: par:'([\w-]+)',)? enun:(`[^`]*`|'[^']*'), opciones:\[(.*?)\]\s*\}", g, re.S):
        cod, par, enun, ops = m.groups()
        opciones = [(plano(cadena(o.group(1))), None if o.group(2) == 'ok:true' else o.group(3))
                    for o in re.finditer(r"\{ t:(`[^`]*`|'[^']*'), (ok:true|error:'([^']*)') \}", ops)]
        out[cod] = dict(par=par, enun=plano(cadena(enun)), opciones=opciones)
    return out


def controla_pagina():
    print('\nLa página')
    html = PAGINA.read_text(encoding='utf-8')
    if '—' in html:
        mal('la página tiene una raya (—)')
    if 'Content-Security-Policy' not in html or 'assets/acceso.js' not in html:
        mal('la página no tiene la CSP o la pantalla de acceso')
    if not re.search(r'data-diapos="[^"]*\.diagnostico-diapo[^"]*\.problema-diapo', html):
        mal('los diagnósticos o los ejercicios no están en el recorrido')
    pag = items_de(html, 'const DIAG_N1 =', 'const ITEMS_IDEAS')
    pag.update(items_de(html, 'const ITEMS_IDEAS', 'const claveVieja'))
    pag.update(items_de(html, 'const DIAG_N2 =', 'const IDEAS_N2'))
    for cod, it in ITEMS.items():
        if cod not in pag:
            mal(f'{cod}: no está en la página')
            continue
        p = pag[cod]
        e1 = p['enun']
        quiero = it['enun'].replace('^(−1/2)', '−1/2')
        if e1.replace('( 4/9 )', '(4/9)').replace(' ', '') != quiero.replace(' ', ''):
            mal(f'{cod}: el enunciado de la página es «{e1}»')
        if sorted(p['opciones'], key=str) != sorted(it['opciones'], key=str):
            mal(f'{cod}: las opciones de la página no son las del verificador: {p["opciones"]}')
        if cod in PARES and p['par'] != PARES[cod]:
            mal(f'{cod}: la página dice que su par es {p["par"]}')
    if set(pag) != set(ITEMS):
        mal(f'la página tiene ítems que el verificador no: {sorted(set(pag) - set(ITEMS))}')
    letras = ''.join(LETRAS[[e for _, e in pag[c]['opciones']].index(None)] for c in sorted((c for c in pag if c.startswith('N')), key=lambda c: int(c[1:])))
    if any(a == b == c for a, b, c in zip(letras, letras[1:], letras[2:])):
        mal(f'la correcta de los ítems de antes queda en la misma letra tres seguidos: {letras}')
    for serie in ('I', 'F'):
        ls = ''.join(LETRAS[[e for _, e in pag[c]['opciones']].index(None)] for c in sorted(c for c in pag if c.startswith('D1-' + serie)))
        if len(ls) != 6 or any(a == b == c for a, b, c in zip(ls, ls[1:], ls[2:])):
            mal(f'los ítems D1-{serie}: no son seis, o la correcta queda tres seguidos en la misma letra: {ls}')
    finales = sorted(c for c in pag if c.startswith('D1-F'))
    if [PARES[c] for c in finales] == [f'D1-I{k}' for k in range(1, 7)]:
        mal('el autodiagnóstico final va en el mismo orden que el inicial')
    # las ideas de la página son las de la matriz
    vistas = 0
    for m in re.finditer(r"\{ n:(\d+), nombre:'([^']*)', item:'(N\d+)', ejs:\[([\d, ]*)\] \}", html):
        n, nombre, cod, ejs = int(m.group(1)), m.group(2), m.group(3), [int(x) for x in m.group(4).split(',')]
        vistas += 1
        if nombre != IDEAS[n] or ITEMS[cod]['idea'] != n or ejs != ejercicios_de(n):
            mal(f'idea {n}: en la página dice «{nombre}», {cod}, {ejs}; la matriz, {ejercicios_de(n)}')
    if vistas != len(IDEAS):
        mal(f'la página tiene {vistas} ideas')
    # el título de cada ejercicio es su número; los colores se pintan
    if ("problemas:c.ejercicios.map(e => ({ ...e, num:String(e.n), titulo:`Ejercicio ${e.n}` }))" not in html
            or 'titulo:`Ejercicio ${e.ref}`' not in html or 'class="usa"' in html):
        mal('el título de los ejercicios no es solo su número')
    if "pinta(document.getElementById('prob-' + e.cod), c)" not in html or "pinta(document.getElementById('mc-' + it.cod)" not in html:
        mal('la página no pinta las categorías del nivel 2')
    for frase in ('diagnostico:DIAG_N1,', 'diagnosticoFinal:i === CAT1.length - 1 ? DIAG_N1_FINAL : undefined',
                  "pinta(document.getElementById('mc-' + it.cod), CAT1[", 'cortoNav:c.nav, color:c.color', 'Pizarra.columnas();'):
        if frase not in html:
            mal(f'la página no tiene «{frase}»')
    if 'autodiagnóstico inicial y final (6 ítems cada uno)' not in html:
        mal('la tarjeta del nivel 1 no dice los ítems')
    # lo raro, en las Notas de la unidad
    un = html[html.index('const UNIDAD'):]
    for k in ('<li>1:', '<li>7:', '<li>8:', '<li>14:', '<li>21:', '<li>38:', '<li>39:'):
        if k not in un:
            mal(f'las Notas de la unidad no dicen lo raro del {k[4:-1]}')
    print(f'  {len(pag)} ítems, correctas del nivel 1 en {letras}; {vistas} ideas; los títulos y los colores, controlados')


def controla_lamina():
    print('\nLa lámina')
    s = LAMINA.read_text(encoding='utf-8')
    guion = s[s.index('<script>'):]
    for prohibido in ('.letra', '.res', '.pistas', '.dudoso', '.error', '.ok', '.conceptual', 'data-ok'):
        if re.search(re.escape(prohibido) + r'\b', guion):
            mal(f'la lámina lee {prohibido}: no puede mostrar nada de la clave')
    if '—' in s:
        mal('la lámina tiene una raya (—)')
    if 'CATS1.categorias.map(c => bloqueCat(c, e => `Ejercicio ${e.n}`))' not in s or 'fondoCat(c.color)' not in s:
        mal('la lámina no tiene los 40 por categoría, con su número y su color')
    print('  sin la clave; los dos niveles por categoría, con sus colores')


def main():
    controla_items()
    controla_datos()
    controla_categorias()
    controla_pagina()
    controla_lamina()
    for f in (RAIZ / 'cursillo').rglob('*'):
        if f.is_file() and re.search(r'CLAVE|RESPUESTA', f.name, re.I) and 'materiales' not in str(f) and 'Presentaciones' not in str(f):
            mal(f'hay un archivo con CLAVE o RESPUESTA en el nombre: {f.name}')
    if fallos:
        print(f'\n{len(fallos)} fallas.')
        sys.exit(1)
    print('\nTodo en orden.')


if __name__ == '__main__':
    main()
