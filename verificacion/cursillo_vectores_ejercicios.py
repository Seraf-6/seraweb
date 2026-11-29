"""SeraWeb · Cursillo · Vectores: la clase de ejercicios.

Fase 1: los 40 ejercicios de la unidad 2 de Geometría Analítica y Cálculo
(Ejercitario 2.1 y Ejercitario 2.2 de fijación). No hay cuestionario ni
capítulo de Matemáticas esenciales para este tema. Cada ejercicio se resuelve
por dos caminos:

  · con componentes (sympy, fracciones exactas), o recorriendo vectores al azar;
  · sin componentes: la fórmula de la clase (‖u ± v‖² = ‖u‖² ± 2 u · v + ‖v‖²,
    u · v = ‖u‖ ‖v‖ cos θ, la proyección), o la figura armada con puntos al azar.

Se prueban las cinco opciones: la correcta tiene que ser una sola y la misma
por los dos caminos. Después se compara con la letra resaltada de «Sus
Solucionarios» (solo se compara acá; no se cita). Los conceptuales (verdadero o
falso sobre definiciones o propiedades generales) se prueban igual: cada
afirmación general sobre muchos vectores al azar, y cada falsa con su
contraejemplo; en la clase van sin clave.
"""
import random
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

RAIZ = Path(__file__).resolve().parent.parent
azar = random.Random(2026)
fallos = []
LETRAS = 'ABCDE'


def mal(m):
    fallos.append(m)
    print('   FALLA:', m)


# ══════════════ vectores con fracciones exactas ══════════════
def suma(*vs):
    return tuple(sum(c) for c in zip(*vs))


def por(k, v):
    return tuple(k * c for c in v)


def resta(u, v):
    return suma(u, por(-1, v))


def pe(u, v):
    return sum(a * b for a, b in zip(u, v))


def mod2(v):
    return pe(v, v)


def paralelos(u, v):
    return u[0] * v[1] - u[1] * v[0] == 0


def al_azar():
    while True:
        v = (F(azar.randint(-12, 12)), F(azar.randint(-12, 12)))
        if v != (0, 0):
            return v


def punto():
    return (F(azar.randint(-30, 30)), F(azar.randint(-30, 30)))


def letras(verdades):
    return {LETRAS[i] for i, v in enumerate(verdades) if v}


NUM = {'una': 1, 'dos': 2, 'tres': 3, 'cuatro': 4, 'cero': 0, 'ninguna': 0}


def cuenta(textos, k, todas=4):
    """'Una', 'Dos', … o '1', '2', …: las opciones que dicen k"""
    def lee(t):
        t = t.lower()
        if t == 'todas':
            return todas
        return NUM[t] if t in NUM else int(t)
    return {LETRAS[i] for i, t in enumerate(textos) if lee(t) == k}


def gms(x):
    s = int(sp.N(x * 3600, 40).round())
    return f'{s // 3600}° {s % 3600 // 60}′ {s % 60}″'


# ══════════════════════════════ los ejercicios ══════════════════════════════
EJ = {}


def ej(cod, textos, sol, conceptual=False, nota=''):
    def deco(fn):
        EJ[cod] = dict(textos=textos, sol=sol, conceptual=conceptual, resuelve=fn, nota=nota)
        return fn
    return deco


def valor(textos, v):
    """las opciones cuyo texto es el número v (con − y fracciones a/b)"""
    out = set()
    for i, t in enumerate(textos):
        s = t.replace('−', '-').replace(' ', '')
        s = re.sub(r'(\d)√', r'\1*√', s)
        s = re.sub(r'√(\d+)', r'sqrt(\1)', s)
        try:
            if sp.simplify(sp.sympify(s) - v) == 0:
                out.add(LETRAS[i])
        except (sp.SympifyError, TypeError, SyntaxError):
            pass
    return out


# ─────────────── 1: una combinación lineal con componentes ───────────────
def combinacion(a, b, ca, cb, textos):
    x1 = suma(por(ca, a), por(cb, b))                                  # ya simplificada
    A, B = sp.Matrix(a), sp.Matrix(b)
    return valor(textos, sum(x1)), A, B


@ej('E21-1', ['8', '12', '10', '7', '24'], 'B')
def _():
    t = EJ['E21-1']['textos']
    a, b = (F(-1), F(3)), (F(4), F(8))
    x = suma(por(3, resta(b, por(2, a))), por(6, a), por(-2, b))      # tal cual
    x2 = b                                                             # simplificado: 3b − 6a + 6a − 2b = b
    return valor(t, sum(x)), valor(t, sum(x2))


@ej('E22-1', ['8', '−8', '16', '−16', '4'], 'B')
def _():
    t = EJ['E22-1']['textos']
    a, b = (F(-2), F(4)), (F(-4), F(8))
    x = suma(por(2, resta(por(2, a), b)), por(2, a), por(-3, b))
    x2 = resta(por(6, a), por(5, b))                                   # simplificado: 6a − 5b
    return valor(t, sum(x)), valor(t, sum(x2))


# ─────────────── 2: igualar componente a componente ───────────────
@ej('E21-2', ['6', '8', '10', '2', '14'], 'E')
def _():
    t = EJ['E21-2']['textos']
    k, m = sp.symbols('k m')
    s = sp.solve([sp.Eq(-2 * k + 3 * m, 2), sp.Eq(k - 2 * m, -4)], [k, m])
    fb = [(kk, mm) for kk in range(-30, 31) for mm in range(-30, 31)
          if (-2 * kk + 3 * mm, kk - 2 * mm) == (2, -4)]
    return valor(t, s[k] + s[m]), {L for kk, mm in fb for L in valor(t, kk + mm)}


@ej('E22-2', ['2', '0', '−3', '3', '−2'], 'E')
def _():
    t = EJ['E22-2']['textos']
    k, m = sp.symbols('k m')
    s = sp.solve([sp.Eq(-2 * k + 3 * (k + 1), 2), sp.Eq(k - 2 * (k + 1), m)], [k, m])
    fb = [(kk, mm) for kk in range(-30, 31) for mm in range(-30, 31)
          if (-2 * kk + 3 * (kk + 1), kk - 2 * (kk + 1)) == (2, mm)]
    return valor(t, s[k] + s[m]), {L for kk, mm in fb for L in valor(t, kk + mm)}


# ─────────────── 3 y 4: las figuras, con puntos al azar ───────────────
def cuadrado():
    x0, y0, l = F(azar.randint(-9, 9)), F(azar.randint(-9, 9)), F(azar.randint(1, 9))
    P = [(x0, y0), (x0, y0 + l), (x0 + l, y0 + l), (x0 + l, y0)]
    O = (x0 + l / 2, y0 + l / 2)
    return {'A': resta(P[1], P[0]), 'B': resta(P[2], P[1]), 'C': resta(P[3], P[2]),
            'D': resta(P[0], P[3]), 'E': resta(O, P[0]), 'F': resta(P[1], O)}


@ej('E21-3', ['D', '2A', '3A', '2D', 'A'], 'E')
def _():
    r1 = None
    for _ in range(200):
        V = cuadrado()
        r = suma(*V.values())
        ver = [r == V['D'], r == por(2, V['A']), r == por(3, V['A']), r == por(2, V['D']), r == V['A']]
        r1 = ver if r1 is None else [a and b for a, b in zip(r1, ver)]
    # sin coordenadas: A + B + C + D se cierra (0) y E + F llega adonde llega A
    return letras(r1), {'E'}


@ej('E22-3', ['D', '2B', '3B', '2D', '2A'], 'E')
def _():
    r1 = None
    for _ in range(200):
        V = cuadrado()
        r = suma(por(2, V['A']), V['B'], V['C'], V['D'], V['E'], V['F'])
        ver = [r == V['D'], r == por(2, V['B']), r == por(3, V['B']), r == por(2, V['D']), r == por(2, V['A'])]
        r1 = ver if r1 is None else [a and b for a, b in zip(r1, ver)]
    # sin coordenadas: 2A + (A + B + C + D) − A + (E + F) = A + 0 + A
    return letras(r1), {'E'}


def pentagono():
    P = [punto() for _ in range(5)]
    return {'A': resta(P[1], P[0]), 'B': resta(P[2], P[1]), 'C': resta(P[3], P[2]),
            'D': resta(P[3], P[4]), 'E': resta(P[4], P[0]), 'F': resta(P[0], P[3]), 'G': resta(P[2], P[0])}


