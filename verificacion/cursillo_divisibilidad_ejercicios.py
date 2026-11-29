"""SeraWeb · Cursillo · Divisibilidad: la clase de ejercicios.

Fase 1: cada ejercicio de la unidad 4 de Aritmética y Álgebra (Ejercitario
3.1, Ejercitario 3.2, Cuestionario) y del ejercitario de 39 del cursillo, una
sola vez, con todas sus fuentes. Cada uno se resuelve por dos caminos:

  · a fuerza bruta: los divisores contados uno por uno, el MCD y el MCM
    buscados recorriendo, los números del enunciado recorridos todos;
  · por la teoría de la clase: la factorización y las fórmulas de la cantidad
    de divisores, MCD · MCM = A · B, N − r múltiplo común.

Se prueban las cinco opciones: la correcta tiene que ser una sola y la misma
por los dos caminos. Después se compara con la letra del solucionario (el
del 3.1 y el del 3.2, y la clave resaltada del Cuestionario); las letras solo
se comparan acá, no se citan. El ejercitario de 39 no tiene solucionario: se
compara con lo que ya resolvió verificacion/cursillo_divisibilidad.py.

Los conceptuales (verdadero o falso sobre una definición o una propiedad
general) se prueban igual, pero van aparte: en la clase se resuelven sin clave.
"""
import re
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

RAIZ = Path(__file__).resolve().parent.parent
fallos = []


def mal(m):
    fallos.append(m)
    print('   FALLA:', m)


LETRAS = 'ABCDE'


