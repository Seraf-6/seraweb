"""SeraWeb · Cursillo · Expresiones algebraicas por niveles.

La clase de ejercicios cursillo/clases/expresiones-niveles.html, sus datos
(expresiones-niveles.js, que lee los 40 de expresiones-ejercicios.js) y su lámina.

Nivel 1. Los 40 de Matemáticas esenciales se resuelven con el verificador de la clase de
teoría (cursillo_expresiones.py), que los hace por dos caminos: acá se corre su parte de los
ejercicios y se usa lo que da. Además: la fuente del Poli de los 15 compartidos y su letra,
que tiene que ser la del solucionario salvo donde hay un aviso; los cuatro mal impresos van
sin clave y su respuesta (la del texto del Poli) es la que sale; las tres pistas; las siete
categorías (escritas aparte) y sus colores.

Nivel 2. Los 15 del Poli que no están en Matemáticas esenciales, cada uno por dos caminos
(sympy y fuerza bruta, la división sintética, el valor en puntos, o un ejemplo y un
contraejemplo para las afirmaciones). De ahí sale la letra, que tiene que ser la del archivo
y la del solucionario (salvo el 4 del Cuestionario, sin clave y con su aviso). Las opciones
tal cual, cada opción que trae un error rehecha desde ese error, las pistas, las categorías.

Los autodiagnósticos: los 24 ítems, cada uno por la cuenta, cada opción desde su error, los
pares con los mismos errores y el final en otro orden. Y: que no haya rayas y que la lámina
no lea nada de la clave.
"""
import random
import re
import sys
from fractions import Fraction as F
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

RAIZ = Path(__file__).resolve().parent.parent
CLASES = RAIZ / 'cursillo' / 'clases'
DATOS = CLASES / 'expresiones-niveles.js'
DATOS_EJ = CLASES / 'expresiones-ejercicios.js'
PAGINA = CLASES / 'expresiones-niveles.html'
LAMINA = CLASES / 'expresiones-niveles-lamina.html'

# ══════════════ los 40, con el verificador de la teoría ══════════════
print('══ Nivel 1: los 40, resueltos por el verificador de la clase de teoría ══')
TEORIA = RAIZ / 'verificacion' / 'cursillo_expresiones.py'
_src = TEORIA.read_text(encoding='utf-8')
_corte = _src.index('# ══════════════ la página ══════════════')
T = {'__file__': str(TEORIA), '__name__': 'teoria'}
exec(compile(_src[:_corte], str(TEORIA), 'exec'), T)
fallos = T['fallos']
mal, ok, val, ex, iguales = T['mal'], T['ok'], T['val'], T['ex'], T['iguales']
POR_N, RES, LETRAS = T['POR_N'], T['RES'], T['LETRAS']
grado_al_azar, ruffini, SIM = T['grado_al_azar'], T['ruffini'], T['SIM']
from sympy import Integer, Poly, Rational, expand, rem, simplify, solve, sqrt, Symbol, div  # noqa: E402
a, b, n, x, y = (SIM[s] for s in 'abnxy')
# las incógnitas, sin suponer el signo (las de SIM son positivas)
k, m, p = Symbol('k'), Symbol('m'), Symbol('p')
random.seed(20261208)
T['FUNCS'].update({'fteR': lambda c: '', 'fteC': lambda c: '', 'refPoli': lambda c: ''})


def sin_html(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).strip()


def arreglo_tras(fuente, marca):
    """el arreglo (o el objeto) que empieza justo después de marca"""
    i = fuente.index(marca) + len(marca)
    return val(fuente, i)[0]


fuente = DATOS.read_text(encoding='utf-8')
# los objetos con claves numéricas (1:[…], 27:'…'): la clave n1, n27
fuente_n = re.sub(r'(?m)^(\s+)(\d+):', r'\1n\2:', fuente)
PISTAS1 = {int(kk[1:]): v for kk, v in arreglo_tras(fuente_n, 'const PISTAS1 = ').items()}
SIN_CLAVE1 = {int(kk[1:]): v for kk, v in arreglo_tras(fuente_n, 'const SIN_CLAVE1 = ').items()}
AVISO_POLI = {int(kk[1:]): v for kk, v in arreglo_tras(fuente_n, 'const AVISO_POLI = ').items()}
NIVEL2 = arreglo_tras(fuente, 'const NIVEL2 = ')
CATS1 = arreglo_tras(fuente, 'const CATS1 = { categorias:')
CATS2 = arreglo_tras(fuente, 'const NIVEL2_CATS = { categorias:')
fuente_ej = DATOS_EJ.read_text(encoding='utf-8')
POLI_EN = {int(kk): v for kk, v in re.findall(r"(\d+):'(E6\d-\d+)'", fuente_ej[fuente_ej.index('const POLI_EN'):fuente_ej.index('const refPoli')])}

# ══════════════ nivel 1: el Poli, los sin clave y las pistas ══════════════
print('\n══ Nivel 1: el Poli, los sin clave y las pistas ══')
# los 15 compartidos (mirados en el escaneo, uno por uno) y la letra de los solucionarios del Poli
COMPARTIDOS = {26: 'E61-1', 27: 'E61-2', 28: 'E61-3', 29: 'E61-4', 30: 'E61-5', 31: 'E61-6', 32: 'E61-7',
               33: 'E61-8', 34: 'E61-9', 35: 'E61-10', 36: 'E62-1', 37: 'E62-3', 38: 'E62-4', 39: 'E62-5', 40: 'E62-6'}