@ej('E21-4', ['A + B − F + C = 0', 'A + G + B = 0', 'E + F = D', 'G + C = D + E', 'C + G = F'], 'D')
def _():
    r1 = None
    for _ in range(200):
        V = pentagono()
        Z = (0, 0)
        ver = [suma(V['A'], V['B'], por(-1, V['F']), V['C']) == Z, suma(V['A'], V['G'], V['B']) == Z,
               suma(V['E'], V['F']) == V['D'], suma(V['G'], V['C']) == suma(V['D'], V['E']),
               suma(V['C'], V['G']) == V['F']]
        r1 = ver if r1 is None else [a and b for a, b in zip(r1, ver)]
    # sin coordenadas: G + C y E + D van los dos del vértice de abajo al de la derecha
    return letras(r1), {'D'}


@ej('E22-4', ['0', 'A', 'F', '−F', 'G'], 'D',
    nota='la figura del 2.2 no tiene G: la opción E nombra un vector que no está')
def _():
    r1 = None
    for _ in range(200):
        V = pentagono()
        r = suma(*(V[k] for k in 'ABCDEF'))
        ver = [r == (0, 0), r == V['A'], r == V['F'], r == por(-1, V['F']), False]
        r1 = ver if r1 is None else [a and b for a, b in zip(r1, ver)]
    # sin coordenadas: A + B + C + F se cierra, y E + D va del vértice de abajo al de la derecha, que es −F
    return letras(r1), {'D'}


# ─────────────── 5: el triángulo isósceles y el punto medio ───────────────
def triangulo():
    O = punto()
    A, B = punto(), punto()
    M = por(F(1, 2), suma(A, B))
    return resta(A, O), resta(B, O), resta(M, O), resta(B, A)


@ej('E21-5', ['m = a + b', '2m = a + b', 'a − b − m = 0', '2m = a − b', 'a + b + m = 0'], 'B')
def _():
    r1 = None
    for _ in range(200):
        a, b, m, _ab = triangulo()
        Z = (0, 0)
        ver = [m == suma(a, b), por(2, m) == suma(a, b), resta(resta(a, b), m) == Z,
               por(2, m) == resta(a, b), suma(a, b, m) == Z]
        r1 = ver if r1 is None else [x and y for x, y in zip(r1, ver)]
    # sin coordenadas: m = a + (la mitad de AB) = a + (b − a)/2
    return letras(r1), {'B'}


@ej('E22-5', ['10', '7,5', '15', '8', '5'], 'B',
    nota='el triángulo no tiene que ser isósceles: el resultado vale para cualquiera')
def _():
    t = [x.replace(',', '.') for x in EJ['E22-5']['textos']]
    vs = set()
    for _ in range(200):
        a, b, m, ab = triangulo()
        w = por(F(1, 3), resta(resta(por(2, a), b), m))
        # ‖w‖ / ‖AB‖ es siempre 1/2: con AB = 15, ‖w‖ = 7,5
        vs.add(F(mod2(w), mod2(ab)))
    r1 = valor(t, sp.sqrt(sp.Rational(vs.pop())) * 15) if len(vs) == 1 else set()
    # sin coordenadas: 2a − b − m = 2a − b − (a + b)/2 = 3/2 (a − b), y (1/3)(3/2) 15 = 7,5
    return r1, valor(t, sp.Rational(1, 3) * sp.Rational(3, 2) * 15)


# ─────────────── 6: dividir por el módulo ───────────────
def con_modulo(m, b, textos):
    B = sp.Matrix(b)
    a = m * B / B.norm()
    k = sp.symbols('k', positive=True)
    kk = sp.solve(sp.Eq((k * B).norm(), m), k)
    return valor(textos, sum(a)), valor(textos, sum(kk[0] * B))


@ej('E21-6', ['25', '−√5', '√5', '5', '−5'], 'C')
def _():
    return con_modulo(5, (2, -1), EJ['E21-6']['textos'])


@ej('E22-6', ['3', '12', '−3', '5', '−5'], 'C')
def _():
    return con_modulo(15, (3, -4), EJ['E22-6']['textos'])


# ─────────────── 7: conceptuales sobre el producto escalar ───────────────
def falsas_7(llano_cuenta):
    I = II = III = IV = True
    for _ in range(3000):
        u, v, w = al_azar(), al_azar(), al_azar()
        if pe(u, por(-1, u)) != -mod2(u):
            I = False
        if pe(u, v) < 0:
            obtuso = pe(u, v) ** 2 < mod2(u) * mod2(v)               # cos en (−1, 0): obtuso
            if not (obtuso or llano_cuenta):
                II = False
        if pe(suma(u, w), resta(u, w)) == 0 and mod2(u) != mod2(w):
            IV = False
    # el contraejemplo de la II: u y −u forman 180°, y su producto es negativo
    u = (F(1), F(2))
    if pe(u, por(-1, u)) < 0 and not llano_cuenta:
        II = False
    for e in [(F(1), F(0)), (F(3, 5), F(-4, 5))]:                   # III: es versor de sí mismo
        if mod2(e) != 1:
            III = False
    return [I, II, III, IV]


@ej('E21-7', ['Una', 'Cuatro', 'Cero', 'Dos', 'Tres'], 'A', conceptual=True,
    nota='la II dice «obtuso» a secas: es falsa por el llano (u y −u). Con «opuestos» = v = −u, la I es verdadera')
def _():
    t = EJ['E21-7']['textos']
    v = falsas_7(llano_cuenta=False)
    return cuenta(t, v.count(False)), cuenta(t, [True, False, True, True].count(False))


@ej('E22-7', ['Una', 'Cuatro', 'Cero', 'Dos', 'Tres'], 'A', conceptual=True)
def _():
    t = EJ['E22-7']['textos']
    I = all(pe(u, por(-1, u)) == 0 for u in [al_azar() for _ in range(200)])   # opuestos: u · v = 0
    rest = falsas_7(llano_cuenta=True)[1:]
    v = [I] + rest
    return cuenta(t, v.count(False)), cuenta(t, [False, True, True, True].count(False))


# ─────────────── 8 y 9: elevar al cuadrado el módulo ───────────────
def coseno(nu, nv, nuv, textos):
    uv = sp.Rational(nuv ** 2 - nu ** 2 - nv ** 2, 2)
    c = uv / (nu * nv)
    s = sp.sqrt(1 - c ** 2)                                         # u = (nu, 0), v = nv (cos, sen)
    ok = sp.simplify((nu + nv * c) ** 2 + (nv * s) ** 2 - nuv ** 2) == 0
    return valor(textos, c), valor(textos, c) if ok else set()


@ej('E21-8', ['−3', '1/16', '−1/16', '2/3', '−2/3'], 'C')
def _():
    return coseno(4, 6, 7, EJ['E21-8']['textos'])


@ej('E22-8', ['−13/216', '29/216', '−29/216', '2/3', '−2/3'], 'C')
def _():
    return coseno(9, 12, 14, EJ['E22-8']['textos'])


def escalar_mas_menos(p, m, textos):
    uv = sp.Rational(p ** 2 - m ** 2, 4)
    vals = set()
    for g in range(0, 360, 15):                                     # u + v = (p, 0), u − v = m (cos, sen)
        c, s = sp.cos(sp.rad(g)), sp.sin(sp.rad(g))
        U = (sp.Rational(1, 2) * (p + m * c), sp.Rational(1, 2) * m * s)
        V_ = (sp.Rational(1, 2) * (p - m * c), -sp.Rational(1, 2) * m * s)
        vals.add(sp.nsimplify(sp.simplify(U[0] * V_[0] + U[1] * V_[1])))
    return valor(textos, uv), valor(textos, vals.pop()) if len(vals) == 1 else set()


@ej('E21-9', ['7/3', '4/3', '7/2', '7/4', '3/4'], 'D')
def _():
    return escalar_mas_menos(4, 3, EJ['E21-9']['textos'])


@ej('E22-9', ['3', '5/3', '9/2', '9/4', '3/4'], 'D')
def _():
    return escalar_mas_menos(5, 4, EJ['E22-9']['textos'])


