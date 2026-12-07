"""SeraWeb · Cursillo · Repaso general de Aritmética (misceláneas).

Los 41 ejercicios de «Varios» de Misceláneas de Aritmética (370 a 410): se proyectan 40 (el
401 es el 383 con fracciones), en seis categorías con su color, con un autodiagnóstico de 6
ítems al empezar y 6 al terminar.

Cada ejercicio se resuelve por dos caminos: por fuerza bruta (se recorren los números del
enunciado hasta encontrar los que cumplen todo) y despejando o con fracciones exactas
(nunca float). Las afirmaciones «siempre» se prueban sobre muchos números. Las verbales (qué
dice una definición) van con su tabla de verdad escrita, y se marcan así. De ahí sale la
letra, que tiene que ser la del archivo de datos; y si la clave del material dice otra cosa,
el ejercicio tiene que traer su aviso, que nombre la letra del material.
Los ítems de los autodiagnósticos: la correcta y cada opción desde su error, y los pares con
los mismos errores. Además, las categorías (las aprobó Juan) y sus colores, el repetido, la
página contra los datos y la lámina sin nada de la clave.
"""
import re
import sys
from fractions import Fraction as F
from itertools import permutations
from math import gcd, prod
from pathlib import Path

from sympy import Rational, Symbol, divisor_count, expand, factorint, isprime, simplify, sympify

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

RAIZ = Path(__file__).resolve().parent.parent
CLASES = RAIZ / 'cursillo' / 'clases'
DATOS = CLASES / 'repaso-aritmetica.js'
PAGINA = CLASES / 'repaso-aritmetica.html'
LAMINA = CLASES / 'repaso-aritmetica-lamina.html'
LETRAS = 'ABCDE'
fallos = []


def mal(msg):
    fallos.append(msg)
    print('   FALLA:', msg)


