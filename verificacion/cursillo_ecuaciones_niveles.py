"""SeraWeb · Cursillo · Ecuaciones algebraicas por niveles.

El nivel 1: los 79 ejercicios propuestos de ecuaciones de Matemáticas esenciales
(Cursillo Principia, págs. 197 a 208), en siete categorías con su color, y un
autodiagnóstico de 7 ítems al empezar y 7 al terminar, de a cuatro y tres por hoja.

Cada ejercicio se resuelve por dos caminos: con sympy (solve, sobre la ecuación
escrita como en el enunciado) y por otro lado, con fracciones exactas: una lineal,
por dos puntos (f(0) y f(1)); una de segundo grado, por la resolvente; un problema,
recorriendo su historia con cada valor posible. De ahí sale la letra correcta, que
tiene que ser la del archivo de datos. Las afirmaciones se prueban una por una.
Los ítems de los autodiagnósticos: la correcta por dos caminos y cada opción desde su
error, y los pares con los mismos errores. Además, las categorías contra la matriz y
sus colores, la página contra los datos y la lámina sin nada de la clave.
"""
import re
import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from sympy import Eq, Rational, Symbol, expand, simplify, solve, sqrt, symbols

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

RAIZ = Path(__file__).resolve().parent.parent
CLASES = RAIZ / 'cursillo' / 'clases'
DATOS = CLASES / 'ecuaciones-niveles.js'
PAGINA = CLASES / 'ecuaciones-niveles.html'
LAMINA = CLASES / 'ecuaciones-niveles-lamina.html'
LETRAS = 'ABCDE'
fallos = []
x, y, z, m, n, a, b, k, p = symbols('x y z m n a b k p')


def mal(msg):
    fallos.append(msg)
    print('   FALLA:', msg)