# ─────────────── 10: u = (1, a) y v = (−a, 1) ───────────────
@ej('E21-10', ['Una', 'Dos', 'Tres', 'Todas', 'Ninguna'], 'B')
def _():
    t = EJ['E21-10']['textos']
    fs = {[pe((1, a), (-a, 1)) == a, pe((1, a), (-a, 1)) == 0, mod2((1, a)) == mod2((-a, 1)),
           paralelos((1, a), (-a, 1))].count(False) for a in range(1, 60)}
    a = sp.symbols('a', positive=True)
    u, v = sp.Matrix([1, a]), sp.Matrix([-a, 1])
    ver = [sp.simplify(u.dot(v) - a) == 0, u.dot(v) == 0, sp.simplify(u.norm() - v.norm()) == 0,
           sp.simplify(u[0] * v[1] - u[1] * v[0]) == 0]
    return (cuenta(t, fs.pop()) if len(fs) == 1 else set()), cuenta(t, ver.count(False))


@ej('E22-10', ['Una', 'Dos', 'Tres', 'Todas', 'Ninguna'], 'C',
    nota='la II dice que el coseno «es 90°»: el coseno es 0 y el ángulo 90°. Leída como falsa, son tres '
         '(la C, la del solucionario); leída como «el ángulo es 90°», son dos (la B)')
def _():
    t = EJ['E22-10']['textos']
    fs = set()
    for a in range(1, 60):
        u, v = (1, a), (-a, 1)
        # la II, tal cual: un coseno no puede valer 90 (está entre −1 y 1)
        fs.add([pe(u, v) == -a, False, mod2(u) == mod2(v), paralelos(u, v)].count(False))
    a = sp.symbols('a', positive=True)
    u, v = sp.Matrix([1, a]), sp.Matrix([-a, 1])
    ver = [sp.simplify(u.dot(v) + a) == 0, False, sp.simplify(u.norm() - v.norm()) == 0,
           sp.simplify(u[0] * v[1] - u[1] * v[0]) == 0]
    return (cuenta(t, fs.pop()) if len(fs) == 1 else set()), cuenta(t, ver.count(False))


# ─────────────── 11: el ángulo con la calculadora ───────────────
def angulo(U, V_):
    U, V_ = sp.Matrix(U), sp.Matrix(V_)
    return sp.acos(sp.nsimplify(U.dot(V_) / (U.norm() * V_.norm()))) * 180 / sp.pi


@ej('E21-11', ['55° 30′ 45″', '124° 29′ 15″', '54° 44′ 8″', '35° 15′ 52″', '125° 15′ 52″'], 'E',
    nota='«el ángulo cuyo suplemento es de»: el suplemento es 54° 44′ 8″ (la C). El solucionario marca el '
         'ángulo mismo, 125° 15′ 52″ (la E)')
def _():
    t = EJ['E21-11']['textos']
    u, v = (3, 0), (1, -sp.sqrt(2))
    ang = angulo((-2 * u[0], -2 * u[1]), (3 * v[0], 3 * v[1]))
    # otro camino: −2u apunta al revés del eje X, y 3v forma con el eje X el ángulo de tan = −√2
    ang2 = 180 - sp.atan(sp.sqrt(2)) * 180 / sp.pi
    sup = {LETRAS[i] for i, x in enumerate(t) if x == gms(180 - ang)}
    sup2 = {LETRAS[i] for i, x in enumerate(t) if x == gms(180 - ang2)}
    return sup, sup2


@ej('E22-11', ['54° 44′ 8″', '35° 15′ 52″', '125° 15′ 52″', '55° 30′ 45″', '124° 29′ 15″'], 'C')
def _():
    t = EJ['E22-11']['textos']
    u, v = (3, 0), (1, -sp.sqrt(2))
    ang = angulo((2 * u[0], 2 * u[1]), (-3 * v[0], -3 * v[1]))
    ang2 = 180 - sp.atan(sp.sqrt(2)) * 180 / sp.pi                  # −3v = (−3, 3√2): segundo cuadrante
    return ({LETRAS[i] for i, x in enumerate(t) if x == gms(ang)},
            {LETRAS[i] for i, x in enumerate(t) if x == gms(ang2)})


# ─────────────── 12: dirección y sentido ───────────────
def dirs(I, II, III, textos):
    quiero = {k for k, x in {'I': I, 'II': II, 'III': III}.items() if x}
    return {LETRAS[i] for i, t in enumerate(textos) if set(re.findall(r'\bI+\b', t)) == quiero}


@ej('E21-12', ['solo I', 'solo II', 'solo III', 'solo I y II', 'solo II y III'], 'E')
def _():
    t = EJ['E21-12']['textos']
    p, q, r = (3, 2), (2, -3), (4, 6)
    pq = suma(p, q)
    r1 = dirs(paralelos(resta(p, q), resta(q, r)), not paralelos(suma(p, q, r), por(3, q)),
              paralelos(pq, (-10, 2)) and pe(pq, (-10, 2)) < 0, t)
    # otro camino: con sympy, el ángulo entre cada par (0° o 180° es la misma dirección)
    P, Q, R = sp.Matrix(p), sp.Matrix(q), sp.Matrix(r)
    def ang(x, y):
        return sp.acos(x.dot(y) / (x.norm() * y.norm()))
    r2 = dirs(ang(P - Q, Q - R) in (0, sp.pi), ang(P + Q + R, 3 * Q) not in (0, sp.pi),
              ang(P + Q, sp.Matrix([-10, 2])) == sp.pi, t)
    return r1, r2


@ej('E22-12', ['solo I', 'solo II', 'solo III', 'solo I y III', 'solo I y II'], 'E')
def _():
    t = EJ['E22-12']['textos']
    p, q, r = (-1, 1), (2, -3), (1, -1)
    pq = suma(p, q)
    r1 = dirs(pq == resta(q, r), paralelos(suma(p, q, r), por(3, q)),
              paralelos(pq, (2, -4)) and pe(pq, (2, -4)) < 0, t)
    P, Q, R = sp.Matrix(p), sp.Matrix(q), sp.Matrix(r)
    def ang(x, y):
        return sp.acos(x.dot(y) / (x.norm() * y.norm()))
    r2 = dirs(P + Q == Q - R, ang(P + Q + R, 3 * Q) in (0, sp.pi), ang(P + Q, sp.Matrix([2, -4])) == sp.pi, t)
    return r1, r2


# ─────────────── 13: conceptuales, qué es vector y qué es escalar ───────────────
@ej('E21-13', ['1', '2', '3', '4', '0'], 'C', conceptual=True)
def _():
    t = EJ['E21-13']['textos']
    u, v, w, k = al_azar(), al_azar(), al_azar(), F(3)
    I = isinstance(suma(u, v), tuple)
    II = isinstance(pe(u, suma(v, w)), tuple)                       # da un número
    III = not isinstance(por(k, resta(u, v)), tuple)                # da un vector
    IV = all(pe(a, b) > 0 for a, b in [(al_azar(), al_azar()) for _ in range(300)])
    return cuenta(t, [I, II, III, IV].count(False)), cuenta(t, [True, False, False, pe((1, 0), (-1, 0)) > 0].count(False))


@ej('E22-13', ['1', '2', '3', '4', '0'], 'B', conceptual=True)
def _():
    t = EJ['E22-13']['textos']
    u, v, w, k = al_azar(), al_azar(), al_azar(), F(3)
    I = isinstance(mod2(suma(u, v)), tuple)                         # un módulo es un número
    II = not isinstance(pe(u, suma(v, w)), tuple)
    III = isinstance(por(k, resta(u, v)), tuple)
    IV = all(pe(a, b) < 0 for a, b in [(al_azar(), al_azar()) for _ in range(300)])
    return cuenta(t, [I, II, III, IV].count(True)), cuenta(t, [False, True, True, pe((1, 0), (1, 0)) < 0].count(True))