# ══════════════ el lector de los literales de la página ══════════════
FUNCS = {
    'Q': lambda u, v: f'({u})/{v}' if ' ' in u else f'{u}/{v}', 'M': lambda s: s,
    'fteM': lambda nn: '', 'fte': lambda s: '', 'af': lambda *xs: ' '.join(xs),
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
    while s[i] in ' \n':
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
        while s[i] in ' \n':
            i += 1
        if s[i] == ')':
            return FUNCS[nombre](*args), i + 1
        v, i = _expr(s, i)
        args.append(v)
        while s[i] in ' \n':
            i += 1
        if s[i] == ',':
            i += 1


def plano(html):
    t = re.sub(r'<[^>]+>', '', html)
    return re.sub(r'\s+', ' ', t).strip()


def lista_js(s, nombre):
    """una lista de literales: const VF = ['…', …];"""
    i = s.index(f'const {nombre} = [') + len(f'const {nombre} = [')
    out = []
    while True:
        while s[i] in ' \n,':
            i += 1
        if s[i] == ']':
            return out
        v, i = _expr(s, i)
        out.append(plano(v))


def opciones_de(bloque, js):
    """opciones:ops([...], k) u opciones:ops(VF, k): los textos y el índice de la correcta"""
    i = bloque.index('opciones:ops(') + 13
    if bloque.startswith(('VF', 'FF'), i):
        textos = lista_js(js, bloque[i:i + 2])
        i += 2
    else:
        assert bloque[i] == '['
        i += 1
        textos = []
        while True:
            while bloque[i] in ' \n,':
                i += 1
            if bloque[i] == ']':
                i += 1
                break
            v, i = _expr(bloque, i)
            textos.append(plano(v))
    k = int(re.match(r'\s*,\s*(\d)\)', bloque[i:]).group(1))
    return textos, k


# ══════════════ las herramientas ══════════════
def divisores(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def simples(n, con_uno=True):
    """los divisores simples: el 1 y los primos (así los usa el material)"""
    return ([1] if con_uno else []) + [p for p in divisores(n) if isprime(p)]


def cifras(n):
    return [int(c) for c in str(n)]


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
    return {LETRAS[i] for i, t in enumerate(ops) if t.lower().rstrip('.') in quiero}


def por_cantidad(ops, n, total):
    """«una», «dos», «tres», «todas», «ninguna»"""
    quiero = 'todas' if n == total else 'ninguna' if n == 0 else CUANTAS[n]
    return {LETRAS[i] for i, t in enumerate(ops) if t == quiero}


def letra_de(ops, texto):
    return {LETRAS[i] for i, t in enumerate(ops) if t == texto}


def num(t):
    """un número como en el material: punto de miles, coma decimal"""
    return F(t.replace('.', '').replace(',', '.').replace('−', '-'))


def por_valor(ops, v):
    return {LETRAS[i] for i, t in enumerate(ops) if re.fullmatch(r'−?[\d.]+(?:,\d+)?', t) and num(t) == v}


def division(D, d):
    """los cuatro números de una división inexacta: q, r, q′, r′"""
    q, r = D // d, D % d
    return q, r, q + 1, d - r


EJ = {}


def ej(cod, opciones):
    def deco(fn):
        EJ[cod] = dict(opciones=opciones, resuelve=fn)
        return fn
    return deco


VF = ['una es verdadera', 'dos son verdaderas', 'tres son verdaderas', 'todas son verdaderas', 'todas son falsas']
FF = ['una es falsa', 'dos son falsas', 'tres son falsas', 'todas son falsas', 'todas son verdaderas']
CANT = ['una', 'dos', 'tres', 'todas', 'ninguna']
PARES = [(a, b) for a in range(1, 30) for b in range(1, a)]


# ══════════════ los ejercicios ══════════════
@ej('370', ['número mayor', 'doble del número mayor', 'número menor', 'doble del número menor', 'al cuadrado del número mayor'])
def _():
    fs = [lambda a, b: a, lambda a, b: 2 * a, lambda a, b: b, lambda a, b: 2 * b, lambda a, b: a * a]
    vs = {LETRAS[i] for i, f in enumerate(fs) if all((a + b) + (a - b) == f(a, b) for a, b in PARES)}
    a, b = Symbol('a'), Symbol('b')
    assert simplify((a + b) + (a - b) - 2 * a) == 0
    return vs, '2a'


@ej('371', ['Pedro', 'Carlos', 'Enrique', 'Roberto', 'Juan'])
def _():
    gente = ['Pedro', 'Carlos', 'Enrique', 'Roberto', 'Juan']
    altos = set()
    for orden in permutations(gente):       # del más alto al más bajo
        h = {p: -i for i, p in enumerate(orden)}
        if h['Pedro'] > h['Juan'] and h['Carlos'] < h['Enrique'] and h['Carlos'] > h['Roberto'] and h['Enrique'] < h['Juan']:
            altos.add(orden[0])
    assert altos == {'Pedro'}
    return letra_de(EJ['371']['opciones'], 'Pedro'), 'Pedro > Juan > Enrique > Carlos > Roberto'


@ej('372', ['más el cuadrado del sustraendo', 'menos el cuadrado del sustraendo', 'más el sustraendo',
            'las tres primeras son verdaderas', 'las tres primeras son falsas.'])
def _():
    fs = [lambda a, b: a * a + b * b, lambda a, b: a * a - b * b, lambda a, b: a * a + b]
    v3 = [all((a + b) * (a - b) == f(a, b) for a, b in PARES) for f in fs]
    vs = v3 + [all(v3), not any(v3)]
    a, b = Symbol('a'), Symbol('b')
    assert expand((a + b) * (a - b)) == a ** 2 - b ** 2
    return {LETRAS[i] for i, v in enumerate(vs) if v}, 'a² − b²'


@ej('373', ['sólo I', 'sólo I y IV', 'sólo II y III', 'sólo II y IV', 'sólo III y V'])
def _():
    v = {'I': all(a * 0 == 0 for a in range(50)),
         'II': all(a - b == b - a for a, b in PARES),
         'III': all((a + b) ** 2 == a ** 2 + b ** 2 for a, b in PARES),
         'IV': all(sum([1] * n) == n for n in range(1, 50)),
         'V': all(F(n, n) == 0 for n in range(1, 50))}
    return por_conjunto(EJ['373']['opciones'], {k for k, x in v.items() if x}), 'I y IV'


@ej('374', ['La suma de los valores absolutos de sus cifras es un número divisor de 3.',
            'La suma de los valores absolutos de sus cifras es un número múltiplo de 5.',
            'Es un número primo.', 'Posee 3 divisores simples.', 'Es múltiplo de 3 y 5 al mismo tiempo.'])
def _():
    Ss = [S for S in range(1, 23670) if (D := 2 * S) and S + D + (S + D) == 23670]
    assert Ss == [23670 // 2 // 3] == [3945]
    S = Ss[0]
    sc = sum(cifras(S))
    vs = [3 % sc == 0, sc % 5 == 0, isprime(S), len(simples(S)) == 3, S % 3 == 0 and S % 5 == 0]
    assert len(simples(S, con_uno=False)) == 3        # sin el 1, la D también valdría: el aviso
    return {LETRAS[i] for i, v in enumerate(vs) if v}, f'S = {S}, cifras {sc}, simples {simples(S)}'


@ej('375', ['ab − c', 'b + c/a', 'a · (b + c)', 'a + bc', 'c + ab'])
def _():
    fs = [lambda a, b, c: a * b - c, lambda a, b, c: b + F(c, a), lambda a, b, c: a * (b + c),
          lambda a, b, c: a + b * c, lambda a, b, c: c + a * b]
    casos = [(a, b, c) for a in range(2, 12) for b in range(0, 12) for c in range(a)]
    vs = set()
    for i, f in enumerate(fs):
        if all(any(D // a == b and D % a == c and D == f(a, b, c) for D in [f(a, b, c)] if F(D).denominator == 1)
               for a, b, c in casos):
            vs.add(LETRAS[i])
    return vs, 'D = c + ab'


def decenas(k):
    return 10 * k


@ej('376', ['sólo el I', 'sólo el II', 'I, III y IV', 'I y IV', 'sólo el IV'])
def _():
    sols = []
    for d in range(2, 60):
        for D in range(d + 1, 600):
            q, r, qp, rp = division(D, d)
            if r and qp == decenas(1) - 5 and 11 - rp == r and rp == 5:
                sols.append(D)
    assert sols == [50] and 11 * 4 + 6 == 50
    D = sols[0]
    v = {'I': any(5 * p * s == D for p in range(2, 30) for s in range(2, 30) if isprime(p) and isprime(s)),
         'II': 3 * decenas(2) == D, 'III': 2 * F(decenas(5), 2) == D, 'IV': F(100 + decenas(5), 3) == D}
    falsas = {k for k, x in v.items() if not x}
    return por_conjunto(EJ['376']['opciones'], falsas), f'D = {D}, falsas {sorted(falsas)}'


@ej('377', ['sólo I', 'sólo II', 'II, III y IV', 'III y IV', 'II y III'])
def _():
    par_primo = [p for p in range(2, 50) if p % 2 == 0 and isprime(p)]
    assert par_primo == [2]
    sols = []
    for d in range(2, 60):
        for D in range(d + 1, 1000):
            q, r, qp, rp = division(D, d)
            if r and qp == 3 * par_primo[0] ** 2 and (rp, r) == (1, 3):
                sols.append((D, q))
    assert sols == [(47, 11)]
    X = sols[0][0] - sols[0][1]
    a_, b_ = cifras(X)
    v = {'I': False,                                   # verbal: X es un número, no una división
         'II': len(simples(X)) == 3, 'III': len(divisores(X)) == 9 == divisor_count(X), 'IV': abs(a_ - b_) == 3}
    assert len(simples(X, con_uno=False)) == 2         # sin el 1, la II es falsa: el aviso
    return por_conjunto(EJ['377']['opciones'], {k for k, x in v.items() if x}), f'X = {X}'


@ej('378', ['el quíntuplo del producto de dos números primos', 'el triple de dos decenas.', '4 unidades del segundo orden.',
            'la mitad de 5 decenas.', 'la cuarta parte de una decena de decena.'])
def _():
    sols = [D for d in range(2, 60) for D in range(d + 1, 600)
            if division(D, d)[1] and division(D, d)[0] == 2 * 2 and division(D, d)[1] == 3 * 2 and division(D, d)[3] == 5]
    assert sols == [50] == [(6 + 5) * 4 + 6]
    D = sols[0]
    vs = [any(5 * p * s == D for p in range(2, 30) for s in range(2, 30) if isprime(p) and isprime(s)),
          3 * decenas(2) == D, 4 * 10 == D, F(decenas(5), 2) == D, F(10 * 10, 4) == D]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, f'D = {D}'


@ej('379', ['54', '33', '69', '21', '12'])
def _():
    qs = set()
    for d in range(2, 200):
        for r in range(1, d):
            rp = d - r
            if rp + 12 == r and r + 21 == d:
                qs.add(d + 15)
    rp = 33 - 12                                       # 2r′ + 12 = r′ + 33
    assert qs == {rp + 33 + 15} == {69}
    return por_valor(EJ['379']['opciones'], 69), 'r′ = 21, r = 33, d = 54'


@ej('380', ['52', '50', '60', '54', '48'])
def _():
    # tal cual se contradice: el residuo por defecto sería 6 y 5 a la vez
    tal_cual = [D for d in range(2, 60) for D in range(d + 1, 600)
                if division(D, d)[2] == 5 and division(D, d)[1] == 6 and division(D, d)[1] == division(D, d)[2]]
    assert tal_cual == []
    # leído «el residuo por exceso es igual al cociente por exceso»
    sols = [D for d in range(2, 60) for D in range(d + 1, 600)
            if division(D, d)[2] == 5 and division(D, d)[1] == 6 and division(D, d)[3] == 5]
    assert sols == [50] == [11 * 4 + 6]
    return por_valor(EJ['380']['opciones'], 50), 'r′ = 5: D = 50'


@ej('381', ['32', '30', '27', '45', '36'])
def _():
    sols = [D for d in range(2, 60) for D in range(d + 1, 600)
            if division(D, d)[0] == 7 and division(D, d)[1] == 2 and division(D, d)[3] == 2]
    assert sols == [(2 + 2) * 7 + 2]
    return por_valor(EJ['381']['opciones'], sols[0]), f'D = {sols[0]}'


@ej('382', ['Una es falsa', 'Dos son falsas', 'Tres son falsas', 'Todas son falsas', 'Todas son verdaderas'])
def _():
    v = [True,                                         # verbal: toda cifra tiene valor absoluto y relativo
         True,                                         # verbal: tres órdenes forman una clase
         all((a + b) + (a - b) == 2 * b for a, b in PARES),
         all(division(D, d)[1] + division(D, d)[3] == d for d in range(2, 30) for D in range(d + 1, 300) if D % d)]
    return por_cuenta(FF, v, falsas=True), 'la III es falsa (verbal la I y la II)'


def es_decimal_exacta(fr):
    den = F(fr).denominator
    for p in (2, 5):
        while den % p == 0:
            den //= p
    return den == 1


def lee_tres(S):
    """las cuatro afirmaciones del 383 (y del 401) sobre la fracción S"""
    a, b = S.numerator, S.denominator
    return [len([p for p in factorint(a - b)]) == 2, isprime(a + b), es_decimal_exacta(S), a < b]


@ej('383', VF)
def _():
    S = (F('-0.3') + F('0.2') * 2) / F('0.08') + (F('-0.22') + F('0.3') * F('0.4')) / (F('0.01') * -5) + F('0.125') * 7
    S2 = sympify('(-3/10 + 2/10*2)/(8/100) + (-22/100 + 3/10*4/10)/(1/100*(-5)) + 125/1000*7')
    # el 401 (el mismo cálculo con fracciones): tiene que dar lo mismo
    S401 = (F(-3, 10) + F(1, 5) * 2) / F(2, 25) + (F(-11, 50) + F(3, 10) * F(2, 5)) / (F(1, 100) * -5) + F(1, 8) * 7
    assert S == F(33, 8) == S401 and S2 == Rational(33, 8)
    return por_cuenta(VF, lee_tres(S)), f'S = {S}: {lee_tres(S)}'


@ej('384', ['84', '48', '81', '62', '18'])
def _():
    ns = [10 * t + u for t in range(1, 10) for u in range(10) if t == 2 * u and (10 * u + t) == (10 * t + u) - 36]
    assert ns == [84] == [21 * 4]                      # 9u = 36
    return por_valor(EJ['384']['opciones'], 84), '84 (invertido, 48)'


def pares_consecutivos(f):
    return {f((b - a) ** 2) for a in range(0, 200, 2) for b in [a + 2]}


@ej('385', ['múltiplo de tres', 'múltiplo de siete', 'número par primo', 'número compuesto', 'múltiplo de cinco'])
def _():
    vals = pares_consecutivos(lambda x: x - 1)
    assert vals == {2 ** 2 - 1}
    vs = [all(v % 3 == 0 for v in vals), all(v % 7 == 0 for v in vals), all(v % 2 == 0 and isprime(v) for v in vals),
          all(v > 1 and not isprime(v) for v in vals), all(v % 5 == 0 for v in vals)]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, f'{vals}'


@ej('386', ['múltiplo de 3', 'número compuesto', 'múltiplo de 7', 'múltiplo de 5', 'número par'])
def _():
    vals = pares_consecutivos(lambda x: x + 1)
    assert vals == {2 ** 2 + 1}
    vs = [all(v % 3 == 0 for v in vals), all(v > 1 and not isprime(v) for v in vals), all(v % 7 == 0 for v in vals),
          all(v % 5 == 0 for v in vals), all(v % 2 == 0 for v in vals)]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, f'{vals}'


@ej('387', ['10', '11', '12', '13', '14'])
def _():
    aes = [a for a in range(10) if (1205 + 10 * a) % 15 == 0]
    assert aes == [a for a in range(10) if (8 + a) % 3 == 0] == [1, 4, 7]
    return por_valor(EJ['387']['opciones'], sum(aes)), f'a = {aes}'


@ej('388', ['5', '4', '6', '7', '9'])
def _():
    ys = [y for x in range(1, 41) for y in [41 - x] if y > x and y == 2 * x - 1]
    assert ys == [2 * 14 - 1] and 3 * 14 - 1 == 41
    return por_valor(EJ['388']['opciones'], sum(cifras(ys[0]))), f'mayor {ys[0]}'


@ej('389', ['10', '8', '12', '13', '15'])
def _():
    ts = [t for t in range(1, 200) if F(1, 10) + F(1, t) == F(1, 6)]
    assert ts == [1 / (F(1, 6) - F(1, 10))]
    return por_valor(EJ['389']['opciones'], ts[0]), f'{ts[0]} minutos'


@ej('390', ['8', '24', '15', '17', '6'])
def _():
    ls = [25 - x for x in range(1, 25) if 25 - x == 2 * x + 1]
    assert ls == [2 * F(25 - 1, 3) + 1]
    return por_valor(EJ['390']['opciones'], ls[0]), f'{ls[0]} cm'


@ej('391', ['82', '24', '42', '28', '62'])
def _():
    ns = [10 * t + u for t in range(1, 10) for u in range(10) if F(u, t) == F(1, 2) and t == u + 2]
    assert ns == [42]
    return por_valor(EJ['391']['opciones'], 42), '42'


@ej('392', ['se adiciona 7 y se sustrae 4', 'se adiciona 14 y se sustrae 7', 'se adiciona 5 y se sustrae 3',
            'se adiciona 3 y se sustrae 5', 'no se adiciona ni se sustrae nada'])
def _():
    suma = min(k for k in range(0, 50) if (906 + k) % 11 == 0)
    resta = min(k for k in range(0, 50) if (906 - k) % 11 == 0)
    assert (suma, resta) == (11 - 906 % 11, 906 % 11) == (7, 4)
    vs = set()
    for i, t in enumerate(EJ['392']['opciones']):
        mm = re.fullmatch(r'se adiciona (\d+) y se sustrae (\d+)', t)
        if (mm and (int(mm.group(1)), int(mm.group(2))) == (suma, resta)) or (not mm and suma == resta == 0):
            vs.add(LETRAS[i])
    assert (906 + 14) % 11 and (906 - 7) % 11            # la B del material no da múltiplos de 11
    return vs, f'+{suma} o −{resta}'


@ej('393', ['cualquier número natural', 'cualquier número real', 'cero', 'uno', 'dos'])
def _():
    cands = [F(k, 4) for k in range(-80, 80)]
    ns = [n for n in cands if (2 * n - 1) - n == 1 and 2 * n - (2 * n - 1) == 1]
    assert ns == [2]
    vs = [all(n in ns for n in range(0, 20)), False, 0 in ns and len(ns) == 1, 1 in ns and len(ns) == 1, 2 in ns and len(ns) == 1]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, 'n = 2'


@ej('394', ['Igual a la unidad', 'Una fracción igual a la primitiva', 'Un quebrado impropio', 'Fracción propia', 'No está definido'])
def _():
    fr = [(a, b) for a in range(1, 40) for b in range(1, 40)]
    red = lambda a, b: (a // gcd(a, b), b // gcd(a, b))
    vs = [all(red(a, b) == (1, 1) for a, b in fr), all(F(*red(a, b)) == F(a, b) for a, b in fr),
          all(red(a, b)[0] > red(a, b)[1] for a, b in fr), all(red(a, b)[0] < red(a, b)[1] for a, b in fr), False]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, 'la misma fracción'


@ej('395', FF)
def _():
    sols = [(x, y) for x in range(1, 34) for y in range(1, x) if x + y == 34 and x - y == 4]
    assert sols == [((34 + 4) // 2, (34 - 4) // 2)]
    x, y = sols[0]
    v = [sum(cifras(x)) % 5 == 0, isprime(x) or isprime(y), y % 3 != 0, gcd(x, y) == 1]
    return por_cuenta(FF, v, falsas=True), f'{x} y {y}: {v}'


@ej('396', FF)
def _():
    P = F(876153801, 10000)
    assert P == 876153801 * F(1, 10 ** 4)
    ent, dec = '87615', '3801'
    assert F(int(ent + dec), 10 ** len(dec)) == P
    todas = [int(c) for c in ent + dec]
    pares = sum(c for c in todas if c % 2 == 0)
    impares = sum(c for c in todas if c % 2)
    orden_impar = sum(int(c) for c in ent[::-1][0::2])
    v = [pares == 2 * 10 + 2, orden_impar == 10 + 7, pares - impares == 5, 4 <= len(ent) <= 6]
    return por_cuenta(FF, v, falsas=True), f'P = {ent},{dec}: pares {pares}, orden impar {orden_impar}, impares {impares}'


@ej('397', CANT)
def _():
    # verbal: I es la potenciación (la multiplicación repite como sumando); II sí; III sí (cuánto
    # excede uno a otro); IV es la resta, no la división
    v = [False, True, True, False]
    return por_cantidad(CANT, sum(v), 4), 'verbal: II y III'


@ej('398', ['I y III son verdaderas', 'solo II es falsa.', 'solo IV es falsa', 'III y IV son verdaderas', 'II, III y IV son falsas.'])
def _():
    llave = 450 + F(50) / 10 * 5 + 25
    R = 2000 - F(1750) / llave * 100 / 10
    R2 = sympify('2000 - 1750 / (450 + 50 / 10 * 5 + 25) * 100 / 10')
    assert R == 1965 and R2 == 1965
    v = {'I': R == 5 * 10 ** 3 * F(1, 1000), 'II': R.denominator != 1 and es_decimal_exacta(R),
         'III': R % 5 == 0, 'IV': R % 3 == 0}
    falsas = {k for k, x in v.items() if not x}
    opc = [v['I'] and v['III'], falsas == {'II'}, falsas == {'IV'}, v['III'] and v['IV'], {'II', 'III', 'IV'} <= falsas]
    return {LETRAS[i] for i, x in enumerate(opc) if x}, f'{R}: falsas {sorted(falsas)}'


@ej('399', CANT)
def _():
    tri = [(a, b, c) for a in range(1, 13) for b in range(1, 13) for c in range(1, 13)]
    irred = lambda a, b: gcd(a, b) == 1
    v = [all(irred(a, b) and irred(b, c) for a, b, c in tri if gcd(gcd(a, b), c) == 1),
         all(gcd(gcd(n, n + 2), n + 4) == n + 4 for n in range(1, 99, 2)),
         all(gcd(gcd(a, b), c) == a * b * c for a, b, c in tri if gcd(a, b) == gcd(b, c) == gcd(a, c) == 1),
         True]                                         # verbal: una fracción es la división de dos enteros
    assert all(irred(a, b) and irred(b, c) for a, b, c in tri if gcd(a, b) == gcd(b, c) == gcd(a, c) == 1)  # «dos a dos»: la I valdría
    return por_cantidad(CANT, 4 - sum(v), 4), f'falsas: {[i + 1 for i, x in enumerate(v) if not x]}'


@ej('400', ['825', '872', '919', '966', '1.013'])
def _():
    sols = [(D, d) for d in range(27, 200) for D in range(d + 1, 1011)
            if D % d and division(D, d)[2] == 20 and division(D, d)[1] == 26 and D + d + division(D, d)[0] + 26 == 1011]
    d = F(1011 - 26 - 19 - 26, 19 + 1)
    assert sols == [(19 * d + 26, d)]
    return por_valor(EJ['400']['opciones'], sols[0][0]), f'd = {sols[0][1]}, D = {sols[0][0]}'


@ej('402', ['30', '35', '40', '45', '50'])
def _():
    fr = {(a, b) for a in range(1, 60) for b in range(1, 60) if gcd(a, b) == 1 and F(a, b) / F(b, a) == F(289, 529)}
    assert fr == {(17, 23)} and 17 ** 2 == 289 and 23 ** 2 == 529
    return por_valor(EJ['402']['opciones'], 17 + 23), '17/23'


@ej('403', ['una es verdadera', 'dos son verdaderas', 'tres son verdaderas', 'todas son verdaderas', 'Todas son falsas.'])
def _():
    v = [all(len({n * k for k in range(1, 500)}) == 499 for n in range(1, 40)),   # siempre aparece uno nuevo
         all(len(divisores(p)) > 2 for p in range(2, 100) if isprime(p)),
         all(n % 1 == 0 for n in range(0, 100)), all(n % n == 0 for n in range(1, 100))]
    return por_cuenta(EJ['403']['opciones'], v), f'{v}'


@ej('404', ['5', '6', '7', '8', '9'])
def _():
    ns = [n for n in range(1, 15) if divisor_count(30 ** n) == 2 * divisor_count(15 * 18 ** n)]
    ns2 = [n for n in range(1, 15) if (n + 1) ** 3 == 2 * 4 * (n + 1) ** 2]
    assert ns == ns2 == [7] and len(divisores(30 ** 2)) == 27
    return por_valor(EJ['404']['opciones'], 7), 'n = 7'


@ej('405', FF)
def _():
    N = 6006
    pr = sorted(factorint(N))
    assert prod(pr) == N and all(e == 1 for e in factorint(N).values())
    todos_primos = [p for p in range(2, pr[-1] + 1) if isprime(p)]
    comp = [k for k in divisores(N) if k > 1 and not isprime(k)]
    cuentas = []
    for con_uno in (True, False):
        s = simples(N, con_uno)
        v = [len(s) == 5, pr == todos_primos[todos_primos.index(pr[0]):todos_primos.index(pr[0]) + len(pr)],
             len(comp) == 27, isprime(sum(s))]
        cuentas.append(por_cuenta(FF, v, falsas=True))
    assert cuentas[0] == cuentas[1]                    # las dos lecturas dan la misma letra
    return cuentas[0], f'{pr}, {len(divisores(N))} divisores, {len(comp)} compuestos'


@ej('406', ['2.310', '16.170', '27.702', '277.702', '277.200'])
def _():
    paso = 110 * 21 // gcd(110, 21)
    Ms = [M for M in range(paso, 10 ** 6, paso) if (a := M // 110) and (b := M // 21)
          and a * b // gcd(a, b) == M and gcd(7 * a, 7 * b) == 840]
    assert Ms == [840 // 7 * 110 * 21] == [277200]
    return por_valor(EJ['406']['opciones'], Ms[0]), 'a = 2.520, b = 13.200'


@ej('407', ['8', '11', '14', '20', '18'])
def _():
    xs = [x for x in range(3001, 4000) if all(x % k == 11 for k in (18, 35, 42))]
    mcm = 18 * 35 // gcd(18, 35)
    mcm = mcm * 42 // gcd(mcm, 42)
    assert max(xs) == mcm * ((4000 - 11) // mcm) + 11 == 3791
    return por_valor(EJ['407']['opciones'], sum(cifras(max(xs)))), f'x = {max(xs)}'


@ej('408', ['2.058', '980', '686', '1.856', '2.158'])
def _():
    sols = [(2 * b, b, 3 * b) for b in range(1, 42) if 2 * b + b + (2 * b + b) == 42]
    assert sols == [(14, 7, 21)]
    return por_valor(EJ['408']['opciones'], prod(sols[0])), '14, 7 y 21'


@ej('409', ['70', '75', '90', '85', '65'])
def _():
    ns = [n for n in range(1, 200) if n * n == 5625]
    assert ns == [75]
    return por_valor(EJ['409']['opciones'], 75), '75'


@ej('410', ['2.000', '2.160', '2.400', '2.450', '2.500'])
def _():
    Xs = [X for X in range(100, 10000, 100) if X - 10 * (X // 100) == 2160]
    assert Xs == [F(2160 * 10, 9)]
    return por_valor(EJ['410']['opciones'], Xs[0]), f'X = {Xs[0]}'


# la clave del material, leída de su tabla (el 401 y el 405 no la tienen; el 406 marca dos)
CLAVE = dict(zip(range(370, 411), 'BABBEEBCACBBAABADCEEDCBEBAAADDCXCBCXCDABC'))
CLAVE[406] = 'CE'
VERBALES = {'377', '382', '397', '399'}
REPETIDOS = {'401': '383'}

# las categorías (las aprobó Juan, 7/12/2026), escritas aparte
CATS = {'propiedades': ['373', '382', '394', '397', '399', '403'],
        'letras': ['370', '372', '385', '386', '393'],
        'division': ['375', '376', '377', '378', '379', '380', '381', '400'],
        'divisibilidad': ['374', '387', '392', '404', '405', '406', '407'],
        'operar': ['383', '396', '398', '402'],
        'plantear': ['371', '384', '388', '389', '390', '391', '395', '408', '409', '410']}


def controla_ejercicios():
    print('\nLos ejercicios de Misceláneas de Aritmética')
    js = DATOS.read_text(encoding='utf-8')
    if '—' in js:
        mal('el archivo de datos tiene una raya (—)')
    if lista_js(js, 'VF') != VF or lista_js(js, 'FF') != FF:
        mal('VF o FF no son las opciones del material')
    cuerpo = js[js.index('const EJERCICIOS = ['):js.index('const fondoCat')]
    bloques = re.split(r'\n  \{ n:', cuerpo)[1:]
    vistos = []
    for bl in bloques:
        cod = re.search(r"cod:'([^']+)'", bl).group(1)
        nn = re.match(r"(\d+),", bl).group(1)
        vistos.append(cod)
        if cod != nn:
            mal(f'{cod}: el código no es su número')
        if cod not in EJ:
            mal(f'{cod}: no está en el verificador')
            continue
        textos, k = opciones_de(bl, js)
        if textos != EJ[cod]['opciones']:
            mal(f'{cod}: las opciones no son las del material: {textos}')
        try:
            verdaderas, detalle = EJ[cod]['resuelve']()
        except AssertionError as e:
            mal(f'{cod}: los dos caminos no coinciden ({e})')
            continue
        letra = re.search(r"letra:'([A-E])'", bl).group(1)
        if len(verdaderas) != 1:
            mal(f'{cod}: la cuenta da {sorted(verdaderas)} ({detalle})')
        elif LETRAS[k] != min(verdaderas) or letra != min(verdaderas):
            mal(f'{cod}: la cuenta da la {min(verdaderas)} ({detalle}) y el archivo marca la {LETRAS[k]}, letra {letra}')
        dudoso = re.search(r"dudoso:'([^']*)'", bl)
        clave = CLAVE[int(cod)]
        if clave != letra:
            if not dudoso:
                mal(f'{cod}: la clave del material dice {clave} y no tiene aviso')
            elif clave == 'X' and 'no trae la clave' not in dudoso.group(1):
                mal(f'{cod}: el aviso no dice que el material no trae la clave')
            elif clave != 'X' and not all(f'la {c}' in dudoso.group(1) for c in clave):
                mal(f'{cod}: el aviso no nombra la letra del material ({clave})')
        pistas = re.search(r"pistas:\[(.*?)\],\s*\n\s*letra:", bl, re.S)
        if not pistas or len(re.findall(r"'(?:[^'\\]|\\.)*'", pistas.group(1))) != 3:
            mal(f'{cod}: no tiene tres pistas')
        if not re.search(r"res:'[^']{5,}", bl):
            mal(f'{cod}: no tiene resolución')
        if f'fteM({nn})' not in bl:
            mal(f'{cod}: la fuente no dice su número')
        aviso = f' · aviso (material: {clave})' if dudoso else ''
        print(f'  {cod} {letra} {detalle}{" (verbal)" if cod in VERBALES else ""}{aviso}')
    quiero = [str(k) for k in range(370, 411) if str(k) not in REPETIDOS]
    if vistos != quiero:
        mal(f'los ejercicios no están todos, en orden y sin el repetido: {vistos}')
    rep = dict(re.findall(r"'(\d+)':'(\d+)'", js[js.index('const REPETIDOS'):js.index('const VF')]))
    if rep != REPETIDOS:
        mal(f'REPETIDOS no es el del material: {rep}')
    print(f'  {len(vistos)} proyectados; el 401 es el 383 (los dos dan 33/8)')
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
    print('\nLas categorías y sus colores')
    cats = re.findall(r"\{ id:'(\w+)', n:(\d+), nav:'[^']+', color:'(#[0-9A-F]{6})', nombreColor:'([^']+)'.*?nums:\[([^\]]+)\]", js, re.S)
    if [c[0] for c in cats] != list(CATS) or [int(c[1]) for c in cats] != list(range(1, 7)):
        mal(f'las categorías no son las seis, en orden: {[c[0] for c in cats]}')
    for cid, nn, color, nombre, nums in cats:
        lista = re.findall(r"'(\d+)'", nums)
        if lista != CATS.get(cid):
            mal(f'{cid}: sus ejercicios son {lista}')
    todos = sorted(k for v in CATS.values() for k in v)
    if todos != [str(k) for k in range(370, 411) if str(k) not in REPETIDOS]:
        mal('las categorías no tienen cada ejercicio una sola vez')
    colores = {c[0]: c[2] for c in cats}
    ids = list(colores)
    peor = min((delta_e(colores[a], colores[b]), a, b) for i, a in enumerate(ids) for b in ids[i + 1:])
    if peor[0] < 25:
        mal(f'{peor[1]} y {peor[2]} tienen colores parecidos (ΔE {peor[0]:.0f})')
    # los colores que vienen de otras clases: la misma idea, el mismo color
    otros = {'division': ('numeracion-niveles.js', "id:'division'"), 'plantear': ('ecuaciones-niveles.js', "nombre:'Plantear'")}
    for cid, (arch, marca) in otros.items():
        src = (CLASES / arch).read_text(encoding='utf-8')
        i = src.index(marca)
        de_alla = re.search(r"color:'(#[0-9A-F]{6})'", src[src.rindex('{', 0, i):]).group(1)
        if de_alla != colores.get(cid):
            mal(f'{cid}: su color no es el de {arch} ({de_alla})')
    print(f'  {", ".join(f"{c[0]} ({c[3]}): {len(CATS.get(c[0], []))}" for c in cats)}')
    print(f'  el par más parecido: {peor[1]} y {peor[2]}, ΔE {peor[0]:.0f}')


# ══════════════ las ideas de cada categoría ══════════════
def controla_ideas():
    print('\nLas cuentas de las ideas')
    q, r, qp, rp = division(47, 6)
    assert (q, r, qp, rp) == (7, 5, 8, 1) and r + rp == 6
    assert divisores(12) == [1, 2, 3, 4, 6, 12] and (2 + 1) * (1 + 1) == 6
    assert F('0.1') / F('0.08') == F(10, 8) == F('1.25')
    assert [x for x in range(50) if x + (3 * x + 2) == 50] == [12] and 3 * 12 + 2 == 38
    assert (7 + 3) + (7 - 3) == 14 == 2 * 7 and 5 - 3 == 2 and 3 - 5 == -2
    print('  47 entre 6; los divisores de 12; 0,1 ÷ 0,08; 12 y 38; 7 y 3')


# ══════════════ los autodiagnósticos ══════════════
ITEMS = {}


def item(cod, opciones):
    def deco(fn):
        ITEMS[cod] = dict(opciones=opciones, rehace=fn)
        return fn
    return deco


# I1 y F3: la afirmación falsa; elegir una verdadera es creer que no vale
AFIRMACIONES = {
    'n : n = 1, con n ≠ 0': (lambda: all(F(n, n) == 1 for n in range(1, 60)), 'creyó que el cociente de dos iguales es 0'),
    'n es múltiplo de n': (lambda: all(n % n == 0 for n in range(1, 60)), 'creyó que un número no es múltiplo de sí mismo'),
    'n · 0 = 0': (lambda: all(n * 0 == 0 for n in range(60)), 'creyó que el cero no absorbe'),
    '0 · n = 0': (lambda: all(0 * n == 0 for n in range(60)), 'creyó que el cero no absorbe'),
    'n es múltiplo de 1': (lambda: all(n % 1 == 0 for n in range(60)), 'creyó que no todo número es múltiplo de 1'),
    'a − b = b − a': (lambda: all(a - b == b - a for a, b in PARES), None),
    'a : b = b : a, con a, b ≠ 0': (lambda: all(F(a, b) == F(b, a) for a, b in PARES), None),
}


def falsa_err(textos):
    d = {}
    for t in textos:
        vale, err = AFIRMACIONES[t]
        if vale():
            d[err] = t
        else:
            assert None not in d
            d[None] = t
    return d


@item('D1-I1', ['n : n = 1, con n ≠ 0', 'n es múltiplo de n', 'a − b = b − a', 'n · 0 = 0', 'n es múltiplo de 1'])
def _():
    return falsa_err(ITEMS['D1-I1']['opciones'])


@item('D1-F3', ['0 · n = 0', 'n es múltiplo de 1', 'n : n = 1, con n ≠ 0', 'n es múltiplo de n', 'a : b = b : a, con a, b ≠ 0'])
def _():
    return falsa_err(ITEMS['D1-F3']['opciones'])


A_, B_ = Symbol('a'), Symbol('b')


def alg(t):
    """una expresión de la página, para sympy: a^2 − b^2, 3ab"""
    s = t.replace('−', '-').replace('^', '**')
    s = re.sub(r'(\d)([ab])', r'\1*\2', s)
    s = re.sub(r'([ab])([ab])', r'\1*\2', s)
    return sympify(s, locals={'a': A_, 'b': B_})


def resta_err(P, Q):
    """(P) − (Q), con Q = q1 + resto"""
    Pe, Qe = alg(P), alg(Q)
    q1 = alg(Q.split(' ')[0])
    return {None: expand(Pe - Qe), 'sumó la diferencia en lugar de restarla': expand(Pe + Qe),
            'le cambió el signo solo al primer término': expand(Pe - q1 + (Qe - q1)),
            'le cambió el signo también al primer paréntesis': expand(-Pe - Qe),
            'multiplicó en lugar de restar': expand(Pe * Qe)}


@item('D1-I2', ['2a', '0', '2b', 'a^2 − b^2', '−2a'])
def _():
    d = resta_err('a + b', 'a − b')
    # por otro camino: con números
    assert all(d[None].subs({A_: a, B_: b}) == (a + b) - (a - b) for a, b in PARES)
    return d


@item('D1-F5', ['a + 2b', '−3a − 2b', '3a + 2b', 'a', '2a^2 + 3ab + b^2'])
def _():
    d = resta_err('2a + b', 'a + b')
    assert all(d[None].subs({A_: a, B_: b}) == (2 * a + b) - (a + b) for a, b in PARES)
    return d


def exceso_err(d, qp, rp):
    Ds = [D for D in range(d + 1, 500) if D % d and division(D, d)[2:] == (qp, rp)]
    assert Ds == [d * qp - rp]
    q = qp - 1
    return {None: Ds[0], 'tomó el cociente por exceso como si fuera por defecto': d * qp + rp,
            'sumó el resto por exceso al cociente por defecto': d * q + rp, 'se olvidó del resto': d * q,
            'restó el resto por exceso del cociente por defecto': d * q - rp}


@item('D1-I3', ['58', '49', '45', '50', '41'])
def _():
    return exceso_err(9, 6, 4)


@item('D1-F1', ['53', '46', '59', '49', '52'])
def _():
    return exceso_err(7, 8, 3)


def divisores_err(N):
    e = list(factorint(N).values())
    assert len(divisores(N)) == prod(x + 1 for x in e)
    return {None: len(divisores(N)), 'multiplicó los exponentes sin sumarles 1': prod(e), 'sumó los exponentes': sum(e),
            'sumó los exponentes más 1 en lugar de multiplicarlos': sum(x + 1 for x in e),
            'no contó el 1 ni el número': len(divisores(N)) - 2}


@item('D1-I4', ['6', '12', '5', '7', '10'])
def _():
    return divisores_err(72)


@item('D1-F6', ['8', '16', '4', '18', '5'])
def _():
    return divisores_err(180)


def operar_err(a, b, c, d):
    """(a + b × c) ÷ d, con decimales"""
    a, b, d = F(a), F(b), F(d)
    assert (a + b * c) / d == sympify(f'(({a}) + ({b})*{c})/({d})')
    return {None: (a + b * c) / d, 'sumó antes de multiplicar': (a + b) * c / d,
            'multiplicó por el divisor en lugar de dividir': (a + b * c) * d,
            'dividió solo el último término': a + b * c / d, 'tomó el divisor diez veces más grande': (a + b * c) / (10 * d)}


@item('D1-I5', ['10', '0,07', '4,3', '0,7', '7'])
def _():
    return operar_err('0.3', '0.2', 2, '0.1')


@item('D1-F4', ['0,16', '4', '9', '0,4', '2'])
def _():
    return operar_err('0.5', '0.1', 3, '0.2')


def plantear_err(S, k):
    """dos números suman S y el mayor es k más que el doble del menor"""
    sols = [2 * x + k for x in range(1, S) if x + 2 * x + k == S]
    assert len(sols) == 1
    x = F(S - k, 3)
    assert sols == [2 * x + k]
    resta, olvido, al_menor = F(S + k, 3), F(S, 3), F(S - 2 * k, 3)
    return {None: sols[0], 'dio el menor': x, f'restó el {k} en lugar de sumarlo': 2 * resta - k,
            f'se olvidó del {k}': 2 * olvido, f'le sumó el {k} al menor antes de duplicarlo': 2 * (al_menor + k)}


@item('D1-I6', ['36', '15', '32', '34', '38'])
def _():
    return plantear_err(51, 6)


@item('D1-F2', ['30', '32', '14', '31', '29'])
def _():
    return plantear_err(45, 3)


def valor(t, de):
    """el texto de una opción, comparable con lo que rehace el verificador"""
    if isinstance(de, str):
        return t
    if re.fullmatch(r'−?[\d.]+(?:,\d+)?', t):
        return num(t)
    return alg(t)


def iguales(t, v):
    x = valor(t, v)
    if isinstance(v, str) or isinstance(x, F):
        return x == v
    return simplify(x - v) == 0


def opciones_diag(bloque):
    i = bloque.index('opciones:[') + 10
    out = []
    while True:
        mm = re.compile(r'\s*\{ t:').match(bloque, i)
        if not mm:
            return out
        v, j = _expr(bloque, mm.end())
        resto = re.compile(r"(?:, ok:true|, error:'([^']*)')? \},?").match(bloque, j)
        out.append((plano(v), ', ok:true' in resto.group(0), resto.group(1)))
        i = resto.end()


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
        ops = opciones_diag(bl)
        textos = [t for t, _, _ in ops]
        if textos != ITEMS[cod]['opciones']:
            mal(f'{cod}: las opciones son {textos}')
        try:
            d = ITEMS[cod]['rehace']()
        except AssertionError as e:
            mal(f'{cod}: los dos caminos no coinciden ({e})')
            continue
        buenas = [t for t, o, _ in ops if o]
        if len(buenas) != 1 or not iguales(buenas[0], d[None]):
            mal(f'{cod}: la correcta es {d[None]} y la página marca {buenas}')
        for t, o, e in ops:
            if not o and (e not in d or not iguales(t, d[e])):
                mal(f'{cod}: el error «{e}» no da «{t}» ({d.get(e)})')
        vals = [valor(t, d[None]) for t in textos]
        if any(iguales(textos[i], vals[j]) for i in range(5) for j in range(i)):
            mal(f'{cod}: hay opciones que valen lo mismo')
        norm = lambda e: re.sub(r'\b\d+\b', 'k', e)
        errores[cod] = (sorted(norm(e) for _, o, e in ops if not o), par)
    for cod, (errs, par) in errores.items():
        if cod.startswith('D1-F') and (not par or par not in errores or errores[par][0] != errs):
            mal(f'{cod}: no tiene los mismos errores que su par {par}')
    clave = lambda c: int(c[4:])
    finales = [errores[c][1] for c in sorted((c for c in errores if c.startswith('D1-F')), key=clave)]
    iniciales = [f'D1-I{i}' for i in range(1, 7)]
    if sorted(finales, key=clave) != iniciales or finales == iniciales:
        mal(f'los finales no son un par de cada inicial, en otro orden: {finales}')
    for nombre in ('inicial', 'final'):
        mm = re.search(r"porHoja:(\d+), nombre:'Autodiagnóstico " + nombre, pag)
        if not mm or mm.group(1) != '3':
            mal(f'el autodiagnóstico {nombre}: las hojas no son de a tres')
    letras = lambda pre: ''.join(LETRAS[[o for _, o, _ in opciones_diag(bloques[f'D1-{pre}{i}'][1])].index(True)] for i in range(1, 7))
    print(f'  12 ítems, cada opción rehecha; las correctas: inicial {letras("I")}, final {letras("F")}')


def controla_pagina():
    print('\nLa página, la lámina y el cursillo')
    pag = PAGINA.read_text(encoding='utf-8')
    if '—' in pag:
        mal('la página tiene una raya (—)')
    for falta in ('repaso-aritmetica.js', 'Pizarra.columnas()', "connect-src 'none'",
                  'data-diapos=".intro, .diagnostico-diapo, .teoria-diapo, .problema-diapo"',
                  'cada uno hace solo los ítems de las categorías en las que trabajó'):
        if falta not in pag:
            mal(f'a la página le falta {falta}')
    if pag.index('src="../../assets/pizarra.js"') > pag.index('src="repaso-aritmetica.js"'):
        mal('los datos se cargan antes que pizarra.js')
    controla_diag(pag)
    lam = LAMINA.read_text(encoding='utf-8')
    if '—' in lam:
        mal('la lámina tiene una raya (—)')
    for clave in ('e.letra', 'e.res', '.pistas', 'o.ok', '.dudoso'):
        if clave in lam:
            mal(f'la lámina lee {clave}: muestra algo de la clave')
    if 'repaso-aritmetica.js' not in lam or 'CATS.categorias.map(c => bloqueCat(' not in lam:
        mal('la lámina no arma los ejercicios por categoría desde los datos')
    # el cursillo: el tema enlaza la clase y la lámina, y la clase del miércoles lo nombra
    sys.path.insert(0, str(RAIZ))
    import cursillo_datos as D
    t = D.TEMAS.get('repaso-aritmetica')
    if not t or ('Ejercicios', 'cursillo/clases/repaso-aritmetica.html') not in t['clases'] \
            or not any(u == 'cursillo/clases/repaso-aritmetica-lamina.html' for _, _, u in t['ejercicios']):
        mal('cursillo_datos.py no enlaza la clase y la lámina del repaso')
    if not any('repaso-aritmetica' in c['temas'] for s in D.SEMANAS for c in s['clases']):
        mal('ninguna clase de la semana usa el repaso')
    print('  la página trae sus datos; la lámina, sin la clave; el cursillo la enlaza')


js = controla_ejercicios()
controla_categorias(js)
controla_ideas()
controla_pagina()
if fallos:
    print(f'\n{len(fallos)} problema(s).')
    sys.exit(1)
print('\nTodo en orden.')