LETRA_POLI = {'E61-1': 'E', 'E61-2': 'C', 'E61-3': 'C', 'E61-4': 'E', 'E61-5': 'D', 'E61-6': 'D', 'E61-7': 'C',
              'E61-8': 'B', 'E61-9': 'E', 'E61-10': 'D', 'E62-1': 'E', 'E62-3': 'A', 'E62-4': 'B', 'E62-5': 'D',
              'E62-6': 'C', 'E62-2': 'C', 'E62-7': 'C', 'E62-8': 'B', 'E62-9': 'C', 'E62-10': 'E',
              'Cu-1': 'C', 'Cu-2': 'B', 'Cu-3': 'B', 'Cu-4': 'C', 'Cu-5': 'D', 'Cu-6': 'D', 'Cu-7': 'B',
              'Cu-8': 'C', 'Cu-9': 'D', 'Cu-10': 'B'}
ok(POLI_EN == COMPARTIDOS, f'las fuentes del Poli: {POLI_EN}')
ok(set(SIN_CLAVE1) == {27, 35, 38, 39}, f'los sin clave por la impresión: {sorted(SIN_CLAVE1)}')
ok(set(AVISO_POLI) == {29, 30}, f'los avisos del Poli: {sorted(AVISO_POLI)}')
for nn, cod in COMPARTIDOS.items():
    e = POR_N[nn]
    letras_, _ = RES[nn]()
    if nn in SIN_CLAVE1:
        # mal impreso en el libro: la respuesta de las Notas es la que sale (leído como en el Poli)
        dice = re.match(r'la ([A-E]) ', SIN_CLAVE1[nn])
        ok(dice and {dice.group(1)} == letras_ == {LETRA_POLI[cod]},
           f'{nn}: las Notas dicen {SIN_CLAVE1[nn][:6]}, sale {sorted(letras_)}, el Poli {LETRA_POLI[cod]}')
        ok(e.get('dudoso'), f'{nn}: sin clave y sin el aviso de la impresión')
    elif LETRA_POLI[cod] != e['letra']:
        ok(nn in AVISO_POLI and f'marca la {LETRA_POLI[cod]}' in AVISO_POLI[nn],
           f'{nn}: el Poli marca {LETRA_POLI[cod]}, el archivo {e["letra"]}, y no hay aviso que lo diga')
        ok(f'la {e["letra"]}.' in AVISO_POLI[nn], f'{nn}: el aviso no dice cuál es la que sale')
    else:
        ok(nn not in AVISO_POLI, f'{nn}: aviso del Poli sin diferencia')
# el 38 tal cual: los dos primeros con y, el tercero sin y; el de mayor grado es x^(a + 4)·y,
# grado a + 5, y el de menor grado es ½xᵃ: a + 5 = ½
ok(F(1, 2) - 5 == F(-9, 2) and not any('9' in o['t'] and '2' in o['t'] for o in POR_N[38]['opciones']),
   '38: tal cual tendría que dar −9/2, que no está entre las opciones')
ok(sorted(PISTAS1) == list(range(1, 41)), 'faltan pistas')
for nn, ps in PISTAS1.items():
    ok(len(ps) == 3 and all(len(q_) > 10 for q_ in ps), f'{nn}: no tiene tres pistas')
print(f'  15 compartidos con el Poli; sin clave: {sorted(SIN_CLAVE1)}; avisos del Poli: {sorted(AVISO_POLI)}')

# ══════════════ las categorías y los colores ══════════════
print('\n══ Las categorías y los colores ══')
CAT_ESPERADAS = [('traducir', '#1F6FD1', [1, 2, 4]), ('grado', '#F07C00', [10, 11, 12, 13, 14, 15, 31, 34]),
                 ('clasificar', '#2E9E44', [30, 32, 36, 37, 38]), ('signos', '#7B3FB5', [3, 5, 6, 7, 8, 21, 22]),
                 ('exponentes', '#E0408A', [9, 20, 24, 25]), ('dividir', '#0097A7', [16, 17, 18, 19, 23, 27, 29, 35, 39]),
                 ('resto', '#8D5524', [26, 28, 33, 40])]
ok([(c['id'], c['color'], [int(v) for v in c['nums']]) for c in CATS1] == CAT_ESPERADAS, 'las categorías del nivel 1')
ok([int(c['n']) for c in CATS1] == list(range(1, 8)), 'la numeración de las categorías')
todos = sorted(int(v) for c in CATS1 for v in c['nums'])
ok(todos == list(range(1, 41)), 'cada uno de los 40 tiene que ir en una sola categoría')
for c in CATS1:
    ok([int(v) for v in c['nums']] == sorted(int(v) for v in c['nums']), f'{c["id"]}: no van en el orden de sus números')
    ok(c.get('idea') and c.get('nombre') and c.get('nav'), f'{c["id"]}: sin idea, nombre o nav')
CAT2_ESPERADAS = [('valor', ['E62-2']), ('signos', ['Cu-3']), ('grado', ['Cu-7', 'Cu-10']),
                  ('dividir', ['E62-8', 'Cu-5', 'Cu-8']),
                  ('resto', ['E62-7', 'E62-9', 'E62-10', 'Cu-1', 'Cu-2', 'Cu-4', 'Cu-6', 'Cu-9'])]
ok([(c['id'], c['cods']) for c in CATS2] == CAT2_ESPERADAS, 'las categorías del nivel 2')
ok(CATS2[0].get('color') == '#6B6B6B', 'el valor numérico va en gris')
ok(all('color' not in c for c in CATS2[1:]), 'las del nivel 2 que repiten una del 1 toman su color de ahí')


def lab(hexa):
    rgb = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    rgb = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    X = (0.4124 * rgb[0] + 0.3576 * rgb[1] + 0.1805 * rgb[2]) / 0.95047
    Y = 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    Z = (0.0193 * rgb[0] + 0.1192 * rgb[1] + 0.9505 * rgb[2]) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    return 116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z))


colores = [(c['id'], c['color']) for c in CATS1] + [('valor', CATS2[0]['color'])]
peor = min((sum((u - v) ** 2 for u, v in zip(lab(c1), lab(c2))) ** 0.5, i1, i2)
           for j, (i1, c1) in enumerate(colores) for (i2, c2) in colores[j + 1:])