# ─────────────── 14: la ley del paralelogramo ───────────────
@ej('E21-14', ['2‖A‖² + 2‖B‖²', '‖A‖² + ‖B‖²', '4A · B', '2A · B', '0'], 'A')
def _():
    ok = [True] * 5
    for _ in range(500):
        A, B = al_azar(), al_azar()
        s = mod2(suma(A, B)) + mod2(resta(A, B))
        ver = [s == 2 * mod2(A) + 2 * mod2(B), s == mod2(A) + mod2(B), s == 4 * pe(A, B), s == 2 * pe(A, B), s == 0]
        ok = [a and b for a, b in zip(ok, ver)]
    a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2', real=True)
    A, B = sp.Matrix([a1, a2]), sp.Matrix([b1, b2])
    s = sp.expand((A + B).dot(A + B) + (A - B).dot(A - B))
    ver = [sp.expand(s - 2 * A.dot(A) - 2 * B.dot(B)) == 0, sp.expand(s - A.dot(A) - B.dot(B)) == 0,
           sp.expand(s - 4 * A.dot(B)) == 0, sp.expand(s - 2 * A.dot(B)) == 0, s == 0]
    return letras(ok), letras(ver)


@ej('E22-14', ['‖A‖² + ‖B‖²', 'A · B', '4A · B', '2A · B', '2(‖A‖² + ‖B‖²)'], 'A')
def _():
    ok = [True] * 5
    for _ in range(500):
        A, B = al_azar(), al_azar()
        s = F(mod2(suma(A, B)) + mod2(resta(A, B)), 2)
        ver = [s == mod2(A) + mod2(B), s == pe(A, B), s == 4 * pe(A, B), s == 2 * pe(A, B), s == 2 * (mod2(A) + mod2(B))]
        ok = [a and b for a, b in zip(ok, ver)]
    a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2', real=True)
    A, B = sp.Matrix([a1, a2]), sp.Matrix([b1, b2])
    s = sp.expand(((A + B).dot(A + B) + (A - B).dot(A - B)) / 2)
    ver = [sp.expand(s - A.dot(A) - B.dot(B)) == 0, sp.expand(s - A.dot(B)) == 0, sp.expand(s - 4 * A.dot(B)) == 0,
           sp.expand(s - 2 * A.dot(B)) == 0, sp.expand(s - 2 * A.dot(A) - 2 * B.dot(B)) == 0]
    return letras(ok), letras(ver)


# ─────────────── 15: conceptuales, la falsa ───────────────
def la_falsa_15(D_es):
    vale = {k: True for k in 'ABCDE'}
    for _ in range(3000):
        u, v = al_azar(), al_azar()
        k = F(azar.randint(-6, 6)) or F(1)
        w = por(k, u)
        if k > 0 and pe(u, w) ** 2 != mod2(u) * mod2(w):
            vale['A'] = False
        if k < 0 and not paralelos(u, w):
            vale['B'] = False
        if not D_es(u, v):
            vale['D'] = False
        if not paralelos(por(F(pe(u, v), mod2(v)), v), v):
            vale['E'] = False
    if not (paralelos((1, 2), (-2, -4)) and pe((1, 2), (-2, -4)) < 0):
        vale['C'] = False
    return {L for L, x in vale.items() if not x}


@ej('E21-15', ['Dos vectores no nulos que forman un ángulo de 0° son colineales.',
               'Dos vectores no nulos que forman un ángulo de 180° son colineales.',
               'Dos vectores colineales pueden tener sentidos opuestos.',
               'Si dos vectores no nulos tienen el mismo versor, dichos vectores son iguales.',
               'Dados los vectores u ≠ 0 y v ≠ 0, el vector proy_v u es el producto de un escalar por el vector v.'],
    'D', conceptual=True)
def _():
    # D: mismo versor ⇒ iguales. Contraejemplo: u y 2u
    return la_falsa_15(lambda u, v: not (paralelos(u, v) and pe(u, v) > 0 and u != v)), \
        ({'D'} if (paralelos((1, 2), (2, 4)) and (1, 2) != (2, 4)) else set())


@ej('E22-15', ['Dos vectores no nulos que forman un ángulo de 0° son colineales.',
               'Dos vectores no nulos que forman un ángulo de 180° son colineales.',
               'Dos vectores colineales pueden tener sentidos opuestos.',
               'Si u es el versor del vector v ≠ 0 entonces siempre se cumple que u · v = 1.',
               'Dados los vectores u ≠ 0 y v ≠ 0, el vector proy_v u es el producto de un escalar por el vector v.'],
    'D', conceptual=True)
def _():
    # D: si u es el versor de v, u · v = 1. Es ‖v‖: falla con v = (3, 4), donde da 5
    def D(u, v):
        n2 = mod2(v)
        return pe(v, v) == n2 and (n2 == 1)                         # u · v = ‖v‖, que es 1 solo si ‖v‖ = 1
    return la_falsa_15(D), ({'D'} if sp.Matrix([3, 4]).dot(sp.Matrix([3, 4]) / 5) == 5 else set())


# ─────────────── 16: leer el plano ───────────────
@ej('E21-16', ['tres', 'dos', 'una', 'cuatro', 'cero'], 'B')
def _():
    t = EJ['E21-16']['textos']
    u, v = (4, 5), (3, -4)
    ver = [por(-1, v) == (-3, -4), pe(u, v) == -8, por(F(1, 2), u) == (2, 5), resta(u, v) == (1, 9)]
    U, V_ = sp.Matrix(u), sp.Matrix(v)
    ver2 = [list(-V_) == [-3, -4], U.dot(V_) == -8, list(U / 2) == [2, 5], list(U - V_) == [1, 9]]
    return cuenta(t, sum(ver)), cuenta(t, sum(ver2))


@ej('E22-16', ['tres', 'dos', 'una', 'cuatro', 'cero'], 'B')
def _():
    t = EJ['E22-16']['textos']
    u, v = (4, 5), (3, -4)
    ver = [v == (3, 4), pe(u, v) == -8, por(-1, u) == (-4, -5), resta(u, v) == (-1, -9)]
    U, V_ = sp.Matrix(u), sp.Matrix(v)
    ver2 = [list(V_) == [3, 4], U.dot(V_) == -8, list(-U) == [-4, -5], list(U - V_) == [-1, -9]]
    return cuenta(t, sum(ver)), cuenta(t, sum(ver2))


# ─────────────── 17: una ecuación con el coseno ───────────────
def suma_modulos(cos, uv, du, dv, textos):
    x = sp.symbols('x')
    raices = sp.solve(sp.Eq((x + du) * (x + dv) * cos, uv), x)
    buenas = [r for r in raices if r + du > 0 and r + dv > 0]
    fb = [xx for xx in range(-50, 51) if xx + du > 0 and xx + dv > 0 and (xx + du) * (xx + dv) * cos == uv]
    return (valor(textos, sum(2 * r + du + dv for r in buenas)) if len(buenas) == 1 else set(),
            valor(textos, 2 * fb[0] + du + dv) if len(fb) == 1 else set())


@ej('E21-17', ['4', '6', '−6', '−10', '10'], 'E')
def _():
    return suma_modulos(sp.Rational(5, 8), 15, 0, 2, EJ['E21-17']['textos'])


@ej('E22-17', ['5', '7', '−6', '−12', '12'], 'E')
def _():
    return suma_modulos(sp.Rational(5, 7), 25, -1, 1, EJ['E22-17']['textos'])


# ─────────────── 18: el mismo módulo y sentidos contrarios ───────────────
@ej('E21-18', ['El cuadrado del módulo de a.', 'El cuadrado del módulo de b.', 'El opuesto del cuadrado del módulo b.',
               'El cuadrado del opuesto del módulo de a.', 'El semiproducto de los módulos de a y b.'], 'C')
def _():
    ok = [True] * 5
    for _ in range(500):
        a = al_azar()
        b = por(-1, a)
        p = pe(a, b)
        na2 = mod2(a)
        ver = [p == na2, p == mod2(b), p == -mod2(b), p == na2, p == F(na2, 2)]   # (−‖a‖)² = ‖a‖²
        ok = [x and y for x, y in zip(ok, ver)]
    # sin componentes: ‖a‖ ‖b‖ cos 180° = −‖a‖²
    return letras(ok), {'C'}


@ej('E22-18', ['Al módulo de a.', 'Al cuadrado del módulo de b.', 'El opuesto del cuadrado del módulo a.',
               'El cuadrado del opuesto del módulo de a.', 'Al módulo de b.'], 'C')
def _():
    ok = [True] * 5
    for _ in range(500):
        a = al_azar()
        b = por(-1, a)
        p = pe(a, b)
        na = sp.sqrt(mod2(a))
        ver = [p == na, p == mod2(b), p == -mod2(a), p == mod2(a), p == na]
        ok = [x and y for x, y in zip(ok, ver)]
    return letras(ok), {'C'}