# ══════════════ a mano, sin fórmulas (como en cursillo_divisibilidad.py) ══════════════
def divisores(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def es_primo(n):
    return n > 1 and all(n % k for k in range(2, int(n ** .5) + 1))


def primos_de(n):
    return [p for p in divisores(n) if es_primo(p)]


def mcd(*xs):
    """el mayor que divide a todos, buscado de arriba hacia abajo"""
    for k in range(min(xs), 0, -1):
        if all(x % k == 0 for x in xs):
            return k


def mcm(*xs):
    """el menor múltiplo común, buscado de abajo hacia arriba"""
    k = max(xs)
    while any(k % x for x in xs):
        k += max(xs)
    return k


# ══════════════ por la teoría: la tabla de exponentes ══════════════
def factoriza(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def cant(n_o_f):
    """la cantidad de divisores con la fórmula: el producto de (exponente + 1)"""
    f = factoriza(n_o_f) if isinstance(n_o_f, int) else n_o_f
    k = 1
    for e in f.values():
        k *= e + 1
    return k


def cant_bruta(n):
    """la cantidad de divisores contada de a pares d · (n/d), sin la fórmula"""
    k, d = 0, 1
    while d * d <= n:
        if n % d == 0:
            k += 1 if d * d == n else 2
        d += 1
    return k


def arma(n):
    """los divisores de un número grande, armados uno por uno desde su factorización
    (cada combinación de potencias): no usa la fórmula de la cantidad"""
    ds = [1]
    for p, e in factoriza(n).items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)


def de_exp(f):
    n = 1
    for p, e in f.items():
        n *= p ** e
    return n


def mcd_t(a, b):
    """MCD por la tabla: el menor exponente de cada columna"""
    fa, fb = factoriza(a), factoriza(b)
    return de_exp({p: min(fa[p], fb[p]) for p in fa if p in fb})


def mcm_t(*xs):
    """MCM por la tabla: el mayor exponente de cada columna"""
    f = {}
    for x in xs:
        for p, e in factoriza(x).items():
            f[p] = max(f.get(p, 0), e)
    return de_exp(f)


def cifras(n):
    return sum(int(c) for c in str(n))


# ══════════════ cómo se elige la letra ══════════════
def por_valor(textos, v):
    """las opciones que dicen el valor v (con su punto de miles)"""
    def num(t):
        t = t.replace('.', '').replace('−', '-').strip()
        m = re.match(r'^-?\d+', t)
        return int(m.group()) if m and re.fullmatch(r'-?\d+( \w+)?', t) else None
    return {LETRAS[i] for i, t in enumerate(textos) if num(t) == v}


def conjunto(textos, verdad, piden):
    """'I y III', 'Solo IV', 'Todas': la que nombra justo las que piden"""
    quiero = {k for k, v in verdad.items() if v == (piden == 'verdaderas')}
    def lee(t):
        if t.lower() == 'todas':
            return set(verdad)
        return set(re.findall(r'\b[IVX]+\b', t))
    return {LETRAS[i] for i, t in enumerate(textos) if lee(t) == quiero}


def cuantas(textos, k):
    nombres = {'una': 1, 'dos': 2, 'tres': 3, 'cuatro': 4, 'todas': None, 'ninguna': 0, 'cero': 0}
    out = set()
    for i, t in enumerate(textos):
        n = nombres[t.lower()]
        if n == k or (n is None and t.lower() == 'todas' and k == 4):
            out.add(LETRAS[i])
    return out


# ══════════════════════════════ los ejercicios ══════════════════════════════
# cod: el del material del Poli si está ahí (E31-n, E32-n, Cu-n); si no, EC-n
# (ejercitario del cursillo). 'fuentes': todas, en el orden de la lámina.
EJ = {}


def ej(cod, fuentes, textos, sol=None, conceptual=False, nota=''):
    def deco(fn):
        EJ[cod] = dict(fuentes=fuentes, textos=textos, sol=sol, conceptual=conceptual,
                       resuelve=fn, nota=nota)
        return fn
    return deco


# ─────────────── Ejercitario 3.1 ───────────────
@ej('E31-1', ['3.1·1', 'EC·1'], ['I y III', 'Solo IV', 'II y IV', 'Solo II', 'todas'], 'C',
    conceptual=True)
def _():
    trios = [(m, n, k, t) for t in range(1, 13) for m, n, k in product(range(t, 49, t), repeat=3)]
    v1 = {'I': all((m + n + k) % t == 0 for m, n, k, t in trios),
          'II': all(max(range(t, 1000, t)) == t for t in range(1, 13)),
          'III': all(m <= n or (m - n) % t == 0 for m, n, k, t in trios),
          'IV': all(len(divisores(t)) > 1000 for t in range(1, 13))}
    # otro camino: m = t·a, n = t·b, k = t·c, y la suma y la resta sacan t factor común
    v2 = {'I': True, 'II': False, 'III': True, 'IV': False}
    return conjunto(EJ['E31-1']['textos'], v1, 'falsas'), conjunto(EJ['E31-1']['textos'], v2, 'falsas')


@ej('E31-2', ['3.1·2', 'EC·2'], ['una', 'dos', 'tres', 'todas', 'ninguna'], 'C',
    nota='el solucionario no marca la letra: deja I, III y IV falsas, que son tres')
def _():
    N = 2340
    ps = primos_de(N)
    v1 = [len(ps) == 5, len(divisores(N)) == 36, sum([1] + ps) == 20, 10 in ps]
    f = factoriza(N)
    v2 = [len(f) == 5 or sum(f.values()) == 5, cant(f) == 36, 1 + sum(f) == 20, 10 in f]
    t = EJ['E31-2']['textos']
    return cuantas(t, v1.count(False)), cuantas(t, v2.count(False))


@ej('E31-3', ['3.1·3'], ['120', '210', '200', '180', '20'], 'B')
def _():
    t = EJ['E31-3']['textos']
    c1 = [n for n in range(100, 1000) if n % 9 == 0 and int(str(n)[::-1]) % 5 == 0
          and str(n)[::-1][0] != '0' and (n // 10) % 8 == 0]
    r1 = set().union(*[por_valor(t, int(a) * int(b) * int(c)) for a, b, c in map(str, c1)])
    # otro camino: al revés termina en 5 (no en 0, sería de 2 cifras): empieza en 5; 5y ∣ 8 → y = 6;
    # 5 + 6 + z múltiplo de 9 → z = 7
    y = [y for y in range(10) if (50 + y) % 8 == 0]
    z = [z for z in range(10) if (5 + y[0] + z) % 9 == 0]
    return r1, por_valor(t, 5 * y[0] * z[0]) if len(y) == len(z) == 1 else set()


@ej('E31-4', ['3.1·4', 'EC·24'], ['5', '36', '3', '7', '6'], 'C')
def _():
    t = EJ['E31-4']['textos']
    s1 = [m for m in range(1, 10) if cant_bruta(3 ** m + 3 ** (m + 3)) - len(primos_de(3 ** m + 3 ** (m + 3))) == 33]
    # otro camino: P = 3^m · 28 = 2² · 3^m · 7, 6(m + 1) divisores, 3 primos: 6(m + 1) − 3 = 33
    s2 = [m for m in range(1, 10) if 6 * (m + 1) - 3 == 33]
    v1 = {len(primos_de(int(str(m) * 3))) for m in s1}
    v2 = {len(factoriza(111 * m)) for m in s2}
    return set().union(*[por_valor(t, v) for v in v1]), set().union(*[por_valor(t, v) for v in v2])


@ej('E31-5', ['3.1·5'], ['10', '6', '8', '5', '7'], 'C')
def _():
    t = EJ['E31-5']['textos']
    s1 = [(a, b) for a in range(1, 8) for b in range(1, 8)
          if cant_bruta(3 ** a * 5 ** b) - cant_bruta(3 ** (a - 1) * 5 ** b) == 6
          and cant_bruta(3 ** a * 5 ** b) - cant_bruta(3 ** a * 5 ** (b - 1)) == 4]
    # otro camino: (a + 1)(b + 1) − a(b + 1) = b + 1 = 6, y (a + 1)(b + 1) − (a + 1)b = a + 1 = 4
    return set().union(*[por_valor(t, a + b) for a, b in s1]), por_valor(t, (4 - 1) + (6 - 1))


@ej('E31-6', ['3.1·6', 'EC·25'], ['24', '16', '12', '36', '40'], 'D')
def _():
    t = EJ['E31-6']['textos']
    r1, r2 = set(), set()
    for x in range(1, 5):
        M = 8 ** (x + 2) - 8 ** x
        ds = arma(M)
        if len([d for d in ds if d > 1 and not es_primo(d)]) == 38:
            p = min(d for d in ds if es_primo(d))
            r1 |= por_valor(t, len([d for d in ds if d % p == 0]))
    # otro camino: M = 2^(3x) · 3² · 7, compuestos 6(3x + 1) − 4 = 38 → x = 2; M = 2 · (2⁵ · 3² · 7)
    for x in range(1, 6):
        if 6 * (3 * x + 1) - 4 == 38:
            r2 |= por_valor(t, cant({2: 3 * x - 1, 3: 2, 7: 1}))
    return r1, r2


@ej('E31-7', ['3.1·7', 'EC·33'], ['13', '6', '45', '78', '12'], 'D')
def _():
    t = EJ['E31-7']['textos']
    obj = 3 ** 12 * 5 ** 6 * 7 ** 6
    r1 = set()
    for n in range(1, 2000):
        ds = divisores(n)
        if len(ds) == 12 and sum(ds) == 624:
            pr = 1
            for d in ds:
                pr *= d
            if pr == obj:
                r1 |= por_valor(t, sum(d for d in ds if d % 7))
    # otro camino: el producto es N^(12/2) = N⁶, así que N = 3² · 5 · 7; sin el 7: (1 + 3 + 9)(1 + 5)
    return r1, por_valor(t, (1 + 3 + 9) * (1 + 5))


@ej('E31-8', ['3.1·8', 'EC·34'], ['30', '45', '55', '60', '80'], 'D')
def _():
    t = EJ['E31-8']['textos']
    v1 = {cant_bruta(mcd(6 ** (3 - a) * 2 ** (4 - a), 4 ** (a + 1) * 3 ** (a + 2))
                     * mcm(6 ** (3 - a) * 2 ** (4 - a), 4 ** (a + 1) * 3 ** (a + 2))) for a in (1, 2, 3)}
    # otro camino: MCD · MCM = M · N = 2⁹ · 3⁵, para cualquier a
    v2 = {cant({2: (3 - a) + (4 - a) + 2 * (a + 1), 3: (3 - a) + (a + 2)}) for a in (1, 2, 3)}
    return set().union(*[por_valor(t, v) for v in v1]), set().union(*[por_valor(t, v) for v in v2])


@ej('E31-9', ['3.1·9', 'EC·26', 'EC·35'], ['12', '15', '10', '5', '20'], 'D')
def _():
    t = EJ['E31-9']['textos']
    pares = [(x, y) for x in range(1, 331) for y in range(x + 1, 331)
             if mcd(x, y) == 1 and mcm(x, y) == 330 and y - x == 7]
    r1 = set().union(*[por_valor(t, mcd(y + 18, x + 40)) for x, y in pares])
    # otro camino: primos entre sí, así que x · y = 330 = 15 · 22
    pares2 = [(x, 330 // x) for x in divisores(330) if 330 // x - x == 7]
    r2 = set().union(*[por_valor(t, mcd_t(y + 18, x + 40)) for x, y in pares2])
    return r1, r2


@ej('E31-10', ['3.1·10'], ['200', '220', '400', '369', '420'], 'D',
    nota='9 también cumple (9 invitados, cero grupos); en las opciones está solo 369')
def _():
    t = EJ['E31-10']['textos']
    s1 = [n for n in range(1, 401) if n % 30 == 9 and n % 18 == 9 and n % 24 == 9]
    s2 = [9 + k * mcm_t(30, 18, 24) for k in range(0, 3) if 9 + k * mcm_t(30, 18, 24) <= 400]
    return set().union(*[por_valor(t, n) for n in s1]), set().union(*[por_valor(t, n) for n in s2])


# ─────────────── Ejercitario 3.2 ───────────────
@ej('E32-1', ['3.2·1', 'EC·27'],
    ['N y 3N poseen la misma cantidad de divisores compuestos.',
     'La cantidad de divisores primos de N es 6.',
     'La cantidad de divisores primos de 3N es 5.',
     '3N posee en total el triple de la cantidad de divisores de N',
     'N posee un divisor primo menos que 3N'], 'C')
def _():
    N = 194040
    def comp(n):
        return cant_bruta(n) - len(primos_de(n)) - 1
    v1 = [comp(N) == comp(3 * N), len(primos_de(N)) == 6, len(primos_de(3 * N)) == 5,
          cant_bruta(3 * N) == 3 * cant_bruta(N), len(primos_de(N)) == len(primos_de(3 * N)) - 1]
    f, f3 = factoriza(N), factoriza(3 * N)
    v2 = [cant(f) - len(f) == cant(f3) - len(f3), len(f) == 6, len(f3) == 5,
          cant(f3) == 3 * cant(f), len(f) == len(f3) - 1]
    return ({LETRAS[i] for i, v in enumerate(v1) if v}, {LETRAS[i] for i, v in enumerate(v2) if v})


@ej('E32-2', ['3.2·2', 'EC·28'], ['una', 'dos', 'tres', 'cuatro', 'cero'], 'B', conceptual=True)
def _():
    R = range(1, 70)
    v1 = [all(B == C or set(primos_de(B)) != set(primos_de(C)) for B in R for C in R),
          all(B % C or all(B % d == 0 for d in divisores(C)) for B in R for C in R),
          all(mcd(B, C) != 1 or mcm(B, C) == B * C for B in R for C in R),
          all(B >= C or len(divisores(B)) < len(divisores(C)) for B in R for C in R)]
    # otro camino: los contraejemplos de la teoría: 6 y 12 (I), 4 y 7 (IV)
    v2 = [set(factoriza(6)) != set(factoriza(12)), True, True, not (cant(4) > cant(7))]
    t = EJ['E32-2']['textos']
    return cuantas(t, sum(v1)), cuantas(t, sum(v2))


@ej('E32-3', ['3.2·3', 'EC·29'], ['23', '97', '29', '141', '6'], 'C')
def _():
    t = EJ['E32-3']['textos']
    r1, r2 = set(), set()
    for m in range(2, 40):
        if len(arma(9 ** m - 9 ** (m - 2))) == 550:
            pr = 1
            for d in divisores(m):
                pr *= d
            r1 |= por_valor(t, pr)
    # otro camino: 9^(m − 2) · 80 = 2⁴ · 3^(2m − 4) · 5, divisores 5 · (2m − 3) · 2 = 550 → m = 29, primo
    for m in range(3, 40):
        if 5 * (2 * m - 3) * 2 == 550:
            r2 |= por_valor(t, m if len(factoriza(m)) == 1 and m in factoriza(m) else 0)
    return r1, r2


@ej('E32-4', ['3.2·4'], ['divisor de todos los números', 'par', 'múltiplo de tres', 'primo', 'divisor de siete'],
    'B y D', nota='a = 2 es par y primo: la B y la D son verdaderas (el solucionario marca las dos)')
def _():
    def props(a):
        return [all(n % a == 0 for n in range(1, 100)), a % 2 == 0, a % 3 == 0, es_primo(a), 7 % a == 0]
    s1 = [a for a in range(10) if int(f'4{a}327') % 9 == 0]
    s2 = [a for a in range(10) if (4 + a + 3 + 2 + 7) % 9 == 0]
    r1 = {LETRAS[i] for a in s1 for i, v in enumerate(props(a)) if v}
    r2 = {LETRAS[i] for a in s2 for i, v in enumerate(props(a)) if v}
    return r1, r2


@ej('E32-5', ['3.2·5'], ['3', '1', '2', '4', '6'], 'C')
def _():
    t = EJ['E32-5']['textos']
    vals = set()
    for A in range(50, 1201, 50):
        for B in range(300, 1201, 300):        # B múltiplo de 50 y de 12
            if mcd(3 * A, 3 * B) != 150:
                continue
            for C in range(12, 601, 12):
                if mcd(4 * B, 4 * C) == 48:
                    vals.add(mcd(A, B, C))
    # otro camino: MCD(kA, kB) = k MCD(A, B): MCD(A, B) = 50 y MCD(B, C) = 12; el de los tres, MCD(50, 12)
    return set().union(*[por_valor(t, v) for v in vals]), por_valor(t, mcd_t(150 // 3, 48 // 4))


@ej('E32-6', ['3.2·6', 'EC·31'], ['6', '7', '8', '9', '10'], 'B')
def _():
    t = EJ['E32-6']['textos']
    # el MCD por el algoritmo de Euclides (números enormes), y sus divisores armados uno por uno
    s1 = [m for m in range(1, 12) if len(arma(gcd(5760 * 270 ** m, 100 * 6 ** (m + 1)))) == 297]
    # otro camino: MCD = 2^(m + 3) · 3^(m + 1) · 5², 3(m + 4)(m + 2) = 297
    s2 = [m for m in range(1, 12) if 3 * (m + 4) * (m + 2) == 297]
    return set().union(*[por_valor(t, m) for m in s1]), set().union(*[por_valor(t, m) for m in s2])


@ej('E32-7', ['3.2·7'], ['724', '737', '837', '881', '908'], 'D')
def _():
    t = EJ['E32-7']['textos']
    cand = [(n % 18, n) for n in range(1, 1000) if n % 18 == n % 32 == n % 24]
    r = max(c[0] for c in cand)
    n1 = max(n for rr, n in cand if rr == r)
    # otro camino: el resto mayor posible es 18 − 1 = 17, y N − 17 es múltiplo del MCM = 288
    n2 = max(17 + k * mcm_t(18, 32, 24) for k in range(4) if 17 + k * mcm_t(18, 32, 24) < 1000)
    return por_valor(t, n1), por_valor(t, n2)


@ej('E32-8', ['3.2·8', 'EC·30'], ['705', '715', '825', '785', '935'], 'B')
def _():
    t = EJ['E32-8']['textos']
    s1 = [n for n in range(701, 800) if n % 15 == 10 and n % 20 == 15 and n % 24 == 19]
    # otro camino: a todos les faltan 5 para el grupo siguiente: N + 5 es múltiplo de 120
    s2 = [k * mcm_t(15, 20, 24) - 5 for k in range(1, 10) if 700 < k * mcm_t(15, 20, 24) - 5 < 800]
    return set().union(*[por_valor(t, n) for n in s1]), set().union(*[por_valor(t, n) for n in s2])


@ej('E32-9', ['3.2·9'], ['5', '10', '22', '40', '20'], 'E')
def _():
    t = EJ['E32-9']['textos']
    cols = (180, 140, 120)
    mejor = min((sum(c // k for c in cols), k) for k in range(1, 121) if all(c % k == 0 for c in cols))
    return por_valor(t, mejor[1]), por_valor(t, mcd_t(mcd_t(180, 140), 120))


@ej('E32-10', ['3.2·10', 'EC·36'], ['1', '2', '4', '3', '5'], 'C')
def _():
    t = EJ['E32-10']['textos']
    r1 = set()
    for a in range(1, 8):
        for b in range(1, 8):
            M = 2 ** a * 5 ** b * 3
            ds = arma(M)
            if sum(d % 15 == 0 for d in ds) == 16 and sum(d % 20 == 0 for d in ds) == 16:
                r1 |= por_valor(t, sum(round(d ** (1 / 3)) ** 3 == d for d in ds))
    # otro camino: (a + 1)b = 16 y 2(a − 1)b = 16 → a = 3, b = 4; cúbicos: exponentes 0 o 3 en 2 y en 5
    r2 = set()
    for a in range(1, 8):
        for b in range(1, 8):
            if (a + 1) * b == 16 and 2 * (a - 1) * b == 16:
                r2 |= por_valor(t, (a // 3 + 1) * (b // 3 + 1))
    return r1, r2


# ─────────────── Cuestionario (la clave viene resaltada) ───────────────
@ej('Cu-1', ['Cu·1'], ['125', '15', '10', '30', '20'], 'D')
def _():
    t = EJ['Cu-1']['textos']
    s1 = {abs(a - b) for a in range(1, 80) for b in range(a, 80) if a * b == 3375 and mcd(a, b) == 15}
    # otro camino: a = 15p, b = 15q con p, q primos entre sí y p · q = 3.375 : 225 = 15
    s2 = {15 * abs(q - p) for p in divisores(15) for q in [15 // p] if p <= q and gcd(p, q) == 1
          and 15 * q < 80}
    return set().union(*[por_valor(t, v) for v in s1]), set().union(*[por_valor(t, v) for v in s2])


@ej('Cu-2', ['Cu·2', 'EC·32'], ['18', '27', '9', '36', '15'], 'C')
def _():
    t = EJ['Cu-2']['textos']
    s1 = [n for n in range(15, 5000, 15) if len(primos_de(n)) == 2
          and cant_bruta(27 * n) == 2 * cant_bruta(n) and cant_bruta(625 * n) == 3 * cant_bruta(n)]
    # «tres divisores simples»: el 1 y dos primos, el 3 y el 5. N = 3^a · 5^b:
    # (a + 4)(b + 1) = 2(a + 1)(b + 1) y (a + 1)(b + 5) = 3(a + 1)(b + 1)
    s2 = [3 ** a * 5 ** b for a in range(1, 9) for b in range(1, 9)
          if (a + 4) == 2 * (a + 1) and (b + 5) == 3 * (b + 1)]
    return (set().union(*[por_valor(t, cifras(n)) for n in s1]),
            set().union(*[por_valor(t, cifras(n)) for n in s2]))


@ej('Cu-3', ['Cu·3'], ['8', '9', '7', '10', '6'], 'B')
def _():
    t = EJ['Cu-3']['textos']
    return (por_valor(t, sum(1 for n in range(302, 499) if n % 4 == 0 and n % 5 == 0)),
            por_valor(t, 499 // 20 - 301 // 20))


@ej('Cu-4', ['Cu·4'], ['9', '7', '5', '6', '4'], 'C')
def _():
    t = EJ['Cu-4']['textos']
    v1 = []
    for m in range(0, 16):
        for n in range(0, 16):
            num, den = 30 ** (m + n + 2), 5 ** (2 * n + 2) * 6 ** 2
            if num % den == 0 and len(arma(num // den)) == 600:
                v1.append(m - n)
    # otro camino: N = 2^(m + n) · 3^(m + n) · 5^(m − n): (m + n + 1)² (m − n + 1) = 600
    v2 = [m - n for m in range(30) for n in range(30) if m >= n
          and (m + n + 1) ** 2 * (m - n + 1) == 600]
    return por_valor(t, max(v1)), por_valor(t, max(v2))


@ej('Cu-5', ['Cu·5'], ['74', '130', '120', '125', '90'], 'B')
def _():
    t = EJ['Cu-5']['textos']
    # a fuerza bruta: los menores con 35 y con 39 divisores, con los mismos primos
    def menor(k, primos):
        n = 2
        while True:
            if set(factoriza(n)) == primos and len(arma(n)) == k:
                return n
            n += 1
    S = {2, 3}
    A, B = menor(35, S), menor(39, S)
    AB = A * B
    r1 = por_valor(t, cant(AB) - len(factoriza(AB)) - 1)
    # otro camino: 35 = 5 · 7 → 2⁶ · 3⁴; 39 = 3 · 13 → 2¹² · 3²; A · B = 2¹⁸ · 3⁶
    r2 = por_valor(t, (18 + 1) * (6 + 1) - 2 - 1)
    if (A, B) != (2 ** 6 * 3 ** 4, 2 ** 12 * 3 ** 2):
        mal(f'Cu-5: A = {A}, B = {B}')
    return r1, r2


@ej('Cu-6', ['Cu·6'], ['40', '36', '48', '24', '20'], 'D')
def _():
    t = EJ['Cu-6']['textos']
    lado = max(k for k in range(1, 37) if 60 % k == 0 and 36 % k == 0)
    estacas = len({(x, y) for x in range(0, 61, lado) for y in range(0, 37, lado)})
    return por_valor(t, estacas), por_valor(t, (60 // mcd_t(60, 36) + 1) * (36 // mcd_t(60, 36) + 1))


@ej('Cu-7', ['Cu·7'], ['7', '49', '13', '12', '15'], 'A')
def _():
    t = EJ['Cu-7']['textos']
    lados = (150, 225, 360)
    d = max(k for k in range(1, 151) if all(l % k == 0 for l in lados))
    arboles = len({(i, x) for i, l in enumerate(lados) for x in range(0, l, d)})   # en el perímetro cerrado
    return por_valor(t, arboles // 7 if arboles % 7 == 0 else -1), por_valor(t, sum(lados) // mcd_t(mcd_t(150, 225), 360) // 7)


@ej('Cu-8', ['Cu·8'], ['92', '90', '94', '98', '100'], 'A')
def _():
    t = EJ['Cu-8']['textos']
    s1 = sum(a for a in range(1, 30) if mcd(a, 20) == 4)
    # otro camino: 20 = 4 · 5, así que MCD(4k, 20) = 4 · MCD(k, 5): k no es múltiplo de 5
    s2 = sum(4 * k for k in range(1, 8) if k % 5)
    return por_valor(t, s1), por_valor(t, s2)


@ej('Cu-9', ['Cu·9'], ['6', '40', '15', '30', '90'], 'B')
def _():
    t = EJ['Cu-9']['textos']
    s1 = [k for k in range(1, 200) if mcd(210 * k, 300 * k, 420 * k) == 1200]
    return set().union(*[por_valor(t, k) for k in s1]), por_valor(t, 1200 // mcd_t(mcd_t(210, 300), 420))


@ej('Cu-10', ['Cu·10'], ['72', '3', '7', '5', '31'], 'C',
    nota='la clave 7 sale solo si cada camión carga a la ida y a la vuelta, y se cuentan las veces '
         'que salieron juntos sin la primera; el enunciado dice que llevan carga de Asunción a Pilar')
def _():
    t = EJ['Cu-10']['textos']
    # a fuerza bruta, día por día: el primero sale cada 16 + 2 días, el segundo cada 21 + 3
    def simula(carga_ida_y_vuelta):
        tot, juntos, dia, salidas = F(0), 0, 0, 0
        while tot < 217:
            s1, s2 = dia % 18 == 0, dia % 24 == 0
            k = 2 if carga_ida_y_vuelta else 1
            if s1:
                tot += 2 * k
                salidas += 1
            if s2:
                tot += F(5, 2) * k
                salidas += 1
            if s1 and s2:
                juntos += 1
            dia += 1
        return tot, juntos, salidas
    r1 = set()
    for k in (False, True):
        tot, juntos, salidas = simula(k)
        if tot == 217:
            # «las veces que salieron (juntos)»: con la primera, o después de la primera
            r1 |= por_valor(t, juntos) | por_valor(t, juntos - 1)
    # otro camino: en cada MCM(18, 24) = 72 días, el primero sale 4 veces y el segundo 3
    por_ciclo = 4 * 2 + 3 * F(5, 2)
    r2 = set()
    for k in (1, 2):
        if F(217) / (por_ciclo * k) == int(F(217) / (por_ciclo * k)):
            r2 |= por_valor(t, int(F(217) / (por_ciclo * k)))
    return r1, r2


# ─────────────── el ejercitario de 39 del cursillo (los que no están en el Poli) ───────────────
@ej('EC-3', ['EC·3'], ['0', '8', '−8', '4', 'NDA'])
def _():
    t = EJ['EC-3']['textos']
    s = [m * n + p * q for m, n, p, q in product(range(8), repeat=4)
         if 7 ** m * 5 ** n * 3 ** p * 2 ** q == 8100]
    f = factoriza(8100)
    return set().union(*[por_valor(t, v) for v in s]), por_valor(t, f.get(7, 0) * f[5] + f[3] * f[2])


@ej('EC-4', ['EC·4'], ['I y II', 'II y IV', 'III y IV', 'I y IV', 'Todas'], conceptual=True,
    nota='la II habla de números concretos; las otras tres, de definiciones')
def _():
    t = EJ['EC-4']['textos']
    PR = [p for p in range(2, 200) if es_primo(p)]
    v1 = {'I': all(len(divisores(p)) == 1 for p in PR),
          'II': all(es_primo(n) and n % 2 for n in (3, 15, 21, 29)),
          'III': all(len([m for m in range(1, 10000) if m % n == 0]) < 50 for n in range(1, 20)),
          'IV': all(n % 4 == 0 for n in range(2, 200, 2))}
    v2 = {'I': False, 'II': 15 % 3 != 0, 'III': False, 'IV': 6 % 4 == 0}
    return conjunto(t, v1, 'falsas'), conjunto(t, v2, 'falsas')


@ej('EC-5', ['EC·5'], ['6', '5', '4', '3', 'NDA'])
def _():
    t = EJ['EC-5']['textos']
    s = [a * b - c * d for a, b, c, d in product(range(10), repeat=4)
         if 2 ** a * 3 ** b * 5 ** c * 7 ** d == 540]
    f = factoriza(540)
    return set().union(*[por_valor(t, v) for v in s]), por_valor(t, f[2] * f[3] - f[5] * f.get(7, 0))


@ej('EC-6', ['EC·6'], ['I, III, V y VI', 'II, III, V y VI', 'I, IV, V y VI', 'III, IV, V y VI',
                       'II, III, IV y VI'], conceptual=True)
def _():
    t = EJ['EC-6']['textos']
    N = range(1, 121)
    v1 = {'I': all(min(m for m in range(1, 500) if m % n == 0) == 1 for n in range(1, 30)),
          'II': all(A % B or B in divisores(A) for A in N for B in N),
          'III': all(n % d == 0 for n in N for d in divisores(n)),
          'IV': all(n == 2 or not es_primo(n) for n in range(2, 300, 2)),
          'V': all(es_primo(n) for n in range(3, 300, 2)),
          'VI': [n for n in range(1, 300) if n % 2 == 0 and es_primo(n)] == [2]}
    v2 = {'I': 7 % 1 != 0, 'II': True, 'III': True, 'IV': True, 'V': es_primo(9), 'VI': True}
    return conjunto(t, v1, 'verdaderas'), conjunto(t, v2, 'verdaderas')


@ej('EC-7', ['EC·7'], ['I, II y III', 'II, III y IV', 'III y IV', 'I, III y IV', 'Solo II'], conceptual=True,
    nota='la IV habla de 5, 7 y 18; las otras tres, de los criterios')
def _():
    t = EJ['EC-7']['textos']
    v1 = {'I': all((n % 10 == 0) == (str(n)[-1] == '0') for n in range(1, 5000)),
          'II': all((n % 10 == 0 or n % 2 == 1) == (n % 2 == 0) for n in range(1, 5000)),
          'III': all((n % 3 == 0) == (cifras(n) % 3 == 0) for n in range(1, 5000)),
          'IV': all(gcd(a, b) == 1 for a, b in combinations((5, 7, 18), 2))}
    v2 = {'I': True, 'II': 3 % 2 == 0, 'III': True, 'IV': mcd_t(18, 5) == mcd_t(18, 7) == mcd_t(5, 7) == 1}
    return conjunto(t, v1, 'falsas'), conjunto(t, v2, 'falsas')


@ej('EC-8', ['EC·8'], ['3', '4', '5', '6', 'NDA'])
def _():
    t = EJ['EC-8']['textos']
    s1 = [n for n in range(1, 10) if len(arma(15 * 18 ** n)) == 144]
    # otro camino: 15 · 18ⁿ = 2ⁿ · 3^(2n + 1) · 5: (n + 1)(2n + 2) · 2 = 4(n + 1)² = 144
    s2 = [n for n in range(1, 10) if 4 * (n + 1) ** 2 == 144]
    return set().union(*[por_valor(t, n) for n in s1]), set().union(*[por_valor(t, n) for n in s2])


@ej('EC-9', ['EC·9'], ['El doble de 6', 'El séxtuplo de 2', 'Triple de 4', 'Suma de 10 y 2', 'TLA'],
    nota='A, B, C y D valen las cuatro 12: la correcta es «todas las anteriores»')
def _():
    sol = [s for s in product(range(8), repeat=3) if 2 ** s[0] * 5 ** s[1] * 9 ** s[2] == 8100]
    a, b, d = sol[0]
    v1 = F(mcm(a, 3 * b, 4 * d), mcd(5 * b, 7 * d))
    f = factoriza(8100)
    a2, b2, d2 = f[2], f[5], f[3] // 2
    v2 = F(mcm_t(a2, 3 * b2, 4 * d2), mcd_t(5 * b2, 7 * d2))
    def letra(v):
        cada = [v == 12, v == 12, v == 12, v == 12]
        return {'E'} if all(cada) else {LETRAS[i] for i, c in enumerate(cada) if c}
    return letra(v1) if len(sol) == 1 else set(), letra(v2)


@ej('EC-10', ['EC·10'], ['12 m', '6 m', '24 m', '2 m', 'NDA'])
def _():
    t = EJ['EC-10']['textos']
    p = max(k for k in range(1, 37) if 36 % k == 0 and 48 % k == 0)
    # «la longitud de cada pedazo es el doble de»: la opción es la mitad del pedazo
    return por_valor(t, p // 2), por_valor(t, mcd_t(36, 48) // 2)


@ej('EC-11', ['EC·11'], [
    'Para que dos números sean primos entre sí, necesariamente deben ser primos absolutos.',
    'Si dos o más números son primos dos a dos, el m.c.m. es su producto.',
    'El número 2 es el único número par primo.',
    'Todo número compuesto tiene por lo menos tres divisores.',
    'Si dos o más números son primos dos a dos, necesariamente son primos entre sí.'], conceptual=True)
def _():
    R = range(1, 30)
    v1 = [all(mcd(x, y) != 1 or (es_primo(x) and es_primo(y)) for x in R for y in R),
          all(mcm(x, y, z) == x * y * z for x, y, z in product(R, repeat=3)
              if mcd(x, y) == mcd(y, z) == mcd(x, z) == 1),
          [n for n in range(1, 300) if n % 2 == 0 and es_primo(n)] == [2],
          all(len(divisores(n)) >= 3 for n in range(4, 300) if not es_primo(n)),
          all(mcd(x, y, z) == 1 for x, y, z in product(R, repeat=3) if mcd(x, y) == mcd(y, z) == mcd(x, z) == 1)]
    v2 = [mcd_t(8, 9) != 1, True, True, True, True]            # 8 y 9: primos entre sí, ninguno primo
    return ({LETRAS[i] for i, v in enumerate(v1) if not v}, {LETRAS[i] for i, v in enumerate(v2) if not v})


@ej('EC-12', ['EC·12'], ['Todas', 'Ninguna', '4', '3', '2'], conceptual=True,
    nota='la V habla de un «suborden», que no está definido; y la IV es falsa en la división entera '
         '(3 entre 5 da cociente 0) y verdadera en la exacta')
def _():
    t = EJ['EC-12']['textos']
    R = range(1, 40)
    I = all(gcd(x ** a, y ** b) == 1 for x in R for y in R if gcd(x, y) == 1 for a in (1, 2, 3) for b in (1, 2, 3))
    II = all(n % p == 0 or gcd(p, n) == 1 for p in R if es_primo(p) for n in R)
    III = False
    IV_entera = all(D // d != 0 or D == 0 for D in range(0, 40) for d in range(1, 40))
    IV_exacta = all(D == 0 for D in range(0, 40) for d in range(1, 40) if D % d == 0 and D // d == 0)
    def n_ver(IV, V):
        return [I, II, III, IV, V].count(True)
    def letra(k):
        return {'A'} if k == 5 else {'B'} if k == 0 else por_valor(t, k)
    # cada lectura de la IV y de la V da otra cuenta
    lecturas = {letra(n_ver(IV, V)).pop() for IV in (IV_entera, IV_exacta) for V in (True, False)
                if letra(n_ver(IV, V))}
    return lecturas, lecturas


@ej('EC-13', ['EC·13'], ['No es divisor del resto.', 'También es divisor del resto.', 'El resto es igual a uno.',
                         'El resto es siempre negativo.', 'No está definido.'], conceptual=True)
def _():
    casos = [(D, d, k) for D in range(1, 150) for d in range(1, 40) for k in range(1, 15)
             if D % k == 0 and d % k == 0]
    v1 = [any((D % d) % k for D, d, k in casos), all((D % d) % k == 0 for D, d, k in casos),
          all(D % d == 1 for D, d, k in casos), all(D % d < 0 for D, d, k in casos), False]
    # otro camino: r = D − q · d, y k divide a D y a q · d
    v2 = [False, True, False, False, False]
    return ({LETRAS[i] for i, v in enumerate(v1) if v}, {LETRAS[i] for i, v in enumerate(v2) if v})


@ej('EC-14', ['EC·14'], ['2.650', '265', '256', '26.500', 'NDA'])
def _():
    t = EJ['EC-14']['textos']
    cajas = (1600, 2000, 3392)
    k = max(b for b in range(1, 1601) if all(c % b == 0 for c in cajas))
    k2 = mcd_t(mcd_t(1600, 2000), 3392)
    return por_valor(t, mcm(*[c // k for c in cajas])), por_valor(t, mcm_t(*[c // k2 for c in cajas]))


@ej('EC-15', ['EC·15'], ['225', '262', '325', '250', '350'],
    nota='ambiguo: «la mayor cantidad de billetes» puede ser el rollo más grande (325) o el total '
         '(812, que no está); y si es el menor número de billetes, 225 y 262 son los otros rollos')
def _():
    t = EJ['EC-15']['textos']
    rollos = (4500, 5240, 6500)
    b = max(k for k in range(1, 4501) if all(r % k == 0 for r in rollos))
    b2 = mcd_t(mcd_t(4500, 5240), 6500)
    return por_valor(t, max(r // b for r in rollos)), por_valor(t, 6500 // b2)


@ej('EC-16', ['EC·16'], ['Solo I', 'Solo II', 'Solo III', 'I y II', 'II y III'])
def _():
    t = EJ['EC-16']['textos']
    nums = {'I': 17820, 'II': 11880, 'III': 17560}
    v1 = {k: all(v % d == 0 for d in (2, 3, 4, 5, 6, 9, 11)) for k, v in nums.items()}
    v2 = {k: v % mcm_t(4, 9, 5, 11) == 0 for k, v in nums.items()}
    return conjunto(t, v1, 'verdaderas'), conjunto(t, v2, 'verdaderas')


@ej('EC-17', ['EC·17'], ['127', '144', '135', '129', '162'],
    nota='entre 120 y 140 hay dos múltiplos de 9, 126 y 135; en las opciones está solo 135')
def _():
    t = EJ['EC-17']['textos']
    s1 = [n for n in range(121, 140) if n % 9 == 0]
    s2 = [n for n in range(121, 140) if cifras(n) % 9 == 0]
    return set().union(*[por_valor(t, n) for n in s1]), set().union(*[por_valor(t, n) for n in s2])


@ej('EC-18', ['EC·18'], ['20', '8', '12', '−12', '12'],
    nota='la C y la E dicen las dos 12')
def _():
    t = EJ['EC-18']['textos']
    return por_valor(t, mcd(20, 80) - mcd(144, 520)), por_valor(t, mcd_t(20, 80) - mcd_t(144, 520))


@ej('EC-19', ['EC·19'], ['120', '349', '280.800', '180', '78'])
def _():
    t = EJ['EC-19']['textos']
    cols = (5400, 2400, 1560)
    mejor = min(sum(c // k for c in cols) for k in range(1, 1561) if all(c % k == 0 for c in cols))
    g = mcd_t(mcd_t(5400, 2400), 1560)
    return por_valor(t, mejor), por_valor(t, sum(c // g for c in cols))


@ej('EC-20', ['EC·20'], ['231', '213', '21', '6', '1'])
def _():
    t = EJ['EC-20']['textos']
    n = min(n for n in range(4, 10000) if all(n % k == 3 for k in (5, 6, 7, 15)))
    return por_valor(t, cifras(n)), por_valor(t, cifras(mcm_t(5, 6, 7, 15) + 3))


@ej('EC-21', ['EC·21'], ['9.075 y 19', '9.075 y 198', '9.075', '198', 'NDA'])
def _():
    t = EJ['EC-21']['textos']
    A, B = 117975, 2574
    p = max(p for p in primos_de(B) if A % p == 0)
    p2 = max(set(factoriza(A)) & set(factoriza(B)))
    def letra(q):
        return {LETRAS[i] for i, x in enumerate(t) if x == f'{q[0]:,} y {q[1]:,}'.replace(',', '.')}
    return letra((A // p, B // p)), letra((A // p2, B // p2))


@ej('EC-22', ['EC·22'], ['7.430', '74.301', '743', '74.300', 'NDA'])
def _():
    t = EJ['EC-22']['textos']
    n = next(n for n in range(12, 200000) if all(n % k == 11 for k in (17, 38, 115)))
    return por_valor(t, n), por_valor(t, mcm_t(17, 38, 115) + 11)


@ej('EC-23', ['EC·23'], ['793', '397', '39', '973', 'NDA'],
    nota='1, 2 y 3 también dan restos iguales y son menores; la clave pide pasar del MCM')
def _():
    t = EJ['EC-23']['textos']
    ds = (4, 6, 9, 11, 12)
    s1 = [n for n in range(1, 2000) if all(n % d for d in ds) and len({n % d for d in ds}) == 1]
    # «el menor» después del MCM: los menores que 4 se descartan por triviales
    s1 = [n for n in s1 if n > max(ds)]
    return por_valor(t, min(s1)), por_valor(t, mcm_t(*ds) + 1)


@ej('EC-37', ['EC·37'], ['A la que tiene 8 huevos.', 'A la de 21 huevos.', 'A la de 12 huevos.',
                         'A la de 24 huevos.', 'A la de 29 huevos.'])
def _():
    t = EJ['EC-37']['textos']
    cestas = [8, 12, 21, 23, 24, 29]
    r1 = set()
    for x in cestas:
        resto = [c for c in cestas if c != x]
        for k in range(len(resto) + 1):
            for pal in combinations(resto, k):
                if 4 * sum(pal) == sum(resto) - sum(pal):
                    r1 |= {LETRAS[i] for i, o in enumerate(t) if re.search(rf'\b{x}\b', o)}
    # otro camino: lo que queda es 5 veces lo de paloma, así que 117 − x es múltiplo de 5
    r2 = {LETRAS[i] for i, o in enumerate(t) for x in cestas
          if (sum(cestas) - x) % 5 == 0 and re.search(rf'\b{x}\b', o)}
    return r1, r2


@ej('EC-38', ['EC·38'], ['40 damas', '38 damas', '32 damas', '30 damas', 'NDA'])
def _():
    t = EJ['EC-38']['textos']
    r1 = set()
    for D in range(1, 121):
        for cab_nob in range(0, 121):
            if 3 * cab_nob != D or D % 5 or D % 4:
                continue
            ninos = D // 5
            cab = 120 - D - ninos
            bailan = cab - cab_nob
            if cab >= 0 and 0 <= bailan <= D:
                r1 |= por_valor(t, D - bailan)
    # otro camino: D es múltiplo de MCM(3, 5, 4) = 60 y menor que 120
    D = mcm_t(3, 5, 4)
    return r1, por_valor(t, D - (120 - D - D // 5 - D // 3))


@ej('EC-39', ['EC·39'], ['85 segundos', '66 segundos', '100 segundos', '60 segundos', '70 segundos'])
def _():
    t = EJ['EC-39']['textos']
    vez, paso = 1, 0
    while vez < 34:
        paso += 1
        if (paso * 75) % 120 == 0:
            vez += 1
    return por_valor(t, int(F(paso * 75, 300))), por_valor(t, int(F(33 * mcm_t(120, 75), 300)))


# lo que ya resolvió cursillo_divisibilidad.py para el de 39 (las letras de la primera clase)
DE_LA_CLASE = {'EC-3': 'B', 'EC-4': 'E', 'EC-5': 'A', 'EC-6': 'E', 'EC-7': 'E', 'EC-8': 'C', 'EC-9': 'E',
               'EC-10': 'B', 'EC-11': 'A', 'EC-13': 'B', 'EC-14': 'D', 'EC-16': 'D', 'EC-17': 'C',
               'EC-19': 'E', 'EC-20': 'D', 'EC-21': 'B', 'EC-22': 'B', 'EC-39': 'B'}


# las claves dudosas, que van con su aviso en las Notas de la unidad: solo estas pueden
# tener más de una opción verdadera o una lectura que no es la del enunciado
DUDOSOS = {'E32-4', 'EC-12', 'EC-15', 'EC-18', 'Cu-10'}


# ══════════════════════════════ el archivo de datos ══════════════════════════════
DATOS = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-ejercicios.js'

# la categoría de cada ejercicio (fase 2, aprobada)
CATEGORIA = {
    'cifras': ['EC-17', 'E32-4', 'EC-16', 'E31-3'],
    'tabla': ['E31-2', 'EC-3', 'EC-5', 'E32-1', 'EC-8', 'E31-4', 'E32-6', 'E31-6', 'E31-7', 'E32-3', 'Cu-4'],
    'elegir': ['E31-5', 'Cu-2', 'E32-10', 'Cu-5'],
    'baldosa': ['EC-10', 'E32-9', 'EC-19', 'Cu-6', 'Cu-7', 'EC-15', 'EC-14', 'EC-21'],
    'coincidencia': ['EC-38', 'EC-39', 'Cu-10'],
    'resto': ['E31-10', 'EC-20', 'E32-8', 'EC-22', 'EC-23', 'E32-7'],
    'producto': ['Cu-1', 'E31-9', 'E31-8'],
    'factor': ['Cu-9', 'Cu-8', 'E32-5'],
    'castellano': ['Cu-3', 'EC-9', 'EC-18', 'EC-37'],
    'conceptuales': ['E31-1', 'E32-2', 'EC-4', 'EC-6', 'EC-7', 'EC-11', 'EC-13', 'EC-12'],
}
# la clase es para un grupo que no hizo las clases de teoría: se proyecta todo, menos estos
SOLO_LAMINA = {'EC-15', 'EC-12'}


def errores():
    """las opciones incorrectas que salen de una cuenta: cod -> {letra: el valor de ese error}"""
    a, b = 3, 5                                   # 3.1-5
    m, n = 7, 2                                   # Cu-4
    g = mcd(180, 140, 120)
    return {
        'E31-4': {'A': 5},                        # m
        'E31-5': {'B': b + 1, 'D': b},
        'E31-7': {'A': sum(divisores(9)), 'B': sum(divisores(5)), 'E': len(divisores(315))},
        'EC-5': {'B': 2 * 3 - 1},                 # ab − c
        'Cu-4': {'A': m + n, 'B': m, 'D': m - n + 1},
        'E32-9': {'C': sum(c // g for c in (180, 140, 120))},
        'Cu-6': {'E': (60 // mcd(60, 36)) * (36 // mcd(60, 36) + 1)},
        'Cu-7': {'B': 735 // mcd(150, 225, 360), 'E': mcd(150, 225, 360)},
        'EC-10': {'A': mcd(36, 48)},
        'EC-19': {'A': mcd(5400, 2400, 1560), 'C': mcm(5400, 2400, 1560)},
        'EC-15': {'A': 4500 // mcd(4500, 5240, 6500), 'B': 5240 // mcd(4500, 5240, 6500)},
        'Cu-10': {'A': mcm(18, 24), 'E': int(2 * (4 * 2 + 3 * F(5, 2)))},
        'EC-20': {'B': mcm(5, 6, 7, 15) + 3},
        'Cu-1': {'B': 15},
        'Cu-9': {'D': mcd(210, 300, 420)},
        'E32-5': {'E': mcd(150, 48)},
        'Cu-3': {'D': len(range(300, 481, 20))},
        'EC-18': {'D': mcd(144, 520) - mcd(20, 80)},
        'EC-17': {'B': 144, 'E': 162},
    }


# los errores que no son una cuenta, sino una lectura: se nombran y no se recalculan
DESCRIPTIVOS = {('E31-2', 'D'), ('EC-3', 'E'), ('E32-1', 'A'), ('E32-1', 'B'), ('E32-1', 'D'), ('E32-1', 'E'),
                ('EC-16', 'A'), ('EC-16', 'B'), ('EC-16', 'E'), ('EC-9', 'A'), ('EC-9', 'B'), ('EC-9', 'C'),
                ('EC-9', 'D'), ('EC-37', 'B')}


def literales(s, i):
    """desde el '[' en s[i], los textos del arreglo de primer nivel: (fin, [textos])"""
    assert s[i] == '['
    out, j, prof = [], i + 1, 1
    while prof:
        c = s[j]
        if c in '\'`"':
            k, buf, llaves = j + 1, '', 0
            while True:
                if s[k] == '\\':
                    buf += s[k:k + 2]
                    k += 2
                    continue
                if c == '`' and s[k:k + 2] == '${':
                    llaves += 1
                elif c == '`' and s[k] == '}' and llaves:
                    llaves -= 1
                elif s[k] == c and not llaves:
                    break
                buf += s[k]
                k += 1
            if prof == 1:
                out.append(buf)
            j = k + 1
            continue
        if c in '[{(':
            prof += 1
        elif c in ']})':
            prof -= 1
        j += 1
    return j, out


def arma_fuentes(t):
    """hace lo que hacen E31(), E32(), CU() y EC() del archivo de datos"""
    t = re.sub(r'\bE31\((\d+)\)', lambda m: f'Ejercitario 3.1, ejercicio {m.group(1)}', t)
    t = re.sub(r'\bE32\((\d+)\)', lambda m: f'Ejercitario 3.2, ejercicio {m.group(1)}', t)
    t = re.sub(r'\bCU\((\d+)\)', lambda m: f'Cuestionario, tema {m.group(1)}', t)
    def ec(m):
        ns = [x.strip() for x in m.group(1).split(',')]
        return 'Ejercitario del cursillo, ejercicio' + (
            's ' + ', '.join(ns[:-1]) + ' y ' + ns[-1] if len(ns) > 1 else ' ' + ns[0])
    return re.sub(r'\bEC\(([\d, ]+)\)', ec, t)


def lee_datos():
    s = DATOS.read_text(encoding='utf-8')
    cats = {}
    for m in re.finditer(r"\n\{\n  id:'(\w+)', n:(\d+),", s):
        cats[m.group(1)] = (int(m.group(2)), m.start())
    orden = sorted(cats.items(), key=lambda kv: kv[1][1])
    ejs = {}
    for k, (cid, (n, ini)) in enumerate(orden):
        fin = orden[k + 1][1][1] if k + 1 < len(orden) else len(s)
        trozo = s[ini:fin]
        for p in re.split(r"\n    \{ cod:'", trozo)[1:]:
            cod = p[:p.index("'")]
            e = {'cat': cid, 'orden': sum(x['cat'] == cid for x in ejs.values())}
            for campo in ('ref', 'dif', 'letra', 'res', 'dudoso'):
                mm = re.search(rf"\b{campo}:'([^']*)'", p)
                e[campo] = mm.group(1) if mm else None
            e['sinClave'] = 'sinClave:true' in p
            e['soloLamina'] = 'soloLamina:true' in p
            mm = re.search(r'\benun:`', p)
            e['enun'] = arma_fuentes(literales('[' + p[mm.end() - 1:], 0)[1][0]) if mm else ''
            i = p.index('opciones:[') + 9
            bloque = p[i:i + literales(p, i)[0] - i]
            e['opciones'] = [(o.group(1), bool(o.group(2)), o.group(3)) for o in re.finditer(
                r"\{ t:'((?:[^'\\]|\\.)*)'(, ok:true)?(?:, error:'((?:[^'\\]|\\.)*)')? \}", bloque)]
            e['pistas'] = literales(p, p.index('pistas:[') + 7)[1] if 'pistas:[' in p else []
            if cod in ejs:
                mal(f'{cod}: está dos veces en el archivo de datos')
            ejs[cod] = e
    return s, cats, ejs


FUENTE_TXT = {'3.1': 'Ejercitario 3.1, ejercicio {}', '3.2': 'Ejercitario 3.2, ejercicio {}', 'Cu': 'Cuestionario, tema {}'}


def fuentes_de(cod):
    """los rótulos que tiene que llevar el enunciado: el del Poli y el del de 39"""
    out, ecs = [], []
    for f in EJ[cod]['fuentes']:
        serie, num = f.split('·')
        if serie == 'EC':
            ecs.append(num)
        else:
            out.append(FUENTE_TXT[serie].format(num))
    if ecs:
        out.append('Ejercitario del cursillo, ejercicio' +
                   ('s ' + ', '.join(ecs[:-1]) + ' y ' + ecs[-1] if len(ecs) > 1 else ' ' + ecs[0]))
    return out


def controla_datos(letras):
    print('\nEl archivo de datos')
    s, cats, ejs = lee_datos()
    if '—' in s:
        mal('el archivo de datos tiene una raya (—)')
    if set(ejs) != set(EJ):
        mal(f'faltan en los datos: {sorted(set(EJ) - set(ejs))}; sobran: {sorted(set(ejs) - set(EJ))}')
    if sorted(cats) != sorted(CATEGORIA):
        mal(f'las categorías no son las de la fase 2: {sorted(cats)}')
    for cid, cods in CATEGORIA.items():
        tiene = [c for c, e in ejs.items() if e['cat'] == cid]
        if sorted(tiene) != sorted(cods):
            mal(f'{cid}: tiene {tiene} y la fase 2 dice {cods}')

    if re.search(r'\bvisto\b|★', s):
        mal('el archivo de datos todavía marca ejercicios vistos')

    err = errores()
    for cod, e in ejs.items():
        if cod not in EJ:
            continue
        v = EJ[cod]
        textos = [o[0] for o in e['opciones']]
        if textos != v['textos']:
            mal(f'{cod}: las opciones no son las del material: {textos}')
        for f in fuentes_de(cod):
            if f not in e['enun']:
                mal(f'{cod}: el enunciado no dice su fuente «{f}»')
        if e['soloLamina'] != (cod in SOLO_LAMINA):
            mal(f'{cod}: soloLamina mal puesto')
        if bool(e['dudoso']) != (cod in DUDOSOS):
            mal(f'{cod}: la marca de dudoso no coincide con la lista de dudosos')
        if e['sinClave']:
            if not v['conceptual']:
                mal(f'{cod}: va sin clave y no es conceptual')
            if any(o[1] or o[2] for o in e['opciones']) or e['letra'] or e['pistas']:
                mal(f'{cod}: es conceptual y trae la clave, errores o pistas')
            continue
        if v['conceptual']:
            mal(f'{cod}: es conceptual y no va con sinClave')
        oks = ''.join(LETRAS[i] for i, o in enumerate(e['opciones']) if o[1])
        if oks != letras[cod]:
            mal(f'{cod}: marca como correcta la {oks} y el verificador da la {letras[cod]}')
        if (e['letra'] or '').replace(' y ', '') != letras[cod]:
            mal(f'{cod}: la letra de las Notas es {e["letra"]} y no {letras[cod]}')
        if e['dif'] not in ('A', 'B', 'C'):
            mal(f'{cod}: sin dificultad')
        if not e['res']:
            mal(f'{cod}: sin resolución corta')
        if len(e['pistas']) != 3:
            mal(f'{cod}: tiene {len(e["pistas"])} pistas y no 3')
        # cada error con una cuenta, recalculado
        for i, (t, ok, error) in enumerate(e['opciones']):
            L = LETRAS[i]
            if error and cod in err and L in err[cod]:
                if L not in por_valor(textos, err[cod][L]):
                    mal(f'{cod}: el error de la {L} da {err[cod][L]}, no «{t}»')
            elif error and (cod, L) not in DESCRIPTIVOS:
                mal(f'{cod}: la {L} tiene un error que no se recalcula ni está entre los descriptivos')
            elif not error and cod in err and L in err[cod]:
                mal(f'{cod}: la {L} sale de un error calculado y no lo dice')

    # de A a C dentro de cada categoría
    for cid in CATEGORIA:
        de_cat = sorted([(e['orden'], c, e) for c, e in ejs.items() if e['cat'] == cid])
        difs = ''.join(e['dif'] or '' for _, c, e in de_cat)
        if list(difs) != sorted(difs):
            mal(f'{cid}: los ejercicios no van de A a C ({difs})')
        nuevos = [c for _, c, e in de_cat if not e['soloLamina']]
        print(f'  {cid:13s} {len(de_cat):2d} ejercicios {difs:11s} con diapositiva: {", ".join(nuevos)}')


# ══════════════════════════════ los dos diagnósticos ══════════════════════════════
# Propios. Cada ítem: sus datos, la respuesta por la idea de su categoría, la misma
# respuesta por fuerza bruta, y cada opción incorrecta calculada desde su error. Los del
# final tienen los mismos errores que su par del inicial, con otros números.
def hora(h, m):
    h, m = h + m // 60, m % 60
    return f'{h}:{m:02d}'


def it_cifra11(izq, der):
    """la cifra a de izq·a·der múltiplo de 11 (cuatro cifras: x a y z)"""
    x, (y, z) = izq, der
    ok = next(a for a in range(10) if ((z + a) - (y + x)) % 11 == 0)
    bruta = [a for a in range(10) if int(f'{x}{a}{y}{z}') % 11 == 0]
    errores = {
        'sumó todas las cifras y buscó un múltiplo de 11': next(a for a in range(10) if (x + a + y + z) % 11 == 0),
        'usó el criterio del 3': next(a for a in range(10) if (x + a + y + z) % 3 == 0),
        'usó el criterio del 9': next(a for a in range(10) if (x + a + y + z) % 9 == 0),
        'alternó mal: puso la a en el mismo grupo que la cifra de las decenas':
            next(a for a in range(10) if ((z + x) - (y + a)) % 11 == 0),
    }
    return ok, bruta, errores


def it_cuenta_suma(p, e1, e2):
    """cuántos divisores tiene p^e1 + p^e2 (e1 > e2)"""
    N = p ** e1 + p ** e2
    ok = cant(N)
    bruta = [cant_bruta(N)]
    resto = p ** (e1 - e2) + 1                      # lo que queda del factor común
    errores = {
        'sumó los exponentes, como si fuera un producto': e1 + e2 + 1,
        'contó los divisores de cada potencia y los sumó': (e1 + 1) + (e2 + 1),
        f'sacó el factor común pero no descompuso el {resto}': (e2 + 1) * 2,
        'no le sumó 1 a cada exponente': de_exp_prod([x for x in factoriza(N).values()]),
    }
    return ok, bruta, errores


def de_exp_prod(xs):
    k = 1
    for x in xs:
        k *= x
    return k


def it_multiplos(p, q, eq, total):
    """N = p^a · q^eq tiene total divisores: ¿cuántos son múltiplos de p · q?"""
    a = next(a for a in range(1, 20) if (a + 1) * (eq + 1) == total)
    ok = a * eq
    N = p ** a * q ** eq
    bruta = [sum(d % (p * q) == 0 for d in divisores(N))]
    errores = {
        f'dio el exponente a': a,
        'dio la cantidad total de divisores': total,
        f'contó los múltiplos de {p}': a * (eq + 1),
        f'contó los múltiplos de {q}': (a + 1) * eq,
    }
    return ok, bruta, errores


def it_varillas(L1, L2):
    g = mcd_t(L1, L2)
    ok = L1 // g + L2 // g
    bruta = [min(L1 // k + L2 // k for k in range(1, L1 + 1) if L1 % k == 0 and L2 % k == 0)]
    chico = min(k for k in range(2, L1 + 1) if L1 % k == 0 and L2 % k == 0)
    errores = {
        'dio el largo de cada pedazo': g,
        'usó el MCM en vez del MCD': mcm_t(L1, L2),
        'contó los pedazos de una sola varilla': L2 // g,
        'cortó en el pedazo común más chico, no en el más grande': L1 // chico + L2 // chico,
    }
    return ok, bruta, errores


def it_colectivos(h, m, c1, c2):
    ok = hora(h, m + mcm_t(c1, c2))
    t = 1
    while t % c1 or t % c2:
        t += 1
    bruta = [hora(h, m + t)]
    errores = {
        'usó el MCD en vez del MCM': hora(h, m + mcd_t(c1, c2)),
        'sumó las dos frecuencias': hora(h, m + c1 + c2),
        'multiplicó las dos frecuencias': hora(h, m + c1 * c2),
        'dio la segunda vez que coinciden': hora(h, m + 2 * mcm_t(c1, c2)),
    }
    return ok, bruta, errores


def it_resto(ds, r, desde):
    L = mcm_t(*ds)
    ok = L + r
    bruta = [min(n for n in range(desde + 1, 10000) if all(n % d == r for d in ds))]
    prod = 1
    for d in ds:
        prod *= d
    errores = {
        'restó el resto en vez de sumarlo': L - r,
        'dio el MCM, sin el resto': L,
        'multiplicó los divisores en vez de buscar el MCM': prod + r,
        'usó el MCD en vez del MCM': mcd_t(mcd_t(ds[0], ds[1]), ds[2]) + r,
    }
    return ok, bruta, errores


def it_otro(g, l, A):
    ok = g * l // A
    bruta = [B for B in range(1, l + 1) if mcd(A, B) == g and mcm(A, B) == l]
    errores = {
        'dividió el MCM por el número': l // A,
        'dividió el MCM por el MCD': l // g,
        'dio MCD · MCM': g * l,
        'restó el número al MCM': l - A,
    }
    return ok, bruta, errores


def it_factor(k, v):
    ok = v // k
    bruta = sorted({mcd(A, B) for A in range(1, 120) for B in range(1, 120) if mcd(k * A, k * B) == v})
    errores = {
        'multiplicó por el factor en vez de sacarlo': v * k,
        'restó el factor': v - k,
        'calculó el MCD del resultado y el factor': mcd_t(v, k),
        'dividió por 2, como si el factor se repartiera entre los dos': v // 2,
    }
    return ok, bruta, errores


def it_y(d1, d2, a, b):
    """cuántos números entre a y b son divisibles por d1 y por d2"""
    def cuenta(k):
        return sum(1 for n in range(a + 1, b) if n % k == 0)
    L = mcm_t(d1, d2)
    ok = (b - 1) // L - a // L
    bruta = [sum(1 for n in range(a + 1, b) if n % d1 == 0 and n % d2 == 0)]
    errores = {
        f'leyó «por {d1} o por {d2}»': cuenta(d1) + cuenta(d2) - cuenta(L),
        f'multiplicó {d1} · {d2} en vez de buscar el MCM': cuenta(d1 * d2),
        'se olvidó de contar el primero': ok - 1,
        f'contó solo los múltiplos de {d1}': cuenta(d1),
    }
    return ok, bruta, errores


# cod: (categoría, enunciado, la función con sus datos, el orden de las opciones)
# el orden es una permutación: qué lugar ocupa la correcta y cada error
DIAG = {
    'I1': ('cifras', 'La cifra a que hace múltiplo de 11 al número 3a52 es:', lambda: it_cifra11(3, (5, 2))),
    'I2': ('tabla', 'La cantidad de divisores de 3⁴ + 3² es:', lambda: it_cuenta_suma(3, 4, 2)),
    'I3': ('elegir', 'N = 2ᵃ · 3² tiene 12 divisores. ¿Cuántos de ellos son múltiplos de 6?',
           lambda: it_multiplos(2, 3, 2, 12)),
    'I4': ('baldosa', 'Dos varillas de 84 cm y 120 cm se cortan en pedazos iguales, lo más largos posible, '
                      'sin que sobre nada. ¿Cuántos pedazos salen en total?', lambda: it_varillas(84, 120)),
    'I5': ('coincidencia', 'Dos colectivos salen juntos de la terminal a las 6:00. Uno sale cada 12 minutos y el '
                           'otro cada 18. ¿A qué hora vuelven a salir juntos?', lambda: it_colectivos(6, 0, 12, 18)),
    'I6': ('resto', 'El menor número mayor que 10 que, dividido entre 4, entre 6 y entre 10, da resto 1, es:',
           lambda: it_resto((4, 6, 10), 1, 10)),
    'I7': ('producto', 'Dos números tienen MCD 6 y MCM 72. Si uno de ellos es 18, el otro es:',
           lambda: it_otro(6, 72, 18)),
    'I8': ('factor', 'Si MCD(6A, 6B) = 84, entonces MCD(A, B) es:', lambda: it_factor(6, 84)),
    'I9': ('castellano', '¿Cuántos números entre 100 y 200 son divisibles por 6 y por 4?',
           lambda: it_y(6, 4, 100, 200)),
    # el final: con otros números y los mismos errores que su par
    'F1': ('resto', 'El menor número mayor que 10 que, dividido entre 6, entre 8 y entre 9, da resto 2, es:',
           lambda: it_resto((6, 8, 9), 2, 10), 'I6'),
    'F2': ('elegir', 'N = 2ᵃ · 5² tiene 15 divisores. ¿Cuántos de ellos son múltiplos de 10?',
           lambda: it_multiplos(2, 5, 2, 15), 'I3'),
    'F3': ('producto', 'Dos números tienen MCD 4 y MCM 120. Si uno de ellos es 24, el otro es:',
           lambda: it_otro(4, 120, 24), 'I7'),
    'F4': ('tabla', 'La cantidad de divisores de 3⁵ + 3³ es:', lambda: it_cuenta_suma(3, 5, 3), 'I2'),
    'F5': ('coincidencia', 'Dos colectivos salen juntos de la terminal a las 7:00. Uno sale cada 15 minutos y el '
                           'otro cada 20. ¿A qué hora vuelven a salir juntos?', lambda: it_colectivos(7, 0, 15, 20), 'I5'),
    'F6': ('baldosa', 'Dos varillas de 90 cm y 150 cm se cortan en pedazos iguales, lo más largos posible, '
                      'sin que sobre nada. ¿Cuántos pedazos salen en total?', lambda: it_varillas(90, 150), 'I4'),
}


def controla_diagnostico():
    print('\nLos diagnósticos')
    hechos = {}
    for cod, d in DIAG.items():
        cat, enun, fn = d[:3]
        ok, bruta, errores = fn()
        if bruta != [ok]:
            mal(f'{cod}: la idea da {ok} y la fuerza bruta {bruta}')
        vals = [ok] + list(errores.values())
        if len(set(map(str, vals))) != 5:
            mal(f'{cod}: dos opciones iguales: {vals}')
        hechos[cod] = (cat, enun, ok, errores)
        print(f'  {cod} [{cat}] {enun}')
        print(f'      ✓ {ok}')
        for t, v in errores.items():
            print(f'        {v}: {t}')
    for cod, d in DIAG.items():
        if len(d) == 4:
            par = d[3]
            if hechos[par][0] != hechos[cod][0]:
                mal(f'{cod}: no mide la misma categoría que {par}')
            if list(hechos[par][3]) != list(hechos[cod][3]) and \
                    [re.sub(r'\d+', 'n', t) for t in hechos[par][3]] != [re.sub(r'\d+', 'n', t) for t in hechos[cod][3]]:
                mal(f'{cod}: sus errores no son los de {par}')
    ini = [c for c in DIAG if c.startswith('I')]
    fin = [c for c in DIAG if c.startswith('F')]
    if not 8 <= len(ini) <= 10 or not 5 <= len(fin) <= 6:
        mal(f'el inicial tiene {len(ini)} ítems y el final {len(fin)}')
    if sorted(DIAG[c][0] for c in ini) != sorted(c for c in CATEGORIA if c != 'conceptuales'):
        mal('el inicial no tiene un ítem por categoría')
    if [DIAG[c][3] for c in fin] == sorted(DIAG[c][3] for c in fin):
        mal('el final va en el mismo orden que el inicial')
    return hechos


# ══════════════════════════════ la página y la lámina ══════════════════════════════
PAGINA = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-ejercicios.html'
LAMINA = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-lamina.html'


def numeros(t):
    """los números de un texto, con los exponentes escritos como superíndice o con ^"""
    t = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹]+', lambda m: '^' + m.group().translate(str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')), t)
    t = re.sub(r'<[^>]+>', '', t)
    return [int(x.replace('.', '')) for x in re.findall(r'\d+(?:\.\d{3})*', t)]


def controla_ideas():
    """las cuentas de las diapositivas de cada categoría y del observador"""
    ok = [
        [a for a in range(10) if (2 + a + 4) % 9 == 0] == [3] and 234 == 9 * 26,          # cifras
        2 ** 5 - 2 ** 3 == 2 ** 3 * 3 and cant_bruta(2 ** 5 - 2 ** 3) == 8 and cant(4) == 3,  # tabla
        [a for a in range(1, 10) if cant_bruta(2 ** a * 5) == 8] == [3] and 2 ** 3 * 5 == 40,  # elegir
        mcd(12, 18) == 6 and (12 // 6) * (18 // 6) == 6,                                    # baldosa
        mcm(6, 8) == 24 and 6 * 8 == 2 * 24,                                                # coincidencia
        min(n for n in range(4, 100) if n % 4 == 3 and n % 6 == 3) == 15,                   # resto
        4 * 24 == 96 == 8 * 12 and mcd(8, 12) == 4 and mcm(8, 12) == 24,                    # producto
        mcd(30, 45) == 15 and mcd(300, 450) == 150,                                         # factor
        8 % 4 == 0 and 8 % 5 != 0,                                                          # castellano
        len(divisores(1)) == 1,                                                             # conceptuales
        mcd(2, 4, 8) == 2 and mcm(2, 4, 8) == 8 and 2 * 8 != 2 * 4 * 8,                     # observador
        all((10 ** k - 1) % 9 == 0 for k in range(1, 8)),
    ]
    if not all(ok):
        mal(f'una cuenta de las ideas o del observador no da: {ok}')


def controla_pagina():
    print('\nLa página y la lámina')
    html = PAGINA.read_text(encoding='utf-8')
    lam = LAMINA.read_text(encoding='utf-8')
    for nombre, t in (('la página', html), ('la lámina', lam)):
        if '—' in t:
            mal(f'{nombre} tiene una raya (—)')
        if 'Content-Security-Policy' not in t or 'assets/acceso.js' not in t:
            mal(f'{nombre} no tiene la CSP o la pantalla de acceso')
        if t.index('src="../../assets/pizarra.js"') > t.index('src="divisibilidad-ejercicios.js"'):
            mal(f'{nombre} carga los datos antes que pizarra.js')
    if 'data-diapos=".intro, .diagnostico-diapo, .teoria-diapo, .problema-diapo"' not in html:
        mal('data-diapos no es el de la clase de ejercicios')
    if 'filter(seProyecta)' not in html or 'const seProyecta = e => !e.soloLamina;' not in html:
        mal('la página no proyecta todo menos los de la lámina')
    for nombre, t in (('la página', html), ('la lámina', lam)):
        if '★' in t or re.search(r'\be\.visto\b', t):
            mal(f'{nombre} todavía marca ejercicios vistos')
    # los conceptuales van sin clave en pantalla, y con su respuesta en las Notas
    nota_c = html[html.index("  conceptuales:`Se resuelven"):html.index("const notasDe")]
    for cod in CATEGORIA['conceptuales']:
        if cod in SOLO_LAMINA:
            continue
        ref = cod.replace('E31-', '3.1-').replace('E32-', '3.2-')
        L = ''.join(sorted(EJ[cod]['resuelve']()[0]))
        if not re.search(rf'<li>{re.escape(ref)}, la <b>{L}</b>', nota_c):
            mal(f'{ref}: las Notas de los conceptuales no dicen «la {L}»')
    # la lámina no muestra nada de la clave
    guion_lam = lam[lam.index('<script>', lam.index('src="divisibilidad-ejercicios.js"')):]
    for campo in re.findall(r'\b[eo]\.(?:ok|letra|res|pistas|error|dudoso)\b|data-ok', guion_lam):
        mal(f'la lámina usa {campo}: muestra algo de la clave')

    # el diagnóstico de la página es el de este verificador
    g = html[html.index('const DIAGNOSTICO'):html.index('const INICIO')]
    vistos = set()
    for m in re.finditer(r"\{ cod:'([IF]\d)', tema:'(\w+)', (?:par:'(I\d)', )?enun:(`[^`]*`|'[^']*'), opciones:\[(.*?)\n\s*\] \}", g, re.S):
        cod, tema, par, enun, ops = m.groups()
        vistos.add(cod)
        if cod not in DIAG:
            mal(f'{cod}: está en la página y no en el verificador')
            continue
        d = DIAG[cod]
        okv, bruta, errores = d[2]()
        if tema != d[0]:
            mal(f'{cod}: en la página es de {tema} y en el verificador de {d[0]}')
        if (par or None) != (d[3] if len(d) == 4 else None):
            mal(f'{cod}: su par en la página es {par}')
        enun_v = enun.replace("${M('a')}", 'a').replace('${M(', '').replace(")}", '')
        if numeros(enun_v) != numeros(d[1].replace('ᵃ', '^a')):
            mal(f'{cod}: los números del enunciado no son los del verificador ({numeros(enun_v)} y {numeros(d[1])})')
        opciones = re.findall(r"\{ t:'([^']*)'(?:, ok:true| *, error:'([^']*)') \}", ops)
        quiero = {(str(okv), '')} | {(str(v), t) for t, v in errores.items()}
        if set(opciones) != quiero or len(opciones) != 5:
            mal(f'{cod}: las opciones de la página no son las del verificador: {sorted(set(opciones) ^ quiero)}')
    if vistos != set(DIAG):
        mal(f'faltan en la página: {sorted(set(DIAG) - vistos)}')
    letras = ''.join(LETRAS[[o[1] for o in re.findall(r"\{ t:'([^']*)'(, ok:true)?", x)].index(', ok:true')]
                     for x in re.findall(r"opciones:\[(.*?)\n\s*\] \}", g, re.S))
    if any(a == b == c for a, b, c in zip(letras, letras[1:], letras[2:])):
        mal(f'la correcta queda en la misma letra tres ítems seguidos: {letras}')

    # el reparto de las cuatro horas, con una pausa, y las claves dudosas con su aviso
    un = html[html.index('const UNIDAD'):]
    rep = re.search(r'<b>El reparto de las cuatro horas\.</b>(.*?)</p>', un, re.S)
    mins = [int(x) for x in re.findall(r', (\d+)', rep.group(1))] if rep else []
    if sum(mins) != 240 or 'Pausa' not in (rep.group(1) if rep else ''):
        mal(f'el reparto suma {sum(mins)} minutos (y tiene que tener una pausa)')
    for cod in DUDOSOS:
        ref = cod.replace('E31-', '3.1-').replace('E32-', '3.2-')
        if f'<li>{ref}' not in un:
            mal(f'{ref}: la clave dudosa no tiene su aviso en las Notas de la unidad')
    controla_ideas()
    print(f'  diagnóstico: {len(vistos)} ítems, correctas en {letras}')
    print('  conceptuales: la respuesta de cada uno, en las Notas')


def main():
    filas = []
    for cod, e in EJ.items():
        r1, r2 = e['resuelve']()
        l1, l2 = ''.join(sorted(r1)), ''.join(sorted(r2))
        sol = e['sol'] or DE_LA_CLASE.get(cod, '')
        if not l1 or not l2:
            mal(f'{cod}: un camino no da ninguna opción ({l1 or "nada"} / {l2 or "nada"})')
        if l1 != l2:
            mal(f'{cod}: los dos caminos no coinciden ({l1} / {l2})')
        unica = len(l1) == 1
        coincide = sol.replace(' y ', '') == l1 if sol else None
        filas.append((cod, e, l1, l2, sol, unica, coincide))

    print('\nEjercicio  Fuentes                   Caminos  Solucionario  ¿Coincide?')
    for cod, e, l1, l2, sol, unica, coincide in filas:
        marca = '' if unica else '  (más de una)'
        print(f'  {cod:7s}  {", ".join(e["fuentes"]):24s}  {l1:2s}/{l2:2s}   {sol or "-":6s}       '
              f'{"sí" if coincide else "no" if coincide is False else "-"}{marca}'
              f'{"  · conceptual" if e["conceptual"] else ""}')
        if e['nota']:
            print(f'           nota: {e["nota"]}')
    ambiguos = [c for c, e, l1, l2, s, u, co in filas if not u]
    for c, e, l1, l2, s_, u, co in filas:
        if c in DUDOSOS:
            continue
        if not u:
            mal(f'{c}: hay más de una opción verdadera ({l1}) y no está entre los dudosos')
        if co is False:
            mal(f'{c}: da la {l1} y el solucionario dice la {s_}')
    distintos = [c for c, e, l1, l2, s, u, co in filas if co is False]
    controla_datos({c: l1 for c, e, l1, l2, s, u, co in filas})
    controla_diagnostico()
    controla_pagina()
    print(f'\n{len(EJ)} ejercicios ({sum(e["conceptual"] for e in EJ.values())} conceptuales).')
    print('Con más de una opción verdadera:', ', '.join(ambiguos) or 'ninguno')
    print('Distintos del solucionario:', ', '.join(distintos) or 'ninguno')
    if fallos:
        print(f'\n{len(fallos)} fallas.')
        sys.exit(1)
    print('\nTodo en orden.')


if __name__ == '__main__':
    main()