ok(peor[0] >= 25, f'{peor[1]} y {peor[2]} tienen colores parecidos (ΔE {peor[0]:.0f})')
print(f'  nivel 1: {", ".join(f"{c[0]} {len(c[2])}" for c in CAT_ESPERADAS)}; nivel 2: '
      f'{", ".join(f"{c[0]} {len(c[1])}" for c in CAT2_ESPERADAS)}; el par más parecido, ΔE {peor[0]:.0f}')

# ══════════════ nivel 2: los 15 del Poli ══════════════
print('\n══ Nivel 2: los 15 del Poli, por dos caminos ══')
N2 = {e['cod']: e for e in NIVEL2}
ok(list(N2) == ['E62-2', 'E62-7', 'E62-8', 'E62-9', 'E62-10'] + [f'Cu-{i}' for i in range(1, 11)], f'los del nivel 2: {list(N2)}')
# las opciones tal cual, leídas en el escaneo (sin el formato)
OPC_POLI = {
    'E62-2': ['Una fracción cuya suma de términos es 30.', 'Una fracción impropia.',
              'Una fracción cuya diferencia positiva de términos es 13.', 'Un número par.', 'Un número impar.'],
    'E62-7': ['−20', '−30', '−35', '40', '45'],
    'E62-8': ['(1)/(2)', '(1)/(3)', '(1)/(5)', '4', '−2'],
    'E62-9': ['2', '−2', '−4', '10', '−12'],
    'E62-10': ['Primo', 'Natural', 'Decimal Periódico', 'Compuesto', 'Decimal Exacto'],
    'Cu-1': ['14', '16', '15', '17', '20'],
    'Cu-2': ['x^2 + 4', 'x^2 − 1', 'x + 2', 'x − 2', '1'],
    'Cu-3': ['Un binomio cuya suma de coeficientes es − 2', 'Un monomio cuyo coeficiente numérico es un número primo',
             'Un binomio cuyos coeficientes suman 1', 'Un monomio que indica el triple del valor de −a.',
             'Un binomio cuyos coeficientes son números opuestos'],
    'Cu-4': ['Una', 'Dos', 'Tres', 'Todas', 'Ninguna'],
    'Cu-5': ['a^(x + 2) − a^(x + 1) + a^x', 'a^(x + 3) + a^(x + 2) + a^(x + 1)', 'a^(2x + 2) + a^(2x + 1) + a^(2x)',
             'a^(2x + 2) − a^(2x + 1) + a^(2x)', 'a^(2x + 2) − 3a^(2x + 1) + a^(2x)'],
    'Cu-6': ['16', '−16', '−81', '−64', '−27'],
    'Cu-7': ['Una', 'Dos', 'Tres', 'Todas', 'Ninguna'],
    'Cu-8': ['Una', 'Dos', 'Tres', 'Todas', 'Ninguna'],
    'Cu-9': ['Siempre 0', '0, si y solamente si, n es un número impar', '2, si y solamente si, n es un número par',
             'Siempre 2', '− 2, si y solamente si, n es un número impar'],
    'Cu-10': ['Una', 'Dos', 'Tres', 'Todos', 'Ninguno'],
}
SOL2 = {}   # cod → (letras correctas, detalle)
ERR2 = {}   # (cod, letra) → lo que da el error


def letra_de_valor(cod, v):
    out = set()
    for i, o in enumerate(N2[cod]['opciones']):
        try:
            if iguales(ex(sin_html(o['t'])), v):
                out.add(LETRAS[i])
        except Exception:
            pass
    return out


def resuelve2(cod):
    def deco(fn):
        SOL2[cod] = fn
        return fn
    return deco


@resuelve2('E62-2')
def _():
    M_, N_, K_ = F(2), F(3), F(1, 5)
    v_ = (M_ ** -2 * N_) / 3 + (M_ ** 3 * N_ ** -2 / K_ ** -1) / ((M_ + N_ ** -1) / 5) - F(1, 4)
    # otro camino: con sympy, desde el texto
    v2 = ex('(2^(−2) · 3)/3 + ((2^3 · 3^(−2)) ÷ (1/5)^(−1)) ÷ ((2 + 3^(−1))/5) − 1/4')
    assert Rational(v_.numerator, v_.denominator) == v2 == Rational(8, 21)
    props = [v_.numerator + v_.denominator == 30, v_ > 1, v_.denominator - v_.numerator == 13,
             v_.denominator == 1 and v_.numerator % 2 == 0, v_.denominator == 1 and v_.numerator % 2 == 1]
    return {LETRAS[i] for i, t in enumerate(props) if t}, f'{v_}'


@resuelve2('E62-7')
def _():
    P_ = 4 * x ** 3 - x ** 2 + m * x + 3
    ms = [mm for mm in range(-100, 101) if P_.subs({m: mm, x: -2}) == 7]
    s_ = solve(rem(P_, x + 2, x) - 7, m)
    assert ms == [-20] and s_ == [-20]
    ERR2[('E62-7', 'A')] = Integer(ms[0])
    return letra_de_valor('E62-7', Integer(2 * ms[0] + 5)), 'm = −20, 2m + 5 = −35'


@resuelve2('E62-8')
def _():
    for xx in range(0, 5):
        D_ = 3 * a ** (xx + 5) - 10 * a ** (xx + 4) + 19 * a ** (xx + 3) - 8 * a ** (xx + 2) + 5 * a ** (xx + 1)
        q_, r_ = div(D_, a ** 2 - 3 * a + 5, a)
        assert r_ == 0
        # otro camino: el cociente que se lee, por el divisor, da el dividendo
        assert expand((a ** 2 - 3 * a + 5) * (3 * a ** (xx + 3) - a ** (xx + 2) + a ** (xx + 1)) - D_) == 0
        cq = Poly(q_, a)
        ratio = cq.coeff_monomial(a ** (xx + 1)) / cq.coeff_monomial(a ** (xx + 3))
    return letra_de_valor('E62-8', ratio), f'cociente 3a^(x+3) − a^(x+2) + a^(x+1): {ratio}'