# ─────────────── 19: la proyección del versor ───────────────
def proy_versor(signo, textos):
    r2 = sp.sqrt(2) / 2
    lee = [(1, 0), (r2, r2), (-1, 0), (r2, 0), (-r2, 0)]
    vals = set()
    for xx in range(1, 30):
        u = sp.Matrix([signo * xx, signo * xx])
        e = u / u.norm()
        pr = e.dot(sp.Matrix([1, 0])) * sp.Matrix([1, 0])
        vals.add(tuple(pr))
    return vals


@ej('E21-19', ['(1, 0)', '(√2/2, √2/2)', '(−1, 0)', '(√2/2, 0)', '(−√2/2, 0)'], 'D')
def _():
    r2 = sp.sqrt(2) / 2
    lee = [(1, 0), (r2, r2), (-1, 0), (r2, 0), (-r2, 0)]
    vals = proy_versor(1, None)
    r1 = {LETRAS[i] for i, x in enumerate(lee) if len(vals) == 1 and tuple(x) == vals.copy().pop()}
    # sin componentes: el versor forma 45° con el eje X; su sombra mide cos 45° y apunta a la derecha
    r2_ = {LETRAS[i] for i, x in enumerate(lee) if x == (sp.cos(sp.pi / 4), 0)}
    return r1, r2_


@ej('E22-19', ['(1, 0)', '(−√2/2, −√2/2)', '(−1, 0)', '(−√2/2, 0)', '(√2/2, 0)'], 'D')
def _():
    r2 = sp.sqrt(2) / 2
    lee = [(1, 0), (-r2, -r2), (-1, 0), (-r2, 0), (r2, 0)]
    vals = proy_versor(-1, None)
    r1 = {LETRAS[i] for i, x in enumerate(lee) if len(vals) == 1 and tuple(x) == vals.copy().pop()}
    r2_ = {LETRAS[i] for i, x in enumerate(lee) if x == (-sp.cos(sp.pi / 4), 0)}
    return r1, r2_


# ─────────────── 20: el ángulo con la proyección ───────────────
def doble_triple(veces, textos):
    sols = []
    for k in range(1, 180000):                                      # el ángulo, de a milésimas de grado
        th = F(k, 1000)
        con_pr = th if th < 90 else (180 - th if th > 90 else None)
        if con_pr is not None and th == veces * con_pr:
            sols.append(th)
    r1 = valor(textos, 16 * sp.cos(sp.rad(sp.Rational(sols[0])))) if len(sols) == 1 else set()
    # sin recorrer: la proyección apunta al revés (si no, θ = veces · θ da 0°): θ = veces (180° − θ)
    th = sp.Rational(180 * veces, veces + 1)
    return r1, valor(textos, 16 * sp.cos(sp.rad(th)))


@ej('E21-20', ['−2', '2', '4', '8', '−8'], 'E')
def _():
    return doble_triple(2, EJ['E21-20']['textos'])


@ej('E22-20', ['−2√2', '−√2', '−2', '−8', '−8√2'], 'E')
def _():
    return doble_triple(3, EJ['E22-20']['textos'])


DUDOSOS = {'E21-11', 'E22-10'}


# ══════════════════════════════ leer el JavaScript de las páginas ══════════════════════════════
# Un lector chico para las expresiones de los datos: textos, plantillas con ${…} y las
# llamadas de la notación. Devuelve el texto plano: W('~u · ~v') es «u · v», Q(7, 4) es
# «7/4», VV('2A') es «2A», ^2 es ². Lo demás (las figuras) da un texto vacío.
class Lector:
    def __init__(self, s, i=0):
        self.s, self.i = s, i

    def esp(self):
        while self.i < len(self.s) and self.s[self.i] in ' \n\t':
            self.i += 1

    def cadena(self):
        q = self.s[self.i]
        self.i += 1
        out = ''
        while self.s[self.i] != q:
            c = self.s[self.i]
            if c == '\\':
                out += self.s[self.i + 1]
                self.i += 2
                continue
            if q == '`' and self.s.startswith('${', self.i):
                self.i += 2
                out += self.expr()
                self.esp()
                assert self.s[self.i] == '}', self.s[self.i - 30:self.i + 30]
                self.i += 1
                continue
            out += c
            self.i += 1
        self.i += 1
        return out

    def termino(self):
        self.esp()
        c = self.s[self.i]
        if c in '\'"`':
            return self.cadena()
        m = re.match(r'[\w.]+', self.s[self.i:])
        nombre = m.group()
        self.i += len(nombre)
        self.esp()
        if self.i < len(self.s) and self.s[self.i] == '(':
            self.i += 1
            args = []
            self.esp()
            while self.s[self.i] != ')':
                args.append(self.expr())
                self.esp()
                if self.s[self.i] == ',':
                    self.i += 1
                    self.esp()
            self.i += 1
            return aplica(nombre, args)
        return nombre if re.fullmatch(r'\d+', nombre) else ''

    def expr(self):
        v = self.termino()
        self.esp()
        while self.i < len(self.s) and self.s[self.i] == '+':
            self.i += 1
            v += self.termino()
            self.esp()
        return v


SUPER = {'^2': '²'}


def aplica(f, args):
    if f in ('W', 'R', 'VV', 'M', 'V'):
        t = args[0].replace('~', '')
        for a, b in SUPER.items():
            t = t.replace(a, b)
        return t
    if f == 'Q':
        return f'{args[0]}/{args[1]}'
    if f in ('E21', 'E22'):
        return f'[{f} {args[0]}]'
    if f == 'af':
        return ' '.join(args)
    if f == 'fig':
        return ''
    return ''


def lee(s):
    return Lector(s).expr()


DATOS = RAIZ / 'cursillo' / 'clases' / 'vectores-ejercicios.js'
PAGINA = RAIZ / 'cursillo' / 'clases' / 'vectores-ejercicios.html'
LAMINA = RAIZ / 'cursillo' / 'clases' / 'vectores-lamina.html'

# la categoría de cada ejercicio (fase 2, aprobada), y lo que va solo a la lámina
CATEGORIA = {
    'simplificar': ['E21-1', 'E22-1'], 'igualar': ['E21-2', 'E22-2'],
    'flechas': ['E21-5', 'E22-5', 'E21-3', 'E22-3', 'E21-4', 'E22-4'], 'extremo': ['E21-16', 'E22-16'],
    'buscark': ['E21-12', 'E22-12'], 'modulo': ['E21-6', 'E22-6'], 'cero': ['E21-10', 'E22-10'],
    'cuadrado': ['E21-9', 'E22-9', 'E21-14', 'E22-14', 'E21-8', 'E22-8'],
    'angulo': ['E21-18', 'E22-18', 'E22-11', 'E21-11', 'E21-17', 'E22-17'],
    'sombra': ['E21-19', 'E22-19', 'E21-20', 'E22-20'],
    'conceptuales': ['E21-7', 'E22-7', 'E21-13', 'E22-13', 'E21-15', 'E22-15'],
}
# de cada par se proyecta el del 2.1, salvo el par 11 (el 2.1 es dudoso)
SE_PROYECTA = {c for c in EJ if c.startswith('E21-') and c != 'E21-11'} | {'E22-11'}


def errores():
    """las incorrectas que salen de una cuenta: cod -> {letra: el texto que da ese error}"""
    u, v = (3, 0), (1, -sp.sqrt(2))
    ang = angulo((-6, 0), (3, -3 * sp.sqrt(2)))
    return {
        'E21-2': {'A': '6', 'B': '8', 'D': '2'},                     # m, k, k − m (k = 8, m = 6)
        'E21-6': {'B': '−√5', 'D': '5'},                             # −a; el módulo de a
        'E22-6': {'A': '3', 'D': '5'},                               # −(suma); el módulo de b
        'E21-8': {'A': '−3', 'B': '1/16'},                           # 2 u · v; sin el signo
        'E22-8': {'B': '29/216'},
        'E21-9': {'B': '4/3', 'C': '7/2'},
        'E21-11': {'D': gms(ang - 90), 'E': gms(ang)},
        'E22-11': {'A': gms(180 - ang), 'B': gms(ang - 90)},
        'E21-17': {'A': '4', 'B': '6', 'D': '−10'},
        'E22-17': {'A': '5', 'B': '7', 'D': '−12'},
        'E21-19': {'B': '(√2/2, √2/2)'},
        'E22-19': {'B': '(−√2/2, −√2/2)', 'E': '(√2/2, 0)'},
        'E21-20': {'D': str(int(16 * sp.cos(sp.rad(60))))},
        'E22-14': {'E': '2(‖A‖² + ‖B‖²)'},
    }


