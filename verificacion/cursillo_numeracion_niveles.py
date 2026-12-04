"""SeraWeb · Cursillo · Numeración y operaciones fundamentales por niveles.

El nivel 1: los ejercicios propuestos de Matemáticas esenciales (Cursillo Principia) de
numeración (los 38 del 1.2.1) y de operaciones fundamentales (los 40 del 1.3.1), en once
categorías con su color, y un autodiagnóstico de 11 ítems al empezar y 11 al terminar.

Cada ejercicio se resuelve por dos caminos:
  · las unidades compuestas, leyendo la frase («decena de millar de millón») palabra por
    palabra y, aparte, con los exponentes escritos a mano;
  · las cuentas, con fracciones exactas (nunca float);
  · los problemas de división, por fuerza bruta sobre el dividendo y el divisor, y
    despejando;
  · las afirmaciones «siempre», sobre muchos números.
De ahí sale la letra correcta, que tiene que ser la del archivo de datos. Las verbales
(qué dice una definición) van con su tabla de verdad escrita, y se marcan así.
Los ítems de los autodiagnósticos: la correcta y cada opción desde su error, con una
función por tipo, y los pares con los mismos errores. Además, las categorías (las de
Juan) y sus colores, los repetidos, los ya vistos en la teoría (contra operaciones.html),
la página contra los datos y la lámina sin nada de la clave.
"""
import re
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from sympy import sqrt, pi

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

RAIZ = Path(__file__).resolve().parent.parent
CLASES = RAIZ / 'cursillo' / 'clases'
DATOS = CLASES / 'numeracion-niveles.js'
PAGINA = CLASES / 'numeracion-niveles.html'
LAMINA = CLASES / 'numeracion-niveles-lamina.html'
TEORIA = CLASES / 'operaciones.html'
LETRAS = 'ABCDE'
fallos = []


def mal(msg):
    fallos.append(msg)
    print('   FALLA:', msg)


# ══════════════ el lector de los literales de la página ══════════════
FUNCS = {
    'Q': lambda u, v: f'({u})/{v}' if ' ' in u else f'{u}/{v}', 'M': lambda s: s,
    'fteN': lambda nn: '', 'fteO': lambda nn: '', 'fte': lambda s: '',
    'af': lambda *xs: ' '.join(xs),
}


def _lit(s, i):
    if s[i] == "'":
        j, out = i + 1, []
        while s[j] != "'":
            if s[j] == '\\':
                j += 1
            out.append(s[j])
            j += 1
        return ''.join(out), j + 1
    assert s[i] == '`', s[i:i + 30]
    j, out = i + 1, []
    while s[j] != '`':
        if s.startswith('${', j):
            v, j = _expr(s, j + 2)
            while s[j] == ' ':
                j += 1
            out.append(str(v))
            j += 1
        else:
            out.append(s[j])
            j += 1
    return ''.join(out), j + 1


def _expr(s, i):
    while s[i] == ' ':
        i += 1
    if s[i] in "'`":
        return _lit(s, i)
    mm = re.match(r"[−-]?\d+(?:\.\d+)?", s[i:])
    if mm:
        return mm.group(0), i + mm.end()
    mm = re.match(r'[A-Za-z_]\w*', s[i:])
    nombre = mm.group(0)
    i += mm.end() + 1
    args = []
    while True:
        while s[i] == ' ':
            i += 1
        if s[i] == ')':
            return FUNCS[nombre](*args), i + 1
        v, i = _expr(s, i)
        args.append(v)
        while s[i] == ' ':
            i += 1
        if s[i] == ',':
            i += 1


def plano(html):
    t = re.sub(r'<sup[^>]*>(.*?)</sup>', r'^\1', html)
    t = re.sub(r'<[^>]+>', '', t)
    return re.sub(r'\s+', ' ', t).strip()


def opciones_de(bloque):
    i = bloque.index('opciones:[') + 10
    out = []
    while True:
        mm = re.compile(r'\s*\{ t:').match(bloque, i)
        if not mm:
            return out
        v, j = _lit(bloque, mm.end())
        resto = re.compile(r"(?:, ok:true|, error:'([^']*)')? \},?").match(bloque, j)
        out.append((plano(v), ', ok:true' in resto.group(0), resto.group(1)))
        i = resto.end()


def enunciado_de(bloque):
    return plano(_lit(bloque, bloque.index('enun:') + 5)[0])