@resuelve2('E62-9')
def _():
    P_ = expand((3 * x + 5) * (x - 2) + x + 5)
    r1 = rem(P_, sqrt(3) * x - 1, x)
    r2 = P_.subs(x, 1 / sqrt(3))
    assert simplify(r1 - r2) == 0 and simplify(r1 + 4) == 0
    ERR2[('E62-9', 'B')] = P_.subs(x, 1)
    return letra_de_valor('E62-9', simplify(r1)), f'P(x) = {P_}, resto {simplify(r1)}'


@resuelve2('E62-10')
def _():
    kk = Symbol('kk')
    r1 = rem(x ** 2 + 4 * x - 2 * kk, x + 1, x)
    r2 = rem(x ** 2 - 2 * x + 3 * kk, x - 1, x)
    s_ = solve(r1 - r2, kk)
    bruto = [F(i, 10) for i in range(-50, 51) if (1 - 4 - 2 * F(i, 10)) == (1 - 2 + 3 * F(i, 10))]
    assert s_ == [Rational(-2, 5)] and bruto == [F(-2, 5)]
    op = -bruto[0]
    den = op.denominator
    while den % 2 == 0:
        den //= 2
    while den % 5 == 0:
        den //= 5
    es_entero = op.denominator == 1
    props = [False, es_entero and op > 0, not es_entero and den != 1, False, not es_entero and den == 1]
    return {LETRAS[i] for i, t in enumerate(props) if t}, f'k = −2/5, su opuesto 0,4'


@resuelve2('Cu-1')
def _():
    E_ = x ** 4 + k * y ** 4 - (x + y) ** 4
    s_ = solve(rem(expand(E_), x - y, x), k)
    bruto = [kk for kk in range(-50, 51) if expand(E_.subs({k: kk, x: y})) == 0]
    assert s_ == [15] and bruto == [15]
    ERR2[('Cu-1', 'B')] = Integer(16)   # sin el x⁴: k − 16 = 0
    ERR2[('Cu-1', 'D')] = Integer(16 + 1)
    return letra_de_valor('Cu-1', Integer(15)), 'k = 15'


@resuelve2('Cu-2')
def _():
    no = set()
    for i, o in enumerate(N2['Cu-2']['opciones']):
        d_ = ex(sin_html(o['t']))
        r_ = rem(x ** 4 - 16, d_, x) if d_.has(x) else 0
        # otro camino: en x = 1, 2, 3… el divisor tiene que dividir al valor (si no se anula)
        if r_ == 0:
            for xx in range(3, 9):
                assert (Integer(xx) ** 4 - 16) % d_.subs(x, xx) == 0
        if r_ != 0:
            no.add(LETRAS[i])
    return no, 'no es divisible por x² − 1'


@resuelve2('Cu-3')
def _():
    c = SIM['c']
    v_ = expand(ex('a − {2b + [3c − 3a − (a + b)] + 2a − (b + 3c)}'))
    # otro camino: en puntos al azar, con enteros
    for _ in range(6):
        aa, bb, cc = (random.randint(-9, 9) for _ in range(3))
        assert aa - (2 * bb + (3 * cc - 3 * aa - (aa + bb)) + 2 * aa - (bb + 3 * cc)) == 3 * aa
    assert v_ == 3 * a
    coef = v_.coeff(a)
    es_primo = coef > 1 and all(coef % d_ for d_ in range(2, int(coef)))
    props = [False, len(v_.as_ordered_terms()) == 1 and es_primo, False, v_ == 3 * (-a), False]
    return {LETRAS[i] for i, t in enumerate(props) if t}, f'{v_}'


@resuelve2('Cu-4')
def _():
    divisores = [a ** 2 - b ** 2, a ** 3 + b ** 3, a ** 2 + b ** 2, a ** 3 - b ** 3]
    no = [d_ for d_ in divisores if rem(a ** 6 - b ** 6, d_, a) != 0]
    # otro camino: con números (a = 2, b = 1 da 63)
    no2 = [d_ for d_ in divisores if 63 % d_.subs({a: 2, b: 1}) != 0]
    assert no == no2 == [a ** 2 + b ** 2]
    si = len(divisores) - len(no)
    ok(f'marca la {LETRA_POLI["Cu-4"]} (Tres)' in N2['Cu-4']['dudoso'] and si == 3, 'Cu-4: el aviso de la clave del Poli')
    return set(), f'no es divisible solo por a² + b²: una (la A); el Poli cuenta las {si} que sí'


@resuelve2('Cu-5')
def _():
    out = set()
    for i, o in enumerate(N2['Cu-5']['opciones']):
        bien = True
        for xx in range(1, 5):
            for aa in (2, 3, 5):
                exacto = F(aa ** (xx + 3) + aa ** xx, aa + 1) * aa ** xx
                if ex(sin_html(o['t'])).subs({x: xx, a: aa}) != Rational(exacto.numerator, exacto.denominator):
                    bien = False
        if bien:
            out.add(LETRAS[i])
    # el otro camino: factor común y la suma de cubos
    xs = Symbol('xs')
    assert expand(a ** xs * (a + 1) * (a ** 2 - a + 1) - (a ** (xs + 3) + a ** xs)) == 0
    ERR2[('Cu-5', 'A')] = a ** x * (a ** 2 - a + 1)
    ERR2[('Cu-5', 'C')] = a ** x * (a ** 2 + a + 1) * a ** x
    return out, 'a^(2x + 2) − a^(2x + 1) + a^(2x)'