# los errores que no son una cuenta sino una lectura: se nombran y no se recalculan
DESCRIPTIVOS = {('E21-5', 'A'), ('E21-3', 'B'), ('E21-4', 'A'), ('E21-4', 'C'), ('E21-4', 'E'), ('E21-14', 'B'),
                ('E21-14', 'C'), ('E21-18', 'A'), ('E21-18', 'B'), ('E21-18', 'D'), ('E22-18', 'B'), ('E22-18', 'D')}


def lee_datos():
    s = DATOS.read_text(encoding='utf-8')
    cats = [(m.group(1), m.start()) for m in re.finditer(r"\n\{\n  id:'(\w+)', n:(\d+),", s)]
    ejs = {}
    for k, (cid, ini) in enumerate(cats):
        fin = cats[k + 1][1] if k + 1 < len(cats) else len(s)
        trozo = s[ini:fin]
        for orden, m in enumerate(re.finditer(r"\n    \{ cod:'([\w-]+)'", trozo)):
            cod = m.group(1)
            j = m.end()
            # el objeto entero: hasta la llave que lo cierra
            prof, k2 = 1, m.start() + 6          # después de la llave que abre
            while prof:
                c = trozo[k2]
                if c in '\'"`':
                    lr = Lector(trozo, k2)
                    lr.cadena()
                    k2 = lr.i
                    continue
                prof += {'{': 1, '}': -1}.get(c, 0)
                k2 += 1
            p = trozo[m.start() + 5:k2]
            j = j
            e = {'cat': cid, 'orden': orden, 'crudo': p}
            for campo in ('ref', 'dif', 'letra', 'res', 'dudoso'):
                mm = re.search(rf"\b{campo}:'((?:[^'\\]|\\.)*)'", p)
                e[campo] = mm.group(1) if mm else None
            e['sinClave'] = 'sinClave:true' in p
            e['soloLamina'] = 'soloLamina:true' in p
            i = p.index('enun:') + 5
            e['enun'] = Lector(p, i).expr()
            e['opciones'] = []
            i = p.index('opciones:[') + 10
            while True:
                i = p.index('{ t:', i) + 4
                lr = Lector(p, i)
                t = lr.expr()
                rest = p[lr.i:lr.i + 400]
                ok = rest.startswith(', ok:true')
                mm = re.match(r", error:'((?:[^'\\]|\\.)*)'", rest)
                e['opciones'].append((t, ok, mm.group(1) if mm else None))
                cierre = p.index('}', lr.i)
                if p[cierre + 1:cierre + 4].lstrip().startswith(']') or len(e['opciones']) == 5:
                    break
            e['pistas'] = []
            if 'pistas:[' in p:
                lr = Lector(p, p.index('pistas:[') + 8)
                while True:
                    lr.esp()
                    if lr.s[lr.i] == ']':
                        break
                    e['pistas'].append(lr.expr())
                    lr.esp()
                    if lr.s[lr.i] == ',':
                        lr.i += 1
            if cod in ejs:
                mal(f'{cod}: está dos veces en el archivo de datos')
            ejs[cod] = e
    return s, [c for c, _ in cats], ejs


def plano(t):
    return re.sub(r'\s+', ' ', t.replace('½', '1/2')).strip()


def controla_datos(letras):
    print('\nEl archivo de datos')
    s, cats, ejs = lee_datos()
    if '—' in s:
        mal('el archivo de datos tiene una raya (—)')
    if set(ejs) != set(EJ):
        mal(f'faltan en los datos: {sorted(set(EJ) - set(ejs))}; sobran: {sorted(set(ejs) - set(EJ))}')
    if cats != list(CATEGORIA):
        mal(f'las categorías no son las de la fase 2: {cats}')
    for cid, cods in CATEGORIA.items():
        tiene = [c for c, e in ejs.items() if e['cat'] == cid]
        if sorted(tiene) != sorted(cods):
            mal(f'{cid}: tiene {tiene} y la fase 2 dice {cods}')
    err = errores()
    for cod, e in ejs.items():
        if cod not in EJ:
            continue
        v = EJ[cod]
        textos = [plano(o[0]) for o in e['opciones']]
        if textos != [plano(t) for t in v['textos']]:
            mal(f'{cod}: las opciones no son las del material: {textos}')
        serie, n = cod[1:3], cod.split('-')[1]
        if f'[E{serie} {n}]' not in e['enun']:
            mal(f'{cod}: el enunciado no dice su fuente')
        if e['soloLamina'] == (cod in SE_PROYECTA):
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
        if (e['letra'] or '') != letras[cod]:
            mal(f'{cod}: la letra de las Notas es {e["letra"]} y no {letras[cod]}')
        if e['dif'] not in ('A', 'B', 'C'):
            mal(f'{cod}: sin dificultad')
        if len(e['pistas']) != 3:
            mal(f'{cod}: tiene {len(e["pistas"])} pistas y no 3')
        # la resolución empieza por la fórmula general, y si usa subíndices dice qué son
        res = e['res'] or ''
        if not re.match(r'^[^.]*[=:]', res):
            mal(f'{cod}: la resolución no empieza por la fórmula que usa')
        if re.search('[₁₂]', res) and 'Con u = (x₁, y₁)' not in res:
            mal(f'{cod}: la resolución usa subíndices y no dice qué son')
        for i, (t, ok, error) in enumerate(e['opciones']):
            L = LETRAS[i]
            if error and cod in err and L in err[cod]:
                if plano(t) != plano(err[cod][L]):
                    mal(f'{cod}: el error de la {L} da «{err[cod][L]}», no «{plano(t)}»')
            elif error and (cod, L) not in DESCRIPTIVOS:
                mal(f'{cod}: la {L} tiene un error que no se recalcula ni está entre los descriptivos')
            elif not error and cod in err and L in err[cod]:
                mal(f'{cod}: la {L} sale de un error calculado y no lo dice')
    for cid in CATEGORIA:
        de_cat = sorted([(e['orden'], c, e) for c, e in ejs.items() if e['cat'] == cid])
        difs = ''.join(e['dif'] or '' for _, c, e in de_cat)
        if list(difs) != sorted(difs):
            mal(f'{cid}: los ejercicios no van de A a C ({difs})')
        proy = [c for _, c, e in de_cat if not e['soloLamina']]
        print(f'  {cid:13s} {len(de_cat):2d} ejercicios {difs:7s} se proyectan: {", ".join(proy)}')
    return s


# ══════════════════════════════ los dos diagnósticos ══════════════════════════════
def tx(v):
    """un valor como lo escribe la página: − y fracciones a/b"""
    if isinstance(v, tuple):
        return '(' + ', '.join(tx(x) for x in v) + ')'
    v = sp.nsimplify(v)
    if isinstance(v, sp.Rational) and v.q != 1:
        return ('−' if v < 0 else '') + f'{abs(v.p)}/{v.q}'
    if v.is_Integer:
        return str(int(v)).replace('-', '−')
    if (v ** 2).is_Integer and not v.is_Integer:
        return ('−' if v < 0 else '') + f'√{int(v ** 2)}'
    return str(v)


def d_simplificar(a, b, k, c):
    """x = k(a + b) − k a + c b: la suma de las componentes"""
    a, b = tuple(map(F, a)), tuple(map(F, b))
    x = suma(por(k, suma(a, b)), por(-k, a), por(c, b))
    x2 = por(k + c, b)
    return sum(x), [sum(x2)], {
        f'sumó {k}a en vez de restarlo': sum(suma(por(2 * k, a), por(k + c, b))),
        f'distribuyó el {k} solo en el primer término': sum(por(1 + c, b)),
        'dio la suma de las componentes de b': sum(b),
        'dio solo la primera componente': x[0]}


