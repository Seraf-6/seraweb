"""SeraWeb · Cursillo · Divisibilidad, nivel 2: los 45 «Ejercicios de aplicación» de
Aritmética y Álgebra.

Fase 1: cada ejercicio se resuelve por dos caminos (la fórmula de la clase y la
fuerza bruta: recorrer los números, contar los divisores uno por uno, buscar el
MCD y el MCM recorriendo), se prueban las cinco opciones y se compara con la
tabla de clave del material. Las letras de la tabla solo se comparan acá.
"""
import datetime as dt
import sys
from fractions import Fraction as F
from itertools import combinations
from math import gcd

import sympy as sp

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

fallos = []
LETRAS = 'ABCDE'


def mal(m):
    fallos.append(m)
    print('   FALLA:', m)


# ══════════════ a mano, sin fórmulas ══════════════
def cant_bruta(n):
    k, d = 0, 1
    while d * d <= n:
        if n % d == 0:
            k += 1 if d * d == n else 2
        d += 1
    return k


def divisores(n):
    out, d = [], 1
    while d * d <= n:
        if n % d == 0:
            out += [d, n // d] if d * d != n else [d]
        d += 1
    return sorted(out)


def es_primo(n):
    return n > 1 and all(n % k for k in range(2, int(n ** .5) + 1))


def compuestos(n):
    return sum(1 for d in divisores(n) if d > 1 and not es_primo(d))


def mcd(*xs):
    for k in range(min(xs), 0, -1):
        if all(x % k == 0 for x in xs):
            return k


def mcm(*xs):
    k = max(xs)
    while any(k % x for x in xs):
        k += max(xs)
    return k


# ══════════════ por la regla: la tabla de exponentes ══════════════
def cant(n):
    return sp.divisor_count(n)


def letra(textos, v):
    return {LETRAS[i] for i, t in enumerate(textos) if t == v}


def num(textos, v):
    out = set()
    for i, t in enumerate(textos):
        try:
            if sp.Rational(t.replace('.', '').replace(',', '.').replace('−', '-')) == v:
                out.add(LETRAS[i])
        except (TypeError, ValueError, sp.SympifyError):
            pass
    return out


def falsas_cuenta(textos, k):
    nombre = {'Una': 1, 'Dos': 2, 'Tres': 3, 'Todas': None, 'Ninguna': 0}
    return {LETRAS[i] for i, t in enumerate(textos) if nombre.get(t.capitalize()) == k}


def conjunto(textos, verdad, piden):
    """'Sólo I', 'I, II y III', 'Ninguna': la que nombra justo las que piden"""
    import re
    quiero = {k for k, x in verdad.items() if x == (piden == 'verdaderas')}
    def lee(t):
        return set() if t == 'Ninguna' else set(re.findall(r'\b[IV]+\b', t))
    return {LETRAS[i] for i, t in enumerate(textos) if lee(t) == quiero}


EJ = {}
# la tabla de clave del material (fila de decenas, columna de unidades)
TABLA = dict(zip(range(1, 46), 'DDCCABCDC' + 'BCEBAACADD' + 'DDDABADDDA' + 'DABAAABACC' + 'CDAEED'))


def ej(n, textos, nota=''):
    def deco(fn):
        EJ[n] = dict(textos=textos, resuelve=fn, nota=nota)
        return fn
    return deco


@ej(1, ['776', '695', '763', '767', '677'])
def _():
    t = EJ[1]['textos']
    # a fuerza bruta: todos los divisores d con resto 659, y d − 63 con el mismo resto y cociente + 1
    s1 = [d + 8975 // d for d in range(660, 8976) if 8975 % d == 659 and d - 63 > 659
          and 8975 % (d - 63) == 659 and 8975 // (d - 63) == 8975 // d + 1]
    # por la regla: 8.316 = d · c = (d − 63)(c + 1), así que d = 63(c + 1) y c(c + 1) = 132
    c = [c for c in range(1, 100) if c * (c + 1) == 132][0]
    return set().union(*[num(t, v) for v in s1]), num(t, 63 * (c + 1) + c)


@ej(2, ['36', '20', '24', '26', '30'],
    nota='«7 décimas de decena» es 7; «el divisor de todos los números» es el 1')
def _():
    t = EJ[2]['textos']
    r, d = 1 + 4, F(7, 10) * 10
    s1 = [D for D in range(1, 200) if D % 7 == r and D // 7 + (D // 7 + 1) == d]
    c = (d - 1) / 2
    return set().union(*[num(t, v) for v in s1]), num(t, d * c + r)


@ej(3, ['3', '4', '5', '6', '7'], nota='es el 8 del ejercitario del cursillo (nivel 1)')
def _():
    t = EJ[3]['textos']
    return (set().union(*[num(t, n) for n in range(1, 10) if cant_bruta(15 * 18 ** n) == 144]),
            set().union(*[num(t, n) for n in range(1, 10) if 4 * (n + 1) ** 2 == 144]))


@ej(4, ['3', '4', '5', '7', '8'])
def _():
    t = EJ[4]['textos']
    return (set().union(*[num(t, n) for n in range(1, 10) if cant(15 * 30 ** n) == 294 and
                          len(divisores(15 * 30 ** n)) == 294]),
            set().union(*[num(t, n) for n in range(1, 10) if (n + 1) * (n + 2) ** 2 == 294]))


@ej(5, ['Una', 'Dos', 'Tres', 'Todas', 'Ninguna'])
def _():
    t = EJ[5]['textos']
    ns = [n for n in range(0, 10) if len(divisores(24 * 5 ** n)) == len(divisores(720)) - 6]
    n = ns[0]
    ver = [es_primo(n), n % 2 == 1, n % 1 == 0, (24 * 5 ** n) % n == 0]
    ns2 = [n for n in range(0, 10) if 8 * (n + 1) == 30 - 6]
    n2 = ns2[0]
    ver2 = [sp.isprime(n2), n2 % 2 == 1, True, sp.Mod(24 * 5 ** n2, n2) == 0]
    return (falsas_cuenta(t, ver.count(False)) if len(ns) == 1 else set()), falsas_cuenta(t, ver2.count(False))


@ej(6, ['2', '4020', '24', '18', '540'])
def _():
    t = EJ[6]['textos']
    s1 = [2 ** n * 1005 for n in range(0, 12) if len(divisores(2 ** n * 1005)) == 9 * n + 6]
    s2 = [2 ** n * 1005 for n in range(0, 12) if 8 * (n + 1) == 9 * n + 6]
    return set().union(*[num(t, v) for v in s1]), set().union(*[num(t, v) for v in s2])


@ej(7, ['9', '11', '13', '15', '16'])
def _():
    t = EJ[7]['textos']
    s1 = [m + n for n in range(0, 15) for m in (n + 3,) if cant_bruta(3 ** m + 3 ** n) == 36]
    s2 = [2 * n + 3 for n in range(0, 15) if 3 * (n + 1) * 2 == 36]                  # 3ⁿ · 28 = 2² · 3ⁿ · 7
    return set().union(*[num(t, v) for v in s1]), set().union(*[num(t, v) for v in s2])


@ej(8, ['4', '5', '6', '8', '9'])
def _():
    t = EJ[8]['textos']
    s1 = [k for k in range(1, 12) if compuestos(9 * 10 ** k) == 239]
    s2 = [k for k in range(1, 12) if 3 * (k + 1) ** 2 - 3 - 1 == 239]
    return set().union(*[num(t, k) for k in s1]), set().union(*[num(t, k) for k in s2])


@ej(9, ['3', '4', '5', '6', '7'])
def _():
    t = EJ[9]['textos']
    s1 = [n for n in range(1, 10) if cant_bruta(12 * 30 ** n) == 2 * cant_bruta(12 ** n * 30)]
    s2 = [n for n in range(1, 10) if (n + 3) * (n + 2) * (n + 1) == 2 * 4 * (n + 1) * (n + 2)]
    return set().union(*[num(t, n) for n in s1]), set().union(*[num(t, n) for n in s2])


@ej(10, ['3', '4', '5', '6', '7'])
def _():
    t = EJ[10]['textos']
    s1 = [k for k in range(1, 9) if compuestos(13 ** (k + 2) - 13 ** k) == 75]
    s2 = [k for k in range(1, 9) if 16 * (k + 1) - 4 - 1 == 75]                     # 13ᵏ · 168 = 2³ · 3 · 7 · 13ᵏ
    return set().union(*[num(t, k) for k in s1]), set().union(*[num(t, k) for k in s2])


@ej(11, ['3', '5', '6', '9', '10'])
def _():
    t = EJ[11]['textos']
    s1 = [k for k in range(1, 12) if cant_bruta(300 * 8 ** k) == 126]
    s2 = [k for k in range(1, 12) if (3 * k + 3) * 2 * 3 == 126]
    return set().union(*[num(t, k) for k in s1]), set().union(*[num(t, k) for k in s2])


@ej(12, ['1', '3', '5', '7', '8'])
def _():
    t = EJ[12]['textos']
    s1 = [n for n in range(1, 12) if compuestos(2 * 11 ** (n + 1) + 11 ** n) == n + 7]
    s2 = [n for n in range(1, 12) if 2 * (n + 1) - 2 - 1 == n + 7]                   # 23 · 11ⁿ
    return set().union(*[num(t, n) for n in s1]), set().union(*[num(t, n) for n in s2])


@ej(13, ['12', '10', '6', '100', '20'], nota='«el divisor de todos los números» es el 1')
def _():
    t = EJ[13]['textos']
    s1 = [11 ** n + 3 * 11 ** (n + 1) for n in range(0, 8) if cant_bruta(11 ** n + 3 * 11 ** (n + 1)) == 1 + 11]
    s2 = [34 * 11 ** n for n in range(0, 8) if 4 * (n + 1) == 12]
    cif = lambda M: sum(map(int, str(M)))
    return set().union(*[num(t, cif(M)) for M in s1]), set().union(*[num(t, cif(M)) for M in s2])


@ej(14, ['1', '2', '3', '4', '0'])
def _():
    t = EJ[14]['textos']
    s1 = [n for n in range(0, 10) if compuestos(2 ** (n + 1) * 9 * 25) == 23]
    s2 = [n for n in range(0, 10) if 9 * (n + 2) - 3 - 1 == 23]
    return set().union(*[num(t, n) for n in s1]), set().union(*[num(t, n) for n in s2])


@ej(15, ['36', '3680', '37', '40', '1280'])
def _():
    t = EJ[15]['textos']
    v1 = min(divisores(20)) + max(divisores(25)) + sum(d for d in divisores(300) if es_primo(d))
    v2 = 1 + 25 + sum(sp.factorint(300))
    return num(t, v1), num(t, v2)


@ej(16, ['El módulo de la suma', 'El módulo de la multiplicación', 'El menor número primo',
         'El menor número natural impar', 'El menor número primo impar'],
    nota='«módulo» es el elemento neutro: el de la suma es 0 y el de la multiplicación, 1')
def _():
    t = EJ[16]['textos']
    ns = [n for n in range(0, 10) if cant_bruta(3 ** (n + 1) + 3 ** (n + 2)) == 12]
    val = [0, 1, 2, 1, 3]                                  # los neutros, el 2, el 1 y el 3
    ns2 = [n for n in range(0, 10) if 3 * (n + 2) == 12]   # 4 · 3ⁿ⁺¹ = 2² · 3ⁿ⁺¹
    return ({LETRAS[i] for i, v in enumerate(val) if ns == [v]},
            {LETRAS[i] for i, v in enumerate(val) if ns2 == [v]})


@ej(17, ['Una', 'Dos', 'Tres', 'Todas', 'Ninguna'],
    nota='cien centenas de diezmilésima = 1; diez unidades de primer suborden (décimas) = 1')
def _():
    t = EJ[17]['textos']
    ns = [n for n in range(0, 10) if cant_bruta(3 ** (n + 1) * 10 * (2 ** n + 2 ** n)) == 6 * n + 18]
    n = ns[0]
    ver = [100 * 100 * F(1, 10000) == n, 2 == n,
           all(mcd(*c) == 1 for c in [(2, 3, 5, 7, 11), (4, 9, 25, 49, 121), (6, 35, 11, 13, 17)]) and n == 1,
           10 * F(1, 10) == n]
    ns2 = [n for n in range(0, 10) if (n + 3) * (n + 2) * 2 == 6 * n + 18]           # 2ⁿ⁺² · 3ⁿ⁺¹ · 5
    return (falsas_cuenta(t, ver.count(False)) if len(ns) == 1 else set()), \
        falsas_cuenta(t, [True, False, True, True].count(False) if ns2 == [1] else -1)


@ej(18, ['A y B son primos entre sí', 'A, B y C son primos relativos', 'El MCD entre A, B y C es igual al MCD entre B y C',
         'El MCM entre A, B y C es igual al MCM entre B y C', 'El producto A.B.C es igual al MCD (A, B, C) . MCM (A, B, C)'])
def _():
    trios = [(a, b, c) for a, b, c in combinations(range(2, 40), 3) if gcd(a, b) == gcd(b, c) == gcd(a, c) == 1]
    vale = [all(gcd(a, b) == 1 for a, b, c in trios), all(gcd(gcd(a, b), c) == 1 for a, b, c in trios),
            all(gcd(gcd(a, b), c) == gcd(b, c) for a, b, c in trios),
            all(sp.ilcm(a, b, c) == sp.ilcm(b, c) for a, b, c in trios),
            all(a * b * c == gcd(gcd(a, b), c) * sp.ilcm(a, b, c) for a, b, c in trios)]
    # NO es correcto: la que falla. Contraejemplo de la D: 2, 3, 5 (MCM 30 y 15)
    return {LETRAS[i] for i, v in enumerate(vale) if not v}, ({'D'} if sp.ilcm(2, 3, 5) != sp.ilcm(3, 5) else set())


@ej(19, ['20', '50', '92', '15', '27600'])
def _():
    t = EJ[19]['textos']
    k = max(k for k in range(1, 241) if 240 % k == 0 and 300 % k == 0 and 460 % k == 0)
    return num(t, 300 // k), num(t, 300 // sp.igcd(240, 300, 460))


@ej(20, ['953', '920', '927', '967', '960'])
def _():
    t = EJ[20]['textos']
    s1 = [n for n in range(901, 1000) if n % 20 == 7 and n % 60 == 7 and n % 40 == 7]
    s2 = [k * sp.ilcm(20, 60, 40) + 7 for k in range(1, 10) if 900 < k * sp.ilcm(20, 60, 40) + 7 < 1000]
    return set().union(*[num(t, v) for v in s1]), set().union(*[num(t, v) for v in s2])


@ej(21, ['Sólo I', 'Sólo III', 'Sólo I y II', 'I, II y III', 'Ninguna'])
def _():
    t = EJ[21]['textos']
    v = {'I': all(p % 2 for p in range(2, 100) if es_primo(p)), 'II': all(not es_primo(n) for n in range(2, 100, 2)),
         'III': all(z >= 1 for z in range(-5, 6))}
    v2 = {'I': 2 % 2 == 1, 'II': not sp.isprime(2), 'III': -1 >= 1}
    return conjunto(t, v, 'falsas'), conjunto(t, v2, 'falsas')


@ej(22, ['Sólo I', 'Sólo II', 'Sólo III', 'Sólo II y III', 'Ninguna'],
    nota='la tabla dice D, pero la III es falsa: el MCM es múltiplo de los dos, no primo relativo con ellos')
def _():
    t = EJ[22]['textos']
    pares = [(a, b) for a in range(2, 60) for b in range(a + 1, 60) if gcd(a, b) == 1]
    v = {'I': all(mcm(a, b) == 1 for a, b in pares), 'II': all(mcm(a, b) == a * b for a, b in pares),
         'III': all(gcd(mcm(a, b), a) == 1 and gcd(mcm(a, b), b) == 1 for a, b in pares)}
    v2 = {'I': sp.ilcm(2, 3) == 1, 'II': True, 'III': sp.igcd(sp.ilcm(2, 3), 2) == 1}       # MCD · MCM = A · B
    return conjunto(t, v, 'verdaderas'), conjunto(t, v2, 'verdaderas')


@ej(23, ['5', '2', '10', '50', '25'])
def _():
    t = EJ[23]['textos']
    s1 = {gcd(a, 9750 // a) for a in divisores(9750) if mcm(a, 9750 // a) == 390 * gcd(a, 9750 // a)}
    s2 = [g for g in range(1, 100) if 390 * g * g == 9750]
    return set().union(*[num(t, v) for v in s1]), set().union(*[num(t, v) for v in s2])


@ej(24, ['Todos los números primos son números naturales', 'Todos los números pares son números naturales',
          'Un conjunto de tres números primos absolutos son números primos dos a dos',
          'Todos los números naturales son números enteros', 'Todos los números enteros son números racionales'],
    nota='la B es incorrecta si «par» incluye a los negativos (−2 es par y no es natural)')
def _():
    PR = [p for p in range(2, 60) if es_primo(p)]
    vale = [all(p >= 1 for p in PR), all(n >= 1 for n in range(-10, 11, 2)),
            all(gcd(a, b) == gcd(b, c) == gcd(a, c) == 1 for a, b, c in combinations(PR, 3)), True, True]
    return {LETRAS[i] for i, v in enumerate(vale) if not v}, {'B'}


@ej(25, ['43', '55', '52', '53', '45'])
def _():
    t = EJ[25]['textos']
    s1 = {gcd(13 * b, b) for b in range(1, 600) if mcm(13 * b, b) == 559}
    return set().union(*[num(t, v) for v in s1]), num(t, 559 // 13)          # A = 13B: el MCM es A


@ej(26, ['335', '165', '515', '435', '505'])
def _():
    t = EJ[26]['textos']
    s1 = [a for a in range(146, 2000) if a % 3 == 0 and mcm(a, a - 145) == 2 * a and mcd(a, a - 145) == a // 3]
    A = sp.symbols('A')
    s2 = sp.solve(sp.Eq(A - 2 * A / 3, 145), A)                                # MCD · MCM = A · B da B = 2A/3
    return set().union(*[num(t, v) for v in s1]), num(t, s2[0])


@ej(27, ['2', '3', '4', '5', '6'])
def _():
    t = EJ[27]['textos']
    s1 = [n for n in range(1, 9) if sp.ilcm(18 * 30 ** n, 45 * 20 ** n) == 19440 * sp.igcd(18 * 30 ** n, 45 * 20 ** n)]
    # por la regla: cada primo, con la diferencia de sus exponentes: 2^|n − 1| · 3ⁿ · 5 = 2⁴ · 3⁵ · 5
    s2 = [n for n in range(1, 9) if 2 ** abs(n - 1) * 3 ** n * 5 == 19440]
    return set().union(*[num(t, n) for n in s1]), set().union(*[num(t, n) for n in s2])


@ej(28, ['126', '135', '140', '168', '191'])
def _():
    t = EJ[28]['textos']
    s1 = {a * b for a in range(1, 80) for b in range(1, 200) if sp.igcd(35 * a, 5 * b) == 70 and sp.ilcm(42 * a, 6 * b) == 504}
    # por la regla: MCD(7A, B) = 14 y MCM(7A, B) = 84, y 7A · B = 14 · 84
    return set().union(*[num(t, v) for v in s1]), num(t, 14 * 84 // 7)


@ej(29, ['738', '792', '810', '784', '791'])
def _():
    t = EJ[29]['textos']
    As = [a for a in range(18, 20000, 18) if cant(a) == 21]
    Bs = [b for b in range(18, 20000, 18) if cant(b) == 10]
    s1 = {a + b for a in As for b in Bs if gcd(a, b) == 18}
    # por la regla: 21 = 3 · 7 (2⁶ · 3² o 2² · 3⁶) y 10 = 2 · 5 (2 · 3⁴); solo 2⁶ · 3² da MCD 18 con 2 · 3⁴
    return set().union(*[num(t, v) for v in s1]), num(t, 2 ** 6 * 3 ** 2 + 2 * 3 ** 4)


@ej(30, ['49', '52', '54', '50', '55'])
def _():
    t = EJ[30]['textos']
    s1 = [n for n in range(49, 56) if n % 3 == 2 and n % 4 == 2 and n % 8 == 2]
    return set().union(*[num(t, v) for v in s1]), num(t, 2 * sp.ilcm(3, 4, 8) + 2)


@ej(31, ['235', '10', '20', '470', '1600560'])
def _():
    t = EJ[31]['textos']
    cols = (1520, 1620, 1560)
    mejor = min(sum(c // k for c in cols) for k in range(1, 1521) if all(c % k == 0 for c in cols))
    return num(t, mejor), num(t, sum(c // sp.igcd(*cols) for c in cols))


@ej(32, ['3874', '3553', '3967', '309', '308'],
    nota='«una unidad de segundo orden» es una decena; el primo consecutivo al menor primo impar (3) es 5')
def _():
    t = EJ[32]['textos']
    s1 = set()
    for d in range(2, 1000):
        for c in range(1, 100):
            r = c + 10
            if r >= d or c + (c + 1) != 25:
                continue
            if (d - r) == r + 277:                            # el resto por exceso
                s1.add(d * c + r - d)
    c = 12
    r = c + 10
    d = r + (r + 277)                                         # r + r′ = d
    return set().union(*[num(t, v) for v in s1]), num(t, d * c + r - d)


@ej(33, ['604', '596', '600', '620', '624'],
    nota='«sobran 4 personas»: el resto es 4 (604). Si se leyera «faltan 4», sería 596, la B')
def _():
    t = EJ[33]['textos']
    s1 = min(n for n in range(5, 5000) if n % 100 == 4 and n % 150 == 4 and n % 200 == 4)
    return num(t, s1), num(t, sp.ilcm(100, 150, 200) + 4)


@ej(34, ['144', '210', '160', '320', '576'],
    nota='la razón 12 : 20 hay que simplificarla a 3 : 5 antes de plantear (con 12k y 20k el MCM no da entero)')
def _():
    t = EJ[34]['textos']
    M = F(9, 10) * 300
    s1 = {a + b for a in range(1, 300) for b in range(1, 500) if 20 * a == 12 * b and mcm(a, b) == M}
    k = M / 15                                                # A = 3k y B = 5k, con MCM 15k
    return set().union(*[num(t, v) for v in s1]), num(t, 8 * k)


@ej(35, ['11 de febrero y 23 de marzo, si es el año no es bisiesto', '10 de febrero y 22 de marzo, si el año es bisiesto',
         '12 de febrero y 24 de marzo, si año es bisiesto', '11 de febrero y 23 de marzo, tanto para año bisiesto como no bisiesto',
         'Más de una opción es correcta'])
def _():
    paso = dt.timedelta(days=sp.ilcm(8, 10, 20))
    f = {}
    for anio in (2025, 2024):                                  # no bisiesto y bisiesto
        a = dt.date(anio, 1, 2) + paso
        f[anio] = (a, a + paso)
    meses = {2: 'febrero', 3: 'marzo'}
    def dice(x):
        return f'{x[0].day} de {meses[x[0].month]} y {x[1].day} de {meses[x[1].month]}'
    vale = [dice(f[2025]) == '11 de febrero y 23 de marzo', dice(f[2024]) == '10 de febrero y 22 de marzo',
            dice(f[2024]) == '12 de febrero y 24 de marzo', dice(f[2025]) == dice(f[2024]) == '11 de febrero y 23 de marzo']
    vale.append(sum(vale) > 1)
    # a mano: 40 días después del 2 de enero es el 11 de febrero; 40 más, 23 de marzo (22 si febrero tiene 29)
    return {LETRAS[i] for i, v in enumerate(vale) if v}, {'A'}


@ej(36, ['3', '7', '4', '28', '12'])
def _():
    t = EJ[36]['textos']
    k = max(k for k in range(1, 37) if 36 % k == 0 and 48 % k == 0)
    return num(t, 36 // k + 48 // k), num(t, 84 // sp.igcd(36, 48))


@ej(37, ['10', '20', '25', '50', '5'])
def _():
    t = EJ[37]['textos']
    s1 = max(x for x in range(5, 105) if all(n % x == 4 for n in (104, 254, 724)))
    return num(t, s1), num(t, sp.igcd(100, 250, 720))


@ej(38, ['La 120', 'La 72', 'La 144', 'La 4', 'La 13'])
def _():
    t = EJ[38]['textos']
    n = next(k for k in range(1, 1000) if k % 16 == 0 and k % 36 == 0)
    return letra(t, f'La {n}'), letra(t, f'La {sp.ilcm(16, 36)}')


@ej(39, ['30 de Julio', '1 de Agosto', '31 de Julio', '2 de Agosto', '2 de Agosto'],
    nota='la D y la E dicen las dos «2 de Agosto»')
def _():
    t = EJ[39]['textos']
    d = dt.date(2026, 7, 1)
    k = 1
    while not (k % 6 == 0 and k % 10 == 0):
        k += 1
    f = d + dt.timedelta(days=k)
    meses = {7: 'Julio', 8: 'Agosto'}
    f2 = d + dt.timedelta(days=int(sp.ilcm(6, 10)))
    return letra(t, f'{f.day} de {meses[f.month]}'), letra(t, f'{f2.day} de {meses[f2.month]}')


@ej(40, ['1', '2', '3', '4', '5'])
def _():
    t = EJ[40]['textos']
    v = F(mcm(121, 605, 1210) + mcm(5, 10, 15, 30, 45), mcd(208, 910, 1690))
    p1 = [p for p in divisores(int(v)) if es_primo(p)] if v.denominator == 1 else []
    v2 = F(int(sp.ilcm(121, 605, 1210) + sp.ilcm(5, 10, 15, 30, 45)), int(sp.igcd(208, 910, 1690)))
    f = sorted(sp.factorint(int(v2)))
    return (num(t, max(p1) - min(p1)) if len(p1) == 2 else set()), num(t, f[1] - f[0])


@ej(41, ['A, B, C y D son números primos absolutos', 'C y D son números primos relativos',
         'B, C y D son primos relativos y primos dos a dos', 'A, B y C son números primos dos a dos',
         '2 alternativas anteriores son correctas'])
def _():
    A, B = mcd(57, 133, 532, 1824), mcd(961, 2821, 2418, 10571)
    C, D = mcd(858, 2288, 3575), mcd(33, 77, 121)
    dos = lambda *xs: all(gcd(x, y) == 1 for x, y in combinations(xs, 2))
    vale = [all(es_primo(x) for x in (A, B, C, D)), gcd(C, D) == 1, gcd(gcd(B, C), D) == 1 and dos(B, C, D), dos(A, B, C)]
    vale.append(sum(vale) == 2)
    A2, B2 = sp.igcd(57, 133, 532, 1824), sp.igcd(961, 2821, 2418, 10571)
    C2, D2 = sp.igcd(858, 2288, 3575), sp.igcd(33, 77, 121)
    vale2 = [all(sp.isprime(x) for x in (A2, B2, C2, D2)), sp.igcd(C2, D2) == 1, dos(B2, C2, D2), dos(A2, B2, C2)]
    vale2.append(sum(vale2) == 2)
    return {LETRAS[i] for i, v in enumerate(vale) if v}, {LETRAS[i] for i, v in enumerate(vale2) if v}


@ej(42, ['La multiplicación de dos números impares, es siempre impar.',
          'La multiplicación de un número par con uno impar es siempre impar.',
          'La adición de un número par con un número impar es siempre par.',
          'Un número primo al cuadrado, es siempre primo.', 'Ninguna de las opciones se puede afirmar con certeza'])
def _():
    R = range(-30, 31)
    vale = [all((a * b) % 2 for a in R if a % 2 for b in R if b % 2), all((a * b) % 2 for a in R if a % 2 == 0 for b in R if b % 2),
            all((a + b) % 2 == 0 for a in R if a % 2 == 0 for b in R if b % 2), all(es_primo(p * p) for p in range(2, 30) if es_primo(p))]
    vale.append(not any(vale))
    return {LETRAS[i] for i, v in enumerate(vale) if v}, {'A'}           # (2a + 1)(2b + 1) = 2(…) + 1


@ej(43, ['Compuesto, natural, racional y real', 'Natural, real, primo y positivo',
         'No natural, pero entero y por tanto racional y real', 'Dos son correctas', 'Ninguna es correcta'])
def _():
    v = F(mcm(10108, 15162), mcd(98, 294) + mcd(54, 76, 114, 234))
    entero = v.denominator == 1
    vale = [entero and v > 0 and not es_primo(int(v)), entero and es_primo(int(v)), entero and v <= 0]
    vale.append(sum(vale) == 2)
    vale.append(not any(vale))
    v2 = sp.Rational(sp.ilcm(10108, 15162), sp.igcd(98, 294) + sp.igcd(54, 76, 114, 234))
    return {LETRAS[i] for i, x in enumerate(vale) if x}, ({'E'} if not v2.is_integer else set())


@ej(44, ['2', '4', '7', '11', '2 son correctas'])
def _():
    vals = [24 * n + 4 * (n + 1) + 10 for n in range(0, 200)]
    divide = {k: all(v % k == 0 for v in vals) for k in (2, 4, 7, 11)}
    vale = [divide[2], divide[4], divide[7], divide[11], sum(divide.values()) == 2]
    n = sp.symbols('n')
    f = sp.factor(24 * n + 4 * (n + 1) + 10)                    # 14(2n + 1)
    vale2 = [sp.Mod(f, k).simplify() == 0 if False else 14 % k == 0 for k in (2, 4, 7, 11)]
    vale2.append(sum(vale2) == 2)
    # «2 son correctas»: la E incluye a la A y a la C; la respuesta es la E
    pick = lambda v: {'E'} if v[4] else {LETRAS[i] for i, x in enumerate(v) if x}
    return pick(vale), pick(vale2)


@ej(45, ['3', '12', '24', '40', '80'])
def _():
    t = EJ[45]['textos']
    return num(t, len(divisores(3240))), num(t, cant(3240))


# ══════════════ las 6 categorías (fase 2) ══════════════
# Un grupo de problemas parecidos por categoría, y cada ejercicio en una sola: la
# que dice qué tipo de problema es. Las ideas sueltas quedan para las pistas.
CATEGORIAS2 = {
    1: ('La división entera', [1, 2, 32]),
    2: ('Llevar a primos', [3, 4, 7, 8, 10, 11, 12, 13, 16, 17]),
    3: ('Contar divisores con parámetro', [5, 6, 9, 14, 15, 29, 45]),
    4: ('MCD y MCM entre sí', [18, 22, 23, 25, 26, 27, 28, 34]),
    5: ('MCD y MCM en problemas', [19, 20, 30, 31, 33, 35, 36, 37, 38, 39, 40, 41]),
    6: ('Números y expresiones', [21, 24, 42, 43, 44]),
}


def controla_categorias():
    print('Las 6 categorías del nivel 2')
    todos = sorted(n for _, xs in CATEGORIAS2.values() for n in xs)
    if todos != list(range(1, 46)):
        mal(f'cada ejercicio tiene que estar en una sola categoría: {todos}')
    for k, (nombre, xs) in CATEGORIAS2.items():
        print(f'  {k}. {nombre}: {len(xs)} → {", ".join(map(str, xs))}')


# ══════════════ el autodiagnóstico del nivel 2 (fase 3) ══════════════
# Un ítem por categoría, propio, de dos minutos como máximo. Cada uno devuelve
# (la respuesta por la regla, la respuesta por fuerza bruta, {error: lo que da}).
# Los del final tienen los mismos errores que su par, con otros números.
def d_division(d, c, r):
    """el resto por exceso de una división entera, con divisor d, cociente c y resto r"""
    D = d * c + r
    bruta = (d * (D // d + 1)) - D                      # cuánto le falta al dividendo para el múltiplo siguiente
    return d - r, bruta, {'dio el resto por defecto': r, 'sumó el divisor y el resto': d + r,
                          'restó el resto al cociente': c - r, 'dio el cociente por exceso': c + 1}


def d_primos(p):
    """pⁿ⁺¹ + pⁿ escrito con sus factores primos: los valores en n = 1, 2, 3 identifican cada opción"""
    ns = (1, 2, 3)
    correcta = tuple(p ** (n + 1) + p ** n for n in ns)
    regla = tuple(sp.prod(q ** e for q, e in sp.factorint(p + 1).items()) * p ** n for n in ns)   # pⁿ(p + 1)
    return regla, correcta, {'multiplicó en vez de sumar': tuple(p ** (2 * n + 1) for n in ns),
                             'contó dos veces la potencia mayor': tuple(2 * p ** (n + 1) for n in ns),
                             'sacó factor común y se olvidó del 1': tuple(p * p ** n for n in ns),
                             'sumó las potencias como si fueran iguales': tuple(2 * p ** n for n in ns)}


def d_contar(p, q, total):
    """pⁿ · q tiene total divisores: ¿cuántos tiene pⁿ · q²?"""
    n = [n for n in range(1, 20) if cant(p ** n * q) == total][0]
    bruta = len(divisores(p ** n * q * q))
    c = total
    return (n + 1) * 3, bruta, {'duplicó la cantidad porque el exponente del primo se duplica': 2 * c,
                                'sumó un divisor': c + 1, 'creyó que la cantidad no cambia': c,
                                'multiplicó la cantidad por 3': 3 * c}


def d_entre_si(veces, producto):
    """el MCM es veces el MCD y el producto es producto: el MCD"""
    g = sp.sqrt(sp.Rational(producto, veces))
    bruta = {gcd(a, producto // a) for a in divisores(producto)
             if sp.ilcm(a, producto // a) == veces * gcd(a, producto // a)}
    return g, (bruta.pop() if len(bruta) == 1 else None), {
        'no sacó la raíz': sp.Rational(producto, veces), 'dio el MCM': veces * g,
        'sacó la mitad en vez de la raíz': sp.Rational(producto, veces) / 2,
        'dividió dos veces por el número de veces': sp.Rational(producto, veces * veces)}


def d_problema(ds, r, desde, hasta):
    L = sp.ilcm(*ds)
    regla = [k * L + r for k in range(1, 20) if desde < k * L + r < hasta]
    bruta = [n for n in range(desde + 1, hasta) if all(n % d == r for d in ds)]
    prod = 1
    for d in ds:
        prod *= d
    return (regla[0] if len(regla) == 1 else None), (bruta[0] if len(bruta) == 1 else None), {
        'se olvidó del resto': regla[0] - r, 'restó el resto': regla[0] - 2 * r,
        'multiplicó los números en vez de buscar el MCM': prod + r, 'usó el MCD en vez del MCM': sp.igcd(*ds) + r}


R6 = range(-40, 41)
AFIRMACIONES = {   # texto: si vale (probado sobre muchos números)
    'El producto de dos impares es impar.': all((a * b) % 2 for a in R6 if a % 2 for b in R6 if b % 2),
    'La suma de dos impares es impar.': all((a + b) % 2 for a in R6 if a % 2 for b in R6 if b % 2),
    'Todo número primo es impar.': all(p % 2 for p in range(2, 200) if es_primo(p)),
    'Todo número entero es natural.': all(z >= 1 for z in R6),
    'Todo número racional es entero.': all(F(a, b).denominator == 1 for a in range(1, 20) for b in range(1, 20)),
    'La suma de dos impares es par.': all((a + b) % 2 == 0 for a in R6 if a % 2 for b in R6 if b % 2),
    'El producto de dos impares es par.': all((a * b) % 2 == 0 for a in R6 if a % 2 for b in R6 if b % 2),
    'Todo número par es compuesto.': all(not es_primo(n) for n in range(2, 200, 2)),
    'Todo número entero es positivo.': all(z > 0 for z in R6),
    'Todo número racional es natural.': all(F(a, b).denominator == 1 and a * b > 0 for a in range(1, 20) for b in range(1, 20)),
}


def d_numeros(correcta, errores):
    # la regla: la paridad con letras, (2a + 1)(2b + 1) = 2(2ab + a + b) + 1 y (2a + 1) + (2b + 1) = 2(a + b + 1)
    regla = {'El producto de dos impares es impar.': True, 'La suma de dos impares es par.': True}
    return correcta, (correcta if AFIRMACIONES[correcta] and regla.get(correcta) else None), errores


DIAG2 = {
    'I1': (1, 'En una división entera el divisor es 9, el cociente por defecto es 12 y el resto por defecto es 5. '
              '¿Cuál es el resto por exceso?', lambda: d_division(9, 12, 5)),
    'I2': (2, 'Escrito con sus factores primos, 5ⁿ⁺¹ + 5ⁿ es:', lambda: d_primos(5)),
    'I3': (3, 'Si 2ⁿ · 5 tiene 10 divisores, ¿cuántos divisores tiene 2ⁿ · 25?', lambda: d_contar(2, 5, 10)),
    'I4': (4, 'El MCM de dos números es 12 veces su MCD, y el producto de los dos es 432. ¿Cuál es el MCD?',
           lambda: d_entre_si(12, 432)),
    'I5': (5, 'Unas monedas se cuentan de 6 en 6, de 8 en 8 y de 10 en 10, y siempre sobran 3. Si son más de 100 '
              'y menos de 150, ¿cuántas son?', lambda: d_problema((6, 8, 10), 3, 100, 150)),
    'I6': (6, 'De las afirmaciones siguientes, la verdadera es:', lambda: d_numeros(
        'El producto de dos impares es impar.', {'cambió una operación por la otra': 'La suma de dos impares es impar.',
                                                 'se olvidó del 2': 'Todo número primo es impar.',
                                                 'se olvidó de los negativos': 'Todo número entero es natural.',
                                                 'confundió los conjuntos': 'Todo número racional es entero.'})),
    # el final: otros números, los mismos errores, en otro orden
    'F1': (3, 'Si 3ⁿ · 7 tiene 12 divisores, ¿cuántos divisores tiene 3ⁿ · 49?', lambda: d_contar(3, 7, 12), 'I3'),
    'F2': (5, 'Unas fichas se cuentan de 4 en 4, de 6 en 6 y de 9 en 9, y siempre sobra 1. Si son más de 100 '
              'y menos de 140, ¿cuántas son?', lambda: d_problema((4, 6, 9), 1, 100, 140), 'I5'),
    'F3': (1, 'En una división entera el divisor es 11, el cociente por defecto es 8 y el resto por defecto es 3. '
              '¿Cuál es el resto por exceso?', lambda: d_division(11, 8, 3), 'I1'),
    'F4': (6, 'De las afirmaciones siguientes, la verdadera es:', lambda: d_numeros(
        'La suma de dos impares es par.', {'cambió una operación por la otra': 'El producto de dos impares es par.',
                                           'se olvidó del 2': 'Todo número par es compuesto.',
                                           'se olvidó de los negativos': 'Todo número entero es positivo.',
                                           'confundió los conjuntos': 'Todo número racional es natural.'}), 'I6'),
    'F5': (2, 'Escrito con sus factores primos, 7ⁿ⁺¹ + 7ⁿ es:', lambda: d_primos(7), 'I2'),
    'F6': (4, 'El MCM de dos números es 20 veces su MCD, y el producto de los dos es 2.000. ¿Cuál es el MCD?',
           lambda: d_entre_si(20, 2000), 'I4'),
}


def controla_diagnostico():
    print('\nEl autodiagnóstico del nivel 2')
    hechos = {}
    for cod, d in DIAG2.items():
        cat, enun, fn = d[:3]
        ok, bruta, errs = fn()
        if bruta is None or ok != bruta:
            mal(f'{cod}: la regla da {ok} y el otro camino {bruta}')
        vals = [ok] + list(errs.values())
        if len(set(map(str, vals))) != 5:
            mal(f'{cod}: dos opciones dan lo mismo: {vals}')
        if cat == 6:
            # las afirmaciones: la correcta vale y cada error es falso
            if not AFIRMACIONES[ok] or any(AFIRMACIONES[t] for t in errs.values()):
                mal(f'{cod}: una afirmación no tiene el valor que dice la clave')
        hechos[cod] = (cat, errs)
        print(f'  {cod} [{CATEGORIAS2[cat][0]}] {enun}\n      ✓ {ok}')
        for t, v in errs.items():
            print(f'        {v}: {t}')
    for cod, d in DIAG2.items():
        if len(d) == 4:
            par = d[3]
            if hechos[par][0] != hechos[cod][0] or list(hechos[par][1]) != list(hechos[cod][1]):
                mal(f'{cod}: no mide lo mismo que {par} o no tiene sus mismos errores')
    ini = sorted(DIAG2[c][0] for c in DIAG2 if c.startswith('I'))
    fin = sorted(DIAG2[c][0] for c in DIAG2 if c.startswith('F'))
    if ini != list(range(1, 7)) or fin != list(range(1, 7)):
        mal('tiene que haber un ítem por categoría al empezar y otro al terminar')
    if [DIAG2[c][3] for c in DIAG2 if c.startswith('F')] == [f'I{k}' for k in range(1, 7)]:
        mal('el final va en el mismo orden que el inicial')


# ══════════════ fase 4: el archivo de datos y la página ══════════════
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-nivel2.js'
PAGINA = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-niveles.html'
LAMINA = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-niveles-lamina.html'
IDS2 = ['division', 'primos', 'contar', 'entresi', 'problemas', 'numeros']
DUDOSOS = {22, 24, 33, 39}
# las opciones que el archivo explica con un error: lo que da ese error, recalculado
ERRORES_X = {
    23: {'25': F(9750, 390)},                                       # no sacó la raíz
    36: {'12': gcd(36, 48)},                                        # la capacidad, no los recipientes
    38: {'La 4': gcd(16, 36)},                                      # el MCD en vez del MCM
    19: {'20': mcd(240, 300, 460)},                                 # las frutas de cada canasta
    31: {'20': mcd(1520, 1620, 1560)},                              # los kilos de cada paquete
    20: {'960': [k for k in range(901, 1000) if k % mcm(20, 60, 40) == 0][0]},   # sin el resto
    33: {'596': mcm(100, 150, 200) - 4, '600': mcm(100, 150, 200)},
}


def cadena(s, i):
    """lee la cadena de JavaScript que empieza en s[i] (' o `); devuelve (texto, fin)"""
    q, j, prof = s[i], i + 1, 0
    while True:
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if q == '`' and s.startswith('${', j):
            prof += 1
        elif q == '`' and c == '}' and prof:
            prof -= 1
        elif c == q and not prof:
            return s[i + 1:j], j + 1
        j += 1


def campo(trozo, nombre):
    m = re.search(r'\b' + nombre + r':\s*([\'`])', trozo)
    return cadena(trozo, m.start(1))[0] if m else None


def lista(trozo, nombre):
    m = re.search(r'\b' + nombre + r':\[', trozo)
    if not m:
        return []
    out, j = [], m.end()
    while True:
        while trozo[j] in ' \n,':
            j += 1
        if trozo[j] == ']':
            return out
        t, j = cadena(trozo, j)
        out.append(t)


def opciones_de(trozo):
    """[(texto, 'ok' | error | None)] de opciones:[{ t:…, ok:true | error:'…' }, …]"""
    m = re.search(r'opciones:\[', trozo)
    fin = re.compile(r'\}\s*\]').search(trozo, m.end()).start()
    ops = []
    for o in re.finditer(r"\{ t:(.+?)(?:, ok:true| , |, error:'([^']*)')? \}", trozo[m.end():fin + 1]):
        t = o.group(1)
        t = t[1:-1] if t[0] in '\'`' else t
        ok = 'ok:true' in o.group(0)
        ops.append((t, 'ok' if ok else o.group(2)))
    return ops


def lee_datos():
    s = DATOS.read_text(encoding='utf-8')
    cats = []
    partes = re.split(r"\n  id:'(\w+)'", s)
    for k in range(1, len(partes), 2):
        cid, cuerpo = partes[k], partes[k + 1]
        ejs = []
        for t in re.split(r"\n    \{ cod:'X-", cuerpo)[1:]:
            n = int(re.match(r'\d+', t).group())
            ejs.append(dict(n=n, enun=campo(t, 'enun'), letra=campo(t, 'letra'),
                            res=campo(t, 'res'), pistas=lista(t, 'pistas'), dudoso=campo(t, 'dudoso'),
                            ops=opciones_de(t), ref=campo(t, 'ref'), titulo=campo(t, 'titulo')))
        cats.append((cid, ejs, re.search(r"color:'(#[0-9A-F]{6})'", cuerpo.split('ejercicios:[')[0])))
    return s, cats


def controla_datos():
    print('\nEl archivo de datos (divisibilidad-nivel2.js)')
    s, cats = lee_datos()
    if [c[0] for c in cats] != IDS2:
        mal(f'las categorías del archivo no son las seis: {[c[0] for c in cats]}')
    colores = [m.group(1) if m else None for _, _, m in cats]
    if None in colores or len(set(colores)) != 6:
        mal(f'cada categoría tiene que tener su color, distinto de los demás: {colores}')
    if re.search(r"\bdif:", s):
        mal('el archivo todavía tiene la dificultad A, B o C')
    for k, (cid, ejs, _) in enumerate(cats, 1):
        if sorted(e['n'] for e in ejs) != sorted(CATEGORIAS2[k][1]):
            mal(f'{cid}: sus ejercicios no son los de la categoría {k}')
        if [e['n'] for e in ejs] != sorted(e['n'] for e in ejs):
            mal(f'{cid}: los ejercicios no van en el orden de sus números')
        for e in ejs:
            n = e['n']
            textos = [t for t, _ in e['ops']]
            if textos != EJ[n]['textos']:
                mal(f'X-{n}: las opciones no son las del material: {textos}')
            oks = [LETRAS[i] for i, (_, m) in enumerate(e['ops']) if m == 'ok']
            r, _ = EJ[n]['resuelve']()
            if oks != sorted(r) or e['letra'] != ''.join(oks):
                mal(f'X-{n}: la correcta del archivo es {oks}/{e["letra"]} y la cuenta da {sorted(r)}')
            if len(e['pistas']) != 3 or not all(p.strip() for p in e['pistas']):
                mal(f'X-{n}: tiene que tener tres pistas')
            if not e['res'] or ':' not in e['res']:
                mal(f'X-{n}: la resolución tiene que empezar por la fórmula que usa')
            if f'fteX({n}' not in e['enun'] or e['ref'] != f'Extra-{n}':
                mal(f'X-{n}: falta su fuente o su referencia')
            if (n in DUDOSOS) != bool(e['dudoso']):
                mal(f'X-{n}: el aviso de clave dudosa no corresponde')
            for i, (t, m) in enumerate(e['ops']):
                if m not in (None, 'ok'):
                    v = ERRORES_X.get(n, {}).get(t)
                    if v is None or re.sub(r'\D', '', t) != str(v):
                        mal(f'X-{n}: la opción {t} dice «{m}» y el error no está recalculado')
        print(f'  {cid} ({colores[k - 1]}): {len(ejs)} ejercicios, {", ".join(str(e["n"]) for e in ejs)}')
    marcados = {(e['n'], t) for _, ejs, _ in cats for e in ejs for t, m in e['ops'] if m not in (None, 'ok')}
    if marcados != {(n, t) for n, d in ERRORES_X.items() for t in d}:
        mal(f'las opciones con error del archivo no son las recalculadas: {sorted(marcados)}')
    if "fteX(3, 'Ejercitario del cursillo, ejercicio 8')" not in s:
        mal('el X-3 tiene que decir que es el 8 del ejercitario del cursillo')
    for patron, que in ((r'—', 'una raya'), (r'(?i)solucionario|clave del material', 'el solucionario')):
        if re.search(patron, s.split('*/', 1)[1]):
            mal(f'el archivo de datos tiene {que}')


SUP = str.maketrans('n+1234567890 ', 'ⁿ⁺¹²³⁴⁵⁶⁷⁸⁹⁰ ')


def plano(t):
    """el texto de la página como lo escribe el verificador: M('5^(n + 1)') → 5ⁿ⁺¹"""
    t = re.sub(r"\$\{M\('([^']*)'\)\}|^M\('([^']*)'\)$", lambda m: m.group(1) or m.group(2), t)
    t = re.sub(r'\^\(([^)]*)\)', lambda m: m.group(1).replace(' ', '').translate(SUP), t)
    return re.sub(r'\^(\w)', lambda m: m.group(1).translate(SUP), t)


def valor(t, n):
    """una expresión de las opciones de I2/F5, en n"""
    e = re.sub(r"M\('([^']*)'\)", r'\1', t).replace('·', '*').replace('^', '**')
    e = re.sub(r'(\d)n', r'\1*n', e)
    return eval(e, {'n': n})


def controla_pagina():
    print('\nLa página (divisibilidad-niveles.html), el nivel 2')
    s = PAGINA.read_text(encoding='utf-8')
    if '<script src="divisibilidad-nivel2.js"></script>' not in s:
        mal('la página no carga divisibilidad-nivel2.js')
    if 'Content-Security-Policy' not in s:
        mal('la página no tiene la CSP')
    if '—' in s:
        mal('la página tiene una raya')
    if "titulo:`Ejercicio ${e.cod.slice(2)}`" not in s or 'dif(' in s:
        mal('en pantalla, el título de cada ejercicio del nivel 2 es solo su número, sin dificultad')
    for falta in ("pinta(document.getElementById('prob-' + e.cod), c)", "pinta(document.getElementById('d-idea-' + c.id), c)",
                  "pinta(document.getElementById('mc-' + it.cod)"):
        if falta not in s:
            mal(f'la página no pinta con el color de su categoría: {falta}')
    vistos = {}
    for m in re.finditer(r"\{ cod:'(D2-[IF]\d)'(?:, par:'D2-(I\d)')?, enun:([`'])", s):
        cod = m.group(1)[3:]
        enun, j = cadena(s, m.start(3))
        fin = s.index('] }', j)
        ops = opciones_de(s[j:fin + 3])
        vistos[cod] = (m.group(2), enun, ops)
    if sorted(vistos) != sorted(DIAG2):
        mal(f'los ítems de la página no son los del verificador: {sorted(vistos)}')
    for cod, (par, enun, ops) in vistos.items():
        if cod not in DIAG2:
            continue
        d = DIAG2[cod]
        if plano(enun) != d[1]:
            mal(f'D2-{cod}: el enunciado no es el del verificador:\n      {plano(enun)}\n      {d[1]}')
        if len(d) == 4 and par != d[3]:
            mal(f'D2-{cod}: su par en la página es {par} y en el verificador {d[3]}')
        ok, _, errs = d[2]()
        if len(ops) != 5 or [m for _, m in ops].count('ok') != 1:
            mal(f'D2-{cod}: tiene que tener cinco opciones y una sola correcta')
            continue
        quiero = {'ok': ok, **errs}
        for t, m in ops:
            if m not in quiero:
                mal(f'D2-{cod}: la opción {t} tiene un error que el verificador no conoce: {m}')
                continue
            v = quiero[m]
            if isinstance(v, tuple):
                bien = tuple(valor(t, n) for n in (1, 2, 3)) == v
            elif isinstance(v, str):
                bien = t == v
            else:
                bien = num([t], v) == {'A'}
            if not bien:
                mal(f'D2-{cod}: la opción {t} ({m}) no da {v}')
        print(f'  D2-{cod}: correcta la {LETRAS[[m for _, m in ops].index("ok")]}')
    letras = [LETRAS[[m for _, m in vistos[c][2]].index('ok')] for c in sorted(vistos) if vistos[c][2]]
    if len(set(letras)) < 3:
        mal(f'las correctas del autodiagnóstico caen casi siempre en la misma letra: {letras}')


def controla_lamina():
    print('\nLa lámina (divisibilidad-niveles-lamina.html)')
    if not LAMINA.exists():
        mal('falta la lámina')
        return
    s = LAMINA.read_text(encoding='utf-8')
    for falta, que in (('divisibilidad-nivel2.js', 'los datos del nivel 2'),
                       ('divisibilidad-ejercicios.js', 'los datos del nivel 1'),
                       ('Content-Security-Policy', 'la CSP')):
        if falta not in s:
            mal(f'la lámina no tiene {que}')
    guion = s.split('<script>')[-1]
    m = re.search(r'\.(letra|res|pistas|dudoso|error|ok)\b|ok:true', guion)
    if m:
        mal(f'la lámina usa {m.group(0)}: muestra algo de la clave')
    if '—' in s:
        mal('la lámina tiene una raya')
    # las tarjetas las arma bloqueCat(), la misma para los dos niveles: su color y su título
    if ('dif(' in s or 'style="--cat:${c.color}; --cat-fondo:${fondoCat(c.color)}"' not in s
            or 'tarjeta(e, titulo(e))' not in s or "bloqueCat(c, e => `Ejercicio ${e.cod.slice(2)}`)" not in s):
        mal('en la lámina, cada categoría va con su color y cada ejercicio con su número, sin dificultad')


def main():
    controla_categorias()
    controla_diagnostico()
    controla_datos()
    controla_pagina()
    controla_lamina()
    print('\nEjercicio  Caminos  Tabla  ¿Coincide?')
    distintos = []
    for n, e in sorted(EJ.items()):
        r1, r2 = e['resuelve']()
        l1, l2 = ''.join(sorted(r1)), ''.join(sorted(r2))
        if not l1 or l1 != l2:
            mal(f'{n}: los caminos dan {l1 or "nada"} y {l2 or "nada"}')
        co = l1 == TABLA[n]
        if not co:
            distintos.append(n)
        print(f'  {n:2d}       {l1:2s}/{l2:2s}   {TABLA[n]}      {"sí" if co else "NO"}'
              f'{"  (más de una)" if len(l1) > 1 else ""}')
        if e['nota']:
            print(f'           nota: {e["nota"]}')
    if sorted(EJ) != list(range(1, 46)):
        mal(f'faltan ejercicios: {sorted(set(range(1, 46)) - set(EJ))}')
    print(f'\n{len(EJ)} ejercicios. Distintos de la tabla: {distintos or "ninguno"}')
    # el único distinto que se acepta es el 22, con su aviso
    if [n for n in distintos if n != 22]:
        mal(f'distintos de la tabla sin explicar: {[n for n in distintos if n != 22]}')
    if fallos:
        print(f'\n{len(fallos)} fallas.')
        sys.exit(1)
    print('\nTodo en orden.')


if __name__ == '__main__':
    main()