@resuelve2('Cu-6')
def _():
    P_ = x ** 4 + p * x ** 3 - 2 * p * x ** 2 - 18 * x + 12
    s_ = solve(rem(P_, x - 3, x) - 3, p)
    bruto = [pp for pp in range(-50, 51) if P_.subs({p: pp, x: 3}) == 3]
    assert s_ == [-4] and bruto == [-4]
    return letra_de_valor('Cu-6', Integer(-4) ** 3), 'p = −4, p³ = −64'


def grado_de(e):
    return Poly(expand(e), x).degree()


@resuelve2('Cu-7')
def _():
    es_pol = True
    try:
        Poly(sqrt(x + 1), x)
    except Exception:
        es_pol = False
    I = es_pol
    # II: completo es tener todos los grados, del mayor al 0: con grado 1 o más, son dos términos o más
    II = all(len([i for i in range(g + 1)]) > 1 for g in range(1, 6))
    III = all(grado_de(5 * grado_al_azar(2)) == 2 for _ in range(6))
    IV = not (grado_de(x ** 2 * x ** 4) == 6)   # x² · x⁴ tiene grado 6 y ninguno es de grado 3
    verdad = [I, II, III, IV]
    assert verdad == [False, True, True, False]
    return {LETRAS[['Una', 'Dos', 'Tres', 'Todas', 'Ninguna'].index('Dos')]}, 'II y III verdaderas'


@resuelve2('Cu-8')
def _():
    E_ = expand(ex('3x − (5y + [−2x + {y − 7 + x} − (−x + y)]) + 5y'))
    S_ = expand(ex('−3x^4 + 7x^2 − x + 5') + ex('4x^4 + 2x^3 − 9x^2 + 7x − 4'))
    q_, r_ = div(S_ - E_, x + 3, x)
    # otro camino: Ruffini
    cq, cr = ruffini([int(c) for c in Poly(S_ - E_, x).all_coeffs()], -3)
    assert E_ == 3 * x + 7 and Poly(q_, x).all_coeffs() == cq and r_ == cr == -6
    I = any(expand((x + t) ** 3 - q_) == 0 for t in range(-9, 10))
    II = len(q_.as_ordered_terms()) == 3 and any(expand((x + t) ** 2 - q_) == 0 for t in range(-9, 10))
    III = Poly(q_, x).coeff_monomial(1) == 0
    IV = False   # x³ − x² + x: los grados son distintos (no es homogéneo) y falta el término independiente
    falsas = [I, II, III, IV].count(False)
    return {LETRAS[falsas - 1]} if falsas < 5 else set(), f'cociente {q_}, resto {r_}: {falsas} falsas'


@resuelve2('Cu-9')
def _():
    restos = {rem(x ** (2 * nn) + 1, x + 1, x) for nn in range(1, 9)}
    restos2 = {(-1) ** (2 * nn) + 1 for nn in range(1, 9)}
    assert restos == restos2 == {2}
    return {'D'}, 'siempre 2'


@resuelve2('Cu-10')
def _():
    # I: x² y x³ son homogéneos y de distinto grado
    I = grado_de(x ** 2) == grado_de(x ** 3)
    # II: completo de grado 2 es ax² + bx + c, con los tres
    II = True
    # III: con el mismo grado también puede quedar el grado de A: x² + x² = 2x²
    III = not (grado_de(x ** 2 + x ** 2) == grado_de(x ** 2))
    # IV: x² + 1 y −x² + x suman x + 1
    IV = grado_de((x ** 2 + 1) + (-x ** 2 + x)) < grado_de(x ** 2 + 1)
    verdad = [I, II, III, IV]
    assert verdad == [False, True, False, True]
    return {'B'}, 'II y IV verdaderas'


for cod, e in N2.items():
    try:
        letras_, det = SOL2[cod]()
    except Exception as exc:
        mal(f'{cod}: no se pudo resolver ({exc!r})')
        continue
    ops = [sin_html(o['t']) for o in e['opciones']]
    ok(ops == OPC_POLI[cod], f'{cod}: las opciones no son las del Poli: {ops}')
    ok(len(e.get('pistas', [])) == 3 and e.get('res') and e.get('titulo'), f'{cod}: sin pistas, resolución o título')
    ok(e['enun'] and 'Poli' not in e['enun'], f'{cod}: sin enunciado')
    if e.get('sinClave'):
        ok(not letras_ and not any(o.get('ok') for o in e['opciones']), f'{cod}: sin clave y con una correcta')
        ok(e.get('conceptual') and e.get('dudoso'), f'{cod}: sin clave y sin su respuesta o su aviso')
        print(f'  {cod:<7} sin clave ({det})')
        continue
    marcadas = [LETRAS[i] for i, o in enumerate(e['opciones']) if o.get('ok')]
    ok(letras_ == set(marcadas) == {e['letra']}, f'{cod}: sale {sorted(letras_)}, el archivo marca {marcadas} y dice {e["letra"]}')
    ok(LETRA_POLI[cod] == e['letra'] or e.get('dudoso'), f'{cod}: el Poli marca {LETRA_POLI[cod]} y no hay aviso')
    print(f'  {cod:<7} {e["letra"]}  {det}')
for cod, e in N2.items():
    for i, o in enumerate(e['opciones']):
        if o.get('error'):
            esp = ERR2.get((cod, LETRAS[i]))
            ok(esp is not None, f'{cod}{LETRAS[i]}: el error «{o["error"]}» no tiene su cuenta')
            if esp is not None:
                ok(iguales(ex(sin_html(o['t'])), esp), f'{cod}{LETRAS[i]}: el error da {esp}, no {o["t"]}')
for (cod, letra) in ERR2:
    ok(N2[cod]['opciones'][LETRAS.index(letra)].get('error'), f'{cod}{letra}: un error del verificador que el archivo no anota')