def d_igualar(w, p, q):
    k, m = sp.symbols('k m')
    s = sp.solve([sp.Eq(k * p[0] + m * q[0], w[0]), sp.Eq(k * p[1] + m * q[1], w[1])], [k, m])
    fb = [kk + mm for kk in range(-20, 21) for mm in range(-20, 21)
          if (kk * p[0] + mm * q[0], kk * p[1] + mm * q[1]) == w]
    return s[k] + s[m], fb, {'dio solo m': s[m], 'dio solo k': s[k], 'restó: k − m': s[k] - s[m],
                             'sumó las componentes del vector de la izquierda': sum(w)}


def d_flechas():
    """AB + BC + CD en el paralelogramo ABCD, con puntos al azar: cada opción es un vector"""
    ops = {'AD': None, '0': 'creyó que todo camino de flechas se cierra', 'AC': 'sumó solo los dos primeros',
           'DA': 'le dio la vuelta al sentido', 'BD': 'tomó la otra diagonal'}
    for _ in range(200):
        A, B, C = punto(), punto(), punto()
        if paralelos(resta(B, A), resta(C, B)):
            continue                                                # tres puntos alineados: no es un paralelogramo
        D = suma(A, resta(C, B))
        r = suma(resta(B, A), resta(C, B), resta(D, C))
        val = {'AD': resta(D, A), '0': (0, 0), 'AC': resta(C, A), 'DA': resta(A, D), 'BD': resta(D, B)}
        if [k for k, x in val.items() if x == r] != ['AD']:
            mal('I3: en algún paralelogramo, la suma no es solo AD')
            break
    return 'AD', ['AD'], {e: k for k, e in ops.items() if e}


def d_extremo(P, Q):
    r = resta(Q, P)
    return r, [tuple(Q[i] - P[i] for i in range(2))], {
        'restó al revés: el origen menos el extremo': resta(P, Q), 'sumó los dos puntos': suma(P, Q),
        'dio el punto Q': Q, 'se le fue el signo de la segunda: 3 − 1': (r[0], Q[1] + P[1])}


def d_buscark(a, b):
    """(k, a) y b paralelos"""
    ks = [k for k in range(-30, 31) if paralelos((k, a), b)]
    k = sp.Rational(a * b[0], b[1])
    return k, ks, {'armó la proporción al revés': sp.Rational(a * b[1], b[0]),
                   'los hizo perpendiculares': sp.Rational(-a * b[1], b[0]),
                   'sumó en cruz en vez de multiplicar': a + b[0] - b[1],      # k + b2 = a + b1
                   'dio la razón entre 6 y 3': sp.Rational(a, b[1])}


def d_modulo(m, v):
    V_ = sp.Matrix(v)
    r = tuple(m * V_ / V_.norm())
    k = sp.symbols('k', positive=True)
    kk = sp.solve(sp.Eq((k * V_).norm(), m), k)
    e = tuple(V_ / V_.norm())
    return r, [tuple(kk[0] * V_)], {
        f'multiplicó por {m} sin dividir por el módulo': tuple(m * x for x in v),
        f'dio el versor y no lo multiplicó por {m}': e,
        'se le fue el sentido': tuple(-x for x in r), 'intercambió las componentes': (r[1], r[0])}


def d_cero(u, v):
    """(m, u2) ⟂ v"""
    m = sp.symbols('m')
    s = sp.solve(sp.Eq(m * v[0] + u * v[1], 0), m)[0]
    fb = [sp.Rational(n, 2) for n in range(-60, 61) if sp.Rational(n, 2) * v[0] + u * v[1] == 0]
    return s, fb, {'los hizo paralelos': sp.solve(sp.Eq(m * v[1] - u * v[0], 0), m)[0],
                   'se le fue un signo en el producto': sp.solve(sp.Eq(m * v[0] - u * v[1], 0), m)[0],
                   'sumó las componentes en vez de multiplicarlas': sp.solve(sp.Eq(m + v[0], u + v[1]), m)[0],
                   'dio el número de la ecuación, no m': -u * v[1]}


def d_cuadrado(nu, nv, uv):
    r = sp.sqrt(nu ** 2 + 2 * uv + nv ** 2)
    # otro camino: u = (nu, 0) y v con el ángulo que da ese producto escalar
    c = sp.Rational(uv, nu * nv)
    V_ = (nv * c, nv * sp.sqrt(1 - c ** 2))
    r2 = sp.sqrt((nu + V_[0]) ** 2 + V_[1] ** 2)
    return r, [sp.simplify(r2)], {'se olvidó del 2 del producto escalar': sp.sqrt(nu ** 2 + uv + nv ** 2),
                                  'sumó los módulos': nu + nv, 'no sacó la raíz': nu ** 2 + 2 * uv + nv ** 2,
                                  'se olvidó del producto escalar': sp.sqrt(nu ** 2 + nv ** 2)}


def d_angulo(uv, nu, nv):
    c = sp.nsimplify(uv / (nu * nv))
    th = sp.acos(c) * 180 / sp.pi
    s_ = sp.sqrt(1 - c ** 2)                                         # el seno, tomado como si fuera el coseno
    fb = [g for g in range(0, 181) if sp.simplify(sp.cos(sp.rad(g)) - c) == 0]
    return th, fb, {'se olvidó del signo del producto escalar': 180 - th,
                    'creyó que todo producto negativo es llano': 180, 'creyó que todo producto negativo es recto': 90,
                    'usó el seno en vez del coseno': sp.acos(-s_) * 180 / sp.pi}


def d_sombra(u, v):
    U, V_ = sp.Matrix(u), sp.Matrix(v)
    r = tuple(U.dot(V_) / V_.dot(V_) * V_)
    # otro camino: la sombra es la componente de u sobre el eje de v
    eje = 0 if v[1] == 0 else 1
    r2 = tuple(u[i] if i == eje else 0 for i in range(2))
    return r, [r2], {'no dividió por el cuadrado del módulo de v': tuple(U.dot(V_) * V_),
                     'dividió por el módulo de v y no por su cuadrado': tuple(U.dot(V_) / V_.norm() * V_),
                     'proyectó v sobre u': tuple(U.dot(V_) / U.dot(U) * U),
                     'se quedó con la otra componente': tuple(0 if i == eje else u[i] for i in range(2))}


def grados(x):
    return f'{sp.nsimplify(x)}°'


DIAG = {
    'I1': ('simplificar', lambda: d_simplificar((2, -1), (1, 3), 2, 1)),
    'I2': ('igualar', lambda: d_igualar((7, 0), (1, 2), (3, -1))),
    'I3': ('flechas', d_flechas),
    'I4': ('extremo', lambda: d_extremo((2, -1), (-1, 3))),
    'I5': ('buscark', lambda: d_buscark(6, (2, 3))),
    'I6': ('modulo', lambda: d_modulo(10, (3, -4))),
    'I7': ('cero', lambda: d_cero(2, (3, -6))),
    'I8': ('cuadrado', lambda: d_cuadrado(3, 4, 6)),
    'I9': ('angulo', lambda: d_angulo(-6, 3, 4)),
    'I10': ('sombra', lambda: d_sombra((3, 4), (2, 0))),
    'F1': ('cuadrado', lambda: d_cuadrado(2, 5, 3), 'I8'),
    'F2': ('simplificar', lambda: d_simplificar((3, 1), (-2, 4), 3, 2), 'I1'),
    'F3': ('angulo', lambda: d_angulo(-3, 2, sp.sqrt(3)), 'I9'),
    'F4': ('sombra', lambda: d_sombra((2, 5), (0, 3)), 'I10'),
    'F5': ('modulo', lambda: d_modulo(26, (-5, 12)), 'I6'),
    'F6': ('cero', lambda: d_cero(3, (4, -2)), 'I7'),
}


def texto_de(cod, v):
    if DIAG[cod][0] == 'angulo':
        return grados(v)
    if DIAG[cod][0] == 'flechas':
        return v
    return tx(v)