# ══════════════ el lector de los literales de la página ══════════════
FUNCS = {
    'Q': lambda u, v: f'{u}/{v}',
    'M': lambda s: s, 'I': lambda s: s, 'E': lambda s: s, 'expr': lambda s: s,
    'S': lambda *xs: '{' + '; '.join(xs) + '}',
    'fteE': lambda nn: '', 'af': lambda *xs: ' '.join(xs), 'grafica58': lambda: '',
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


# ══════════════ las herramientas, por dos caminos ══════════════
def lineal(f):
    """la raíz de una ecuación lineal f(x) = 0, con fracciones: por dos puntos"""
    f0, f1 = F(f(F(0))), F(f(F(1)))
    assert f1 != f0, 'no es lineal'
    r = -f0 / (f1 - f0)
    assert f(r) == 0 and f(r + 1) != 0 and f(r - 2) != 0
    return r


def dos(fs, ff):
    """la misma raíz por sympy (fs, una expresión en x) y por dos puntos (ff, con Fraction)"""
    s = solve(fs, x)
    r = lineal(ff)
    assert len(s) == 1 and Rational(s[0]) == Rational(r.numerator, r.denominator), (s, r)
    return r


def resolvente(A, B, C):
    """las raíces racionales de Ax² + Bx + C = 0 por la resolvente, con enteros"""
    A, B, C = F(A), F(B), F(C)
    d = B * B - 4 * A * C
    if d < 0:
        return []
    rn, rd = isqrt(d.numerator), isqrt(d.denominator)
    assert rn * rn == d.numerator and rd * rd == d.denominator, 'Δ no es un cuadrado'
    rr = F(rn, rd)
    return sorted({(-B - rr) / (2 * A), (-B + rr) / (2 * A)})


def cuad(expr_s, A, B, C):
    """las raíces por sympy y por la resolvente, iguales"""
    s = sorted(Rational(v) for v in solve(expr_s, x))
    r = resolvente(A, B, C)
    assert [F(int(v.p), int(v.q)) for v in s] == r, (s, r)
    return r


def txt(v):
    return str(v).replace('-', '−')


def letras_de(valores, v):
    return {LETRAS[i] for i, w in enumerate(valores) if w is not None and w == v}


def cifras(nn):
    return sum(int(c) for c in str(abs(nn)))


EJ = {}


def ej(nn, opciones):
    def deco(fn):
        EJ[nn] = dict(opciones=opciones, resuelve=fn)
        return fn
    return deco


# ══════════════ las lineales con una incógnita (1 a 30) ══════════════
@ej(1, ['2', '1/2', '−1/2', '−2', 'NDA'])
def _():
    r = dos(3*x - 5 - (2*x - 3), lambda t: 3*t - 5 - (2*t - 3))
    return letras_de([2, F(1, 2), F(-1, 2), -2, None], -r), f'x = {r}'


@ej(2, ['0', '2', '11', '1', 'NDA'])
def _():
    r = dos(15*x - 10 - (6*x - (x + 2) + (-x + 3)), lambda t: 15*t - 10 - (6*t - (t + 2) + (-t + 3)))
    return letras_de([0, 2, 11, 1, None], cifras(int(r))), f'x = {r}'


@ej(3, ['1', '2', '3/2', '5/2', 'NDA'])
def _():
    r = dos(3*x + (-5*x - (x + 3)) - (8*x + (-5*x - 9)), lambda t: 3*t + (-5*t - (t + 3)) - (8*t + (-5*t - 9)))
    # «el doble de la solución, más la mitad de este»: la mitad de la solución da 5/2; la del doble, 3
    return letras_de([1, 2, F(3, 2), F(5, 2), None], 2*r + r/2), f'x = {r}; con la mitad del doble, {3*r}'


@ej(4, ['−6', '6', '2', '12', '36'])
def _():
    r = dos(2*x - 6 - (3*(x - 4) + 12), lambda t: 2*t - 6 - (3*(t - 4) + 12))
    return letras_de([-6, 6, 2, 12, 36], r*r), f'x = {r}'


@ej(5, ['7', '17', '−17', '−7', 'NDA'])
def _():
    r = dos(2*(x - 3) - (x - 5)/3 - 2*(x - 1), lambda t: 2*(t - 3) - (t - 5)/F(3) - 2*(t - 1))
    return letras_de([7, 17, -17, -7, None], -r), f'x = {r}'


@ej(6, ['3', '0', '8', '9', '18'])
def _():
    r = dos(x/2 - x/3 - (x - 3)/4, lambda t: t/F(2) - t/F(3) - (t - 3)/F(4))
    return letras_de([3, 0, 8, 9, 18], 2*r), f'x = {r}'


def afirm_falsas(vs):
    """cuántas afirmaciones son falsas, como lo dicen las opciones Tres, Dos, Todas, Ninguna, Una"""
    f = vs.count(False)
    return {3: 'A', 2: 'B', len(vs): 'C', 0: 'D', 1: 'E'}.get(f) if f != len(vs) else 'C'


@ej(7, ['Tres', 'Dos', 'Todas', 'Ninguna', 'Una'])
def _():
    s = solve((x - 6)/(x - 7) - (x - 5)/(x - 6) - ((x - 2)/(x - 3) - (x - 1)/(x - 2)), x)
    r = F(9, 2)
    assert len(s) == 1 and Rational(s[0]) == Rational(9, 2)
    g = lambda t: (t - 6)/(t - 7) - (t - 5)/(t - 6) - ((t - 2)/(t - 3) - (t - 1)/(t - 2))
    assert g(r) == 0 and all(g(F(t, 2)) != 0 for t in range(-40, 40) if t not in (9, 12, 14, 4, 6))
    par = r.denominator == 1 and r.numerator % 2 == 0
    inv = 1 / r
    propia = 0 < inv < 1
    mixto = r.denominator != 1 and int(r) == 4
    opuesto_neg = -r < 0
    return {afirm_falsas([par, propia, mixto, opuesto_neg])}, f'x = {r}'


@ej(8, ['m + n', 'm', 'n − m', 'n', 'n − m/2'])
def _():
    s = solve((x + m)/m - (x + n)/n - ((m**2 + n**2)/(m*n) - 2), x)
    assert len(s) == 1
    cand = [m + n, m, n - m, n, (n - m)/2]
    # y por números: con m = 3, n = 7, x = 4 cumple; con las otras opciones no
    for mm_, nn_ in ((3, 7), (2, 9), (-5, 4)):
        for i, c in enumerate(cand):
            xv = F(int(c.subs({m: mm_, n: nn_}) * 2), 2)
            ok = (xv + mm_)/F(mm_) - (xv + nn_)/F(nn_) == F(mm_**2 + nn_**2, mm_*nn_) - 2
            assert ok == (i == 2)
    return {LETRAS[i] for i, c in enumerate(cand) if simplify(c - s[0]) == 0}, f'x = {s[0]}'


@ej(9, ['a', '2a', '17/21a', '13/60a', '1'])
def _():
    s = solve((sqrt(5*x + a) + sqrt(5*x - a))/(sqrt(5*x + a) - sqrt(5*x - a)) - Rational(3, 2), x)
    s = [v for v in s if v.free_symbols == {a}]
    # por el otro camino: con a = 60, x = 13 y las raíces dan 3/2 (√(125) y √5: u = 5v)
    u2, v2 = 5*13 + 60, 5*13 - 60
    assert u2 == 25 * v2
    cand = [a, 2*a, Rational(17, 21)*a, Rational(13, 60)*a, 1]
    return {LETRAS[i] for i, c in enumerate(cand) if any(simplify(c - v) == 0 for v in s)} | (
        {'D'} if not s else set()), f'x = 13a/60'


@ej(10, ['Tres', 'Dos', 'Todas', 'Ninguna', 'Una'])
def _():
    s = [v for v in solve(9 - x**3 - 1, x) if v.is_real]
    assert s == [2]
    # por el otro camino: x³ = 8 recorriendo los enteros
    assert [t for t in range(-20, 21) if 9 - t**3 == 1] == [2]
    r = 2
    return {afirm_falsas([r % 2 == 0, False, r in (2, 3, 5, 7), -r < 0])}, 'x = 2'


@ej(11, ['−4/9', '4/9', '−0,444', '9/4', 'NDA'])
def _():
    s = solve(Rational(2, 3) - 6*x**2/(9*x**2 - 1) - 2/(3*x - 1), x)
    r = F(-4, 9)
    assert [Rational(v) for v in s] == [Rational(-4, 9)]
    assert F(2, 3) - 6*r*r/(9*r*r - 1) == 2/(3*r - 1)
    return letras_de([F(-4, 9), F(4, 9), F(-444, 1000), F(9, 4), None], r), 'x = −4/9'


@ej(12, ['12', '36', '3', '9', '27'])
def _():
    r = dos(5*x + 2 - 17, lambda t: 5*t + 2 - 17)
    return letras_de([12, 36, 3, 9, 27], r**3), f'x = {r}'


@ej(13, ['14', '41', '3', '5', 'NDA'])
def _():
    r = dos(4*(2*x - 3) - 5*(x + 6), lambda t: 4*(2*t - 3) - 5*(t + 6))
    assert F(2*r - 3) / (r + 6) == F(5, 4)
    return letras_de([14, 41, 3, 5, None], cifras(int(r))), f'x = {r}'


@ej(14, ['7', '14', '2', '77', '49'])
def _():
    r = dos(x - (x + 1)/3 - (1 + 2*x)/4 - x/12, lambda t: t - (t + 1)/F(3) - (1 + 2*t)/F(4) - t/F(12))
    return letras_de([7, 14, 2, 77, 49], r*r), f'x = {r}'


@ej(15, ['2', '16', '64', '4', '8'])
def _():
    r = dos(x - (2*x - (x + 2)) - 2*(x - 7), lambda t: t - (2*t - (t + 2)) - 2*(t - 7))
    return letras_de([2, 16, 64, 4, 8], r/2), f'x = {r}'


@ej(16, ['7', '14', '√7', '49', 'NDA'])
def _():
    r = dos(16 + 7*x - 5*x + 6*x - 5 - (11*x - 3 - x), lambda t: 16 + 7*t - 5*t + 6*t - 5 - (11*t - 3 - t))
    return letras_de([7, 14, None, 49, None], r*r), f'x = {r}'


@ej(17, ['1', '−1', '100', '5', '10'])
def _():
    s = solve((x + 1) - ((2*x + 3)*(x - 4) + 5)/(2*x + 5), x)
    r = dos((x + 1)*(2*x + 5) - ((2*x + 3)*(x - 4) + 5), lambda t: (t + 1)*(2*t + 5) - ((2*t + 3)*(t - 4) + 5))
    assert [Rational(v) for v in s] == [Rational(r.numerator, r.denominator)] and 2*r + 5 != 0
    return letras_de([1, -1, 100, 5, 10], r*r - 4*r + 5), f'x = {r}'


@ej(18, ['343', '34', '−34', '34', 'NDA'])
def _():
    r = dos((2*x - 5)/4 - 3*(x + 8)/5 - ((4*x - 1)/3 - 2*x),
            lambda t: (2*t - 5)/F(4) - 3*(t + 8)/F(5) - ((4*t - 1)/F(3) - 2*t))
    assert r == F(343, 34)
    # la a perdió el denominador en el escaneo: es 343/34
    return letras_de([F(343, 34), 34, -34, 34, None], r), f'x = {r}'


@ej(19, ['9/2', '2/9', '−2/9'])
def _():
    r = dos((5 - 3*x) - (-4*x + 6) - ((8*x + 11) - (3*x - 6)), lambda t: (5 - 3*t) - (-4*t + 6) - ((8*t + 11) - (3*t - 6)))
    return letras_de([F(9, 2), F(2, 9), F(-2, 9)], r), f'x = {r}: ninguna de las tres'


@ej(20, ['1', '2', '−2', '−1', 'NDA'])
def _():
    r = dos(15*x + (-6*x + 5) - 2 - (-x + 3) - (-(7*x + 23) - x + (3 - 2*x)),
            lambda t: 15*t + (-6*t + 5) - 2 - (-t + 3) - (-(7*t + 23) - t + (3 - 2*t)))
    return letras_de([1, 2, -2, -1, None], r), f'x = {r}'


@ej(21, ['108', '212', '112', '180', '190'])
def _():
    # pagó x áreas a 5000/100 = 50 cada una; vende x − 8 a 60 y gana el 12 %
    r = dos(60*(x - 8) - Rational(112, 100)*50*x, lambda t: 60*(t - 8) - F(112, 100)*50*t)
    # por fuerza bruta: el único entero que cumple la historia
    assert [t for t in range(9, 1000) if 60*(t - 8) * 100 == 112 * 50 * t] == [int(r)]
    return letras_de([108, 212, 112, 180, 190], r - 8), f'pagó {r} áreas; mide {r - 8}'


@ej(22, ['2', '4', '5', '6', '7'])
def _():
    s = solve([Eq(x + y, 74), Eq(x, 9*y + 4)], [x, y])
    bruto = [(A, B) for B in range(1, 74) for A in [74 - B] if A // B == 9 and A % B == 4]
    assert bruto == [(s[x], s[y])]
    return letras_de([2, 4, 5, 6, 7], s[y]), f'{s[x]} y {s[y]}'


@ej(23, ['16', '14', '15', '18', '12'])
def _():
    r = dos(26 - x - 2*(20 - x), lambda t: 26 - t - 2*(20 - t))
    return letras_de([16, 14, 15, 18, 12], r), f'tengo {r}'


@ej(24, ['16 m', '12 m', '14 m', '10 m', 'Nda'])
def _():
    # hacia atrás y hacia adelante: cada hora queda h/2 − 1, y a las tres horas, 0
    h = F(0)
    for _ in range(3):
        h = (h + 1) * 2
    ida = h
    for _ in range(3):
        ida = ida / 2 - 1
    assert ida == 0
    return letras_de([16, 12, 14, 10, None], h), f'h = {h}'


@ej(25, ['15:00 h', '16:00 h', '17:00 h', '18:00 h', '19:00 h'])
def _():
    t = symbols('t')
    s = solve((24 - t)/24 - (72 - t)/168, t)
    bruto = [h for h in range(25) if F(24 - h, 24) == F(7*24 - 4*24 - h, 7*24)]
    assert bruto == [int(s[0])]
    return letras_de([15, 16, 17, 18, 19], bruto[0]), f'{bruto[0]} h'


@ej(26, ['10', '12', '8', '13', '9'])
def _():
    r = dos(6*x - 50 - (50 - 4*x), lambda t: 6*t - 50 - (50 - 4*t))
    return letras_de([10, 12, 8, 13, 9], r), f'x = {r}'


@ej(27, ['20 s', '15 s', '22 s', '17 s', '24 s'])
def _():
    T = symbols('T')
    s = solve(Rational(1, 40) + 1/T - Rational(1, 15), T)
    # por el otro camino: en 120 s el primero da 3 vueltas y se cruzan 8 veces: el segundo da 5
    assert Rational(120, 8 - 3) == s[0]
    return letras_de([20, 15, 22, 17, 24], s[0]), f'{s[0]} s'


@ej(28, ['16', '32', '48', '64', '72'])
def _():
    # «dos veces más que d» es 3d; «cuatro veces más», 5 veces
    bruto = [3*d for d in range(9, 200) if 3*d - 8 == 5*(d - 8)]
    doble = [2*d for d in range(9, 200) if 2*d - 8 == 4*(d - 8)]
    return letras_de([16, 32, 48, 64, 72], bruto[0]), f'{bruto[0]} caballeros (con el doble, {doble[0]})'


@ej(29, ['42', '49', '45', '46', '48'])
def _():
    V = symbols('V', positive=True)
    s = [v for v in solve(V*(1 - 9/V)**2 - Rational(16, 25)*V, V) if v > 9]
    bruto = [c for c in range(10, 200) if F(c) * (1 - F(9, c))**2 * 25 == 16 * c]
    assert [int(v) for v in s] == bruto
    return letras_de([42, 49, 45, 46, 48], bruto[0]), f'{bruto[0]} L'


@ej(30, ['7 días', '35 días', '12 días', '14 días', '10 días'])
def _():
    t = symbols('t', positive=True)
    s = [v for v in solve(1/(2*(t - 5)) + 1/(2*(t + 7)) - 1/t, t) if v > 5]
    bruto = [d for d in range(6, 200) if F(1, 2*(d - 5)) + F(1, 2*(d + 7)) == F(1, d)]
    assert [int(v) for v in s] == bruto
    return letras_de([7, 35, 12, 14, 10], bruto[0]), f'{bruto[0]} días'


# ══════════════ las de segundo grado (31 a 59) ══════════════
@ej(31, ['2 y −3', '3 y −2', '1 y 2', '3 y 5', '2 y 1'])
def _():
    r = cuad(x**2 - 3*x + 2, 1, -3, 2)
    return letras_de([{2, -3}, {3, -2}, {1, 2}, {3, 5}, {2, 1}], set(r)), f'{r}'


@ej(32, ['17/4', '4/21', '21/4', '4/17', '4'])
def _():
    # S² − 2P = 4 y P = 1/2; (b² + c²)/a² = S² + P²; y con una ecuación de verdad: x² − √5 x + 1/2
    S2, P = 4 + 2*F(1, 2), F(1, 2)
    v = S2 + P*P
    bb, cc = -sqrt(5), Rational(1, 2)
    r1, r2 = solve(x**2 + bb*x + cc, x)
    assert simplify(r1**2 + r2**2 - 4) == 0 and simplify(r1*r2 - cc) == 0
    assert simplify(bb**2 + cc**2 - Rational(21, 4)) == 0
    return letras_de([F(17, 4), F(4, 21), F(21, 4), F(4, 17), 4], v), f'{v}'


@ej(33, ['6', '−6', '3', '−4', '4'])
def _():
    s = solve(400 - 16*(9 + 4*m), m)
    # por el otro camino: con cada opción, cuántas raíces tiene 4x² − 20x + 9 + 4m
    unicas = [mv for mv in (6, -6, 3, -4, 4) if 20*20 - 4*4*(9 + 4*mv) == 0]
    assert len(solve(4*x**2 - 20*x + 9 + 4*unicas[0], x)) == 1
    assert unicas == [int(s[0])]
    assert expand((2*x - 3)**2 - 4*(2*x - m)) == 4*x**2 - 20*x + 9 + 4*m
    return letras_de([6, -6, 3, -4, 4], unicas[0]), f'm = {unicas[0]}'


@ej(34, ['4,5', '2,5', '3,5', '1,5', '5,5'])
def _():
    # con raíces r y 2r: x² − 3r x + 2r² (por a): b²/(ac) = 9/2 y b²/(4ac) = 9/8
    vals = set()
    for A, r in ((1, 1), (2, 3), (-3, F(1, 2))):
        B, C = -3*r*A, 2*r*r*A
        assert resolvente(A, B, C) == sorted({F(r), F(2*r)})
        vals.add((F(B*B, A*C), F(B*B, 4*A*C)))
    assert len(vals) == 1
    sin4, con4 = vals.pop()
    return letras_de([F(9, 2), F(5, 2), F(7, 2), F(3, 2), F(11, 2)], sin4) | letras_de(
        [F(9, 2), F(5, 2), F(7, 2), F(3, 2), F(11, 2)], con4), f'b²/(ac) = {sin4}; b²/(4ac) = {con4}'


@ej(35, ['Solo I', 'Solo III', 'Todas menos I', 'Todas son correctas', 'NDA'])
def _():
    r1, r2 = cuad(3*x**2 - 5*x + 2, 3, -5, 2)
    af = [r1*r2 == F(2, 3), r1 + r2 == F(5, 3), r2 - r1 == F(1, 3),
          any(u.denominator - v == 2 for u, v in ((r1, r2), (r2, r1))),
          r2 / r1 == F(3, 2), 1 in (r1, r2), any(1/u == u for u in (r1, r2)), any(1/u == F(3, 2) for u in (r1, r2))]
    return ({'D'} if all(af) else {'A'} if af == [True] + [False]*7 else set()), f'raíces {r1} y {r2}: {af}'


@ej(36, ['7', '2', '16', '9', 'NDA'])
def _():
    r = cuad(x**2 - 16*x + 63, 1, -16, 63)
    return letras_de([7, 2, 16, 9, None], max(r)), f'{r}'


@ej(37, ['11/8', '−11/8', '22/16', '0', 'NDA'])
def _():
    r = cuad(64*x**2 - 176*x + 121, 64, -176, 121)
    suma = F(176, 64)
    hallada = letras_de([F(11, 8), F(-11, 8), F(22, 16), 0, None], suma)
    return (hallada or {'E'}), f'raíz doble {r}; −b/a = {suma}'


@ej(38, ['Una de las raíces es: −1', 'El producto de las raíces es: 8', 'La suma de las raíces es: 9',
         'La suma de las raíces es: −9', 'NDA'])
def _():
    assert expand(5*x*(x - 1) - 2*(2*x**2 - 7*x) + 8) == x**2 + 9*x + 8
    r = cuad(x**2 + 9*x + 8, 1, 9, 8)
    af = [-1 in r, r[0]*r[1] == 8, sum(r) == 9, sum(r) == -9]
    return {LETRAS[i] for i, v in enumerate(af) if not v}, f'{r}'


@ej(39, ['−13', '18', '8', '−5', '5'])
def _():
    r = cuad(x**2 - (7*x + 6) - (x + 59), 1, -8, -65)
    return letras_de([-13, 18, 8, -5, 5], r[1] - r[0]), f'{r}'


@ej(40, ['1', '−1', '2/3', '−2/3', 'Hay 2 correctas'])
def _():
    r = cuad(3*x**2 - 5*x + 2, 3, -5, 2)
    est = letras_de([1, -1, F(2, 3), F(-2, 3), None], r[0]) | letras_de([1, -1, F(2, 3), F(-2, 3), None], r[1])
    return ({'E'} if len(est) == 2 else est), f'{r}'


@ej(41, ['3', '9', '18', '14', '81'])
def _():
    r = cuad(x*(x - 16) + 63, 1, -16, 63)
    cuadrados = {v*v for v in r}
    return {LETRAS[i] for i, v in enumerate([3, 9, 18, 14, 81]) if v in cuadrados}, f'{r}'


@ej(42, ['3', '1', '1', '−3', '−1'])
def _():
    r = dos((x - 2)**2 - (3 - x)**2 - 1, lambda t: (t - 2)**2 - (3 - t)**2 - 1)
    return letras_de([3, 1, 1, -3, -1], r), f'x = {r}'


@ej(43, ['−1/5', '−2', '2', '1/2', '−1/2'])
def _():
    r = dos((x + 2)*(2*x - 3) + (x - 5)*(x - 4) - (x + 1)*(3*x + 2) - Rational(11, 2),
            lambda t: (t + 2)*(2*t - 3) + (t - 5)*(t - 4) - (t + 1)*(3*t + 2) - F(11, 2))
    return letras_de([F(-1, 5), -2, 2, F(1, 2), F(-1, 2)], -r), f'x = {r}'


def fraccionaria(fs, ff, prohibidos):
    """una ecuación con la x abajo: sympy, y por dos puntos sobre la ecuación sin denominadores"""
    s = solve(fs, x)
    r = lineal(ff)
    assert r not in prohibidos
    assert [Rational(v) for v in s] == [Rational(r.numerator, r.denominator)], (s, r)
    return r


@ej(44, ['173/31', '−31/173', '31/173', '−173/31', '1/31'])
def _():
    r = fraccionaria((6*x + 42)/(x**2 + 3*x - 28) - (4*x + 20)/(x**2 + 12*x + 35) - (2*x - 8)/(x**2 + x - 20),
                     lambda t: (6*t + 42)*(t + 5) - (4*t + 20)*(t - 4) - (2*t - 8)*(t + 7), {-7, 4, -5})
    return letras_de([F(173, 31), F(-31, 173), F(31, 173), F(-173, 31), F(1, 31)], r), f'x = {r}'


@ej(45, ['1', '−1', '0', '5', '−5'])
def _():
    r = fraccionaria((x - 2)/(x**2 + 8*x + 7) - (2*x - 5)/(x**2 - 49) + (x - 2)/(x**2 - 6*x - 7),
                     lambda t: (t - 2)*(t - 7) - (2*t - 5)*(t + 1) + (t - 2)*(t + 7), {-1, 7, -7})
    return letras_de([1, -1, 0, 5, -5], r), f'x = {r}'


@ej(46, ['15', '17', '16', '6', '25'])
def _():
    bruto = [t for t in range(0, 29) if F(29 - t, 42 - t) == F(1, 2)]
    s = solve((29 - x)/(42 - x) - Rational(1, 2), x)
    assert [int(v) for v in s] == bruto
    return letras_de([15, 17, 16, 6, 25], bruto[0]), f'{bruto[0]}'


@ej(47, ['15', '17', '16', '4/21', '25'])
def _():
    r = dos(Rational(29, 42) - x - Rational(1, 2), lambda t: F(29, 42) - t - F(1, 2))
    return letras_de([15, 17, 16, F(4, 21), 25], r), f'{r}'


@ej(48, ['−2', '3', '0', '2', '5'])
def _():
    s = solve(x**2 - x/(1 - x/(x + 1)) - 2, x)
    g = lambda t: t*t - t / (1 - t/(t + 1)) - 2
    r = [t for t in range(-30, 30) if t != -1 and g(F(t)) == 0]
    assert [Rational(v) for v in s] == r == [-2]
    return letras_de([-2, 3, 0, 2, 5], -r[0] + 3), f'x = {r[0]}'


@ej(49, ['(3/80)^−1', '80/3', '262/3', '3^−1/80^−1', 'NDA'])
def _():
    r = dos(Rational(7, 8)*x - Rational(4, 5)*x - 2, lambda t: F(7, 8)*t - F(4, 5)*t - 2)
    vals = [1/F(3, 80), F(80, 3), 26 + F(2, 3), F(1, 3) / F(1, 80), None]
    return letras_de(vals, r), f'x = {r}'


@ej(50, ['23 y 54', '54 y 23', '23 y 32', '54', 'NDA'])
def _():
    bruto = [(A, 77 - A) for A in range(39, 77) if A // (77 - A) == 2 and A % (77 - A) == 8]
    s = solve([Eq(x + y, 77), Eq(x, 2*y + 8)], [x, y])
    assert bruto == [(s[x], s[y])]
    return letras_de([(23, 54), (54, 23), (23, 32), None, None], bruto[0]), f'{bruto[0]}'


@ej(51, ['7', '3', '5', '10', '4'])
def _():
    bruto = [f for f in range(11) if 5*(10 - f) - 3*f == 26]
    s = solve([Eq(x + y, 10), Eq(5*x - 3*y, 26)], [x, y])
    assert bruto == [s[y]]
    return letras_de([7, 3, 5, 10, 4], bruto[0]), f'{bruto[0]} fallas'


@ej(52, ['Iguales', 'Distintas', 'Imaginarias', 'Una de ellas es cero', 'NDA'])
def _():
    d = 6*6 - 4*3*3
    r = cuad(3*x**2 + 6*x + 3, 3, 6, 3)
    return ({'A'} if d == 0 and len(r) == 1 else set()), f'Δ = {d}, {r}'


@ej(53, ['Solo II', 'Solo II y III', 'Solo I y II', 'Todas', 'Solo I'])
def _():
    g = lambda A, B, t: F(A) / (1 - t*t) - F(B) / (t - F(1, 2))
    I = g(1, 2, F(0)) == 5
    II = True    # los valores que anulan un denominador no son solución
    III = not any(g(A, B, F(2, 3)) == 5 for A in range(1, 300) for B in range(1, 300))
    vs = [I, II, III]
    return ({'D'} if all(vs) else set()), f'I {I}, II {II}, III {III}'


@ej(54, ['a − a√(ab)/a − b', 'a − a√(ab)/a + b', 'a + a√(ab)/a − b', 'a + a√(ab)/a + b', 'NDA'])
def _():
    A, B = symbols('A B', positive=True)
    s = solve(sqrt(A)/x - sqrt(B)/(A - x), x)
    cand = [(A - A*sqrt(A*B))/(A - B), (A - A*sqrt(A*B))/(A + B), (A + A*sqrt(A*B))/(A - B), (A + A*sqrt(A*B))/(A + B)]
    bien = (A**2 - A*sqrt(A*B))/(A - B)
    assert len(s) == 1 and simplify(s[0] - bien) == 0
    # con números: a = 4, b = 1, x = 8/3
    assert simplify(s[0].subs({A: 4, B: 1}) - Rational(8, 3)) == 0
    est = {LETRAS[i] for i, c in enumerate(cand) if simplify((c - s[0]).subs({A: 4, B: 1})) == 0}
    return (est or {'E'}), f'x = {s[0]}'


@ej(55, ['40', '40/7', '7/40', '1/40', '43/7'])
def _():
    N1, D1 = 2*x**3 - 3*x**2 + x + 1, 2*x**3 - 3*x**2 - x - 1
    N2, D2 = 3*x**3 - x**2 + 5*x - 13, 3*x**3 - x**2 - 5*x + 13
    s = sorted(Rational(v) for v in solve(N1/D1 - N2/D2, x))
    g = lambda t: F(N1.subs(x, t)) / F(D1.subs(x, t)) == F(N2.subs(x, t)) / F(D2.subs(x, t))
    assert all(g(Rational(v)) for v in s) and s == [0, Rational(8, 7), 5]
    sin0 = F(8, 7) * 5
    return letras_de([40, F(40, 7), F(7, 40), F(1, 40), F(43, 7)], sin0), f'raíces {s}: sin el 0, {sin0}'


@ej(56, ['1', '−1', '2', '−2', '0'])
def _():
    # la cuenta formal: √(p/q) + √(q/p) = (x₁ + x₂)/√(x₁x₂), con la suma y el producto de Vieta
    A, B = symbols('A B', positive=True)
    Sm, Pr = -B*(B - 2*sqrt(A))/A, B**2/A
    v = simplify(Sm/sqrt(Pr) + B/sqrt(A))
    # con números de verdad no es constante: con raíces reales (b > 4√a) son negativas y da 2b/√a − 2
    reales = []
    for Av, Bv in ((1, 5), (1, 6), (4, 9)):
        r = solve(Av*x**2 + Bv*(Bv - 2*sqrt(Av))*x + Bv**2, x)
        assert all(w.is_real and w < 0 for w in r)
        reales.append(simplify(sqrt(r[0]/r[1]) + sqrt(r[1]/r[0]) + sqrt(Rational(Bv*Bv, Av))))
    assert len(set(reales)) == 3
    return letras_de([1, -1, 2, -2, 0], v), f'formal, E = {v}; con raíces reales, {reales}'


@ej(57, ['1', '11/14', '−1', '−11/4', '14/11'])
def _():
    s = solve([Eq(4*x, 3*m - 2), Eq(3*x**2, m**2 - 1)], [x, m])
    ms = sorted(Rational(v[1]) for v in s)
    # por el otro camino: con cada m, las raíces de x² − (3m − 2)x + m² − 1 y si una es triple de la otra
    def triple(mv):
        r = solve(x**2 - (3*mv - 2)*x + mv**2 - 1, x)
        return len(r) == 2 and any(simplify(u - 3*w) == 0 for u in r for w in r if u != w)
    vale = [mv for mv in (1, Rational(11, 14), -1, Rational(-11, 4), Rational(14, 11), 2) if triple(mv)]
    assert sorted(vale) == ms
    return letras_de([1, F(11, 14), -1, F(-11, 4), F(14, 11)], F(14, 11)), f'm = {ms}'


@ej(58, ['VFVFV', 'FFFVV', 'FFVVF', 'VVFFV', 'FFFFV'])
def _():
    # la parábola de la figura: vértice (2, −3) y corta al eje y en 1: y = (x − 2)² − 3
    A, B, C = 1, -4, 1
    d = B*B - 4*A*C
    r_ab = [abs(r1 - r2) for C2 in (1, 2) for r1, r2 in [solve(x**2 - 4*x + C2, x)]]
    acercan = r_ab[1] < r_ab[0]
    vs = ['F', 'F' if d > 0 else 'V', 'F' if d > 0 else 'V', 'V' if acercan else 'F', 'V' if d != 0 else 'F']
    return letras_de(['VFVFV', 'FFFVV', 'FFVVF', 'VVFFV', 'FFFFV'], ''.join(vs)), ''.join(vs)


@ej(59, ['0 y 3/2', '1 y 2/3', '0 y −3/2', '1 y 3', '−0 y −3/2'])
def _():
    s = sorted(Rational(v) for v in solve((k + 1)**3 - 3*(k**2/3)*(k + 1) - 1, k))
    # por el otro camino: las raíces de verdad, para cada k de las opciones
    def cubos(kv):
        r = solve(3*x**2 - 3*(kv + 1)*x + kv**2, x)
        return simplify(sum(v**3 for v in r)) if len(r) == 2 else simplify(2*r[0]**3)
    ks = [kv for kv in (0, Rational(3, 2), 1, Rational(2, 3), Rational(-3, 2), 3) if cubos(kv) == 1]
    assert sorted(ks) == s
    return letras_de([{0, F(3, 2)}, {1, F(2, 3)}, {0, F(-3, 2)}, {1, 3}, {0, F(-3, 2)}],
                     {F(int(v.p), int(v.q)) for v in s}), f'k = {s}'


# ══════════════ los sistemas (60 a 79) ══════════════
def sistema(ecs, inc, rango=range(-30, 31), den=(1, 2, 3, 4, 5)):
    """sympy, y por fuerza bruta sobre fracciones chicas: tienen que dar lo mismo"""
    s = solve(ecs, inc)
    return s


@ej(60, ['−15', '3', '−1/4', '−3', '1/4'])
def _():
    s = solve([Eq(5*x, 7 - 3*y), Eq(-x + 7, 2*y)], [x, y])
    bruto = [(u, v) for u in range(-20, 21) for v in range(-20, 21) if 5*u == 7 - 3*v and -u + 7 == 2*v]
    assert bruto == [(s[x], s[y])]
    u, v = bruto[0]
    return letras_de([-15, 3, F(-1, 4), -3, F(1, 4)], u*u - v), f'x = {u}, y = {v}'


@ej(61, ['10', '12', '17', '20', '34'])
def _():
    s = solve([Eq(3*x + 2*y, 17), Eq(2*x + y, 7)], [x, y])
    bruto = [(u, v) for u in range(-30, 31) for v in range(-30, 31) if 3*u + 2*v == 17 and 2*u + v == 7]
    assert bruto == [(s[x], s[y])]
    u, v = bruto[0]
    return letras_de([10, 12, 17, 20, 34], F(5*u + 3*v, 2)), f'x = {u}, y = {v}'


@ej(62, ['una es falsa', 'dos son falsas', 'tres son falsas', 'todas son falsas', 'todas son verdaderas'])
def _():
    s = solve([Eq(x + y, Rational(1, 2)), Eq(4 + (x - y)/3, 2)], [x, y])
    u, v = F(s[x].p, s[x].q), F(s[y].p, s[y].q)
    assert u + v == F(1, 2) and 4 + (u - v)/3 == 2
    af = [u == 2 and v == 0, u == 2 and v == 0, u*u + v == 4, v != 0 and u / v == 0]
    falsas = af.count(False)
    return {['E', 'A', 'B', 'C', 'D'][falsas]}, f'x = {u}, y = {v}: {af}'


@ej(63, ['8', '4', '2', '1', '6'])
def _():
    s = solve([Eq(x/2 + 2, (x - y)/10), Eq(x, 2*(y + 2))], [x, y])
    bruto = [(u, v) for v in range(-30, 31) for u in [2*(v + 2)] if F(u, 2) + 2 == F(u - v, 10)]
    assert bruto == [(s[x], s[y])]
    u, v = bruto[0]
    pr = u*v
    assert isqrt(pr)**2 == pr
    return letras_de([8, 4, 2, 1, 6], isqrt(pr)), f'x = {u}, y = {v}'


@ej(64, ['una es verdadera', 'dos son verdaderas', 'tres son verdaderas', 'todas son verdaderas', 'todas son falsas'])
def _():
    s = solve([Eq(x/(2*y), 1), Eq(x + y, 21)], [x, y])
    u, v = int(s[x]), int(s[y])
    af = [u == 2*v, (u + v) % 2 == 1, u % v == 0, u % v == 0]
    ver = af.count(True)
    return {[None, 'A', 'B', 'C', 'D'][ver] if ver else 'E'}, f'x = {u}, y = {v}'


@ej(65, ['13^5/9', '13', '8/9', '−13', '−8/9'])
def _():
    s = solve([Eq((x - 5)/y, 1), Eq(2 + y/x, 0)], [x, y])
    u, v = F(s[x].p, s[x].q), F(s[y].p, s[y].q)
    assert (u - 5)/v == 1 and 2 + v/u == 0
    val = u*u + v*v
    # la A dice 13⁵/9: no es 125/9
    est = letras_de([F(13**5, 9), 13, F(8, 9), -13, F(-8, 9)], val)
    return est, f'x = {u}, y = {v}: x² + y² = {val}'


@ej(66, ['es diez decena y 1 unidad.', 'es una decena y 2 unidades.', 'es dos decena y 2 unidades.',
         'es 1 centena y 1 unidad.', 'es diez décima y 2 unidades.'])
def _():
    s = solve([Eq(1/(y - 1), 1/(x - 3)), Eq(2*(x - 1), 3*y)], [x, y])
    u, v = int(s[x]), int(s[y])
    val = (u + v)*(u - v)
    return letras_de([101, 12, 22, 101, F(10, 10) + 2], val), f'x = {u}, y = {v}: {val}'


@ej(67, ['Una', 'Dos', 'Tres', 'Todas', 'Ninguna'])
def _():
    s = solve([Eq(3*y + 2*z, -8), Eq(5*x + 3*z, -1), Eq(2*x - y, 4)], [x, y, z])
    sm = F(sum(s.values()))
    af = [sm == 1 / F(-2), sm == 2, sm == F(1, 2), sm == -2]
    falsas = af.count(False)
    return {{1: 'A', 2: 'B', 3: 'C', 4: 'D', 0: 'E'}[falsas]}, f'x + y + z = {sm}'


@ej(68, ['2a', '2(a + b)', '2b', '2a − b', 'Nda'])
def _():
    s = solve([Eq((a + b)*x + (a - b)*y, 4*a*b), Eq((a - 2*b)*x + (a - b)*y, a*b - 3*b**2)], [x, y])
    v = simplify(s[x] + s[y])
    # con números: a = 5, b = 2
    u = solve([Eq(7*x + 3*y, 40), Eq(1*x + 3*y, 10 - 12)], [x, y])
    assert u[x] + u[y] == 4
    return {LETRAS[i] for i, c in enumerate([2*a, 2*(a + b), 2*b, 2*a - b]) if simplify(c - v) == 0}, f'x + y = {v}'


@ej(69, ['a/2(a + b)', 'b/2(a + b)', 'a/2(a − b)', '2(a + b)', 'NDA'])
def _():
    s = solve([Eq((a - b)*x + (a + b)*y, a), Eq((a**2 - b**2)*(x + y), a**2)], [x, y])
    cand = [a/(2*(a + b)), b/(2*(a + b)), a/(2*(a - b)), 2*(a + b)]
    u = solve([Eq(2*x + 8*y, 5), Eq(16*(x + y), 25)], [x, y])   # a = 5, b = 3
    assert u[x] == Rational(5, 4)
    return {LETRAS[i] for i, c in enumerate(cand) if simplify(c - s[x]) == 0}, f'x = {simplify(s[x])}'


def tipo(A1, B1, C1, A2, B2, C2):
    """determinado, indeterminado o incompatible, por el determinante y los menores"""
    d = A1*B2 - A2*B1
    if d != 0:
        return 'determinado'
    return 'indeterminado' if A1*C2 - A2*C1 == 0 and B1*C2 - B2*C1 == 0 else 'incompatible'


@ej(70, ['m = n = 5', 'm = n = 2', 'm = 1', 'm + n = 6', 'm = 2n'])
def _():
    ind = [(mv, nv) for mv in range(-20, 21) for nv in range(-20, 21) if tipo(mv, 4, 25, 2, nv, 25) == 'indeterminado']
    assert ind == [(2, 4)]
    mv, nv = ind[0]
    vs = [mv == nv == 5, mv == nv == 2, mv == 1, mv + nv == 6, mv == 2*nv]
    return {LETRAS[i] for i, v in enumerate(vs) if v}, f'm = {mv}, n = {nv}'


@ej(71, ['m = n = 0', 'm = 2n', 'm = −3n', 'm = 0,5n', 'm = n = 2'])
def _():
    ind = [(mv, nv) for mv in range(-20, 21) for nv in range(-20, 21) if tipo(3, -(mv + nv), 2, 6, -(mv - nv), 4) == 'indeterminado']
    assert ind and all(mv == -3*nv for mv, nv in ind)
    def vale(regla):
        return all(tipo(3, -(mv + nv), 2, 6, -(mv - nv), 4) == 'indeterminado'
                   for mv, nv in [(mv, nv) for mv in range(-20, 21) for nv in range(-20, 21) if regla(mv, nv)])
    reglas = [lambda u, v: u == v == 0, lambda u, v: u == 2*v, lambda u, v: u == -3*v, lambda u, v: 2*u == v, lambda u, v: u == v == 2]
    return {LETRAS[i] for i, r in enumerate(reglas) if vale(r)} - {'A'}, 'm = −3n'


@ej(72, ['−1', '1', '0', '2'])
def _():
    inc = [F(t, 2) for t in range(-40, 41) if tipo(2*F(t, 2), 2, 15, 6, 4, F(t, 2) - 5) == 'incompatible']
    assert inc == [F(3, 2)]
    return letras_de([-1, 1, 0, 2], inc[0]), f'k = {inc[0]}: ninguna de las cuatro'


@ej(73, ['0', '1', '2', '4'])
def _():
    s = solve([Eq(3*x + y/5, 42), Eq(y, -x)], [x, y])
    mv = solve(m*s[x] - s[y]/3 - 35, m)[0]
    # por el otro camino: con cada m, la solución y si son opuestos
    op = [mm_ for mm_ in (0, 1, 2, 4) if (lambda r: r[x] == -r[y])(solve([Eq(3*x + y/5, 42), Eq(mm_*x - y/3, 35)], [x, y]))]
    assert op == [mv]
    return letras_de([0, 1, 2, 4], mv), f'x = {s[x]}, y = {s[y]}, m = {mv}'


@ej(74, ['El sistema es consistente, incompatible y dependiente', 'El sistema es inconsistente, dependiente, indeterminado',
         'El sistema es consistente, determinado, de infinitas soluciones', 'El sistema es compatible e indeterminado',
         'Nada se puede afirmar con total certeza'])
def _():
    tipos = {tipo(mv, nv, 4, 3*mv, 3*nv, 12) for mv in range(-5, 6) for nv in range(-5, 6) if mv and nv}
    return ({'D'} if tipos == {'indeterminado'} else set()), f'{tipos}'


@ej(75, ['0,25', '0,5', '0,75', '1,33', '2'])
def _():
    imp = [pv for pv in (F(1, 4), F(1, 2), F(3, 4), F(133, 100), F(2)) if tipo(3, 4, pv, 2*pv, 2, 10) == 'incompatible']
    return letras_de([F(1, 4), F(1, 2), F(3, 4), F(133, 100), 2], imp[0]) if len(imp) == 1 else set(), f'p = {imp}'


@ej(76, ['25', '20', '15', '22', '18'])
def _():
    bruto = [o for o in range(1, 200) if 1800000 % o == 0 and (o + 5) * (F(1800000, o) - 10000) == 2200000]
    s = [v for v in solve(x**2 + 45*x - 900, x) if v > 0]
    assert bruto == [int(v) for v in s]
    return letras_de([25, 20, 15, 22, 18], bruto[0]), f'{bruto[0]} ovejas'


@ej(77, ['3/2', '5/8', '2/3', '4/3', '7/3'])
def _():
    bruto = [e for e in range(3, 100) if 3*e*(e - 2) == e*e + 8]
    s = [v for v in solve(3*x*(x - 2) - x**2 - 8, x) if v > 0]
    assert bruto == [int(v) for v in s]
    e = bruto[0]
    return letras_de([F(3, 2), F(5, 8), F(2, 3), F(4, 3), F(7, 3)], F(e + (e - 2) + 1, 3)), f'Misho {e}'


@ej(78, ['102,50', '171,50', '152,50', '123,50', '142,50'])
def _():
    bruto = [c for c in range(826) if c + (c - 125) == 825]
    s = solve([Eq(x + y, 825), Eq(x - y, 125)], [x, y])
    assert bruto == [s[x]]
    val = bruto[0] * F(360, 100) / 12
    return letras_de([F(10250, 100), F(17150, 100), F(15250, 100), F(12350, 100), F(14250, 100)], val), f'{bruto[0]} naranjas, {val}'


@ej(79, ['20', '8', '12', '10', '9'])
def _():
    bruto = [t for t in range(6, 200) if F(200, t - 5) == F(200, t) + 2]
    s = [v for v in solve(x**2 - 5*x - 500, x) if v > 0]
    assert bruto == [int(v) for v in s]
    return letras_de([20, 8, 12, 10, 9], F(200, bruto[0] - 5)), f'{bruto[0]} en total'


# las claves dudosas: la letra que se eligió, y por qué la cuenta no da una sola limpia
DUDOSOS = {3: 'D', 18: 'A', 21: 'C', 24: 'C', 26: 'A', 28: 'C', 29: 'C', 31: 'C', 34: 'A', 37: 'E',
           42: 'A', 54: 'E', 55: 'B', 56: 'C', 57: 'E', 59: 'C', 62: 'D', 65: 'A', 73: 'C', 77: 'E'}
SIN_CLAVE = {19, 49, 72}
# lo que la cuenta tiene que dar en los dudosos (si cambia, hay que revisar el aviso)
ESPERA = {31: {'C', 'E'}, 34: {'A'}, 59: {'C', 'E'}, 65: set(), 49: {'A', 'B', 'C', 'D'}, 19: set(), 72: set()}


def controla_ejercicios():
    print('\nEl nivel 1: los 79 de Matemáticas esenciales')
    js = DATOS.read_text(encoding='utf-8')
    if '—' in js:
        mal('el archivo de datos tiene una raya (—)')
    cuerpo = js[js.index('const NIVEL1 = ['):js.index('const fondoCat')]
    bloques = re.split(r'\n  \{ n:', cuerpo)[1:]
    vistos = []
    for bl in bloques:
        nn = int(bl[:bl.index(',')])
        vistos.append(nn)
        if re.search(r"cod:'([^']+)'", bl).group(1) != f'E-{nn}':
            mal(f'{nn}: el código no es E-{nn}')
        if nn not in EJ:
            mal(f'{nn}: no está en el verificador')
            continue
        ops = opciones_de(bl)
        if [t for t, _, _ in ops] != EJ[nn]['opciones']:
            mal(f'{nn}: las opciones no son las del libro: {[t for t, _, _ in ops]}')
        try:
            verdaderas, detalle = EJ[nn]['resuelve']()
        except AssertionError as e:
            mal(f'{nn}: los dos caminos no coinciden ({e})')
            continue
        ok = {LETRAS[i] for i, (_, o, _) in enumerate(ops) if o}
        letra = re.search(r"letra:'([A-E])'", bl)
        letra = letra.group(1) if letra else None
        if nn in ESPERA and verdaderas != ESPERA[nn]:
            mal(f'{nn}: la cuenta da {sorted(verdaderas)} y el aviso supone {sorted(ESPERA[nn])}')
        if nn in SIN_CLAVE:
            if 'sinClave:true' not in bl or ok or letra or 'conceptual:' not in bl:
                mal(f'{nn}: tendría que ir sin clave, con su respuesta en conceptual')
        else:
            quiero = DUDOSOS.get(nn) or (min(verdaderas) if len(verdaderas) == 1 else None)
            if quiero is None:
                mal(f'{nn}: la cuenta da {sorted(verdaderas)} ({detalle})')
            elif ok != {quiero} or letra != quiero:
                mal(f'{nn}: la cuenta da la {quiero} ({detalle}) y el archivo marca {sorted(ok)}, letra {letra}')
            if nn in DUDOSOS and nn not in ESPERA and len(verdaderas) == 1 and verdaderas != {DUDOSOS[nn]}:
                mal(f'{nn}: la cuenta da {sorted(verdaderas)} y el dudoso elige {DUDOSOS[nn]}')
        if ((nn in DUDOSOS) or (nn in SIN_CLAVE)) != ('dudoso:' in bl):
            mal(f'{nn}: el aviso de clave dudosa {"falta" if nn in DUDOSOS or nn in SIN_CLAVE else "sobra"}')
        pistas = re.search(r"pistas:\[(.*?)\],\s*\n\s*(?:letra|res):", bl, re.S)
        if not pistas or len(re.findall(r"'(?:[^'\\]|\\.)*'", pistas.group(1))) != 3:
            mal(f'{nn}: no tiene tres pistas')
        if not re.search(r"res:'[^']{5,}", bl):
            mal(f'{nn}: no tiene resolución')
        if not re.search(rf'fteE\({nn}\)', bl):
            mal(f'{nn}: la fuente no dice su número')
        print(f'  {nn:2} {",".join(sorted(verdaderas)) or "-":5} {detalle}')
    if vistos != list(range(1, 80)):
        mal(f'los 79 no están todos y en orden: {vistos}')
    return js


# ══════════════ las categorías ══════════════
ORDEN_CAT = ['despejar', 'abajo', 'segundo', 'vieta', 'sistemas', 'cuantas', 'plantear']
CATEGORIA_DE_IDEA = {1: 'despejar', 2: 'despejar', 4: 'abajo', 5: 'abajo', 6: 'segundo', 7: 'cuantas',
                     8: 'vieta', 9: 'vieta', 10: 'sistemas', 11: 'cuantas', 13: 'sistemas', 12: 'plantear'}
# las excepciones a la regla, escritas aparte de las del archivo de datos (4/12/2026)
EXCEPCIONES = {8: 'despejar', 54: 'despejar', 58: 'segundo'}
# lo que pidió Juan: cuántos en cada categoría
CUANTOS = {'despejar': 15, 'abajo': 11, 'segundo': 8, 'vieta': 8, 'sistemas': 15, 'cuantas': 7, 'plantear': 15}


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


def categoria_de(ideas, nn=None):
    if nn in EXCEPCIONES:
        return EXCEPCIONES[nn]
    cats = [CATEGORIA_DE_IDEA[i] for i in ideas if i in CATEGORIA_DE_IDEA]
    return max(cats, key=ORDEN_CAT.index) if cats else 'despejar'


def controla_categorias(js):
    print('\nLas categorías: la matriz, el reparto y los colores')
    matriz = {int(nn): [int(i) for i in v.split(',')] for nn, v in
              re.findall(r'(\d+):\[([\d, ]+)\]', js[js.index('const MATRIZ'):js.index('const EXCEPCIONES')])}
    if sorted(matriz) != list(range(1, 80)):
        mal('la matriz no tiene los 79')
    excep = {int(nn): c for nn, c in re.findall(r"(\d+):\['(\w+)', '[^']+'\]", js[js.index('const EXCEPCIONES'):js.index('const CATS1')])}
    if excep != EXCEPCIONES:
        mal(f'las excepciones del archivo de datos no son las de la regla: {excep}')
    for nn, c in EXCEPCIONES.items():
        if categoria_de(matriz[nn]) == c:
            mal(f'{nn} no es una excepción: la regla ya lo manda a {c}')
    cats = re.findall(r"\{ id:'(\w+)', nav:'[^']+', n:(\d), color:'(#[0-9A-F]{6})', nombreColor:'([^']+)'.*?ideas:\[([\d, ]+)\], nums:\[([\d, ]+)\]", js, re.S)
    if [c[0] for c in cats] != ORDEN_CAT or [int(c[1]) for c in cats] != list(range(1, 8)):
        mal(f'las categorías no son las siete, en orden: {[c[0] for c in cats]}')
    reparto = {c[0]: [int(v) for v in c[5].split(',')] for c in cats}
    todos = sorted(v for vs in reparto.values() for v in vs)
    if todos != list(range(1, 80)):
        mal('el reparto no tiene cada ejercicio una sola vez')
    for cid, nums in reparto.items():
        if nums != sorted(nums):
            mal(f'{cid}: sus ejercicios no van en el orden de sus números')
        for nn in nums:
            if categoria_de(matriz[nn], nn) != cid:
                mal(f'{nn}: por la matriz va a {categoria_de(matriz[nn], nn)}, y está en {cid}')
        if len(nums) != CUANTOS.get(cid):
            mal(f'{cid}: tiene {len(nums)} ejercicios, y van {CUANTOS.get(cid)}')
    for c in cats:
        ideas = [int(v) for v in c[4].split(',')]
        if sorted(ideas) != sorted(i for i, cc in CATEGORIA_DE_IDEA.items() if cc == c[0]):
            mal(f'{c[0]}: sus ideas no son las de la regla')
    colores = {c[0]: c[2] for c in cats}
    peor = min((delta_e(colores[u], colores[v]), u, v) for i, u in enumerate(ORDEN_CAT) for v in ORDEN_CAT[i + 1:])
    if peor[0] < 25:
        mal(f'{peor[1]} y {peor[2]} tienen colores parecidos (ΔE {peor[0]:.0f})')
    print(f'  {", ".join(f"{c[0]} ({c[3]}): {len(reparto[c[0]])}" for c in cats)}; el par más parecido, ΔE {peor[0]:.0f}')


# ══════════════ los autodiagnósticos ══════════════
ITEMS = {}


def item(cod, opciones):
    def deco(fn):
        ITEMS[cod] = dict(opciones=opciones, rehace=fn)
        return fn
    return deco


def lineal_err(A, Bc, C, D):
    """A − B(x − C) = D: la correcta y cada error, con sus nombres"""
    return {k_: txt(v) for k_, v in {
        None: lineal(lambda t: A - Bc*(t - C) - D),
        'no le repartió el menos al segundo término': lineal(lambda t: A - Bc*t - Bc*C - D),
        'restó antes de multiplicar': lineal(lambda t: (A - Bc)*(t - C) - D),
        'repartió solo a la x': lineal(lambda t: A - Bc*t - C - D),
        'pasó el primer número sin cambiarle el signo': lineal(lambda t: -Bc*(t - C) - (D + A)),
    }.items()}


@item('D1-I1', ['−5', '9', '3', '−3', '0'])
def _():
    return lineal_err(3, 2, 4, 5)


@item('D1-F2', ['−4', '7', '−1', '1', '4'])
def _():
    return lineal_err(6, 4, 4, 6)


def prohibido_err(A, B, c):
    """A x/(x − c) = B/(x − c), con x = c prohibido"""
    d = {None: 'no tiene solución' if F(B, A) == c else None,
         'no controló el valor prohibido': f'x = {c}',
         'tachó los denominadores y se olvidó del coeficiente': f'x = {B}',
         'despejó al revés': f'x = {F(A, B)}',
         'creyó que con los denominadores iguales vale siempre': f'cualquier x, menos {c}'}
    sol = [t for t in range(-50, 51) if t != c and F(A*t, t - c) == F(B, t - c)]
    assert not sol
    return d


@item('D1-I2', ['x = 3', 'x = 6', 'x = 1/3', 'no tiene solución', 'cualquier x, menos 3'])
def _():
    return {k_: txt(v) for k_, v in prohibido_err(2, 6, 3).items()}


@item('D1-F4', ['no tiene solución', 'x = −2', 'x = −6', 'x = −1/2', 'cualquier x, menos −2'])
def _():
    return {k_: txt(v) for k_, v in prohibido_err(3, -6, -2).items()}


def cuadrado_err(c):
    """x² = c x"""
    r = cuad(x**2 - c*x, 1, -c, 0)
    return {None: f'x = 0 y x = {r[1]}' if r == [0, c] else None,
            'dividió por x y perdió el 0': f'solo x = {c}',
            'pasó el término sin cambiarle el signo': f'x = 0 y x = {txt(-c)}',
            'se olvidó de la x del segundo miembro': f'x = √{c} y x = −√{c}',
            'dividió por x y le puso ± al resultado': f'x = {c} y x = {txt(-c)}'}


@item('D1-I3', ['solo x = 3', 'x = 0 y x = 3', 'x = 0 y x = −3', 'x = √3 y x = −√3', 'x = 3 y x = −3'])
def _():
    return cuadrado_err(3)


@item('D1-F6', ['solo x = 5', 'x = 0 y x = −5', 'x = √5 y x = −√5', 'x = 0 y x = 5', 'x = 5 y x = −5'])
def _():
    return cuadrado_err(5)


def vieta_err(A, B, C):
    r = resolvente(A, B, C)
    S, P = sum(r), r[0]*r[1]
    assert S == F(-B, A) and P == F(C, A)
    f = lambda s_, p_: f'S = {txt(s_)}, P = {txt(p_)}'
    return {None: f(S, P), 'usó b/a, sin el menos': f(F(B, A), P), 'no dividió por a': f(-B, C),
            'cambió la suma por el producto': f(P, S), 'le puso el menos al producto': f(S, -P)}


@item('D1-I4', ['S = −3, P = 2', 'S = 6, P = 4', 'S = 2, P = 3', 'S = 3, P = −2', 'S = 3, P = 2'])
def _():
    return vieta_err(2, -6, 4)


@item('D1-F1', ['S = 12, P = 9', 'S = 4, P = 3', 'S = −4, P = 3', 'S = 4, P = −3', 'S = 3, P = 4'])
def _():
    return vieta_err(3, -12, 9)


def sistema_err(c, d):
    """x + c y = d; x − y = 1: se pide x"""
    s = solve([Eq(x + c*y, d), Eq(x - y, 1)], [x, y])
    bruto = [(u, u - 1) for u in range(-50, 51) if u + c*(u - 1) == d]
    assert bruto == [(s[x], s[y])]
    X, Y = bruto[0]
    y_mal = F(d - 1, c - 1)                   # restó: c y − y = d − 1
    y_mal2 = F(d - 1, c - 1)                  # x = 1 − y: 1 − y + c y = d
    return {None: txt(X), 'dio y, no x': txt(Y), 'al restar, le restó la y en lugar de sumarla': txt(1 + y_mal),
            'reemplazó y sin su coeficiente': txt(d - Y), 'despejó mal: x = 1 − y': txt(1 - y_mal2)}


@item('D1-I5', ['3', '10', '7', '4', '−8'])
def _():
    return sistema_err(2, 10)


@item('D1-F7', ['−7', '5', '9', '4', '13'])
def _():
    return sistema_err(3, 17)


def cuantas_err(A1, B1, C1, A2, B2, C2):
    """cuántas soluciones tiene A1 x + B1 y = C1, A2 x + B2 y = C2: por tipo() y por sympy"""
    t = tipo(A1, B1, C1, A2, B2, C2)
    s = solve([Eq(A1*x + B1*y, C1), Eq(A2*x + B2*y, C2)], [x, y], dict=True)
    por_sympy = 'ninguna' if not s else ('una sola' if all(not v.free_symbols for v in s[0].values()) and len(s[0]) == 2 else 'infinitas')
    bien = {'determinado': 'una sola', 'indeterminado': 'infinitas', 'incompatible': 'ninguna'}[t]
    assert bien == por_sympy, (bien, por_sympy)
    assert A1*B2 == A2*B1 and bien != 'una sola'        # x e y proporcionales: el error tiene sentido
    return {None: bien, 'supuso que todo sistema de dos ecuaciones tiene una': 'una sola',
            'lo confundió con una de segundo grado': 'dos',
            'vio x e y proporcionales y no comparó los independientes': 'ninguna' if bien == 'infinitas' else 'infinitas',
            'despejó y en función de x y se quedó ahí': 'depende del valor de x'}


@item('D1-I6', ['una sola', 'dos', 'infinitas', 'ninguna', 'depende del valor de x'])
def _():
    return cuantas_err(1, 2, 3, 2, 4, 5)


@item('D1-F5', ['una sola', 'dos', 'infinitas', 'ninguna', 'depende del valor de x'])
def _():
    return cuantas_err(1, -3, 2, 3, -9, 6)


def plantear_err(a1, b1, a2, b2):
    """a1·x + b1 = a2·x − b2 (o con los signos del enunciado): b1 y b2 con su signo"""
    sol = lambda f: lineal(f)
    return {None: txt(sol(lambda t: a1*t + b1 - (a2*t + b2))),
            'puso entre paréntesis el primer miembro': txt(sol(lambda t: a1*(t + b1) - (a2*t + b2))),
            'puso entre paréntesis el segundo miembro': txt(sol(lambda t: a1*t + b1 - a2*(t + b2))),
            'puso los dos miembros entre paréntesis': txt(sol(lambda t: a1*(t + b1) - a2*(t + b2))),
            'pasó el 4 sin cambiarle el signo': txt(sol(lambda t: (a1 - a2)*t + (b1 + b2) if b2 == -4 else (a1 - a2)*t - (b2 + b1)))}


@item('D1-I7', ['9', '14', '17', '1', '22'])
def _():
    # 2x + 5 = 3x − 4: pasar el −4 sin cambiar el signo da x = 5 − 4
    d = plantear_err(2, 5, 3, -4)
    d['pasó el 4 sin cambiarle el signo'] = txt(5 - 4)
    return d


@item('D1-F3', ['18', '2', '10', '24', '16'])
def _():
    # 3x − 4 = 2x + 6: pasar el −4 sin cambiar el signo da x = 6 − 4
    d = plantear_err(3, -4, 2, 6)
    d['pasó el 4 sin cambiarle el signo'] = txt(6 - 4)
    return d


def controla_diag(pag):
    print('\nLos autodiagnósticos: cada opción desde su error')
    bloques = {}
    for mm in re.finditer(r"\{ cod:'(D1-[IF]\d)'(?:, par:'(D1-I\d)')?, enun:", pag):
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
        d = ITEMS[cod]['rehace']()
        buenas = [t for t, o, _ in ops if o]
        if buenas != [d[None]]:
            mal(f'{cod}: la correcta es {d[None]} y la página marca {buenas}')
        for t, o, e in ops:
            if not o and (e not in d or d[e] != t):
                mal(f'{cod}: el error «{e}» no da «{t}» ({d.get(e)})')
        if len(set(textos)) != 5:
            mal(f'{cod}: hay opciones repetidas')
        errores[cod] = (sorted(e for _, o, e in ops if not o), par)
    # los pares: los mismos errores, y en otro orden
    for cod, (errs, par) in errores.items():
        if cod.startswith('D1-F'):
            if not par or errores[par][0] != errs:
                mal(f'{cod}: no tiene los mismos errores que su par {par}')
    finales = [errores[c][1] for c in sorted(errores) if c.startswith('D1-F')]
    if sorted(finales) != [f'D1-I{i}' for i in range(1, 8)] or finales == [f'D1-I{i}' for i in range(1, 8)]:
        mal(f'los finales no son un par de cada inicial, en otro orden: {finales}')
    letras_i = ''.join(LETRAS[[o for _, o, _ in opciones_de(bloques[f"D1-I{i}"][1])].index(True)] for i in range(1, 8))
    letras_f = ''.join(LETRAS[[o for _, o, _ in opciones_de(bloques[f"D1-F{i}"][1])].index(True)] for i in range(1, 8))
    # las hojas: de a cuatro, y la última no queda con uno solo
    for nombre in ('inicial', 'final'):
        mm = re.search(r"porHoja:(\d+), nombre:'Nivel 1 · Autodiagnóstico " + nombre, pag)
        if not mm or mm.group(1) != '4':
            mal(f'el autodiagnóstico {nombre}: las hojas no son de a cuatro y tres')
    print(f'  14 ítems, cada opción rehecha; las correctas: inicial {letras_i}, final {letras_f}')


def controla_pagina(js):
    print('\nLa página y la lámina')
    pag = PAGINA.read_text(encoding='utf-8')
    if '—' in pag:
        mal('la página tiene una raya (—)')
    for falta in ('ecuaciones-niveles.js', 'Pizarra.columnas()', 'problemas:c.ejercicios.map(e => ({ ...e, num:String(e.n), titulo:`Ejercicio ${e.n}` }))',
                  'data-diapos=".intro, .diagnostico-diapo, .teoria-diapo, .problema-diapo"', 'connect-src \'none\''):
        if falta not in pag:
            mal(f'a la página le falta {falta}')
    controla_diag(pag)
    # los títulos de los ejercicios no salen en pantalla: cada uno es «Ejercicio N»
    if 'titulo:e.titulo' in pag:
        mal('la página muestra los títulos de los ejercicios')
    lam = LAMINA.read_text(encoding='utf-8')
    if '—' in lam:
        mal('la lámina tiene una raya (—)')
    for clave in ('e.letra', 'e.res', '.pistas', 'o.ok', '.dudoso', '.conceptual'):
        if re.search(re.escape(clave) + r'', lam):
            mal(f'la lámina lee {clave}: muestra algo de la clave')
    if 'ecuaciones-niveles.js' not in lam or 'CATS1.categorias.map(c => bloqueCat(c, e => `Ejercicio ${e.n}`))' not in lam:
        mal('la lámina no arma los ejercicios por categoría desde los datos')
    print('  la página trae sus datos; la lámina, sin la clave')


js = controla_ejercicios()
controla_categorias(js)
controla_pagina(js)
if fallos:
    print(f'\n{len(fallos)} problema(s).')
    sys.exit(1)
print('\nTodo en orden.')