print(f'  {len(ERR2)} opciones rehechas desde su error')

# ══════════════ los autodiagnósticos ══════════════
print('\n══ Los autodiagnósticos ══')
pagina = PAGINA.read_text(encoding='utf-8')
DIAG = {}
for nombre in ('DIAG_N1', 'DIAG_N1_FINAL', 'DIAG_N2', 'DIAG_N2_FINAL'):
    bloque = pagina[pagina.index(f'const {nombre} = '):]
    DIAG[nombre] = arreglo_tras(bloque, 'items:')
    ok(re.search(r'porHoja:(\d)', bloque).group(1) == '3', f'{nombre}: las hojas')
ITEMS = {it['cod']: it for its in DIAG.values() for it in its}


def chequea(cod, correcta, errores):
    """la correcta por la cuenta, y cada opción desde su error; devuelve los errores"""
    it = ITEMS[cod]
    ops = it['opciones']
    ok(len(ops) == 5 and sum(1 for o in ops if o.get('ok')) == 1, f'{cod}: no tiene 5 opciones y una correcta')
    ok(len({sin_html(o['t']) for o in ops}) == 5, f'{cod}: opciones repetidas')
    vistos = []
    for o in ops:
        t_ = sin_html(o['t'])
        if o.get('ok'):
            v_ = correcta
        else:
            if not ok(o.get('error') in errores, f'{cod}: el error «{o.get("error")}» no tiene su cuenta'):
                continue
            v_ = errores[o['error']]
            vistos.append(o['error'])
        ok(v_ == t_ if isinstance(v_, str) else iguales(ex(t_), v_), f'{cod}: «{t_}» no sale ({v_})')
    ok(sorted(vistos) == sorted(errores), f'{cod}: los errores no son los esperados')
    return sorted(vistos)


# 1. traducir
c_ = SIM['c']
for cod, (ini, g_, r_, cant, pre, cobra, cosas, letra) in (
        ('D1-I1', (x, a, b, 3, c_, 'restó lo que cobró', 'cuadernos', 'c')),
        ('D1-F3', (y, SIM['m'], n, 4, SIM['p'], 'restó lo que le regalaron', 'lápices', 'p'))):
    chequea(cod, ini - g_ + r_ - cant * pre, {
        cobra: ini - g_ - r_ - cant * pre,
        f'sumó lo que pagó por los {cosas}': ini - g_ + r_ + cant * pre,
        'sumó lo que gastó': ini + g_ + r_ - cant * pre,
        f'tomó «{cant} {cosas} de {letra}» como {cant} + {letra}': ini - g_ + r_ - (cant + pre)})


# 2. el grado de A · B + B²
for cod, (ga, gb) in (('D1-I2', (5, 3)), ('D1-F5', (4, 3))):
    A_, B_ = grado_al_azar(ga), grado_al_azar(gb)
    g_ = grado_de(A_ * B_ + B_ ** 2)
    assert g_ == max(ga + gb, 2 * gb)
    chequea(cod, Integer(g_), {'multiplicó los grados en A · B': Integer(max(ga * gb, 2 * gb)),
                               'dio el grado del último sumando': Integer(2 * gb),
                               'sumó los grados de los dos sumandos': Integer(ga + gb + 2 * gb),
                               'elevó el grado al cuadrado en B²': Integer(max(ga + gb, gb ** 2))})


# 3. homogéneo
def homogeneo(terminos):
    """terminos: (suma al exponente de x en el primero, exponente de y del primero, exp. de x del segundo, el tercero)"""
    sx, ey1, ex2, (ex3, ey3) = terminos
    sol = [(mm, nn) for mm in range(0, 15) for nn in range(0, 15)
           if Poly(x ** (mm + sx) * y ** ey1 + x ** ex2 * y ** nn + x ** ex3 * y ** ey3, x, y).is_homogeneous]
    assert len(sol) == 1
    mm, nn = sol[0]
    gr = ex3 + ey3
    assert mm + sx + ey1 == gr and ex2 + nn == gr   # otro camino: igualar cada grado
    return mm, nn, gr, sx


for cod, t_ in (('D1-I3', (1, 3, 3, (2, 6))), ('D1-F7', (2, 2, 4, (3, 4)))):
    mm, nn, gr, sx = homogeneo(t_)
    chequea(cod, Integer(mm + nn), {'dio el grado del polinomio': Integer(gr), 'dio solo m': Integer(mm),
                                    'multiplicó m por n': Integer(mm * nn),
                                    'se olvidó del número que se suma al exponente de x': Integer(mm + sx + nn)})


# 4. signos: u − [v − (p1 + p2)]
def signos(u, v, p1, p2, primero, resto):
    """primero y resto: el contenido del corchete ya simplificado, en el orden en que se escribe"""
    assert expand(primero + resto - (v - p1 - p2)) == 0
    return u - v + p1 + p2, {
        'en el paréntesis le cambió el signo solo al primer término': u - (v - p1 + p2),
        'sacó el corchete como si tuviera un más adelante': u + (v - p1 - p2),
        'sacó el paréntesis como si tuviera un más adelante': u - (v + p1 + p2),
        'en el corchete le cambió el signo solo al primer término': u - primero + resto}


for cod, args in (('D1-I4', (3 * a, 2 * b, a, -b, 3 * b, -a)), ('D1-F1', (5 * x, 3 * y, 2 * x, -y, 4 * y, -2 * x))):
    corr, errs = signos(*args)
    assert iguales(corr, ex(sin_html(ITEMS[cod]['enun']).split(' es igual')[0]))
    chequea(cod, corr, errs)