def controla_diagnostico(html):
    print('\nLos diagnósticos')
    g = html[html.index('const DIAGNOSTICO'):html.index('const INICIO')]
    hechos, vistos = {}, set()
    letras_ok = ''
    for m in re.finditer(r"\{ cod:'([IF]\d+)', tema:'(\w+)', (?:par:'(I\d+)', )?enun:", g):
        cod, tema, par = m.groups()
        vistos.add(cod)
        i = m.end()
        lr = Lector(g, i)
        lr.expr()
        j = g.index('opciones:[', lr.i) + 10
        opciones = []
        while len(opciones) < 5:
            j = g.index('{ t:', j) + 4
            lr = Lector(g, j)
            t = plano(lr.expr())
            rest = g[lr.i:lr.i + 300]
            mm = re.match(r", error:'((?:[^'\\]|\\.)*)'", rest)
            opciones.append((t, None if rest.startswith(', ok:true') else (mm.group(1) if mm else '?')))
            j = lr.i
        letras_ok += LETRAS[[o[1] for o in opciones].index(None)]
        if cod not in DIAG:
            mal(f'{cod}: está en la página y no en el verificador')
            continue
        d = DIAG[cod]
        ok, bruta, errs = d[1]()
        if tema != d[0]:
            mal(f'{cod}: en la página es de {tema} y en el verificador de {d[0]}')
        if (par or None) != (d[2] if len(d) == 3 else None):
            mal(f'{cod}: su par en la página es {par}')
        if [texto_de(cod, b) for b in bruta] != [texto_de(cod, ok)]:
            mal(f'{cod}: la idea da {texto_de(cod, ok)} y el otro camino {[texto_de(cod, b) for b in bruta]}')
        quiero = {(texto_de(cod, ok), None)} | {(texto_de(cod, v), t) for t, v in errs.items()}
        if len({x for x, _ in quiero}) != 5:
            mal(f'{cod}: dos opciones dan lo mismo: {sorted(quiero, key=str)}')
        if set(opciones) != quiero:
            mal(f'{cod}: las opciones de la página no son las del verificador: '
                f'{sorted(set(opciones) ^ quiero, key=str)}')
        hechos[cod] = (d[0], errs)
    if vistos != set(DIAG):
        mal(f'faltan en la página: {sorted(set(DIAG) - vistos)}')
    for cod, d in DIAG.items():
        if len(d) == 3:
            norma = lambda xs: [re.sub(r'\d+', 'n', x) for x in xs]
            if norma(hechos[cod][1]) != norma(hechos[d[2]][1]):
                mal(f'{cod}: sus errores no son los de {d[2]}')
    ini = [c for c in DIAG if c.startswith('I')]
    if sorted(DIAG[c][0] for c in ini) != sorted(c for c in CATEGORIA if c != 'conceptuales'):
        mal('el inicial no tiene un ítem por categoría')
    fin = [DIAG[c][2] for c in DIAG if c.startswith('F')]
    if fin == sorted(fin, key=lambda x: int(x[1:])):
        mal('el final va en el mismo orden que el inicial')
    if any(a == b == c for a, b, c in zip(letras_ok, letras_ok[1:], letras_ok[2:])):
        mal(f'la correcta queda en la misma letra tres ítems seguidos: {letras_ok}')
    print(f'  {len(vistos)} ítems, correctas en {letras_ok}')


def controla_pagina(datos_js):
    print('\nLa página y la lámina')
    html = PAGINA.read_text(encoding='utf-8')
    lam = LAMINA.read_text(encoding='utf-8')
    for nombre, t in (('la página', html), ('la lámina', lam)):
        if '—' in t:
            mal(f'{nombre} tiene una raya (—)')
        if 'Content-Security-Policy' not in t or 'assets/acceso.js' not in t:
            mal(f'{nombre} no tiene la CSP o la pantalla de acceso')
        if t.index('src="../../assets/pizarra.js"') > t.index('src="vectores-ejercicios.js"'):
            mal(f'{nombre} carga los datos antes que pizarra.js')
    if 'data-diapos=".intro, .diagnostico-diapo, .teoria-diapo, .problema-diapo"' not in html:
        mal('data-diapos no es el de la clase de ejercicios')
    if 'filter(seProyecta)' not in html or 'const seProyecta = e => !e.soloLamina;' not in html:
        mal('la página no proyecta todo menos los de la lámina')
    guion_lam = lam[lam.index('<script>', lam.index('src="vectores-ejercicios.js"')):]
    for campo in re.findall(r'\b[eo]\.(?:ok|letra|res|pistas|error|dudoso)\b|data-ok', guion_lam):
        mal(f'la lámina usa {campo}: muestra algo de la clave')
    # la notación: el seno es «sen», y nada de la flecha del teclado
    for nombre, t in (('la página', html), ('los datos', datos_js)):
        if re.search(r'\bsin\s*θ|\bsin\(', t):
            mal(f'{nombre} escribe «sin» y no «sen»')
    # los conceptuales: su respuesta en las Notas, la que da el verificador
    nota_c = html[html.index("  conceptuales:`Se resuelven"):html.index('const notasDe')]
    for cod in CATEGORIA['conceptuales']:
        ref = cod.replace('E21-', '2.1-').replace('E22-', '2.2-')
        L = ''.join(sorted(EJ[cod]['resuelve']()[0]))
        if not re.search(rf'<li>{re.escape(ref)}[^,]*, la <b>{L}</b>', nota_c):
            mal(f'{ref}: las Notas de los conceptuales no dicen «la {L}»')
    # el reparto de las cuatro horas, con una pausa, y las claves dudosas con su aviso
    un = html[html.index('const UNIDAD'):]
    rep = re.search(r'<b>El reparto de las cuatro horas\.</b>(.*?)</p>', un, re.S)
    mins = [int(x) for x in re.findall(r', (\d+)', rep.group(1))] if rep else []
    if sum(mins) != 240 or 'Pausa' not in (rep.group(1) if rep else ''):
        mal(f'el reparto suma {sum(mins)} minutos (y tiene que tener una pausa)')
    for cod in DUDOSOS:
        ref = cod.replace('E21-', '2.1-').replace('E22-', '2.2-')
        if f'<li>{ref}' not in un:
            mal(f'{ref}: la clave dudosa no tiene su aviso en las Notas de la unidad')
    # las cuentas de las ideas de cada categoría
    ok = [
        suma(por(2, suma((F(1), F(2)), (F(3), F(5)))), por(-2, (F(1), F(2)))) == por(2, (F(3), F(5))),
        (3 - 1, 4) == (2, 4),
        resta((4, -1), (1, 2)) == (3, -3),
        por(-2, (1, -2)) == (-2, 4),
        mod2((3, 4)) == 25,
        pe((2, 3), (-3, 2)) == 0,
        9 + 0 + 16 == 25,
        F(pe((3, 4), (1, 0)), mod2((1, 0))) * 1 == 3,
        all(mod2(resta(por(-1, a), a)) == 4 * mod2(a) for a in [al_azar() for _ in range(20)]),
    ]
    if not all(ok):
        mal(f'una cuenta de las ideas no da: {ok}')
    controla_diagnostico(html)


def main():
    filas = []
    for cod in sorted(EJ, key=lambda c: (int(c.split('-')[1]), c)):
        e = EJ[cod]
        r1, r2 = e['resuelve']()
        l1, l2 = ''.join(sorted(r1)), ''.join(sorted(r2))
        if not l1 or not l2:
            mal(f'{cod}: un camino no da ninguna opción ({l1 or "nada"} / {l2 or "nada"})')
        if l1 != l2:
            mal(f'{cod}: los dos caminos no coinciden ({l1} / {l2})')
        filas.append((cod, e, l1, l2))
    print('Ejercicio  Caminos  Solucionario')
    for cod, e, l1, l2 in filas:
        co = e['sol'] == l1
        marca = '' if len(l1) == 1 else '  (más de una)'
        print(f'  {cod:7s}  {l1:2s}/{l2:2s}   {e["sol"]}  {"sí" if co else "NO"}{marca}'
              f'{"  · conceptual" if e["conceptual"] else ""}{"  · dudoso" if cod in DUDOSOS else ""}')
        if e['nota']:
            print(f'           nota: {e["nota"]}')
        if cod not in DUDOSOS and (not co or len(l1) != 1):
            mal(f'{cod}: da la {l1} y el solucionario dice la {e["sol"]}')
    datos = controla_datos({c: l1 for c, e, l1, l2 in filas})
    controla_pagina(datos)
    print(f'\n{len(EJ)} ejercicios ({sum(e["conceptual"] for e in EJ.values())} conceptuales).')
    if fallos:
        print(f'\n{len(fallos)} fallas.')
        sys.exit(1)
    print('\nTodo en orden.')


if __name__ == '__main__':
    main()
