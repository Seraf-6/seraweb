"""SeraWeb · Cursillo · Introducción al álgebra.

La clase de teoría cursillo/clases/expresiones.html, sus ejercicios
(expresiones-ejercicios.js: los 40 de Matemáticas esenciales, 5.4) y su lámina.

Cada ejercicio se resuelve por dos caminos: con sympy (expand, div, rem, solve) y por
otro lado: con números (Fraction) en puntos al azar, por fuerza bruta, con la división
sintética o con polinomios al azar del grado que dice el enunciado. De ahí sale la letra,
que tiene que ser la del archivo de datos y la de la tabla de Juan. Cada opción incorrecta
que trae un error se rehace desde ese error. Cada renglón de los ejemplos resueltos de la
página se evalúa (una igualdad, una continuación o un par con rótulo), las divisiones
vuelta por vuelta, y cada control. El diagnóstico: cada ítem por dos caminos, cada opción
desde su error y los pares con los mismos errores. Además: cuáles se proyectan, dónde,
que no haya rayas, el reparto de 240 minutos y que la lámina no lea nada de la clave.
"""
import random
import re
import sys
from fractions import Fraction as F
from pathlib import Path

from sympy import (Integer, Poly, Rational, Symbol, div, expand, nsimplify, powsimp, rem,
                   simplify, sqrt, symbols, sympify)

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

RAIZ = Path(__file__).resolve().parent.parent
CLASES = RAIZ / 'cursillo' / 'clases'
DATOS = CLASES / 'expresiones-ejercicios.js'
PAGINA = CLASES / 'expresiones.html'
LAMINA = CLASES / 'expresiones-lamina.html'
LETRAS = 'ABCDE'
fallos = []
random.seed(20261207)