# ══════════════ las herramientas ══════════════
def fmt(v):
    """un número como en el libro: punto de miles, coma decimal, el menos largo"""
    v = F(v)
    neg = v < 0
    v = abs(v)
    if v.denominator == 1:
        t = f'{v.numerator:,}'.replace(',', '.')
    else:
        ent = v.numerator // v.denominator
        dec = v - ent
        cif = ''
        while dec and len(cif) < 12:
            dec *= 10
            cif += str(dec.numerator // dec.denominator)
            dec -= dec.numerator // dec.denominator
        t = f'{ent:,}'.replace(',', '.') + ',' + cif
    return ('−' if neg else '') + t


# las palabras de las unidades: cada una es una potencia de 10 (la docena, 12)
POT = {'unidad': 0, 'unidades': 0, 'decena': 1, 'decenas': 1, 'centena': 2, 'centenas': 2,
       'millar': 3, 'millares': 3, 'millón': 6, 'millones': 6, 'décima': -1, 'décimas': -1,
       'centésima': -2, 'centésimas': -2, 'milésima': -3, 'milésimas': -3,
       'diezmilésima': -4, 'diezmilésimas': -4, 'millonésima': -6, 'millonésimas': -6}
NUMS = {'un': 1, 'una': 1, 'uno': 1, 'dos': 2, 'tres': 3, 'cuatro': 4, 'cinco': 5, 'seis': 6, 'diez': 10,
        'cien': 100, 'setenta': 70}
ORDINAL = {'primer': 1, 'segundo': 2, 'tercer': 3, 'quinto': 5, 'sexto': 6, '9°': 9}


def cant(frase):
    """el valor de una frase como «7 decenas de centenas de millar y 132 unidades», leída
    palabra por palabra: la cantidad por cada palabra multiplicada"""
    total = F(0)
    for termino in frase.split(' y '):
        pal = [w for w in termino.split() if w not in ('de', 'del', 'en')]
        k = F(1)
        if pal and re.fullmatch(r'[\d.]+(?:,\d+)?', pal[0]):
            k = F(pal.pop(0).replace('.', '').replace(',', '.'))
        elif pal and pal[0] in NUMS:
            k = F(NUMS[pal.pop(0)])
        v = k
        i = 0
        while i < len(pal):
            w = pal[i]
            if w in ('docena', 'docenas'):
                v *= 12
            elif w in ORDINAL and i + 1 < len(pal) and pal[i + 1] == 'orden':
                v *= F(10) ** (ORDINAL[w] - 1)
                i += 1
            elif w in POT:
                v *= F(10) ** POT[w]
            else:
                raise AssertionError(f'no sé leer «{w}» en «{frase}»')
            i += 1
        total += v
    return total


def romanos(t):
    return set(re.findall(r'\b(IV|V|I{1,3})\b', t))


def por_conjunto(ops, conj):
    """las letras de las opciones que nombran justo ese conjunto de afirmaciones"""
    return {LETRAS[i] for i, t in enumerate(ops) if romanos(t) == conj}


CUANTAS = {1: 'una', 2: 'dos', 3: 'tres', 4: 'cuatro'}


def por_cuenta(ops, vs, falsas=False):
    """las letras de «dos son verdaderas», «todas son falsas»…, según la tabla vs"""
    nv = sum(vs)
    n = len(vs) - nv if falsas else nv
    pal = 'falsas' if falsas else 'verdaderas'
    otra = 'verdaderas' if falsas else 'falsas'
    if n == len(vs):
        quiero = [f'todas son {pal}']
    elif n == 0:
        quiero = [f'todas son {otra}']
    else:
        quiero = [f'{CUANTAS[n]} es {pal[:-1]}' if n == 1 else f'{CUANTAS[n]} son {pal}']
    return {LETRAS[i] for i, t in enumerate(ops) if t.lower() in quiero}


def letra_de(ops, texto):
    return {LETRAS[i] for i, t in enumerate(ops) if t == texto}


def ordenes(numero):
    """las cifras de la parte entera desde la derecha: [1.er orden, 2.°, …]"""
    return [int(c) for c in reversed(str(numero))]


EJ = {}


def ej(cod, opciones):
    def deco(fn):
        EJ[cod] = dict(opciones=opciones, resuelve=fn)
        return fn
    return deco


# ══════════════ unidad 1 · numeración ══════════════
VF = ['una es verdadera', 'dos son verdaderas', 'tres son verdaderas', 'todas son verdaderas', 'todas son falsas']
FF = ['una es falsa', 'dos son falsas', 'tres son falsas', 'todas son falsas', 'todas son verdaderas']


@ej('N-1', VF)
def _():
    # verbal: un número se forma juntando unidades (adición, agregación); el libro toma la
    # «suma» como el resultado, no como la operación
    vs = [False, False, False, True, True]
    return por_cuenta(VF, vs), 'IV y V (verbal)'


@ej('N-2', ['m + n + p + q', '1000m + 100n + 10p + q', '10^(3)m + 10^(2)n + p · q', 'm · n · p · q', '1000^m + 100^n + 10^p + q'])
def _():
    exprs = [lambda m, n, p, q: m + n + p + q, lambda m, n, p, q: 1000 * m + 100 * n + 10 * p + q,
             lambda m, n, p, q: 1000 * m + 100 * n + p * q, lambda m, n, p, q: m * n * p * q,
             lambda m, n, p, q: 1000 ** m + 100 ** n + 10 ** p + q]
    buenas = set()
    for i, f in enumerate(exprs):
        if all(f(m, n, p, q) == int(f'{m}{n}{p}{q}') for m, n, p, q in product(range(1, 10), range(10), range(10), range(10))):
            buenas.add(LETRAS[i])
    return buenas, 'probada con los 9.000 números de cuatro cifras'


@ej('N-3', ['La cantidad de butacas de un cine', 'la cantidad de asistentes a un cine local', 'número de vacas de una granja', 'la temperatura de la Antártida', 'cantidad total de libros de una biblioteca'])
def _():
    return {'D'}, 'la única que puede ser negativa (verbal)'


@ej('N-4', ['I, II, III', 'I y II', 'I y III', 'III y IV', 'I y IV'])
def _():
    buscado = cant('una decena de millar de millón')
    assert buscado == F(10) ** (1 + 3 + 6)
    af_ = ['una centena de millón', 'un millón de millón', 'una centena de centena de millón', 'una decena de millón de decena de centena']
    a_mano = [2 + 6, 6 + 6, 2 + 2 + 6, 1 + 6 + 1 + 2]
    vs = [cant(t) == buscado for t in af_]
    assert vs == [F(10) ** e == buscado for e in a_mano]
    return por_conjunto(EJ['N-4']['opciones'], {r for r, v in zip(['I', 'II', 'III', 'IV'], vs) if v}), '10^10'


def clases(v):
    return -(-len(str(int(v))) // 3)


@ej('N-6', VF)
def _():
    buscado = cant('cien decenas de centena de millar')
    assert buscado == F(10) ** (2 + 1 + 2 + 3)
    vs = [cant('100.000.000 unidades') == buscado, cant('10.000 centenas de centena') == buscado,
          cant('10 decenas de decena de centena') == buscado, clases(buscado) == 3]
    return por_cuenta(VF, vs), f'{fmt(buscado)}: I, II y IV («tres clases»: nueve cifras)'


@ej('N-7', ['I y II', 'sólo IV', 'I', 'I y IV', 'sólo III'])
def _():
    buscado = cant('Dos unidades de centena de millón'.lower())
    assert buscado == 2 * F(10) ** 8
    vs = [cant('2 unidades de millón de decena de decena') == buscado, cant('20 unidades de millón de decena') == buscado,
          cant('2 unidades de millar de millón') == buscado,
          cant('1 centena de millón') + cant('una decena de decena de millón') == buscado]
    return por_conjunto(EJ['N-7']['opciones'], {r for r, v in zip(['I', 'II', 'III', 'IV'], vs) if not v}), 'falsa solo la III'


@ej('N-8', ['sólo I', 'I, II y III', 'I y III', 'II y IV', 'II, III y IV'])
def _():
    buscado = cant('una centena de millar de millar')
    assert buscado / cant('una centena de millar') == 1000
    vs = [cant(t) == buscado for t in ('1 millar de centena de millar', '1 millón de centena de millar',
                                         '1 centena de millar de centena de millar', '1 decena de millón de centena de millar')]
    return por_conjunto(EJ['N-8']['opciones'], {r for r, v in zip(['I', 'II', 'III', 'IV'], vs) if not v}), 'mil centenas de millar'


@ej('N-9', FF)
def _():
    buscado = cant('una millonésima de décima de millar')
    assert buscado == F(10) ** (-6 - 1 + 3)
    vs = [cant(t) == buscado for t in ('una décima de milésima', 'una diezmilésima', 'una decena de centésima', 'una centena de milésima')]
    return por_cuenta(FF, vs, falsas=True), '10^−4: I y II verdaderas'


@ej('N-10', VF)
def _():
    buscado = cant('cien decenas de centenas de millar')
    vs = [cant('una decena de millar de millar de unidades') == buscado, cant('10.000 centenas de centenas') == buscado,
          cant('unidad del 9° orden') == buscado, clases(buscado) == 3]
    assert buscado == F(10) ** 8
    return por_cuenta(VF, vs), 'II, III y IV'


@ej('N-11', ['7.000.000', '70.000', '70.000.000', '700.000.000', '7.000.000.000'])
def _():
    v = cant('setenta decenas de centenas de millar')
    assert v == 7 * F(10) ** 7
    return letra_de(EJ['N-11']['opciones'], fmt(v)), fmt(v)


@ej('N-12', ['7.530.132', '753.132', '7.351.320', '5.378.910', '537.132'])
def _():
    v = cant('3 unidades del quinto orden y 7 decenas de centenas de millar y 5 centenas de millar y 132 unidades')
    assert v == int('7' + '5' + '3' + '0' + '132')
    return letra_de(EJ['N-12']['opciones'], fmt(v)), fmt(v)


@ej('N-13', ['3 unidades de tercer orden y 2 centésimas de millar.', '1 decena de milésima y 4 centésimas.', '5 diezmilésimas de decenas de millar.', '3 centenas de centésima y 2 unidades de segundo orden.', '5 milésimas de centena y una decena.'])
def _():
    v = (cant('15.900 milésimas') + cant('910 centésimas')) * cant('2 décimas')
    assert v == (F(159, 10) + F(91, 10)) * F(2, 10) == 5
    return {LETRAS[i] for i, t in enumerate(EJ['N-13']['opciones']) if cant(t.rstrip('.')) == v}, f'da {fmt(v)}'


@ej('N-14', ['I, III', 'I y IV', 'II, III y V', 'IV, V', 'I, II y III'])
def _():
    v = (cant('14.900 diezmilésimas') + cant('15.000 millonésimas')) / cant('215 milésimas')
    assert v == (F(149, 100) + F(15, 1000)) / F(215, 1000) == 7
    af_ = ['1 millar de milésimas y 6 unidades', '7 décimas de docenas', '2 diezmilésimas de millonésimas y 5 decenas',
           '7.000 unidades de milésimas', '2 centenas de centésimas y 4 unidades']
    vs = [cant(t) == v for t in af_]
    return por_conjunto(EJ['N-14']['opciones'], {r for r, x in zip(['I', 'II', 'III', 'IV', 'V'], vs) if x}), 'da 7'


@ej('N-16', ['a + b', 'a − b', 'ac + bc', 'abc', 'a − (a − c)'])
def _():
    fs = [lambda a, b, c: a + b, lambda a, b, c: a - b, lambda a, b, c: a * c + b * c, lambda a, b, c: a * b * c, lambda a, b, c: a - (a - c)]
    malas = {LETRAS[i] for i, f in enumerate(fs) if any(f(a, b, c) < 1 for a, b, c in product(range(1, 12), repeat=3))}
    return malas, 'a − b falla con a < b'


@ej('N-17', ['Un número es racional si se lo puede expresar como cociente de números enteros, cuyo divisor debe ser distinto de cero.', 'El conjunto de los números enteros es el conjunto de todos los números naturales positivos y sus respectivos opuestos.', 'Un número es real si, o es racional o es irracional', 'Todo número natural es también racional.', 'En el conjunto de los números irracionales no hay ningún número entero.'])
def _():
    # la B: los naturales positivos y sus opuestos dejan afuera el 0, que es entero
    enteros = set(range(-20, 21))
    de_b = {k for k in range(1, 21)} | {-k for k in range(1, 21)}
    assert enteros - de_b == {0}
    return {'B'}, 'la B se olvida del 0'


@ej('N-18', ['una clase', '8 órdenes', 'un período', '2 clases', '7 órdenes'])
def _():
    a_ = cant('4 millones y 17 decenas de millar y 34 decenas')
    b_ = cant('6 centenas de decenas y 8 decenas y 14 unidades')
    d = a_ - b_
    assert d == 4170340 - 6094
    nc = len(str(int(d)))
    vs = [nc <= 3, nc == 8, nc <= 6, clases(d) == 2, nc == 7]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, f'{fmt(d)}, {nc} cifras'


@ej('N-19', ['Natural, entero, racional y real', 'Entero, racional y real', 'Positivo, entero y real', 'Natural, par o impar', 'Todas son correctas'])
def _():
    ys = {X - Z for X in range(1, 30) for Z in range(1, 30)}      # Y = X − (X − Y)
    nat, pos = all(v >= 1 for v in ys), all(v > 0 for v in ys)
    vs = [nat, True, pos, nat, False]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, 'Y puede ser 0 o negativo'


@ej('N-20', FF)
def _():
    o = ordenes(74832)
    impar, par = sum(o[0::2]), sum(o[1::2])
    v = impar - par
    assert (impar, par, v) == (17, 7, 10)
    af_ = ['diez decenas y dos centenas de centésima', 'tres centenas de décima y diez unidades', 'tres unidades', 'cuatro unidades']
    vs = [cant(t) == v for t in af_]
    # la otra lectura (cifras pares en valor): 17 − 14 = 3
    otra = impar - sum(c for c in o if c % 2 == 0)
    assert otra == 3 and [cant(t) == otra for t in af_] == [False, False, True, False]
    return por_cuenta(FF, vs, falsas=True), '17 − 7 = 10'


@ej('N-21', ['Solo I', 'Solo I y II', 'Solo III y IV', 'I, II y III', 'I, II, III y IV'])
def _():
    # verbal: N ⊂ Q, Q ∩ I = ∅; la III es falsa si «fracción» es «no entero»; la IV, al revés
    return por_conjunto(EJ['N-21']['opciones'], {'I', 'II'}), 'I y II (verbal)'


@ej('N-22', ['Sólo I', 'I, II y III', 'Sólo III', 'I, II y IV', 'NDA'])
def _():
    qs = [F(a, b) for a in range(-6, 7) for b in range(1, 5)]
    I = all(B != 0 for A in qs for B in qs)                       # A/B existe siempre
    II = all((A * B).denominator != 1 for A in qs for B in qs)
    III = all((A + B).denominator >= 1 for A in qs for B in qs)
    IV = all((A - B).denominator != 1 for A in qs for B in qs)
    conj = {r for r, v in zip(['I', 'II', 'III', 'IV'], [I, II, III, IV]) if v}
    return por_conjunto(EJ['N-22']['opciones'], conj), 'solo la III'


@ej('N-23', ['20 centenas de millar tiene 200 millares', '50 decenas de milésimas tiene 5 unidades', 'En cuatro milésimas hay 4000 unidades', '3 millones tiene 3000 millares', 'En una docena hay 100 décimas'])
def _():
    vs = [cant('20 centenas de millar') == cant('200 millares'), cant('50 decenas de milésimas') == cant('5 unidades'),
          cant('cuatro milésimas') == cant('4000 unidades'), cant('3 millones') == cant('3000 millares'),
          12 == cant('100 décimas')]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, '3.000.000 = 3.000 millares'


@ej('N-24', VF)
def _():
    v = (cant('45.000 diezmilésimas') - cant('150 centésimas')) * 1000
    assert v == (F(45, 10) - F(15, 10)) * 1000 == 3000
    vs = [cant(t) == v for t in ('3 centenas', '3.000 unidades', '3 millar de milésimas', '3 décimas de decena de millar')]
    return por_cuenta(VF, vs), 'da 3.000'


@ej('N-25', VF)
def _():
    P = F(8539123406, 10 ** 5)
    assert cant('unidad del sexto orden') == 10 ** 5
    ent = P.numerator // P.denominator
    dec = str(8539123406)[-5:]                     # los subórdenes: 2, 3, 4, 0, 6
    o = ordenes(ent)
    sub = [int(c) for c in dec]
    impar = sum(o[0::2])
    I = impar % 3 == 0
    II = sum(c for c in o if c % 2 == 0) % 2 == 0 and sum(o[1::2]) % 2 == 0     # las dos lecturas
    III = F(impar, sum(sub[0::2])) == 0            # la cifra auxiliar es el 0
    rel = sum(c * 10 ** i for i, c in enumerate(o) if i % 2 == 0)
    IV = len(str(rel)) == 3                        # una clase son tres órdenes
    assert (ent, impar, sum(sub[0::2]), rel) == (85391, 12, 12, 80301)
    return por_cuenta(VF, [I, II, III, IV]), 'I y II'


@ej('N-26', VF)
def _():
    A = F(4776782, 10000) * 1000
    ent = A.numerator // A.denominator
    o = ordenes(ent)
    sub = [int(c) for c in fmt(A).split(',')[1]]
    assert A == F(4776782, 10) and ent == 477678 and sub == [2]
    I = sum(o[0::2]) % 2 == 1
    II = sum(c * 10 ** i for i, c in enumerate(o) if i % 2 == 1) == 18
    III = F(sum(o[1::2]), sum(sub[0::2])) % 3 == 0
    rel = sum(c * 10 ** i for i, c in enumerate(o) if i % 2 == 0)
    IV = len(str(rel)) == 6                        # un período son seis órdenes
    return por_cuenta(VF, [I, II, III, IV]), 'I y III'


@ej('N-27', ['0', '−0,558', '0,558', '−0,258', '−0,162'])
def _():
    v = cant('6,2 centésimas') + cant('18 milésimas') - cant('8 centésimas')
    assert v == F(62, 1000) + F(18, 1000) - F(8, 100)
    return letra_de(EJ['N-27']['opciones'], fmt(v)), fmt(v)


@ej('N-28', ['8', '9', '14', '13', '10'])
def _():
    o = ordenes(237452)
    v = sum(o[1::2])
    assert v == 5 + 7 + 2
    return letra_de(EJ['N-28']['opciones'], fmt(v)), str(v)


@ej('N-30', ['Positivo', 'par', 'natural', 'entero', '2 son correctas'])
def _():
    ds = [x_ - y_ for x_ in range(1, 25) for y_ in range(1, 25)]
    vs = [all(d > 0 for d in ds), all(d % 2 == 0 for d in ds), all(d >= 1 for d in ds), True]
    vs.append(sum(vs) == 2)
    return {LETRAS[i] for i, v in enumerate(vs) if v}, 'solo entero'


@ej('N-31', ['El conjunto de los irracionales contiene a los racionales.', 'El módulo de la adición es un irracional.', 'Todo número real es irracional.', 'Un irracional se puede representar como el cociente entre dos enteros', 'La suma entre un irracional y un racional es irracional.'])
def _():
    E_ = all((sqrt(2) + F(a, b)).is_rational is False for a in range(-5, 6) for b in range(1, 4))
    vs = [False, (0 + 0 * sqrt(2)).is_rational is False, sqrt(4).is_rational is False, sqrt(2).is_rational, E_]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, '√2 + r es irracional'


@ej('N-32', ['Todo número entero es irracional.', 'El producto entre dos números enteros da como resultado siempre un número natural.', 'La intersección entre los números racionales e irracionales son los racionales.', 'Todo número racional es un número real.', 'Todo número real es un número racional.'])
def _():
    vs = [False, all(a * b >= 1 for a in range(-5, 6) for b in range(-5, 6)), False, True, sqrt(2).is_rational is True]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, 'Q ⊂ R'


@ej('N-33', ['Todo número entero es un número natural.', 'La diferencia de dos números naturales es siempre un número natural.', 'El cociente de dos números enteros resulta siempre de un número entero.', 'El producto de dos números irracionales puede ser un entero.', 'El conjunto de los números irracionales está incluido en los números racionales.'])
def _():
    vs = [all(k >= 1 for k in range(-3, 4)), all(a - b >= 1 for a in range(1, 9) for b in range(1, 9)),
          all(F(a, b).denominator == 1 for a in range(-5, 6) for b in range(1, 6)), (sqrt(2) * sqrt(2)).is_integer, False]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, '√2 · √2 = 2'


def cambio(numero, cambios):
    """cuánto cambia un número al cambiar cifras: por la regla y rehaciendo el número"""
    s = list(str(numero))
    lugares = [s.index(str(vieja)) for vieja, _ in cambios]     # en el número de antes
    regla = 0
    for (vieja, nueva), i in zip(cambios, lugares):
        regla += (nueva - vieja) * 10 ** (len(s) - 1 - i)
        s[i] = str(nueva)
    assert int(''.join(s)) - numero == regla
    return regla


@ej('N-34', ['trescientas unidades', 'tres centenas dos decenas y tres unidades', 'seis centenas cinco decenas y una unidad', 'seiscientos cincuenta y una unidades', 'dos centenas tres decenas y tres unidades'])
def _():
    d = -cambio(23974, [(9, 6), (7, 5), (4, 1)])
    vals = [300, cant('tres centenas y dos decenas y tres unidades'), cant('seis centenas y cinco decenas y una unidad'), 651,
            cant('dos centenas y tres decenas y tres unidades')]
    return {LETRAS[i] for i, v in enumerate(vals) if v == d}, f'disminuye {d}'


@ej('N-35', ['el número aumenta tres veces su valor', 'el número aumenta en 1.000 unidades', 'el número aumenta mil veces su valor', 'el número aumenta en 1.998 unidades', 'el número no cambia'])
def _():
    nuevo = int('2' + '000')
    vs = [nuevo == 2 + 3 * 2, nuevo == 2 + 1000, nuevo == 2 + 1000 * 2, nuevo == 2 + 1998, nuevo == 2]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, '2.000 − 2 = 1.998'


@ej('N-36', ['aumentado en 305 unidades', 'disminuido en 3.050 unidades', 'disminuido en 2.650 unidades', 'aumentado en 3.050 unidades', 'disminuido en 2.650 unidades'])
def _():
    d = (3 - 8) * 10 + (7 - 6) * 100 + (5 - 2) * 1000
    # por otro camino: una suma cualquiera con las cifras bien y mal puestas
    bien, malo = 2680 + 1234, 5730 + 1234
    assert malo - bien == d == 3050
    t = f'aumentado en {fmt(d)} unidades' if d > 0 else f'disminuido en {fmt(-d)} unidades'
    return letra_de(EJ['N-36']['opciones'], t), t


# ══════════════ unidad 2 · operaciones ══════════════
NAT = range(0, 12)


@ej('O-1', ['I, II y IV', 'I, III, IV y V', 'I, II, III y V', 'I, II, IV y V', 'II, III, IV y V'])
def _():
    I = all((m + n) + p == m + (n + p) for m, n, p in product(NAT, repeat=3))
    II = all(m + n == n + m for m, n in product(NAT, repeat=2))
    III = all(n + 0 == 0 for n in NAT)
    IV = all(m == n for m, n, p in product(NAT, repeat=3) if m + p == n + p)
    V = all(m + p == n + p for m, n, p in product(NAT, repeat=3) if m == n)
    conj = {r for r, v in zip(['I', 'II', 'III', 'IV', 'V'], [I, II, III, IV, V]) if v}
    return por_conjunto(EJ['O-1']['opciones'], conj), 'todas menos la III'


@ej('O-2', ['efectúa la suma de las cifras en valor absoluto de los órdenes correspondientes.', 'empieza por la izquierda.', 'efectúa la suma de las cifras en valor relativo de los órdenes correspondientes.', 'empieza por sumar las cifras del orden inmediato superior a las unidades.', 'empieza por sumar las cifras del orden inmediato inferior a los millares.'])
def _():
    return {'A'}, 'cada columna, sus cifras (verbal)'


def restas():
    return [(M_, S_, M_ - S_) for M_ in range(0, 30) for S_ in range(0, M_ + 1)]


@ej('O-3', ['M', 'S', '2M', '2S', 'NDA'])
def _():
    vals = [lambda M_, S_: M_, lambda M_, S_: S_, lambda M_, S_: 2 * M_, lambda M_, S_: 2 * S_]
    buenas = {LETRAS[i] for i, f in enumerate(vals) if all(M_ + S_ + D_ == f(M_, S_) for M_, S_, D_ in restas())}
    return buenas or {'E'}, 'M + S + D = 2M'


@ej('O-4', ['M', 'S', '1', '2M', 'NDA'])
def _():
    vals = [lambda M_, S_: M_, lambda M_, S_: S_, lambda M_, S_: 1, lambda M_, S_: 2 * M_]
    buenas = {LETRAS[i] for i, f in enumerate(vals) if all(M_ - D_ - S_ == f(M_, S_) for M_, S_, D_ in restas())}
    assert all(M_ - D_ - S_ == 0 for M_, S_, D_ in restas())
    return buenas or {'E'}, 'da 0'


@ej('O-5', ['Todas son verdaderas', 'Sólo I y IV son verdaderas', 'Sólo I y III son verdaderas', 'Sólo I, II y III son verdaderas', 'Sólo I, II y V son verdaderas'])
def _():
    I = all(sum([1] * p_) == p_ for p_ in NAT)
    II = all(m + n + p_ == n + p_ + m for m, n, p_ in product(NAT, repeat=3))
    III = all(n + 0 == p_ + 0 for n, p_ in product(NAT, repeat=2))
    IV = all(sum([n] * p_) == n + p_ for n, p_ in product(NAT, repeat=2))
    V = all(p_ == r_ == s_ == 0 for p_, r_, s_ in product(NAT, repeat=3) if 1 + p_ + r_ + s_ == 1)
    conj = {r for r, v in zip(['I', 'II', 'III', 'IV', 'V'], [I, II, III, IV, V]) if v}
    return por_conjunto(EJ['O-5']['opciones'], conj), 'I, II y V (el 0 natural)'


@ej('O-6', ['queda dividida por el mismo número.', 'aumenta el mismo número.', 'disminuye el mismo número.', 'queda multiplicada por el mismo número.', 'no varía.'])
def _():
    assert all((a + k) + (b - k) == a + b for a, b, k in product(range(-5, 6), repeat=3))
    return {'E'}, '(a + k) + (b − k) = a + b'


@ej('O-7', ['Si un sumando aumenta o disminuye un número cualquiera, la suma aumenta o disminuye el mismo número.', 'Si un sumando aumenta un número cualquiera y otro sumando disminuye el mismo número, la suma varía.', 'Sumando miembro a miembro desigualdades del mismo sentido con igualdades resulta una desigualdad del mismo sentido que las dadas.', 'La suma de varios números no se altera descomponiendo uno o varios sumandos en dos o más sumandos.', 'La suma de varios números no varía sustituyendo varios sumandos por su suma.'])
def _():
    R = range(-5, 6)
    vs = [all((a + k) + b == a + b + k for a, b, k in product(R, repeat=3)),
          any((a + k) + (b - k) != a + b for a, b, k in product(R, repeat=3) if k),
          all(a + c < b + c for a, b, c in product(R, repeat=3) if a < b),
          all(a + b + c == (a + b - k) + k + c for a, b, c, k in product(range(0, 5), repeat=4)),
          all(a + b + c == a + (b + c) for a, b, c in product(R, repeat=3))]
    return {LETRAS[i] for i, v in enumerate(vs) if not v}, 'la falsa es la B'


@ej('O-8', ['Aumenta en 14', 'Disminuye en 24', 'Aumenta en 10', 'Disminuye en 10', 'No varía'])
def _():
    cambios = {(M_ + 14) - (S_ + 24) - D_ for M_, S_, D_ in restas()}
    assert cambios == {-10}
    return {'D'}, '14 − 24 = −10'


@ej('O-9', ['I, II y III', 'I y II', 'II y III', 'II, III y IV', 'III y IV'])
def _():
    # en M = S + D: la suma es M; el sumando conocido, S; el desconocido, D
    assert all(S_ + D_ == M_ for M_, S_, D_ in restas())
    return por_conjunto(EJ['O-9']['opciones'], {'III', 'IV'}), 'M = S + D'


@ej('O-10', ['cero', 'uno', 'el doble de la diferencia', 'el doble del minuendo', 'el doble del sustraendo'])
def _():
    vals = [lambda M_, S_, D_: 0, lambda M_, S_, D_: 1, lambda M_, S_, D_: 2 * D_, lambda M_, S_, D_: 2 * M_, lambda M_, S_, D_: 2 * S_]
    return {LETRAS[i] for i, f in enumerate(vals) if all(M_ + S_ + D_ == f(M_, S_, D_) for M_, S_, D_ in restas())}, '2M'


@ej('O-11', ['55', '17', '45', '42', '83'])
def _():
    sols = [(M_, S_, M_ - S_) for M_ in range(0, 200) for S_ in range(0, M_ + 1) if 2 * M_ == 142 and M_ + S_ == 100]
    assert sols == [(71, 29, 42)] and cant('unidad del tercer orden') == 100
    return letra_de(EJ['O-11']['opciones'], '42'), 'M = 71, S = 29'


@ej('O-12', ['el doble del minuendo', 'el doble de la diferencia', 'la misma diferencia', 'el minuendo', '0'])
def _():
    assert all(M_ - (S_ + D_) == 0 for M_, S_, D_ in restas())
    return {'E'}, 'da 0'


@ej('O-13', ['1000', '1', '40', '4', '1040'])
def _():
    sols = [(S_ + 960, S_) for S_ in range(0, 5000) if (S_ + 960) + S_ + 960 == 50 * S_]
    assert sols == [(1000, 40)]
    v = sum(int(c) for c in str(sols[0][0]))
    return letra_de(EJ['O-13']['opciones'], str(v)), 'M = 1.000'


@ej('O-14', ['I y II', 'II y IV', 'II y III', 'III y IV', 'I y IV'])
def _():
    # verbal: II y III verdaderas; I y IV como definición general fallan con fracciones
    return por_conjunto(EJ['O-14']['opciones'], {'I', 'IV'}), 'falsas I y IV (verbal)'


@ej('O-15', ['Si b = 1, entonces p = a.', 'Si b > 1, entonces p > a.', 'Si b < 1, entonces p = 0.', 'Si b = 0, entonces p = 0.', 'Si b = a, entonces p = a^2.'])
def _():
    As = range(1, 10)
    Bs = [F(k, 4) for k in range(0, 21)]
    vs = [all(a * b == a for a in As for b in Bs if b == 1), all(a * b > a for a in As for b in Bs if b > 1),
          all(a * b == 0 for a in As for b in Bs if b < 1), all(a * b == 0 for a in As for b in Bs if b == 0),
          all(a * a == a ** 2 for a in As)]
    assert not all(0 * b > 0 for b in Bs if b > 1)     # con a = 0 la B también falla
    return {LETRAS[i] for i, v in enumerate(vs) if not v}, 'la C'


@ej('O-16', ['suma y resta', 'suma y multiplicación', 'multiplicación y división', 'resta y división', 'adición y división'])
def _():
    R = [F(k) for k in range(1, 8)]
    conm = {'suma': all(a + b == b + a for a in R for b in R), 'resta': all(a - b == b - a for a in R for b in R),
            'multiplicación': all(a * b == b * a for a in R for b in R), 'división': all(a / b == b / a for a in R for b in R)}
    conm['adición'] = conm['suma']
    buenas = {LETRAS[i] for i, t in enumerate(EJ['O-16']['opciones']) if all(conm[w] for w in t.split(' y '))}
    return buenas, 'suma y multiplicación'


@ej('O-17', ['Si el multiplicando se multiplica y divide por un número, el producto varía.', 'Si el multiplicando se divide por un número, el producto queda dividido por dicho número.', 'Si el multiplicando se multiplica por un número y el multiplicador se divide por el mismo número o viceversa, el producto no varía.', 'Los productos de números respectivamente iguales no son iguales.', 'El producto de dos números tiene distintos valores o siempre es igual.'])
def _():
    R = [F(k) for k in range(1, 8)]
    vs = [any(a * k / k * b != a * b for a in R for b in R for k in R),
          all((a / k) * b == a * b / k for a in R for b in R for k in R),
          all((a * k) * (b / k) == a * b and (a / k) * (b * k) == a * b for a in R for b in R for k in R),
          False, False]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, 'la B y la C son verdaderas'


@ej('O-18', ['el dividendo es múltiplo del divisor.', 'el divisor es 1.', 'el cociente es par.', 'el resto es igual a la unidad.', 'el divisor es impar.'])
def _():
    pares = [(D_, d_) for D_ in range(1, 80) for d_ in range(1, 20)]
    exacta = lambda D_, d_: D_ % d_ == 0
    conds = [lambda D_, d_: any(D_ == d_ * k for k in range(0, 81)), lambda D_, d_: d_ == 1, lambda D_, d_: (D_ // d_) % 2 == 0,
             lambda D_, d_: D_ % d_ == 1, lambda D_, d_: d_ % 2 == 1]
    # «es exacta cuando»: la condición que dice exactamente cuándo
    return {LETRAS[i] for i, c in enumerate(conds) if all(c(*pq) == exacta(*pq) for pq in pares)}, 'la A (la B es solo un caso)'


@ej('O-19', ['una es verdadera', 'cuatro son verdaderas', 'dos son verdaderas', 'todas son falsas', 'tres son verdaderas'])
def _():
    casos = [(D_, d_, D_ % d_) for D_ in range(0, 60) for d_ in range(1, 12)]
    vs = [all(r < 0 and r < d_ for D_, d_, r in casos), all(r < 0 for D_, d_, r in casos), all(r > d_ for D_, d_, r in casos),
          all(r == d_ - 1 for D_, d_, r in casos), all(r == D_ - d_ for D_, d_, r in casos)]
    return por_cuenta(EJ['O-19']['opciones'], vs), 'todas falsas'


@ej('O-20', ['9', '7', '5', '12', '15'])
def _():
    qs = set()
    for D_ in range(1, 600):
        for d_ in range(1, D_):
            r = D_ % d_
            if r and D_ + d_ == 31 * r and D_ - d_ == 21 * r:
                qs.add(D_ // d_)
    assert qs == {5} and F(26, 1) == 26          # D = 26r, d = 5r: 26r = 5r · 5 + r
    return letra_de(EJ['O-20']['opciones'], '5'), 'q = 5'


@ej('O-21', ['cualquiera', 'más de una', 'uno único por la ley de monotonía', 'sólo la unidad', 'uno único por la ley de uniformidad'])
def _():
    assert {q for q in range(0, 200) if 4 * q == 164} == {41}
    return {'E'}, 'uno solo, 41 (uniformidad)'


@ej('O-22', ['Una', 'Dos', 'Tres', 'Todas', 'Ninguna'])
def _():
    casos = [(D_, d_, D_ // d_, D_ % d_) for D_ in range(1, 80) for d_ in range(2, 15) if D_ % d_]
    I = all(d_ < r for D_, d_, q, r in casos)
    II = all(r + (d_ - r) == q for D_, d_, q, r in casos)
    III = all(r % k == 0 for D_, d_, q, r in casos for k in range(1, 15) if D_ % k == 0 and d_ % k == 0)
    IV = all(D_ == d_ for D_, d_, q, r in casos if q == 1)
    falsas = [not v for v in (I, II, III, IV)]
    n = sum(falsas)
    return letra_de(EJ['O-22']['opciones'], {1: 'Una', 2: 'Dos', 3: 'Tres', 4: 'Todas', 0: 'Ninguna'}[n]), f'{n} falsas'


def divisiones(Dmax, dmax):
    for D_ in range(1, Dmax):
        for d_ in range(1, min(D_, dmax)):
            yield D_, d_, D_ // d_, D_ % d_


@ej('O-23', ['8', '6', '12', '13', '16'])
def _():
    ds = {d_ for D_, d_, q, r in divisiones(3000, 100) if r == d_ - 1 - 13 and D_ >= 131
          and (D_ - 131) // d_ == q - 6 and (D_ - 131) % d_ == d_ - 1}
    assert ds == {24} and 6 * 24 == 131 + 13
    v = sum(int(c) for c in '24')
    return letra_de(EJ['O-23']['opciones'], str(v)), 'd = 24'


@ej('O-24', ['1.500', '1.800', '1.058', '2.116', '1.580'])
def _():
    d_ = cant('dos decenas y tres unidades')
    q = 4 * d_ / 2
    xs = {X for X in range(1, 5000) if X % d_ == 0 and X // d_ == q}
    assert xs == {1058}
    return letra_de(EJ['O-24']['opciones'], fmt(1058)), '23 · 46'


@ej('O-25', ['26', '5', '7', '2', '4'])
def _():
    ds = {d_ for D_, d_, q, r in divisiones(60, 60) if r and D_ + d_ + q + r == 41
          and D_ + d_ + (q + 1) + (d_ - r) == 39 and q + q + 1 == 7}
    assert ds == {7}
    return letra_de(EJ['O-25']['opciones'], '7'), 'd = 7, D = 26'


@ej('O-26', ['25', '53', '48', '16', '75'])
def _():
    ds = {d_ for d_ in range(1, 2588) if 1237 % d_ == 37 and 2587 % d_ == 43}
    from math import gcd
    assert ds == {48} and gcd(1200, 2544) == 48
    return letra_de(EJ['O-26']['opciones'], '48'), 'el 48'


@ej('O-27', ['30', '160', '480', '4800', '300'])
def _():
    sols = {(a, b) for a in range(5, 200) for b in range(1, 400) if a * b - (a - 4) * b == 640 and a * (b + 4) - a * b == 120}
    assert sols == {(30, 160)}
    return letra_de(EJ['O-27']['opciones'], str(30 * 160)), '30 · 160'


@ej('O-28', ['128', '135', '126', '143', '137'])
def _():
    Ds = {D_ for D_ in range(13, 500) if D_ % 12 and (12 - D_ % 12) == D_ % 12 + 2 and (12 - D_ % 12) + 4 == D_ // 12}
    assert Ds == {137}
    return letra_de(EJ['O-28']['opciones'], '137'), 'D = 137'


@ej('O-29', ['8', '0', '7', '24', '15'])
def _():
    sols = set()
    for d_ in range(2, 800):
        for q in range(1, 60):
            r = 300 + q + 1
            if r < d_ and d_ - r == q and q + q + 1 == 47:
                sols.add(d_ * q + r)
    assert sols == {8305} and 8305 // 347 == 23 and 8305 % 347 == 324
    o = ordenes(8305)
    v = o[1] * o[3]
    return letra_de(EJ['O-29']['opciones'], str(v)), 'D = 8.305'


@ej('O-30', ['Un número par', 'Una cifra no significativa', 'El módulo de la multiplicación', 'Un número negativo', 'Un número primo'])
def _():
    v = 7 - (-(65 - 56) - (44 - (-24 - 73) - 36) - 30) + 103
    paso = 44 + 97 - 36
    assert v == 7 + 9 + paso + 30 + 103 == 254
    primo = v > 1 and all(v % k for k in range(2, v))
    vs = [v % 2 == 0, v == 0, v == 1, v < 0, primo]
    return {LETRAS[i] for i, x in enumerate(vs) if x}, f'da {v}'


@ej('O-31', ['825', '872', '919', '966', '1013'])
def _():
    Ds = {D_ for D_, d_, q, r in divisiones(1100, 1100) if q == 19 and r == 26 and D_ + d_ + q + r == 1011}
    assert Ds == {919}
    return letra_de(EJ['O-31']['opciones'], '919'), 'd = 47'


@ej('O-32', ['564', '470', '462', '480', '475'])
def _():
    Ds = {D_ for D_, d_, q, r in divisiones(600, 600) if q == 12 and 2 * r == d_ and D_ + d_ + q + r == 544}
    assert Ds == {475}
    return letra_de(EJ['O-32']['opciones'], '475'), 'd = 38'


@ej('O-33', ['238', '240', '244', '241', '243'])
def _():
    sols = {D_ + d_ for D_, d_, q, r in divisiones(400, 400) if q == 17 and r == 9 and (D_ + 49) // d_ == 21 and (D_ + 49) % d_ == 6}
    assert sols == {243}
    return letra_de(EJ['O-33']['opciones'], '243'), 'D = 230, d = 13'


@ej('O-34', ['65', '42', '66', '88', '87'])
def _():
    xs = set()
    for q in range(1, 30):
        D_ = 23 * q + 4
        xs.add(max(x_ for x_ in range(0, 200) if (D_ + x_) // 23 == q + 3))
    assert xs == {87}
    return letra_de(EJ['O-34']['opciones'], '87'), '3 · 23 + 18'


@ej('O-35', ['el residuo por defecto más la unidad.', 'la unidad.', 'el residuo por exceso.', 'el residuo por defecto.', 'el residuo por exceso menos la unidad.'])
def _():
    casos = [(D_, d_, D_ % d_) for D_ in range(1, 80) for d_ in range(2, 12) if D_ % d_]
    menor = lambda D_, d_: min(k for k in range(0, D_ + 1) if (D_ - k) % d_ == 0)
    vals = [lambda D_, d_, r: r + 1, lambda D_, d_, r: 1, lambda D_, d_, r: d_ - r, lambda D_, d_, r: r, lambda D_, d_, r: d_ - r - 1]
    return {LETRAS[i] for i, f in enumerate(vals) if all(f(D_, d_, r) == menor(D_, d_) for D_, d_, r in casos)}, 'el resto por defecto'


@ej('O-36', ['1', '2', '3', '4', '5'])
def _():
    ds = [d_ for d_ in range(1, 508) if 508 // d_ == 13 and 508 % d_]
    assert ds == [37, 38, 39]
    return letra_de(EJ['O-36']['opciones'], str(len(ds))), 'd = 37, 38 o 39'


@ej('O-37', ['2196', '2228', '1956', '3128', '2000'])
def _():
    Ds = set()
    for d_ in range(2, 300):
        for q in range(1, 40):
            for r in range(1, d_):
                rp = d_ - r
                if 4 * r == r + 96 and F(rp, 3) == rp - 60 and q + q + 1 == 37:
                    Ds.add(d_ * q + r)
    assert Ds == {2228} and 2228 % 3 and (4 * 2228) % (4 * 122) == 32 + 96
    return letra_de(EJ['O-37']['opciones'], '2228'), 'd = 122, q = 18, r = 32'


@ej('O-38', ['756', '806', '587', '743', '692'])
def _():
    Ds = {D_ for D_, d_, q, r in divisiones(900, 900) if r and q + q + 1 == 19 and D_ + d_ + q + r == 847
          and D_ + d_ + q + 1 + (d_ - r) == 901}
    assert Ds == {743}
    return letra_de(EJ['O-38']['opciones'], '743'), 'd = 81, r = 14'


@ej('O-39', ['3128', '3712', '3648', '3216', '3526'])
def _():
    Ns = {N for N in range(1, 20000) if N % 150 and N % 150 == 3 * (N // 150 + 1) and 150 - N % 150 == 4 * (N // 150)}
    assert Ns == {3216}
    return letra_de(EJ['O-39']['opciones'], '3216'), 'q = 21, r = 66'


@ej('O-40', ['1806', '2706', '1904', '3512', '4198'])
def _():
    Ds = set()
    for d_ in range(25, 400):
        q, r = 3 * d_, d_ - 24
        if 0 < r < d_ and (d_ - r) - r == 18:
            Ds.add(d_ * q + r)
    assert Ds == {2706} and 2706 // 30 == 90 and 2706 % 30 == 6
    return letra_de(EJ['O-40']['opciones'], '2706'), 'd = 30'


# los dudosos: la letra que va, aunque la cuenta dé otra cosa o más de una
DUDOSOS = {'N-1': 'B', 'N-6': 'C', 'N-9': 'B', 'N-10': 'C', 'N-17': 'B', 'N-20': 'D', 'N-21': 'B',
           'N-25': 'B', 'N-35': 'D', 'N-36': 'D', 'O-2': 'A', 'O-5': 'E', 'O-14': 'E', 'O-15': 'C',
           'O-17': 'C', 'O-18': 'A', 'O-37': 'B'}
# lo que la cuenta tiene que dar en los que tienen dos letras que valen (si cambia, revisar el aviso)
ESPERA = {'N-36': {'D'}, 'O-17': {'B', 'C'}}
VERBALES = {'N-1', 'N-3', 'N-21', 'O-2', 'O-14', 'O-21'}

# las categorías de Juan (4/12/2026)
CATS = {'compuestas': ['N-4', 'N-6', 'N-7', 'N-8', 'N-9', 'N-10', 'N-11', 'N-12', 'N-23'],
        'operar': ['N-13', 'N-14', 'N-18', 'N-24', 'N-27'],
        'orden': ['N-20', 'N-25', 'N-26', 'N-28'],
        'cambiar': ['N-2', 'N-34', 'N-35', 'N-36'],
        'siempre': ['N-3', 'N-5', 'N-16', 'N-19', 'N-22', 'N-30'],
        'conjuntos': ['N-1', 'N-17', 'N-21', 'N-31', 'N-32', 'N-33'],
        'leyes': ['O-1', 'O-2', 'O-5', 'O-7', 'O-14', 'O-15', 'O-16', 'O-21', 'O-30'],
        'smd': ['O-3', 'O-4', 'O-9', 'O-10', 'O-11', 'O-12', 'O-13'],
        'cambia': ['O-6', 'O-8', 'O-17', 'O-27'],
        'division': ['O-18', 'O-19', 'O-20', 'O-22', 'O-24', 'O-26', 'O-31', 'O-32', 'O-33', 'O-36'],
        'exceso': ['O-23', 'O-25', 'O-28', 'O-29', 'O-34', 'O-35', 'O-37', 'O-38', 'O-39', 'O-40']}
REPETIDOS = {'N-29': 'N-20', 'N-37': 'N-20', 'N-38': 'N-12'}


@ej('N-5', ['Un número natural', 'Un número fraccionario', 'Un número entero', 'Un número irracional', 'NDA'])
def _():
    sumas = {a + b + c for a, b, c in product(range(-6, 7), repeat=3)}
    vs = [all(s >= 1 for s in sumas), False, all(isinstance(s, int) for s in sumas), False]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, 'entero, puede ser negativo'


def controla_ejercicios():
    print('\nEl nivel 1: numeración y operaciones de Matemáticas esenciales')
    js = DATOS.read_text(encoding='utf-8')
    if '—' in js:
        mal('el archivo de datos tiene una raya (—)')
    cuerpo = js[js.index('const NIVEL1 = ['):js.index('const fondoCat')]
    bloques = re.split(r'\n  \{ u:', cuerpo)[1:]
    vistos = []
    for bl in bloques:
        cod = re.search(r"cod:'([^']+)'", bl).group(1)
        u, nn = re.match(r"(\d), n:(\d+),", bl).groups()
        vistos.append(cod)
        if cod != ('N-' if u == '1' else 'O-') + nn:
            mal(f'{cod}: el código no dice su unidad y su número')
        if cod not in EJ:
            mal(f'{cod}: no está en el verificador')
            continue
        ops = opciones_de(bl)
        if [t for t, _, _ in ops] != EJ[cod]['opciones']:
            mal(f'{cod}: las opciones no son las del libro: {[t for t, _, _ in ops]}')
        try:
            verdaderas, detalle = EJ[cod]['resuelve']()
        except AssertionError as e:
            mal(f'{cod}: los dos caminos no coinciden ({e})')
            continue
        ok = {LETRAS[i] for i, (_, o, _) in enumerate(ops) if o}
        letra = re.search(r"letra:'([A-E])'", bl).group(1)
        if cod in ESPERA and verdaderas != ESPERA[cod]:
            mal(f'{cod}: la cuenta da {sorted(verdaderas)} y el aviso supone {sorted(ESPERA[cod])}')
        quiero = DUDOSOS.get(cod) or (min(verdaderas) if len(verdaderas) == 1 else None)
        if quiero is None:
            mal(f'{cod}: la cuenta da {sorted(verdaderas)} ({detalle})')
        elif ok != {quiero} or letra != quiero:
            mal(f'{cod}: la cuenta da la {quiero} ({detalle}) y el archivo marca {sorted(ok)}, letra {letra}')
        if cod in DUDOSOS and cod not in ESPERA and verdaderas and verdaderas != {DUDOSOS[cod]}:
            mal(f'{cod}: la cuenta da {sorted(verdaderas)} y el dudoso elige {DUDOSOS[cod]}')
        if (cod in DUDOSOS) != ('dudoso:' in bl):
            mal(f'{cod}: el aviso de clave dudosa {"falta" if cod in DUDOSOS else "sobra"}')
        pistas = re.search(r"pistas:\[(.*?)\],\s*\n\s*letra:", bl, re.S)
        if not pistas or len(re.findall(r"'(?:[^'\\]|\\.)*'", pistas.group(1))) != 3:
            mal(f'{cod}: no tiene tres pistas')
        if not re.search(r"res:'[^']{5,}", bl):
            mal(f'{cod}: no tiene resolución')
        fuente = 'fte(\'Matemáticas esenciales, numeración, ejercicios 14 y 15\')' if cod == 'N-14' else f"{'fteN' if u == '1' else 'fteO'}({nn})"
        if fuente not in bl:
            mal(f'{cod}: la fuente no dice su número')
        print(f'  {cod:5} {",".join(sorted(verdaderas)) or "-":5} {detalle}{" (verbal)" if cod in VERBALES and "verbal" not in detalle else ""}')
    quiero = [f'N-{k}' for k in range(1, 37) if k not in (15, 29)] + [f'O-{k}' for k in range(1, 41)]
    if vistos != quiero:
        mal(f'los ejercicios no están todos, en orden y sin los repetidos: {vistos}')
    if not all(k in vistos for k in REPETIDOS.values()) or any(k in vistos for k in REPETIDOS):
        mal('los repetidos no están bien')
    rep = dict(re.findall(r"'(N-\d+)':'(N-\d+)'", js[js.index('const REPETIDOS'):js.index('const NIVEL1')]))
    if rep != REPETIDOS:
        mal(f'REPETIDOS no es el del libro: {rep}')
    # los ya vistos en la teoría: los que proyecta operaciones.html, y su desafío (el 39)
    teo = TEORIA.read_text(encoding='utf-8')
    en_teoria = {f'O-{k}' for k in re.findall(r"cod:'E(\d+)'", teo)}
    if 'El ejercicio 39 del ejercitario' in teo:
        en_teoria.add('O-39')
    marcados = {re.search(r"cod:'([^']+)'", bl).group(1) for bl in bloques if 'visto:true' in bl}
    if marcados != en_teoria:
        mal(f'los «ya visto» no son los de la teoría: sobran {sorted(marcados - en_teoria)}, faltan {sorted(en_teoria - marcados)}')
    print(f'  {len(vistos)} proyectados; ya vistos en la teoría: {len(marcados)}')
    return js


# ══════════════ las categorías ══════════════
def lab(hexa):
    rgb = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    rgb = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    X = (0.4124 * rgb[0] + 0.3576 * rgb[1] + 0.1805 * rgb[2]) / 0.95047
    Y = 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    Z = (0.0193 * rgb[0] + 0.1192 * rgb[1] + 0.9505 * rgb[2]) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    return 116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z))


def delta_e(c1, c2):
    return sum((u - v) ** 2 for u, v in zip(lab(c1), lab(c2))) ** 0.5


def controla_categorias(js):
    print('\nLas categorías: las de Juan y sus colores')
    cats = re.findall(r"\{ id:'(\w+)', u:(\d), n:(\d+), nav:'[^']+', color:'(#[0-9A-F]{6})', nombreColor:'([^']+)'.*?nums:\[([^\]]+)\]", js, re.S)
    if [c[0] for c in cats] != list(CATS) or [int(c[2]) for c in cats] != list(range(1, 12)):
        mal(f'las categorías no son las once, en orden: {[c[0] for c in cats]}')
    for cid, u, nn, color, nombre, nums in cats:
        lista = re.findall(r"'([NO]-\d+)'", nums)
        if lista != CATS.get(cid):
            mal(f'{cid}: sus ejercicios son {lista}')
        if any(k[0] != ('N' if u == '1' else 'O') for k in lista):
            mal(f'{cid}: tiene ejercicios de la otra unidad')
    colores = {c[0]: c[3] for c in cats}
    ids = list(colores)
    peor = min((delta_e(colores[a], colores[b]), a, b) for i, a in enumerate(ids) for b in ids[i + 1:])
    if peor[0] < 25:
        mal(f'{peor[1]} y {peor[2]} tienen colores parecidos (ΔE {peor[0]:.0f})')
    print(f'  {", ".join(f"{c[0]} ({c[4]}): {len(CATS.get(c[0], []))}" for c in cats)}')
    print(f'  el par más parecido: {peor[1]} y {peor[2]}, ΔE {peor[0]:.0f}')


# ══════════════ los autodiagnósticos ══════════════
ITEMS = {}


def item(cod, opciones):
    def deco(fn):
        ITEMS[cod] = dict(opciones=opciones, rehace=fn)
        return fn
    return deco


def compuesta_err(e0, e1, e2):
    """una [e0] de [e1] de [e2]: la correcta y cada error"""
    return {None: fmt(10 ** (e0 + e1 + e2)), 'se saltó la palabra del medio': fmt(10 ** (e0 + e2)),
            'sumó las palabras en lugar de multiplicarlas': fmt(10 ** e0 + 10 ** e1 + 10 ** e2),
            'tomó la centena como 10³: contó sus cifras': fmt(10 ** (3 + e1 + e2)),
            'leyó solo la última palabra': fmt(10 ** e2)}


@item('D1-I1', ['100.000', '1.110', '1.000.000', '10.000.000', '1.000'])
def _():
    d = compuesta_err(2, 1, 3)
    assert d[None] == fmt(cant('una centena de decena de millar'))
    return d


@item('D1-F3', ['1.000.000', '100.000.000', '10.000.000.000', '1.000.000.000', '1.000.110'])
def _():
    d = compuesta_err(2, 1, 6)
    assert d[None] == fmt(cant('una centena de decena de millón'))
    return d


def unidades_err(a, ea, b, eb, c, ec):
    """(a · 10^ea + b · 10^eb) · (c · 10^ec)"""
    t = lambda x_, e: F(x_) * F(10) ** e
    return {None: fmt((t(a, ea) + t(b, eb)) * t(c, ec)),
            'tomó el multiplicador como unidades': fmt((t(a, ea) + t(b, eb)) * c),
            'leyó el segundo sumando un orden más arriba': fmt((t(a, ea) + t(b, eb + 1)) * t(c, ec)),
            'leyó el primer sumando un orden más arriba': fmt((t(a, ea + 1) + t(b, eb)) * t(c, ec)),
            'operó con los números sin pasarlos a unidades': fmt((a + b) * c)}


@item('D1-I2', ['4', '40', '310', '130', '3.100'])
def _():
    d = unidades_err(25, -2, 750, -3, 4, 1)
    assert d[None] == fmt((cant('25 centésimas') + cant('750 milésimas')) * cant('4 decenas'))
    return d


@item('D1-F1', ['5.550', '15', '4.605', '10.950', '1.500'])
def _():
    d = unidades_err(35, -1, 1500, -3, 3, 2)
    assert d[None] == fmt((cant('35 décimas') + cant('1.500 milésimas')) * cant('3 centenas'))
    return d


def orden_err(numero):
    o = ordenes(numero)
    izq = [int(c) for c in str(numero)]
    return {None: fmt(sum(o[1::2])), 'contó los órdenes desde la izquierda': fmt(sum(izq[1::2])),
            'sumó las cifras pares en valor': fmt(sum(c for c in o if c % 2 == 0)),
            'sumó todas las cifras': fmt(sum(o)),
            'sumó los valores relativos': fmt(sum(c * 10 ** i for i, c in enumerate(o) if i % 2 == 1))}


@item('D1-I3', ['6', '10', '26', '20', '805.070'])
def _():
    return orden_err(835172)


@item('D1-F4', ['21', '20', '9', '708.060', '30'])
def _():
    return orden_err(728364)


def cambio_err(numero, c1, c2):
    """dos cifras cambiadas: c = (vieja, nueva); la primera, la de más valor"""
    s = str(numero)
    pos = lambda v: len(s) - 1 - s.index(str(v))
    d1, d2 = (c1[1] - c1[0]) * 10 ** pos(c1[0]), (c2[1] - c2[0]) * 10 ** pos(c2[0])
    dice = lambda v: f'aumenta {fmt(v)}' if v > 0 else f'disminuye {fmt(-v)}'
    assert d1 + d2 == cambio(numero, [c1, c2])
    signo = 1 if d1 > 0 else -1
    return {None: dice(d1 + d2), 'sumó los cambios sin mirar el signo': dice(signo * (abs(d1) + abs(d2))),
            'contó la segunda cifra un orden más arriba': dice(d1 + 10 * d2),
            'restó al revés: cifra vieja menos cifra nueva': dice(-(d1 + d2)),
            'cambió las cifras sin su valor posicional': dice((c1[1] - c1[0]) + (c2[1] - c2[0]))}


@item('D1-I4', ['disminuye 2', 'aumenta 3.050', 'disminuye 2.950', 'aumenta 2.500', 'aumenta 2.950'])
def _():
    return cambio_err(46285, (6, 9), (8, 3))


@item('D1-F2', ['aumenta 1.950', 'disminuye 1.950', 'aumenta 3', 'disminuye 2.050', 'disminuye 1.500'])
def _():
    return cambio_err(73518, (3, 1), (1, 6))


EXPR_ENT = {'a − b': lambda a, b: a - b, '−a': lambda a, b: -a, 'a · b': lambda a, b: a * b,
            'a/b': lambda a, b: F(a, b), '(a + b)/2': lambda a, b: F(a + b, 2)}
ERR_ENT = {'a − b': 'confundió los enteros con los naturales', '−a': 'creyó que un negativo no es entero',
           'a · b': 'creyó que con b = 0 el producto no es entero', 'todos son enteros': 'probó con un solo ejemplo que da bien'}


def entero_err(correcta):
    pares = [(a, b) for a in range(-6, 7) for b in range(-6, 7) if b]
    no_siempre = {t for t, f in EXPR_ENT.items() if any(F(f(a, b)).denominator != 1 for a, b in pares)}
    assert no_siempre == {'a/b', '(a + b)/2'}
    d = {None: correcta}
    d.update({e: t for t, e in ERR_ENT.items()})
    return d


@item('D1-I5', ['a − b', '−a', 'a/b', 'a · b', 'todos son enteros'])
def _():
    return entero_err('a/b')


@item('D1-F6', ['todos son enteros', 'a · b', 'a − b', '(a + b)/2', '−a'])
def _():
    return entero_err('(a + b)/2')


def falsa_err(afirmaciones):
    """afirmaciones: (texto, tipo, valor); la falsa es la correcta; cada verdadera, su error"""
    ERR = {'raiz': 'creyó que toda raíz es racional', 'negativo': 'creyó que los negativos no son racionales',
           'decimal': 'creyó que un decimal no es racional', 'real': 'creyó que los irracionales no son reales'}
    d = {}
    for t, tipo, v in afirmaciones:
        if tipo == 'real':
            cierta = v.is_real
        elif tipo == 'raiz':
            cierta = v.is_rational is False if 'irracional' in t else v.is_rational
        else:
            cierta = F(v).denominator >= 1 and 'racional' in t and 'irracional' not in t
        if cierta:
            d[ERR[tipo]] = t
        else:
            assert None not in d
            d[None] = t
    return d


@item('D1-I6', ['√2 es irracional', '−3 es racional', '√4 es irracional', '0,5 es racional', 'π es real'])
def _():
    return falsa_err([('√2 es irracional', 'raiz', sqrt(2)), ('−3 es racional', 'negativo', -3), ('√4 es irracional', 'raiz', sqrt(4)),
                      ('0,5 es racional', 'decimal', F(1, 2)), ('π es real', 'real', pi)])


@item('D1-F5', ['−7 es racional', '1,5 es racional', '√3 es irracional', '√2 es real', '√25 es irracional'])
def _():
    return falsa_err([('−7 es racional', 'negativo', -7), ('1,5 es racional', 'decimal', F(3, 2)), ('√3 es irracional', 'raiz', sqrt(3)),
                      ('√2 es real', 'real', sqrt(2)), ('√25 es irracional', 'raiz', sqrt(25))])


def llaves_err(A, B, C, D):
    """A − [B − (C − D)]"""
    return {None: fmt(A - (B - (C - D))), 'sacó el paréntesis sin cambiar los signos': fmt(A - (B - C - D)),
            'restó al revés adentro del paréntesis': fmt(A - (B - (D - C))),
            'restó de izquierda a derecha sin mirar los agrupamientos': fmt(A - B - C - D),
            'sumó el corchete en lugar de restarlo': fmt(A + (B - (C - D)))}


@item('D1-I7', ['21', '3', '9', '−9', '17'])
def _():
    return llaves_err(10, 4, 6, 9)


@item('D1-F9', ['18', '12', '22', '2', '−4'])
def _():
    return llaves_err(12, 5, 3, 8)


def msd_err(total):
    Ms = {M_ for M_, S_, D_ in [(M_, S_, M_ - S_) for M_ in range(0, total) for S_ in range(0, M_ + 1)] if M_ + S_ + D_ == total}
    assert Ms == {total // 2}
    return {None: fmt(total // 2), 'repartió la suma en tres partes iguales': fmt(F(total, 3)),
            'tomó la suma como el minuendo': fmt(total), 'multiplicó por 2 en lugar de dividir': fmt(2 * total),
            'creyó que faltan datos': 'no se puede saber'}


@item('D1-I8', ['100', '300', '150', '600', 'no se puede saber'])
def _():
    return msd_err(300)


@item('D1-F7', ['no se puede saber', '960', '160', '240', '480'])
def _():
    return msd_err(480)


def diferencia_err(dM, dS):
    dice = lambda v: 'no varía' if v == 0 else (f'aumenta {fmt(v)}' if v > 0 else f'disminuye {fmt(-v)}')
    assert {(M_ + dM) - (S_ + dS) - D_ for M_, S_, D_ in restas()} == {dM - dS}
    return {None: dice(dM - dS), 'trató el cambio del sustraendo como el del minuendo': dice(dM + dS),
            'creyó que los cambios se compensan': dice(0), 'miró solo el minuendo': dice(dM),
            'le cambió el signo al resultado': dice(-(dM - dS))}


@item('D1-I9', ['aumenta 2', 'no varía', 'aumenta 7', 'disminuye 12', 'aumenta 12'])
def _():
    return diferencia_err(7, -5)


@item('D1-F11', ['disminuye 10', 'aumenta 10', 'aumenta 2', 'disminuye 4', 'no varía'])
def _():
    return diferencia_err(-4, 6)


def dividendo_err(d_, q, r):
    Ds = [D_ for D_ in range(1, 500) if D_ // d_ == q and D_ % d_ == r]
    assert Ds == [d_ * q + r]
    return {None: fmt(Ds[0]), 'se olvidó del resto': fmt(d_ * q), 'sumó el resto al divisor antes de multiplicar': fmt((d_ + r) * q),
            'restó el resto': fmt(d_ * q - r), 'sumó los tres números': fmt(d_ + q + r)}


@item('D1-I10', ['48', '88', '43', '19', '53'])
def _():
    return dividendo_err(6, 8, 5)


@item('D1-F8', ['91', '67', '20', '63', '59'])
def _():
    return dividendo_err(9, 7, 4)


def exceso_err(D_, d_):
    q, r = D_ // d_, D_ % d_
    qp = min(k for k in range(0, D_ + 1) if d_ * k >= D_)
    rp = d_ * qp - D_
    assert (qp, rp) == (q + 1, d_ - r)
    t = lambda a_, b_: f'r′ = {a_}, q′ = {b_}'
    return {None: t(rp, qp), 'dio la división por defecto': t(r, q), 'tomó el resto por exceso como el cociente por defecto': t(q, qp),
            'no le sumó 1 al cociente': t(rp, q), 'dejó el resto por defecto': t(r, qp)}


@item('D1-I11', ['r′ = 5, q′ = 7', 'r′ = 1, q′ = 8', 'r′ = 7, q′ = 8', 'r′ = 1, q′ = 7', 'r′ = 5, q′ = 8'])
def _():
    return exceso_err(47, 6)


@item('D1-F10', ['r′ = 3, q′ = 8', 'r′ = 5, q′ = 7', 'r′ = 3, q′ = 7', 'r′ = 7, q′ = 8', 'r′ = 5, q′ = 8'])
def _():
    return exceso_err(59, 8)


def controla_diag(pag):
    print('\nLos autodiagnósticos: cada opción desde su error')
    bloques = {}
    for mm in re.finditer(r"\{ cod:'(D1-[IF]\d+)'(?:, par:'(D1-I\d+)')?, enun:", pag):
        fin = pag.index('] }', mm.end())
        bloques[mm.group(1)] = (mm.group(2), pag[mm.start():fin + 3])
    if sorted(bloques) != sorted(ITEMS):
        mal(f'los ítems de la página no son los del verificador: {sorted(bloques)}')
        return
    errores = {}
    for cod, (par, bl) in bloques.items():
        ops = opciones_de(bl)
        textos = [t for t, _, _ in ops]
        if textos != ITEMS[cod]['opciones']:
            mal(f'{cod}: las opciones son {textos}')
        try:
            d = ITEMS[cod]['rehace']()
        except AssertionError as e:
            mal(f'{cod}: los dos caminos no coinciden ({e})')
            continue
        buenas = [t for t, o, _ in ops if o]
        if buenas != [d[None]]:
            mal(f'{cod}: la correcta es {d[None]} y la página marca {buenas}')
        for t, o, e in ops:
            if not o and (e not in d or d[e] != t):
                mal(f'{cod}: el error «{e}» no da «{t}» ({d.get(e)})')
        if len(set(textos)) != 5:
            mal(f'{cod}: hay opciones repetidas')
        errores[cod] = (sorted(e for _, o, e in ops if not o), par)
    for cod, (errs, par) in errores.items():
        if cod.startswith('D1-F') and (not par or par not in errores or errores[par][0] != errs):
            mal(f'{cod}: no tiene los mismos errores que su par {par}')
    clave = lambda c: int(c[4:])
    finales = [errores[c][1] for c in sorted((c for c in errores if c.startswith('D1-F')), key=clave)]
    iniciales = [f'D1-I{i}' for i in range(1, 12)]
    if sorted(finales, key=clave) != iniciales or finales == iniciales:
        mal(f'los finales no son un par de cada inicial, en otro orden: {finales}')
    # primero los de numeración (I1 a I6) y después los de operaciones (I7 a I11)
    if any(clave(p) > 6 for p in finales[:6]) or any(clave(p) <= 6 for p in finales[6:]):
        mal('el final no va primero con los de numeración y después con los de operaciones')
    for nombre in ('inicial', 'final'):
        mm = re.search(r"porHoja:(\d+), nombre:'Nivel 1 · Autodiagnóstico " + nombre, pag)
        if not mm or mm.group(1) != '4':
            mal(f'el autodiagnóstico {nombre}: las hojas no son de a cuatro (4, 4 y 3)')
    letras = lambda pre: ''.join(LETRAS[[o for _, o, _ in opciones_de(bloques[f'D1-{pre}{i}'][1])].index(True)] for i in range(1, 12))
    print(f'  22 ítems, cada opción rehecha; las correctas: inicial {letras("I")}, final {letras("F")}')


def controla_pagina(js):
    print('\nLa página y la lámina')
    pag = PAGINA.read_text(encoding='utf-8')
    if '—' in pag:
        mal('la página tiene una raya (—)')
    for falta in ('numeracion-niveles.js', 'Pizarra.columnas()', "connect-src 'none'",
                  'data-diapos=".intro, .diagnostico-diapo, .teoria-diapo, .problema-diapo"',
                  'cada uno hace solo los ítems de las categorías en las que trabajó'):
        if falta not in pag:
            mal(f'a la página le falta {falta}')
    controla_diag(pag)
    lam = LAMINA.read_text(encoding='utf-8')
    if '—' in lam:
        mal('la lámina tiene una raya (—)')
    for clave in ('e.letra', 'e.res', '.pistas', 'o.ok', '.dudoso'):
        if clave in lam:
            mal(f'la lámina lee {clave}: muestra algo de la clave')
    if 'numeracion-niveles.js' not in lam or 'CATS1.categorias.map(c => bloqueCat(' not in lam:
        mal('la lámina no arma los ejercicios por categoría desde los datos')
    print('  la página trae sus datos; la lámina, sin la clave')


js = controla_ejercicios()
controla_categorias(js)
controla_pagina(js)
if fallos:
    print(f'\n{len(fallos)} problema(s).')
    sys.exit(1)
print('\nTodo en orden.')