# 5. exponentes: (base^e1)^e2 · base^e3 ÷ base^e4
for cod, (bs, e1, e2, e3, e4) in (('D1-I5', (x, 3, 2, 4, 5)), ('D1-F4', (a, 2, 3, 2, 4))):
    corr = bs ** (e1 * e2 + e3 - e4)
    assert simplify((bs ** e1) ** e2 * bs ** e3 / bs ** e4 - corr) == 0
    chequea(cod, corr, {'en la potencia de potencia sumó los exponentes': bs ** (e1 + e2 + e3 - e4),
                        'en el producto multiplicó los exponentes': bs ** (e1 * e2 * e3 - e4),
                        'al dividir restó al revés': bs ** (e4 - e1 * e2 - e3),
                        'al dividir dividió los exponentes': bs ** Rational(e1 * e2 + e3, e4)})


# 6. dividir con Ruffini: (x³ + c1·x + c0) ÷ (x − r)
def pol(coefs):
    return sum(c * x ** (len(coefs) - 1 - i) for i, c in enumerate(coefs))


for cod, (c1, c0, r_) in (('D1-I6', (-7, 6, 2)), ('D1-F6', (-13, 12, 3))):
    D_ = x ** 3 + c1 * x + c0
    q_, rr = div(D_, x - r_, x)
    cq, cr = ruffini([1, 0, c1, c0], r_)
    assert rr == cr == 0 and expand(pol(cq) - q_) == 0
    chequea(cod, q_, {f'en Ruffini usó −{r_}, el número del divisor con su signo': pol(ruffini([1, 0, c1, c0], -r_)[0]),
                      'no completó el dividendo con 0x²': pol(ruffini([1, c1, c0], r_)[0]),
                      'tomó el resto como un coeficiente más del cociente': pol(cq + [cr]),
                      'bajó los coeficientes sin operar': pol([1, 0, c1])})


# 7. el teorema del resto: P(x) entre x + r
for cod, (P_, r_) in (('D1-I7', (x ** 3 - 2 * x ** 2 + 4, 1)), ('D1-F2', (x ** 3 + 3 * x ** 2 - 5, 2))):
    corr = P_.subs(x, -r_)
    assert corr == rem(P_, x + r_, x)
    cs = Poly(P_, x).all_coeffs()
    cuad_negativo = sum(c * (-(r_ ** (3 - i)) if (3 - i) == 2 else (-r_) ** (3 - i)) for i, c in enumerate(cs))
    chequea(cod, corr, {f'reemplazó x por {r_}, con el signo del divisor': P_.subs(x, r_),
                        f'tomó (−{r_})² como −{r_ ** 2}': cuad_negativo,
                        'dio el término independiente': P_.subs(x, 0),
                        'le cambió el signo al resto': -corr})


# N2-1. valor numérico: a²b − a⁻¹b²
for cod, (aa, bb) in (('D2-I1', (F(3), F(-2))), ('D2-F3', (F(4), F(-1)))):
    corr = aa ** 2 * bb - aa ** -1 * bb ** 2
    assert Rational(corr.numerator, corr.denominator) == (a ** 2 * b - b ** 2 / a).subs({a: int(aa), b: int(bb)})
    R = lambda f_: Rational(f_.numerator, f_.denominator)
    chequea(cod, R(corr), {'tomó a⁻¹ como −a': R(aa ** 2 * bb - (-aa) * bb ** 2),
                           f'tomó (−{abs(int(bb))})² como −{int(bb) ** 2}': R(aa ** 2 * bb - aa ** -1 * (-(bb ** 2))),
                           'tomó a² como 2a': R(2 * aa * bb - aa ** -1 * bb ** 2),
                           'restó al revés': R(-corr)})


# N2-2. signos con tres niveles: u − {v − [w − (p1 + p2)]}
def signos3(u, v, w, p1, p2, corchete_primero, corchete_resto):
    paren = p1 + p2
    corr = u - (v - (w - paren))
    assert expand(corchete_primero + corchete_resto - (w - paren)) == 0
    return corr, {
        'en el paréntesis le cambió el signo solo al primer término': u - (v - (w - p1 + p2)),
        'sacó la llave como si tuviera un más adelante': u + (v - (w - paren)),
        'en el corchete le cambió el signo solo al primer término': u - (v - corchete_primero + corchete_resto),
        'sacó todo sin cambiar ningún signo': u - v - w - p1 + p2}


for cod, args in (('D2-I2', (a, 2 * b, a, b, -a, 2 * a, -b)), ('D2-F4', (x, 3 * y, x, y, -x, 2 * x, -y))):
    corr, errs = signos3(*args)
    assert iguales(corr, ex(sin_html(ITEMS[cod]['enun']).split(' es igual')[0]))
    chequea(cod, corr, errs)


# N2-3. el grado de una suma de dos del mismo grado: el mismo o menos
for cod, g_ in (('D2-I3', 4), ('D2-F1', 3)):
    vistos_ = {grado_de(grado_al_azar(g_) + grado_al_azar(g_)) for _ in range(40)}
    A_ = grado_al_azar(g_)
    vistos_.add(grado_de(A_ + (-A_ + x)))
    assert max(vistos_) == g_ and min(vistos_) < g_
    chequea(cod, f'{g_} o menos', {'creyó que la suma siempre tiene el grado de los sumandos': str(g_),
                                   'sumó los grados': str(2 * g_), 'multiplicó los grados': str(g_ * g_),
                                   'creyó que los términos de mayor grado se anulan siempre': '0'})


# N2-4. (b^(n + 2) − b^n) ÷ (b ± 1), por bⁿ: en puntos
def en_n(e1, e2):
    return all(e1.subs({n: nn, a: aa, x: aa}) == e2.subs({n: nn, a: aa, x: aa}) for nn in range(1, 5) for aa in (2, 3, 5))