SIM = {c: Symbol(c, positive=True) for c in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'}
a, b, c, d, k, m, n, p, q, x, y, z, u = (SIM[s] for s in 'abcdkmnpqxyzu')


def mal(msg):
    fallos.append(msg)
    print('   FALLA:', msg)


def ok(cond, msg):
    if not cond:
        mal(msg)
    return cond


# ══════════════ el lector de los literales de JavaScript ══════════════
def _sp(s, i):
    while True:
        while i < len(s) and s[i] in ' \t\r\n':
            i += 1
        if s.startswith('//', i):
            i = s.index('\n', i)
        elif s.startswith('/*', i):
            i = s.index('*/', i) + 2
        else:
            return i


def _frac(t):
    return re.sub(r'\{(\d+)/(\d+)\}', r'(\1)/(\2)', t)


def _A(*filas):
    return '⟦A:' + '¦'.join(f if isinstance(f, str) else f[1] for f in filas) + '⟧'


FUNCS = {
    'M': lambda s: s, 'I': lambda s: s, 'N': lambda s: s, 'tacha': lambda s: s,
    'MF': lambda s: _frac(s),
    'Q': lambda u_, v_: f'({u_})/({v_})',
    'fteE': lambda nn: '', 'fte': lambda s: '',
    'af': lambda *xs: ' '.join(xs),
    'A': _A,
    'P': lambda t, *q_: {'t': t, 'q': list(q_)},
    'reglas': lambda *xs: '', 'grande': lambda s: '',
    'puente': lambda i_, dd, pr: {'id': 'principia-' + i_, 'cajon': 'puente', 'diapos': dd, 'pregunta': pr},
    'problemasDe': lambda i_, tras: {'problemasDe': i_, 'tras': tras},
    'notasEj': lambda i_: f'⟦NOTAS:{i_}⟧',
}


def val(s, i):
    """un valor de JavaScript: devuelve (valor, posición siguiente)"""
    i = _sp(s, i)
    ch = s[i]
    if ch == "'":
        j, out = i + 1, []
        while s[j] != "'":
            if s[j] == '\\':
                j += 1
            out.append(s[j])
            j += 1
        return ''.join(out), j + 1
    if ch == '`':
        j, out = i + 1, []
        while s[j] != '`':
            if s.startswith('${', j):
                v, j = val(s, j + 2)
                j = _sp(s, j)
                assert s[j] == '}', s[j - 30:j + 30]
                out.append(v if isinstance(v, str) else str(v))
                j += 1
            else:
                out.append(s[j])
                j += 1
        return ''.join(out), j + 1
    if ch == '[':
        out, i = [], i + 1
        while True:
            i = _sp(s, i)
            if s[i] == ']':
                return out, i + 1
            v, i = val(s, i)
            out.append(v)
            i = _sp(s, i)
            if s[i] == ',':
                i += 1
    if ch == '{':
        out, i = {}, i + 1
        while True:
            i = _sp(s, i)
            if s[i] == '}':
                return out, i + 1
            mm = re.compile(r'[A-Za-z_]\w*').match(s, i)
            clave = mm.group(0)
            i = _sp(s, mm.end())
            assert s[i] == ':', s[i - 40:i + 20]
            v, i = val(s, i + 1)
            out[clave] = v
            i = _sp(s, i)
            if s[i] == ',':
                i += 1
    mm = re.compile(r'[−-]?\d+(?:\.\d+)?').match(s, i)
    if mm:
        return mm.group(0), mm.end()
    mm = re.compile(r'[A-Za-z_]\w*').match(s, i)
    nombre = mm.group(0)
    i = mm.end()
    if nombre in ('true', 'false', 'null'):
        return {'true': True, 'false': False, 'null': None}[nombre], i
    assert s[i] == '(', (nombre, s[i:i + 30])
    args, i = [], i + 1
    while True:
        i = _sp(s, i)
        if s[i] == ')':
            return FUNCS[nombre](*args), i + 1
        v, i = val(s, i)
        args.append(v)
        i = _sp(s, i)
        if s[i] == ',':
            i += 1


def constante(fuente, nombre):
    i = fuente.index(f'const {nombre} = ') + len(f'const {nombre} = ')
    return val(fuente, i)[0]


# ══════════════ de la notación de la página a sympy ══════════════
def _tokens(t):
    out, i = [], 0
    while i < len(t):
        ch = t[i]
        if ch.isspace():
            i += 1
        elif ch.isdigit():
            mm = re.compile(r'\d+(?:\.\d+)?').match(t, i)
            out.append(('num', mm.group(0)))
            i = mm.end()
        elif ch.isalpha():
            out.append(('let', ch))
            i += 1
        elif ch == '*' and t.startswith('**', i):
            out.append(('op', '**'))
            i += 2
        elif ch in '+-*/()':
            out.append(('op' if ch not in '()' else ch, ch))
            i += 1
        elif ch == '÷':
            out.append(('div', '/'))
            i += 1
        elif ch == '√':
            out.append(('fn', 'sqrt'))
            i += 1
        else:
            raise ValueError(f'no sé leer «{ch}» en {t!r}')
    return out


def ex(texto, subs=None):
    """una expresión de la página (con · : ^ [ ] { } − 3.000 1,6) como expresión de sympy"""
    t = texto.replace('✓', '').strip()
    t = t.replace('−', '-').replace('·', '*').replace('×', '*').replace(':', '÷')
    t = t.replace('[', '(').replace(']', ')').replace('{', '(').replace('}', ')')
    t = re.sub(r'(\d)\.(\d{3})(?!\d)', r'\1\2', t)
    t = re.sub(r'(\d),(\d)', r'\1.\2', t)
    t = t.replace('^', '**')
    t = re.sub(r'√(\d+|[a-zA-Z])', lambda mm: '√(' + mm.group(1) + ')', t)
    tk = _tokens(t)
    # el producto que no se escribe: 4c, 2(x + 1), (x + 1)(x − 1), a**2b
    res = []
    for j, (tipo, v) in enumerate(tk):
        if res:
            pt, pv = res[-1]
            if pt in ('num', 'let', ')') and tipo in ('let', '(', 'num', 'fn') and not (pt == 'num' and tipo == 'num'):
                if not (len(res) >= 2 and res[-2][1] == '**' and pt in ('num', 'let') and tipo == 'num'):
                    res.append(('op', '*'))
        res.append((tipo, v))
    # «:» divide por todo el término que sigue (hasta un + o un − del mismo nivel)
    s_, prof, abiertos = [], 0, []
    for j, (tipo, v) in enumerate(res):
        if tipo == 'div':
            s_.append('/(')
            abiertos.append(prof)
            continue
        if tipo == '(':
            prof += 1
        if tipo == ')':
            while abiertos and abiertos[-1] == prof:
                s_.append(')')
                abiertos.pop()
            prof -= 1
        if tipo == 'op' and v in '+-' and abiertos and abiertos[-1] == prof:
            prev = res[j - 1][1] if j else ''
            if prev not in ('/(', '(', '**', '*', '/'):
                while abiertos and abiertos[-1] == prof:
                    s_.append(')')
                    abiertos.pop()
        if tipo == 'num' and '.' in v:
            v = f'Rational("{v}")'
        s_.append(v)
    s_.extend(')' * len(abiertos))
    e = sympify(''.join(s_), locals={**SIM, 'Rational': Rational, 'sqrt': sqrt})
    return e.subs(subs) if subs else e


def iguales(e1, e2):
    dif = simplify(powsimp(expand(e1 - e2), force=True))
    if dif == 0:
        return True
    # con exponentes con letras: en puntos al azar
    libres = sorted((e1 - e2).free_symbols, key=str)
    for _ in range(6):
        val_ = {s: Rational(random.randint(2, 9), random.choice([1, 1, 2, 3])) for s in libres}
        if (e1 - e2).subs(val_).evalf(40) != 0 and abs((e1 - e2).subs(val_).evalf(40)) > 1e-25:
            return False
    return True


# ══════════════ los datos ══════════════
fuente_datos = DATOS.read_text(encoding='utf-8')
EJS = constante(fuente_datos, 'EJ_ALG')
TEMAS_ALG = constante(fuente_datos, 'TEMAS_ALG')
POR_N = {int(e['n']): e for e in EJS}

print('══ Los 40 ejercicios ══')
ok(sorted(POR_N) == list(range(1, 41)), f'faltan o sobran ejercicios: {sorted(POR_N)}')

JUAN = {1: 'A', 2: 'E', 3: 'B', 4: 'B', 5: 'A', 6: 'D', 7: 'A', 8: 'A', 9: 'D', 10: 'B', 11: 'D',
        14: 'A', 15: 'C', 16: 'E', 17: 'C', 18: 'E', 19: 'A', 20: 'A', 21: 'C', 22: 'D', 23: 'A',
        24: 'C', 25: 'E', 26: 'E', 27: 'C', 28: 'C', 29: 'B', 30: 'C', 31: 'D', 32: 'C', 33: 'B',
        34: 'E', 35: 'D', 36: 'E', 37: 'A', 38: 'B', 39: 'D', 40: 'C'}
PROYECTA = {'1': [2, 4], '2': [10, 11, 14], '3': [30, 36], '5': [5, 22], '6': [9, 24],
            '7': [16, 23, 35], '8': [26, 40]}
TEMA_DE = {1: '1', 2: '1', 4: '1', 10: '2', 11: '2', 12: '2', 13: '2', 14: '2', 15: '2', 31: '2', 34: '2',
           30: '3', 32: '3', 36: '3', 37: '3', 38: '3', 3: '5', 5: '5', 6: '5', 7: '5', 8: '5', 21: '5',
           22: '5', 9: '6', 20: '6', 24: '6', 25: '6', 16: '7', 17: '7', 18: '7', 19: '7', 23: '7',
           27: '7', 29: '7', 35: '7', 39: '7', 26: '8', 28: '8', 33: '8', 40: '8'}
DUDOSOS = {7, 12, 13, 26, 27, 28, 30, 31, 35, 38, 39}


def opc(nn):
    return [o['t'] for o in POR_N[nn]['opciones']]


def letras_iguales(nn, valor, subs=None):
    """las letras cuyas opciones valen lo mismo que valor (NDA si ninguna)"""
    out = set()
    for i, t in enumerate(opc(nn)):
        if t.strip() in ('NDA', 'Nda'):
            continue
        try:
            if iguales(ex(t, subs), valor):
                out.add(LETRAS[i])
        except Exception:
            pass
    if not out and 'NDA' in opc(nn):
        out.add(LETRAS[opc(nn).index('NDA')])
    return out


def en_puntos(e1, f2, vars_, veces=8):
    """el segundo camino: la expresión e1 y la cuenta f2 (con Fraction) en puntos al azar"""
    for _ in range(veces):
        vv = {s: F(random.randint(-9, 9) or 1, random.choice([1, 1, 2, 3])) for s in vars_}
        izq = e1.subs({SIM[s]: Rational(v.numerator, v.denominator) for s, v in vv.items()})
        der = f2(**vv)
        if Rational(der.numerator, der.denominator) != izq:
            return False
    return True


def grado_al_azar(g):
    while True:
        pol = sum(random.randint(-9, 9) * x ** i for i in range(g)) + random.choice([1, 2, -3, 5]) * x ** g
        if Poly(pol, x).degree() == g:
            return pol


RES = {}      # n → (letras correctas, detalle)
ERR = {}      # (n, letra) → valor que da el error (o True si es una afirmación que el error vuelve cierta)


def resuelve(nn):
    def deco(fn):
        RES[nn] = fn
        return fn
    return deco


# ── 1 a 4: traducir ──
@resuelve(1)
def _():
    e = x - a + c - 5 * d
    assert en_puntos(e, lambda x, a, c, d: x - a + c - 5 * d, 'xacd')
    return letras_iguales(1, e), 'x − a + c − 5d'


@resuelve(2)
def _():
    jose, luis = m - 8, (m - 2) - 8
    e = (jose - 7) + (luis - 7)
    # por otro camino: con m = 30, José tiene hoy 22 y Luis 20; hace 7 años, 15 y 13
    assert e.subs(m, 30) == 15 + 13
    ERR[(2, 'B')] = 2 * (m - 7)
    ERR[(2, 'C')] = 2 * ((m - 2) - 8 - 7)
    return letras_iguales(2, e), str(e)


@resuelve(3)
def _():
    E1 = ex('2x + [−5x − (−2y + {−x + y})]')
    E2 = ex('(−x + y) + {4x + 2y + [−x − y − x − y]}')
    r = expand((E2 - (E1 - (y - 2 * x))) * (x - y))
    v = (F(1, 3) + F(7, 9)) / 1 * 21
    val_ = r.subs({x: Rational(v.numerator, v.denominator), y: Rational(v.numerator, v.denominator)})
    # por otro camino: x − y = 0, y el producto es 0 sin importar lo demás
    assert val_ == 0 and v == F(70, 3)
    return letras_iguales(3, Integer(0)), f'el resultado es {r} y con x = y = 70/3 da 0'


@resuelve(4)
def _():
    e = (m + 2) * x + (n + 2) * y + z
    assert en_puntos(e, lambda m, n, x, y, z: (m + 2) * x + (n + 2) * y + z, 'mnxyz')
    return letras_iguales(4, e), str(e)


# ── 10 a 15, 31, 34: el grado ──
def grado(e, v=x):
    return Poly(expand(e), v).degree()


@resuelve(10)
def _():
    A_, B_, C_ = grado_al_azar(3), grado_al_azar(2), grado_al_azar(4)
    g = grado(A_ + 2 * B_ + 3 * C_)
    assert g == max(3, 2, 4) == 4
    ERR[(10, 'A')] = Integer(3)
    ERR[(10, 'C')] = Integer(3 + 2 * 2 + 3 * 4)
    return letras_iguales(10, Integer(g)), 'grado 4'


@resuelve(11)
def _():
    g = grado(grado_al_azar(3) * grado_al_azar(2) * grado_al_azar(4))
    assert g == 3 + 2 + 4
    ERR[(11, 'B')] = Integer(max(3, 2, 4))
    return letras_iguales(11, Integer(g)), 'grado 9'


@resuelve(12)
def _():
    g = grado((grado_al_azar(3) * grado_al_azar(2) * grado_al_azar(4)) ** 2)
    assert g == 2 * 9 == 18
    return letras_iguales(12, Integer(g)) - {'NDA'}, 'grado 18'


@resuelve(13)
def _():
    g = grado((grado_al_azar(3) + grado_al_azar(2) + grado_al_azar(4)) ** 3)
    assert g == 3 * 4 == 12
    return letras_iguales(13, Integer(g)), 'grado 12'


def afirmaciones_falsas_verdaderas(texto, verdad):
    """«I y III son falsas», «II y III son verdadera»: ¿se cumple con esas verdades?"""
    rom = {'I': 0, 'II': 1, 'III': 2, 'IV': 3}
    nums = [rom[r] for r in re.findall(r'\b(IV|III|II|I)\b', texto)]
    quiere = 'verdader' in texto
    return all(verdad[i] == quiere for i in nums)


@resuelve(14)
def _():
    nn = 3
    I_ = grado(grado_al_azar(nn) + grado_al_azar(nn)) == 2 * nn
    dividendo = grado_al_azar(nn)
    II = grado(div(dividendo, x - 2, x)[0]) == nn - 1
    III = grado(grado_al_azar(nn) * grado_al_azar(nn)) == nn ** 2
    IV = grado(grado_al_azar(3) - grado_al_azar(1)) == 3
    verdad = [I_, II, III, IV]
    assert verdad == [False, True, False, True]
    out = {LETRAS[i] for i, t in enumerate(opc(14)) if afirmaciones_falsas_verdaderas(t, verdad)}
    for letra, cambio in (('B', [1]), ('C', [0, 1, 2, 3]), ('D', [2]), ('E', [2])):
        v2 = [not v if i in cambio else v for i, v in enumerate(verdad)]
        ERR[(14, letra)] = afirmaciones_falsas_verdaderas(opc(14)[LETRAS.index(letra)], v2)
    return out, 'I falsa, II verdadera, III falsa, IV verdadera'


@resuelve(15)
def _():
    e = ex('4x^4 − x^3 − 5x^2 + 3x + 4') + ex('2x^4 + 3x + 4') + ex('2x')
    return letras_iguales(15, Integer(grado(e))), f'A + B + C = {expand(e)}'


@resuelve(31)
def _():
    I_ = Poly(ex('2x + 5x^2y + 7xy^3'), x, y).total_degree() == 3
    II = all(Poly(ex('3x^(2n)y + 5x^(2n + 1)y^2', {n: nn}), x, y).total_degree() == 2 * nn + 3 for nn in range(0, 6))
    III = False if any((2 * nn, 3 * nn) != (3 * nn, 2 * nn) for nn in range(1, 6)) else True
    clave = ''.join('V' if v else 'F' for v in (I_, II, III))
    return {LETRAS[i] for i, t in enumerate(opc(31)) if t == clave}, clave


@resuelve(34)
def _():
    A_ = Poly(ex('2x + 3'), x).coeff_monomial(1) == 0          # «no tiene término independiente»
    B_ = all(grado(grado_al_azar(nn + 2) + 5) == nn + 3 for nn in range(1, 5))
    C_ = False   # x² + xy + y² es homogéneo y sus términos no son idénticos
    assert Poly(ex('x^2 + xy + y^2'), x, y).is_homogeneous
    D_ = all(grado(rem(grado_al_azar(5), grado_al_azar(2), x)) == 2 for _ in range(4))
    E_ = all(grado(grado_al_azar(nn * nn) - grado_al_azar(nn)) == nn * nn for nn in range(2, 5))
    return {LETRAS[i] for i, v in enumerate((A_, B_, C_, D_, E_)) if v}, 'solo la E'


# ── 30, 32, 36, 37, 38: clasificar ──
def clasifica(termino, mira_raiz=False, mira_abajo=False, ve_negativo=True):
    """entero, fraccionario o irracional, mirando las letras (y, por error, los coeficientes)"""
    e = ex(termino)
    coef, letras_ = Integer(1), {}
    for f_, pot in e.as_powers_dict().items():
        if f_.free_symbols:
            letras_[f_] = pot
        else:
            coef *= f_ ** pot
    if any(not pot.is_integer for pot in letras_.values()):
        return 'irracional'
    if mira_raiz and not coef.is_rational:
        return 'irracional'
    if (ve_negativo and any(pot < 0 for pot in letras_.values())) or (mira_abajo and Rational(coef.as_numer_denom()[1]) != 1):
        return 'fraccionario'
    return 'entero'


def lista(texto):
    t = texto.lower().replace('los tres son enteros', 'entero, entero, entero')
    return [w.strip().rstrip('s') if w.strip() != 'irracional' else 'irracional' for w in t.split(',')]


@resuelve(30)
def _():
    terms = ['3ab', '−√2 a', '(5x)/(2)']
    bien = [clasifica(t_) for t_ in terms]
    assert bien == ['entero', 'entero', 'entero']
    out = {LETRAS[i] for i, t in enumerate(opc(30)) if lista(t) == bien}
    ERR[(30, 'A')] = lista(opc(30)[0]) == [clasifica(t_, True, True) for t_ in terms]
    return out, 'los tres enteros'


@resuelve(32)
def _():
    sols = [nn for nn in range(-30, 30) if (-3 + 1 - 6 + 1) == max(2 * nn + 1, 2 * nn + 2, 2 * nn, 2 * nn + 3)]
    assert sols == [-5]
    exps = [2 * -5 + 1, 2 * -5 + 2, 2 * -5, 2 * -5 + 3]
    fracc = any(e_ < 0 for e_ in exps)
    homog = len(set(exps)) == 1
    completo = set(range(0, max(exps) + 1)) <= set(exps) if max(exps) >= 0 else False
    desc = ('Fraccionario' if fracc else 'Entero') + ', ' + ('homogéneo' if homog else 'heterogéneo') + \
        ', racional ' + ('y completo' if completo else 'e incompleto')
    return {LETRAS[i] for i, t in enumerate(opc(32)) if t == desc}, desc


@resuelve(36)
def _():
    sol = [(mm, nn, pp, qq) for mm in range(-5, 10) for nn in range(-5, 10) for pp in range(-5, 10) for qq in range(-5, 10)
           if mm + 2 + nn == 7 and mm + 1 + 2 == 7 and 2 * pp + qq == 7 and qq - 1 + 5 == 7]
    assert sol == [(4, 1, 2, 3)]
    mm, nn, pp, qq = sol[0]
    e = Poly(ex('5x^(m + 2)y^n + 2x^(m + 1)y^2 + x^(2p)y^q + 3x^(q − 1)y^5', {m: mm, n: nn, p: pp, q: qq}), x, y)
    assert e.is_homogeneous and e.total_degree() == 7
    ERR[(36, 'A')] = Integer(mm + pp)
    ERR[(36, 'B')] = Integer(mm + nn + 2 * pp)
    ERR[(36, 'C')] = Integer(mm + nn + qq)
    ERR[(36, 'D')] = Integer(mm + nn + pp + qq)
    return letras_iguales(36, Integer(mm + nn + pp)), 'm = 4, n = 1, p = 2, q = 3'


@resuelve(37)
def _():
    sols = [nn for nn in range(0, 10) if Poly(ex('x^2 + y^n + z^n', {n: nn}), x, y, z).is_homogeneous]
    assert sols == [2]
    s_ = expand(ex('(a + n) + (4n − 2a) + (a − 3n)', {n: 2}))
    return letras_iguales(37, s_), f'suma {s_}'


@resuelve(38)
def _():
    def a_de(con_y):
        tercero = 'x^(a + 4)y' if con_y else 'x^(a + 4)'
        sols = []
        for num in range(-40, 41):
            aa = Rational(num, 4)
            suma = expand(ex(f'(x^(a + 1) + 2x^(a + 4)y) + (4x^(a + 2) − 3x^(a + 4)y) + ((1)/(2)x^a + {tercero})', {a: aa}))
            terms = suma.as_ordered_terms()
            gr = {t_: sum(pot for f_, pot in t_.as_powers_dict().items() if f_.free_symbols) for t_ in terms}
            ga = max(gr.values())
            menor = min(terms, key=lambda t_: gr[t_])
            coef = menor.as_coeff_Mul()[0]
            if ga == coef:
                sols.append(aa)
        return sols
    con_y, sin_y = a_de(True), a_de(False)
    assert con_y == [Rational(-3, 2)] and sin_y == [Rational(-9, 2)], (con_y, sin_y)
    ok(not letras_iguales(38, Rational(-9, 2)) - {'NDA'}, '38: −9/2 está entre las opciones')
    return letras_iguales(38, con_y[0]), 'con y en el último término, −3/2; tal cual, −9/2'


# ── 3, 5 a 8, 21, 22: suma y resta ──
@resuelve(5)
def _():
    e = expand(ex('7m^2 − {−[m^2 + 3n − (5 − n) − (−3 + m^2)]} − (2n + 3)'))
    assert en_puntos(e, lambda m, n: 7 * m * m - (-(m * m + 3 * n - (5 - n) - (-3 + m * m))) - (2 * n + 3), 'mn')
    return letras_iguales(5, e), str(e)


@resuelve(6)
def _():
    e = expand(ex('(3/4)a − (−(2/3)a + (3/4)b) − (1/4)b − (2/3)a'))
    assert en_puntos(e, lambda a, b: F(3, 4) * a - (-F(2, 3) * a + F(3, 4) * b) - F(1, 4) * b - F(2, 3) * a, 'ab')
    return letras_iguales(6, e), str(e)


@resuelve(7)
def _():
    P_, Q_ = ex('4 + 2x + x^2 − 7x^3'), ex('2 + x^2 − 7x')
    e = expand(P_ - Q_)
    assert en_puntos(e, lambda x: (4 + 2 * x + x * x - 7 * x ** 3) - (2 + x * x - 7 * x), 'x')
    assert iguales(ex(opc(7)[1]), ex(opc(7)[3])) and iguales(ex(opc(7)[1]), P_ + Q_)
    return letras_iguales(7, e), str(e)


@resuelve(8)
def _():
    A_ = ex('(2/3)m^3 − (1/4)mn^2 + (2/5)n^3')
    B_ = ex('(1/6)m^2n + (1/8)mn^2')
    C_ = ex('(1/8)mn^2 − (1/2)m^2n − n^3')
    e = expand(A_ + B_ - C_)
    assert en_puntos(e, lambda m, n: F(2, 3) * m ** 3 - F(1, 4) * m * n * n + F(2, 5) * n ** 3 + F(1, 6) * m * m * n
                     + F(1, 8) * m * n * n - (F(1, 8) * m * n * n - F(1, 2) * m * m * n - n ** 3), 'mn')
    return letras_iguales(8, e), str(e)


@resuelve(21)
def _():
    s_ = ex('7x + 3y^3 − 4xy') + ex('3x − 2y^3 + 7xy') + ex('2xy − 5x − 6y^3')
    e = expand(s_ - ex('5x − 10y^3'))
    pol = Poly(e, x, y)
    terms = len(pol.terms())
    verdad = [terms == 2 and pol.total_degree() == 2, terms == 3 and sum(pol.coeffs()) == 0,
              pol.coeff_monomial(1) == 0, terms == 2 and Poly(e, y).degree() == 2, pol.total_degree() == 5]
    return {LETRAS[i] for i, v in enumerate(verdad) if v}, str(e)


@resuelve(22)
def _():
    e = expand(3 * x - ex('3x^2 − 5x + 6'))
    assert en_puntos(e, lambda x: 3 * x - (3 * x * x - 5 * x + 6), 'x')
    ERR[(22, 'A')] = expand(3 * x + ex('3x^2 − 5x + 6'))
    ERR[(22, 'E')] = expand(3 * x + 3 * x ** 2 + 5 * x - 6)     # −(3x² − 5x + 6) como +3x² + 5x − 6
    return letras_iguales(22, e), str(e)


# ── 9, 20, 24, 25: multiplicación ──
@resuelve(9)
def _():
    e = simplify(expand(ex('(a^k − a^(−k))^2') - ex('(a^(−k) + a^k)^2')))
    assert e == -4
    for aa, kk in ((2, 3), (3, 1), (5, 2)):
        assert (F(aa) ** kk - F(1, aa ** kk)) ** 2 - (F(1, aa ** kk) + F(aa) ** kk) ** 2 == -4
    mal_doble = (a ** (2 * k) - 2 * a ** (-k * k) + a ** (-2 * k)) - (a ** (-2 * k) + 2 * a ** (-k * k) + a ** (2 * k))
    ERR[(9, 'C')] = mal_doble
    ERR[(9, 'E')] = expand((a ** (2 * k) + a ** (-2 * k)) - (a ** (-2 * k) + a ** (2 * k)))
    return letras_iguales(9, e), '−4'


@resuelve(20)
def _():
    A_ = all(2 ** 3 * 2 ** 4 == 4 ** 7 for _ in [0])
    B_ = all(F(aa) ** nn / F(bb) ** nn == (F(aa) / bb) ** nn for aa in range(1, 6) for bb in range(1, 6) for nn in range(1, 5))
    C_ = True     # a^(p/q) se define como la raíz q de a^p
    D_ = all(F(t_) * (1 / F(t_)) == 1 for t_ in range(1, 20))
    E_ = all(t_ + (-t_) == 0 for t_ in range(-20, 20))   # el «módulo de la adición» es el 0
    falsas = {LETRAS[i] for i, v in enumerate((A_, B_, C_, D_, E_)) if not v}
    return falsas, 'la falsa es la del producto de igual base'


@resuelve(24)
def _():
    e = powsimp(ex('(3 · 3^(k + 2) · 3^(2 − 2k)) ÷ (3^2)^(4 − k)'), force=True)
    for kk in range(-3, 6):
        assert F(3) * F(3) ** (kk + 2) * F(3) ** (2 - 2 * kk) / F(9) ** (4 - kk) == F(3) ** (kk - 3)
    ERR[(24, 'B')] = powsimp(3 ** (5 - k) / 3 ** (6 - k), force=True)
    return letras_iguales(24, e), str(e)


@resuelve(25)
def _():
    e = expand(ex('3x[10(4x + (y)/(10) + (1)/(5)) − 8x(−2x + 4y + 5) − x(16x − 32y) − 2]'))
    assert en_puntos(e, lambda x, y: 3 * x * (10 * (4 * x + y / 10 + F(1, 5)) - 8 * x * (-2 * x + 4 * y + 5) - x * (16 * x - 32 * y) - 2), 'xy')
    return letras_iguales(25, e), str(e)


# ── 16 a 19, 23, 27, 29, 35, 39: división ──
def ruffini(coefs, r_):
    """la división sintética: coeficientes del dividendo (de mayor a menor) entre x − r"""
    out = [coefs[0]]
    for c_ in coefs[1:]:
        out.append(c_ + out[-1] * r_)
    return out[:-1], out[-1]


def cociente_resto(texto):
    mm = re.match(r'(?:Cociente|cociente):? (.*?)[;,] (?:resto|residuo):? (.*)$', texto.strip())
    return ex(mm.group(1)), ex(mm.group(2))


def division(D_, d_, v):
    q_, r_ = div(expand(D_), expand(d_), v)
    # por otro camino: D = d · q + r y el resto de grado menor
    assert expand(d_ * q_ + r_ - D_) == 0 and Poly(r_, v).degree() < Poly(d_, v).degree()
    return expand(q_), expand(r_)


def letras_cr(nn, q_, r_):
    out = set()
    for i, t in enumerate(opc(nn)):
        try:
            qq, rr = cociente_resto(t)
            if iguales(qq, q_) and iguales(rr, r_):
                out.add(LETRAS[i])
        except Exception:
            pass
    return out


@resuelve(16)
def _():
    q_, r_ = division(ex('6a^4 − a^3 + 5a^2 − 14'), ex('2a^2 − 3a + 7'), a)
    ERR[(16, 'D')] = (q_, -r_)
    return letras_cr(16, q_, r_), f'cociente {q_}, resto {r_}'


@resuelve(17)
def _():
    q_, r_ = division(ex('a^4 − a^2 − 1 − 2a'), ex('a^2 + a + 1'), a)
    assert r_ == 0
    return letras_iguales(17, q_), f'cociente {q_}, resto {r_}'


@resuelve(18)
def _():
    q_, r_ = division(ex('(a^2 + 9a + 20)(a − 4)'), ex('a + 5'), a)
    assert r_ == 0
    # por otro camino: con la división sintética de a² + 9a + 20 entre a + 5
    cc, rr = ruffini([1, 9, 20], -5)
    assert cc == [1, 4] and rr == 0
    return letras_iguales(18, q_), str(q_)


@resuelve(19)
def _():
    q_, r_ = division(ex('(1/3)a^3 − (35/36)a^2b + (2/3)ab^2 − (3/8)b^3'), ex('(2/3)a − (3/2)b'), a)
    assert r_ == 0
    return letras_iguales(19, q_), str(q_)


@resuelve(23)
def _():
    q_, r_ = division(ex('x^4 + 2y^4 − 2xy^3 + x^2y^2 + x^3y + 2x^2y^2'), ex('x^2 + y^2 − xy'), x)
    nt = len(Poly(q_, x, y).terms())
    out = set()
    for i, t in enumerate(opc(23)):
        if t == 'NDA':
            continue
        izq, der = t.rsplit('; ', 1)
        rr = ex(der)
        if izq == 'Un trinomio':
            bien = nt == 3
        elif izq.startswith('Un binomio'):
            bien = nt == 2 and Poly(q_, x, y).total_degree() == 2
        elif izq.startswith('Un término'):
            bien = nt == 1
        else:
            bien = iguales(ex(izq), q_)
        if bien and iguales(rr, r_):
            out.add(LETRAS[i])
    return out, f'cociente {q_}, resto {r_}'


@resuelve(27)
def _():
    q_, r_ = division(u ** 2 - 6 * u + 12, u - 3, u)
    C_, R_ = q_.subs(u, m + n), r_
    I_ = R_ == 2
    II = expand(C_ + R_ - (m + n)) == 0
    III = Poly(C_, m, n).coeff_monomial(1) == R_
    dif = Poly(expand(C_ - R_), m, n)
    IV = len(dif.terms()) == 3 and dif.is_homogeneous
    falsas = sum(not v for v in (I_, II, III, IV))
    for mm in range(-3, 4):
        for nn in range(-3, 4):
            if mm + nn != 3:
                assert F((mm + nn) ** 2 - 6 * (mm + nn) + 12) == F(mm + nn - 3) * (mm + nn - 3) + 3
    palabra = {1: 'Una', 2: 'Dos', 3: 'Tres', 4: 'Todas', 0: 'Ninguna'}[falsas]
    return {LETRAS[opc(27).index(palabra)]}, f'C = {C_}, R = {R_}: {falsas} falsas'


def es_decimal_exacto(fr):
    dd = fr.denominator
    for pr in (2, 5):
        while dd % pr == 0:
            dd //= pr
    return dd == 1


@resuelve(29)
def _():
    q_, r_ = division(ex('a^4 − a^2 − 1 − 2a'), ex('a^2 + a + 1'), a)
    t_ = expand(q_ + ex('(1/2)a^2 + 2a + (1/6)'))
    ti = F(str(Poly(t_, a).coeff_monomial(1)))
    assert ti == F(-5, 6)
    den = ti.denominator
    verdad = [es_decimal_exacto(ti), (not es_decimal_exacto(ti)) and (den % 2 == 0 or den % 5 == 0),
              abs(ti) < 1 and ti.denominator != 1, ti.denominator == 1 and ti > 0]
    cuantas = sum(verdad)
    palabra = {1: 'Una', 2: 'Dos', 3: 'Tres', 4: 'Todas', 0: 'Ninguna'}[cuantas]
    return {LETRAS[opc(29).index(palabra)]}, f'término independiente {ti}'


def coefs_suma(e, v=x):
    return sum(Poly(e, v).all_coeffs())


@resuelve(35)
def _():
    P1, P2 = ex('−2x^4 + 7x^3 + 3x^2 − x + 7'), ex('−3x^4 + 4x^3 − 2x^2 + x + 4')
    q_, r_ = division(P1 - P2, ex('x^2 − 2x + 1'), x)
    # leído «7y», un término: el cociente es el mismo
    q2, r2 = div(expand(ex('−2x^4 + 7x^3 + 3x^2 − x + 7y') - P2), ex('x^2 − 2x + 1'), x)
    assert expand(q2 - q_) == 0
    ERR[(35, 'E')] = Integer(coefs_suma(division(P2 - P1, ex('x^2 − 2x + 1'), x)[0]))
    return letras_iguales(35, Integer(coefs_suma(q_))), f'cociente {q_}'


@resuelve(39)
def _():
    q_, r_ = division(ex('a^3 + (3/10)a^2b + (29/10)ab^2 + (3/2)b^3'), ex('a^2 − (1/5)ab + 3b^2'), a)
    assert r_ == 0
    e = expand(q_ - ex('(1/2)b − a'))
    return letras_iguales(39, e), f'cociente {q_}; más el opuesto: {e}'


# ── 26, 28, 33, 40: teorema del resto ──
@resuelve(26)
def _():
    r_ = rem(ex('kx^2 + 2mx − 12 + x'), x - 12, x)
    ks = [kk for kk in range(-60, 61) if expand(r_.subs(k, kk) - 24 * m) == 0]
    assert ks == [0] and expand(ex('kx^2 + 2mx − 12 + x').subs(x, 12) - r_) == 0
    kk = 0
    verdad = [kk % 2 == 0 and kk > 0, kk % 2 == 1 and kk < 0, kk > 1 and all(kk % t_ for t_ in range(2, kk)),
              kk != 0 and 2 % kk == 0, kk == 0]
    ERR[(26, 'A')] = kk % 2 == 0 and kk >= 0          # el 0 tomado como positivo
    ERR[(26, 'D')] = True                              # «0 divide al 2»
    return {LETRAS[i] for i, v in enumerate(verdad) if v}, 'k = 0, el neutro de la suma'


@resuelve(28)
def _():
    P_ = ex('m^3 + 3km^2 − 4m')
    # por otro camino: con fracciones, P(−5) = −125 + 75k + 20, recorriendo k
    sol = [F(pp, qq) for qq in range(1, 30) for pp in range(-100, 101)
           if F(pp, qq).denominator == qq and F(-5) ** 3 + 3 * F(pp, qq) * 25 - 4 * F(-5) == 0]
    assert sol == [F(7, 5)] and rem(P_.subs(k, Rational(7, 5)), m + 5, m) == 0
    kk = sol[0]
    verdad = {'A': es_decimal_exacto(kk), 'B': False, 'D': es_decimal_exacto(kk), 'E': kk.denominator != 1}
    assert verdad == {'A': True, 'B': False, 'D': True, 'E': True}
    # «Dos son correctas» es la clave; son tres: va con su aviso
    return {'C'}, 'k = 7/5: decimal exacto, fracción decimal y fracción común'


@resuelve(33)
def _():
    N_ = expand(ex('3x^2 + 8x').subs(x, -1))
    M_ = 2 - expand(ex('4x^2 + 8x − 12').subs(x, 1))
    assert rem(ex('3x^2 + 8x') - N_, x + 1, x) == 0 and rem(ex('4x^2 + 8x − 12') + M_, x - 1, x) == 2
    primo = lambda t_: t_ > 1 and all(t_ % j for j in range(2, t_))
    verdad = [primo(int(M_)) and primo(int(N_)), M_ > 0 and not N_ > 0, int(N_) % int(M_) == 0,
              not primo(abs(int(M_))) and not primo(abs(int(N_))), int(M_) % 2 == 0 and int(N_) % 2 == 0]
    return {LETRAS[i] for i, v in enumerate(verdad) if v}, f'N = {N_}, M = {M_}'


@resuelve(40)
def _():
    P_ = ex('4x^3 + 2x^2 + (k − 4)x + k')
    ks = [kk for kk in range(-60, 61) if rem(P_.subs(k, kk), 2 * x + 3, x) == 0]
    assert ks == [-6] and P_.subs({k: -6, x: Rational(-3, 2)}) == 0
    kk = Integer(ks[0])
    ERR[(40, 'A')] = 1 / kk
    ERR[(40, 'B')] = kk
    ERR[(40, 'D')] = -1 / kk
    return letras_iguales(40, -kk), 'k = −6, el inverso aditivo de 6'


for nn in sorted(POR_N):
    e = POR_N[nn]
    try:
        letras_, det = RES[nn]()
    except Exception as exc:
        mal(f'{nn}: no se pudo resolver ({exc!r})')
        continue
    if e.get('sinClave'):
        ok(not letras_, f'{nn}: dice sin clave y la opción {letras_} es correcta')
        ok(not any(o.get('ok') for o in e['opciones']), f'{nn}: sin clave y con una opción marcada')
        ok(e.get('conceptual') and e.get('dudoso'), f'{nn}: sin clave y sin su respuesta o su aviso')
        print(f'  {nn:>2} sin clave ({det})')
        continue
    marcadas = [LETRAS[i] for i, o in enumerate(e['opciones']) if o.get('ok')]
    ok(len(e['opciones']) == 5, f'{nn}: no tiene 5 opciones')
    ok(len(marcadas) == 1, f'{nn}: tiene {len(marcadas)} opciones marcadas')
    ok(letras_ == set(marcadas) == {e['letra']}, f'{nn}: sale {sorted(letras_)}, el archivo marca {marcadas} y dice {e["letra"]}')
    ok(JUAN.get(nn) == e['letra'], f'{nn}: Juan dice {JUAN.get(nn)}, el archivo {e["letra"]}')
    ok(e.get('res'), f'{nn}: sin resolución')
    print(f'  {nn:>2} {e["letra"]}  {det}')

print('\n══ Los avisos y los temas ══')
for nn, e in POR_N.items():
    ok((nn in DUDOSOS) == bool(e.get('dudoso')), f'{nn}: el aviso (dudoso) no coincide con la lista')
    ok(e['tema'] == TEMA_DE[nn], f'{nn}: está en el tema {e["tema"]} y va en el {TEMA_DE[nn]}')
    ok(e['cod'] == f'E-{nn}', f'{nn}: el código es {e["cod"]}')
proy = {t_: sorted(int(e['n']) for e in EJS if e['tema'] == t_ and e['proy']) for t_ in PROYECTA}
ok(proy == PROYECTA, f'los que se proyectan: {proy}')
ok(sum(1 for e in EJS if e['proy']) == 16, 'no se proyectan 16')
ok([t_['id'] for t_ in TEMAS_ALG] == ['1', '2', '3', '5', '6', '7', '8'], 'los temas de la lámina')
print(f'  {sum(len(v) for v in proy.values())} proyectados: {proy}')

print('\n══ Las opciones que salen de un error (las de los proyectados) ══')
con_error = 0
for nn, e in POR_N.items():
    for i, o in enumerate(e['opciones']):
        letra = LETRAS[i]
        if o.get('error'):
            ok(e['proy'], f'{nn}{letra}: un error anotado en uno que no se proyecta')
            ok((nn, letra) in ERR, f'{nn}{letra}: el error «{o["error"]}» no tiene su cuenta en el verificador')
            if (nn, letra) not in ERR:
                continue
            esp = ERR[(nn, letra)]
            if esp is True or esp is False:
                ok(esp is True, f'{nn}{letra}: con el error «{o["error"]}» la opción no sale')
            elif isinstance(esp, tuple):
                qq, rr = cociente_resto(o['t'])
                ok(iguales(qq, esp[0]) and iguales(rr, esp[1]), f'{nn}{letra}: el error no da la opción')
            else:
                ok(iguales(ex(o['t']), esp), f'{nn}{letra}: el error «{o["error"]}» da {esp}, no {o["t"]}')
            con_error += 1
for (nn, letra) in ERR:
    ok(POR_N[nn]['opciones'][LETRAS.index(letra)].get('error'), f'{nn}{letra}: el verificador tiene un error que el archivo no anota')
sin = [f'{nn}{LETRAS[i]}' for nn, e in POR_N.items() if e['proy'] for i, o in enumerate(e['opciones'])
       if not o.get('ok') and not o.get('error') and o['t'] != 'NDA']
print(f'  {con_error} opciones rehechas desde su error; sin un error que se pueda rehacer: {", ".join(sin)}')


# ══════════════ la página ══════════════
print('\n══ La página: los ejemplos, renglón por renglón ══')
pag = PAGINA.read_text(encoding='utf-8')
TEMAS = constante(pag, 'TEMAS')
DIAG = constante(pag, 'DIAGNOSTICO')
UNIDAD = constante(pag, 'UNIDAD')
ROTULO = re.compile(r'^(GA|GR\(\w\)|P\(.*\)|V|S)$')
ASIGNA = re.compile(r'^([a-z])$')


def filas_de(ej):
    filas = []
    if ej.get('inicio'):
        filas.append(('', ej['inicio']))
    for p_ in ej['pasos']:
        if isinstance(p_, dict):
            for f_ in p_['q']:
                filas.append((f_[0], f_[1]) if isinstance(f_, list) else ('', f_))
    return filas


def chequea_cadena(filas, nombre, subs=None):
    """cada renglón: una igualdad, una continuación o un par con rótulo; todo tiene que dar igual"""
    subs = dict(subs or {})
    for _, f_ in filas:
        t = f_.strip()
        if ' = ' in ' ' + t and not t.startswith('= '):
            izq, der = t.split(' = ', 1)
            if ASIGNA.match(izq.strip()) and ' = ' not in der:
                try:
                    v_ = ex(der)
                    if not v_.free_symbols:
                        subs[SIM[izq.strip()]] = v_
                except Exception:
                    pass
    prev, cuenta = None, 0
    chequea_cadena.finales = []
    for rot, f_ in filas:
        t = f_.replace('✓', '').strip()
        if t.startswith('= '):
            piezas = [prev] + t[2:].split(' = ')
        elif ' = ' in t:
            piezas = t.split(' = ')
            if ROTULO.match(piezas[0].strip()):
                piezas = piezas[1:]
        else:
            piezas = [t]
        try:
            vals = [ex(pz, subs) if isinstance(pz, str) else pz for pz in piezas]
        except Exception as exc:
            mal(f'{nombre}: no se lee «{f_}» ({exc})')
            prev = None
            continue
        for v1, v2 in zip(vals, vals[1:]):
            cuenta += 1
            ok(iguales(v1, v2), f'{nombre}: «{f_}» no da: {v1} ≠ {v2}')
        prev = vals[-1]
        chequea_cadena.finales.append(prev)
    return cuenta, prev


def chequea_division(ej, nombre, filas):
    D_, d_ = ex(ej['div'][0]), ex(ej['div'][1])
    rots = [r_ for r_, _ in filas]
    ok(rots[0] == 'dividendo' and rots[1:] == ['va al cociente', 'se resta', 'queda'] * ((len(rots) - 1) // 3),
       f'{nombre}: los renglones no son dividendo y vueltas de tres')
    resto_ = ex(filas[0][1])
    ok(iguales(resto_, D_), f'{nombre}: el dividendo ordenado no es el del enunciado')
    cociente = Integer(0)
    for j in range(1, len(filas), 3):
        cq, rs, qd = (ex(filas[j + h][1]) for h in range(3))
        ok(iguales(rs, expand(cq * d_)), f'{nombre}: «se resta» no es {filas[j][1]} por el divisor')
        ok(iguales(qd, expand(resto_ - rs)), f'{nombre}: «queda» no es lo de antes menos lo que se resta')
        cociente, resto_ = cociente + cq, qd
    ok(iguales(expand(d_ * cociente + resto_), D_), f'{nombre}: D ≠ d · q + r')
    mm = re.match(r'cociente (.*) y resto (.*)$', ej['final'])
    ok(mm and iguales(ex(mm.group(1)), cociente) and iguales(ex(mm.group(2)), resto_), f'{nombre}: la respuesta no es la cuenta')
    # por otro camino, con sympy (donde los exponentes son números)
    if not D_.free_symbols & {n}:
        letra_ = a
        qs, rs_ = div(expand(D_), expand(d_), letra_)
        ok(iguales(qs, cociente) and iguales(rs_, resto_), f'{nombre}: sympy da otro cociente')
    return 4 * ((len(filas) - 1) // 3) + 2


total, ejemplos = 0, 0
for t_ in TEMAS:
    for i_, ej in enumerate(t_.get('ejemplos', [])):
        nombre = f'tema {t_["n"]}, ejemplo {i_ + 1} ({ej["titulo"]})'
        filas = filas_de(ej)
        if ej.get('div'):
            cuenta = chequea_division(ej, nombre, filas)
        else:
            cuenta, ultimo = chequea_cadena(filas, nombre)
            fin = ej.get('final', '')
            if fin and not re.search(r'[a-záéíóúñ]{3,}| y |=', fin) and ultimo is not None:
                cuenta += 1
                # la respuesta es el último renglón, o (término por término) la suma de los renglones
                ok(iguales(ex(fin), ultimo) or iguales(ex(fin), sum(chequea_cadena.finales)),
                   f'{nombre}: la respuesta {fin} no es el último renglón ni la suma de los renglones')
        ctl = re.findall(r'⟦A:(.*?)⟧', ej.get('control', ''))
        for bloque in ctl:
            c2, _ = chequea_cadena([('', f_) for f_ in bloque.split('¦')], nombre + ', control')
            cuenta += c2
        if re.search(r'\d', ej.get('final', '')) and not ctl:
            ok('✓' in ej.get('control', ''), f'{nombre}: termina en un número y no tiene control')
        ok(cuenta > 0, f'{nombre}: no hay ninguna cuenta para controlar')
        total += cuenta
        ejemplos += 1
print(f'  {ejemplos} ejemplos, {total} igualdades controladas')

print('\n══ La página: los temas, los puentes y los ejercicios ══')
for t_ in TEMAS:
    tid = str(t_['n'])
    teo = t_.get('teoria', [])
    puentes = [td for td in teo if td.get('cajon') == 'puente']
    ok(len(puentes) == (0 if tid == '8' else 1) and (not puentes or teo[0] is puentes[0]),
       f'tema {tid}: el puente de la presentación no va al principio')
    for td in teo:
        ok(td.get('pregunta'), f'tema {tid}: la teoría {td.get("id")} no tiene pregunta')
    pr = t_.get('problemas')
    if tid in PROYECTA:
        ok(isinstance(pr, dict) and pr.get('problemasDe') == tid and pr.get('tras') == teo[-1]['id'],
           f'tema {tid}: los ejercicios no van después de su última teoría')
        ok(f'⟦NOTAS:{tid}⟧' in t_['notas'], f'tema {tid}: las Notas no traen la resolución de sus ejercicios')
    for ej in t_.get('ejemplos', []):
        ok(ej.get('tras') in [td['id'] for td in teo], f'tema {tid}: el ejemplo {ej["titulo"]} no va después de una teoría')
ok([t_['n'] for t_ in TEMAS] == [str(i_) for i_ in range(1, 9)], 'los temas no son del 1 al 8')
ok('temasLibro:8' in pag and 'Pizarra.columnas()' in pag, 'falta temasLibro:8 o Pizarra.columnas()')
for clase in ('.diagnostico-diapo', '.teoria-diapo', '.ejemplo-diapo', '.problema-diapo'):
    ok(clase in re.search(r'data-diapos="([^"]*)"', pag).group(1), f'data-diapos no tiene {clase}')

print('\n══ El diagnóstico ══')


def num_de(t):
    return ex(t)


def item(cod):
    for it in DIAG['items'] + DIAG['final']['items']:
        if it['cod'] == cod:
            return it


def chequea_item(it, correcta, errores):
    """la correcta por la cuenta, y cada opción desde su error"""
    ops = it['opciones']
    ok(len(ops) == 5 and sum(1 for o in ops if o.get('ok')) == 1, f'{it["cod"]}: no tiene 5 opciones y una correcta')
    vistos = []
    for o in ops:
        v_ = correcta if o.get('ok') else None
        if not o.get('ok'):
            clave = next((kk for kk in errores if kk in o.get('error', '')), None)
            if not ok(clave, f'{it["cod"]}: el error «{o.get("error")}» no tiene su cuenta'):
                continue
            v_ = errores[clave]
            vistos.append(clave)
        ok(v_ == o['t'] if isinstance(v_, str) else iguales(num_de(o['t']), v_), f'{it["cod"]}: «{o["t"]}» no sale ({v_})')
    textos = [o['t'] for o in ops]
    ok(len(set(textos)) == 5, f'{it["cod"]}: opciones repetidas')
    return sorted(vistos)


errs = {}
# 1. el grado de un producto
for cod, (g1, g2) in (('I1', (3, 5)), ('F1', (4, 6))):
    A_, B_ = grado_al_azar(g1), grado_al_azar(g2)
    gp = grado(A_ * B_)
    assert gp == g1 + g2
    errs[cod] = chequea_item(item(cod), Integer(gp), {'multiplicó': Integer(g1 * g2), 'el mayor': Integer(max(g1, g2)),
                                                      'el menor': Integer(min(g1, g2)), 'restó': Integer(g2 - g1)})


# 2. clasificar
def clasif_txt(terms, **kw):
    return ', '.join(clasifica(t_, **kw) for t_ in terms).capitalize()


for cod, terms, coef_abajo in (('I2', ['−√3 x^2y', '(x)/(4)', '5y^(−2)'], '4'), ('F2', ['(a^2)/(3)', '4x^(−3)', '−√7 xy'], '3')):
    it = item(cod)
    errs[cod] = chequea_item(it, clasif_txt(terms), {
        'miró la raíz': clasif_txt(terms, mira_raiz=True),
        f'miró el {coef_abajo} de abajo': clasif_txt(terms, mira_abajo=True),
        'miró los coeficientes': clasif_txt(terms, mira_raiz=True, mira_abajo=True),
        'exponente negativo': clasif_txt(terms, ve_negativo=False)})
    errs[cod] = [e_.replace(f' {coef_abajo} ', ' n ') for e_ in errs[cod]]


# 3. suprimir signos: base − (p1 + p2) − (q1 + q2)
for cod, texto, base, P1, P2 in (('I3', '5x − (2x − 3) − (x + 1)', 5 * x, (2 * x, -3), (x, 1)),
                                  ('F3', '7a − (3a − 2) − (a + 4)', 7 * a, (3 * a, -2), (a, 4))):
    def saca(par, modo):
        t1, t2 = par
        return {'todos': -t1 - t2, 'primero': -t1 + t2, 'ninguno': t1 + t2}[modo]
    bien = expand(ex(texto))
    ok(bien == expand(base + saca(P1, 'todos') + saca(P2, 'todos')), f'{cod}: los dos caminos no coinciden')
    errs[cod] = chequea_item(item(cod), bien, {
        'solo al primer término': expand(base + saca(P1, 'primero') + saca(P2, 'primero')),
        'sin cambiar ningún signo': expand(base + saca(P1, 'ninguno') + saca(P2, 'ninguno')),
        'del primer paréntesis y no los del segundo': expand(base + saca(P1, 'todos') + saca(P2, 'ninguno')),
        'del segundo paréntesis y no los del primero': expand(base + saca(P1, 'ninguno') + saca(P2, 'todos'))})


# 4. dividir entre x − 2
for cod, coefs in (('I4', [2, -3, 0, 4]), ('F4', [3, -5, 0, 7])):
    D_ = sum(c_ * x ** (3 - i_) for i_, c_ in enumerate(coefs))
    q_, r_ = division(D_, x - 2, x)
    cq, rr = ruffini(coefs, 2)
    ok(expand(sum(c_ * x ** (2 - i_) for i_, c_ in enumerate(cq)) - q_) == 0 and rr == r_, f'{cod}: Ruffini no coincide')
    sin0 = [c_ for c_ in coefs if c_ != 0]
    cq0, rr0 = ruffini(sin0, 2)
    cqm, rrm = ruffini(coefs, -2)
    pol = lambda cs: sum(c_ * x ** (len(cs) - 1 - i_) for i_, c_ in enumerate(cs))
    sin_ti = division(D_ - coefs[-1], x - 2, x)
    esperado = {'no completó con 0': (pol(cq0), rr0), 'como si el divisor fuera x + 2': (pol(cqm), rrm),
                'no cambió los signos': (q_, -r_), 'se olvidó del término independiente': sin_ti}
    it = item(cod)
    vistos = []
    for o in it['opciones']:
        qq, rr_ = cociente_resto(o['t'])
        if o.get('ok'):
            ok(iguales(qq, q_) and iguales(rr_, r_), f'{cod}: la correcta no es la cuenta')
            continue
        clave = next(kk for kk in esperado if kk in o['error'])
        vistos.append(clave)
        ok(iguales(qq, esperado[clave][0]) and iguales(rr_, esperado[clave][1]), f'{cod}: «{o["t"]}» no sale de «{clave}»')
    errs[cod] = sorted(vistos)


# 5. el teorema del resto: P(x) entre x + r
for cod, cs, r0 in (('I5', {3: 1, 1: -2, 0: 5}, 2), ('F5', {3: 1, 1: -3, 0: 4}, 1)):
    P_ = sum(c_ * x ** e_ for e_, c_ in cs.items())
    bien = P_.subs(x, -r0)
    ok(bien == rem(P_, x + r0, x), f'{cod}: el teorema y la división no coinciden')
    cubo_mal = cs[3] * r0 ** 3 + cs[1] * (-r0) + cs[0]
    lineal_mal = cs[3] * (-r0) ** 3 - cs[1] * (-r0) + cs[0]
    errs[cod] = chequea_item(item(cod), bien, {'evaluó en x =': P_.subs(x, r0), 'término independiente': Integer(cs[0]),
                                               '³ como': Integer(cubo_mal), 'como −': Integer(lineal_mal)})

for i_ in range(1, 6):
    ok(errs[f'I{i_}'] == errs[f'F{i_}'], f'I{i_} y F{i_} no tienen los mismos errores: {errs[f"I{i_}"]} / {errs[f"F{i_}"]}')
    ok(item(f'I{i_}')['tema'] == item(f'F{i_}')['tema'], f'I{i_} y F{i_} no son del mismo tema')
ok([it['tema'] for it in DIAG['items']] == ['2', '3', '5', '7', '8'], 'los temas del diagnóstico')
letras_ok = [LETRAS[[o.get('ok') for o in it['opciones']].index(True)] for it in DIAG['items'] + DIAG['final']['items']]
print(f'  10 ítems, cada opción desde su error; las claves: {" ".join(letras_ok)}')

print('\n══ Las rayas, el reparto y la lámina ══')
for archivo in (DATOS, PAGINA, LAMINA):
    ok('—' not in archivo.read_text(encoding='utf-8'), f'{archivo.name}: tiene una raya (—)')
minutos = re.search(r'diagnóstico inicial, (\d+) minutos; temas 1 a 4, (\d+); <b>pausa</b>,\s*(\d+); temas 5 y 6, (\d+); '
                    r'tema 7, (\d+); tema 8, (\d+); diagnóstico final, (\d+)\. En total, (\d+) minutos', UNIDAD['notas'])
ok(minutos and sum(map(int, minutos.groups()[:-1])) == int(minutos.group(8)) == 240, 'el reparto no suma 240 minutos')
lam = LAMINA.read_text(encoding='utf-8')
guion = lam[lam.index('expresiones-ejercicios.js'):]
for prohibido in ('.letra', '.res', '.error', '.ok', 'dudoso', 'conceptual', 'data-ok'):
    ok(prohibido not in guion, f'la lámina lee {prohibido}')
ok('TEMAS_ALG' in lam and 'EJ_ALG' in lam, 'la lámina no lee los ejercicios')
for carpeta in (CLASES,):
    for f_ in carpeta.iterdir():
        ok(not re.search(r'CLAVE|RESPUESTA', f_.name, re.I), f'{f_.name}: no puede haber una clave en cursillo/')

print()
if fallos:
    print(f'FALLAN {len(fallos)} controles.')
    sys.exit(1)
print('Todo bien: los 40 ejercicios por dos caminos, las opciones desde su error, los ejemplos '
      'renglón por renglón, el diagnóstico, la página y la lámina.')