for cod, (bs, s_) in (('D2-I4', (a, 1)), ('D2-F5', (x, -1))):
    divisor = bs + s_
    q_ = (bs ** (n + 2) - bs ** n) / divisor
    corr = q_ * bs ** n
    otro = bs ** n * (bs - s_)          # bⁿ(b² − 1) = bⁿ(b + 1)(b − 1)
    assert en_n(expand(otro * divisor), expand(bs ** (n + 2) - bs ** n))
    errs = {'no multiplicó por la potencia': otro,
            'factorizó la diferencia de cuadrados como un cuadrado': bs ** n * divisor * bs ** n,
            'multiplicó solo el primer término': bs ** (2 * n + 1) - s_ * bs ** n,
            'al multiplicar, multiplicó los exponentes': bs ** (n * (n + 1)) - s_ * bs ** (n * n)}
    it = ITEMS[cod]
    vistos = []
    for o in it['opciones']:
        v_ = corr if o.get('ok') else errs.get(o.get('error'))
        if not ok(v_ is not None, f'{cod}: el error «{o.get("error")}» no tiene su cuenta'):
            continue
        ok(en_n(ex(sin_html(o['t'])), v_), f'{cod}: «{sin_html(o["t"])}» no sale')
        if not o.get('ok'):
            vistos.append(o['error'])
    ok(sorted(vistos) == sorted(errs) and sum(1 for o in it['opciones'] if o.get('ok')) == 1, f'{cod}: los errores o la correcta')


# N2-5. el resto da R: x³ + kx² + c0 entre x − r
for cod, (c0, r_, R_) in (('D2-I5', (-4, 2, 8)), ('D2-F2', (-6, 3, 12))):
    P_ = x ** 3 + k * x ** 2 + c0
    s_ = solve(rem(P_, x - r_, x) - R_, k)
    bruto = [F(i, 3) for i in range(-60, 61) if r_ ** 3 + F(i, 3) * r_ ** 2 + c0 == R_]
    assert len(s_) == 1 and Rational(bruto[0].numerator, bruto[0].denominator) == s_[0]
    chequea(cod, s_[0], {'reemplazó x por el número del divisor con su signo': solve(P_.subs(x, -r_) - R_, k)[0],
                         'igualó el resto a 0': solve(P_.subs(x, r_), k)[0],
                         'tomó el cubo como el número por 3': solve(3 * r_ + k * r_ ** 2 + c0 - R_, k)[0],
                         'tomó x² como x al reemplazar': solve(r_ ** 3 + k * r_ + c0 - R_, k)[0]})

# los pares: los mismos errores, y el final en otro orden
for ini, fin in (('DIAG_N1', 'DIAG_N1_FINAL'), ('DIAG_N2', 'DIAG_N2_FINAL')):
    cods_i = [it['cod'] for it in DIAG[ini]]
    pares = [it['par'] for it in DIAG[fin]]
    ok(sorted(pares) == sorted(cods_i), f'{fin}: los pares no son los del inicial')
    ok(pares != cods_i, f'{fin}: el final va en el mismo orden que el inicial')
    ok([it['cod'][-1] for it in DIAG[ini]] == [str(i) for i in range(1, len(cods_i) + 1)], f'{ini}: los códigos')
    for it in DIAG[fin]:
        par = ITEMS[it['par']]
        e1 = sorted(o['error'] for o in par['opciones'] if o.get('error'))
        e2 = sorted(o['error'] for o in it['opciones'] if o.get('error'))
        # los mismos errores; los que nombran sus números, con otros números (y el F3, con otras cosas)
        norma = lambda es: sorted(re.sub(r'−?\d+|[a-zA-Z]', '#', e_) for e_ in es)
        ok(norma(e1) == norma(e2) or it['cod'] == 'D1-F3', f'{it["cod"]}: no tiene los mismos errores que {it["par"]}')
ok(len(DIAG['DIAG_N1']) == 7 and len(DIAG['DIAG_N2']) == 5, 'los autodiagnósticos: 7 y 5 ítems')
print(f'  {len(ITEMS)} ítems, cada opción desde su error; los pares con los mismos errores')

# ══════════════ la página, las rayas y la lámina ══════════════
print('\n══ La página, las rayas y la lámina ══')
lamina = LAMINA.read_text(encoding='utf-8')
for nombre, texto in (('la página', pagina), ('los datos', fuente), ('la lámina', lamina), ('los ejercicios', fuente_ej)):
    ok('—' not in texto, f'{nombre}: tiene rayas (—)')
for src_ in ('expresiones-ejercicios.js', 'expresiones-niveles.js'):
    ok(f'<script src="{src_}"></script>' in pagina and f'<script src="{src_}"></script>' in lamina, f'falta {src_}')
ok(pagina.index('<script src="expresiones-ejercicios.js">') < pagina.index('<script src="expresiones-niveles.js">'), 'el orden de los guiones')
guion_lamina = lamina[lamina.index('<script src="expresiones-niveles.js"></script>'):]
for prohibido in ('.letra', '.res', '.pistas', 'o.ok', '.ok ', 'conceptual', 'dudoso', 'avisoPoli', 'error'):
    ok(prohibido not in guion_lamina, f'la lámina lee {prohibido}')
ok('visto' not in pagina, 'la página marca ejercicios vistos (no van marcados)')
ok('Lo importante es no dejar de hacerse preguntas.' in pagina, 'la cita de la tapa')
datos_c = (RAIZ / 'cursillo_datos.py').read_text(encoding='utf-8')
ok("'cursillo/clases/expresiones-niveles.html'" in datos_c, 'cursillo_datos.py no enlaza la clase')
ok("'cursillo/clases/expresiones-niveles-lamina.html'" in datos_c, 'cursillo_datos.py no enlaza la lámina')

print()
if fallos:
    print(f'{len(fallos)} FALLAS')
    sys.exit(1)
print('Todo bien: los 40 por el verificador de la teoría, el Poli y los sin clave, los 15 del nivel 2 '
      'por dos caminos, las categorías y sus colores, los 24 ítems desde sus errores y la lámina sin la clave.')
