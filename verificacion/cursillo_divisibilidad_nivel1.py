"""SeraWeb · Cursillo · Divisibilidad, nivel 1: el diagnóstico de prerrequisitos.

Catorce ítems, uno por idea de las que hay detrás de los 39 ejercicios del
ejercitario del cursillo (Matemáticas esenciales, capítulo de divisibilidad).
Cada ítem mide una sola idea, aislada, con números chicos: si un alumno falla
un ejercicio grande, el ítem dice qué idea se le cayó.

Cada ítem se resuelve por dos caminos (a fuerza bruta y por la regla), y cada
opción incorrecta se rehace desde su error: tiene que dar exactamente el texto
de la opción, y ese texto no puede ser el de la correcta. Las afirmaciones
generales se prueban sobre muchos números: la correcta vale siempre, y cada
incorrecta tiene un contraejemplo.
"""
import re
import sys
from math import gcd
from pathlib import Path

import sympy as sp

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

RAIZ = Path(__file__).resolve().parent.parent
fallos = []
LETRAS = 'ABCDE'


def mal(m):
    fallos.append(m)
    print('   FALLA:', m)


# ══════════════ a mano, sin fórmulas ══════════════
def divisores(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def es_primo(n):
    return n > 1 and all(n % k for k in range(2, n))


def mcd(a, b):
    return max(k for k in range(1, min(a, b) + 1) if a % k == 0 and b % k == 0)


def mcm(*xs):
    k = max(xs)
    while any(k % x for x in xs):
        k += 1
    return k


def miles(n):
    return f'{n:,}'.replace(',', '.')


# ══════════════ la matriz de la fase 1 ══════════════
IDEAS = {
    1: 'Vocabulario', 2: 'Los casos especiales: el 0, el 1 y el 2', 3: 'Principios y división entera',
    4: 'Criterios', 5: 'Descomposición única', 6: 'Factor común en potencias', 7: 'Cantidad de divisores',
    8: 'Contar con condición', 9: 'Suma y producto de los divisores', 10: 'MCD y MCM por exponentes',
    11: 'MCD · MCM = A · B', 12: '¿Reparto o coincidencia?', 13: 'Mismo resto o falta lo mismo',
    14: 'Leer qué se pide',
}
MATRIZ = {1: [1, 2, 3], 2: [1, 2, 5, 7], 3: [5], 4: [1, 2, 4], 5: [5], 6: [1, 2, 3], 7: [1, 4], 8: [5, 7],
          9: [5, 10, 14], 10: [10, 12, 14], 11: [1, 2, 11], 12: [1, 2, 3, 5], 13: [3], 14: [10, 12, 14],
          15: [10, 12, 14], 16: [4, 10], 17: [4], 18: [10, 14], 19: [10, 12, 14], 20: [10, 13, 14],
          21: [5, 10], 22: [10, 11, 13], 23: [10, 13], 24: [5, 6, 7, 8], 25: [5, 6, 7, 8], 26: [5, 10, 11],
          27: [5, 7, 8], 28: [3, 5, 7, 11], 29: [5, 6, 7, 9], 30: [10, 13], 31: [5, 7, 10], 32: [1, 2, 5, 7],
          33: [5, 7, 8, 9], 34: [5, 7, 10, 11], 36: [5, 7, 8], 37: [4, 14], 38: [10, 14], 39: [10, 12, 14]}


def ejercicios_de(idea):
    return [e for e, ids in MATRIZ.items() if idea in ids]


# ══════════════ los ítems ══════════════
# Cada ítem: (idea, enunciado, [(texto, error o None)], resuelve). resuelve()
# devuelve {texto: valor por fuerza bruta} y {texto: valor por la regla}, o, en
# las afirmaciones, {texto: verdadera siempre}; la correcta es la que coincide con
# lo que pide el enunciado por los dos caminos.
ITEMS = {}


def item(cod, idea, enun, opciones):
    def deco(fn):
        ITEMS[cod] = dict(idea=idea, enun=enun, opciones=opciones, resuelve=fn)
        return fn
    return deco


@item('N1', 1, '8 y 15 son:', [
    ('primos entre sí', None),
    ('primos absolutos', 'creyó que primos entre sí quiere decir que cada uno es primo'),
    ('múltiplos uno del otro', 'confundió primos entre sí con múltiplos'),
    ('no primos entre sí, porque ninguno es primo', 'creyó que dos compuestos no pueden ser primos entre sí'),
    ('divisores uno del otro', 'confundió primos entre sí con divisores')])
def _():
    a, b = 8, 15
    bruta = {'primos entre sí': not [k for k in range(2, 9) if a % k == 0 and b % k == 0],
             'primos absolutos': es_primo(a) and es_primo(b),
             'múltiplos uno del otro': a % b == 0 or b % a == 0,
             'no primos entre sí, porque ninguno es primo': mcd(a, b) != 1,
             'divisores uno del otro': a in divisores(b) or b in divisores(a)}
    fa, fb = sp.factorint(a), sp.factorint(b)
    regla = {'primos entre sí': not set(fa) & set(fb), 'primos absolutos': len(fa) == len(fb) == 1 and
             list(fa.values()) == list(fb.values()) == [1],
             'múltiplos uno del otro': all(fa.get(p, 0) <= fb.get(p, 0) for p in fa) or
             all(fb.get(p, 0) <= fa.get(p, 0) for p in fb),
             'no primos entre sí, porque ninguno es primo': bool(set(fa) & set(fb)),
             'divisores uno del otro': all(fa.get(p, 0) <= fb.get(p, 0) for p in fa) or
             all(fb.get(p, 0) <= fa.get(p, 0) for p in fb)}
    return bruta, regla


@item('N2', 2, 'De las afirmaciones siguientes, la verdadera es:', [
    ('El 1 no es primo ni compuesto.', None),
    ('El 1 es primo.', 'creyó que el 1 es primo porque solo se divide por sí mismo'),
    ('El 0 no es múltiplo de 7.', 'creyó que el 0 no es múltiplo de ningún número'),
    ('El 7 tiene infinitos divisores.', 'confundió los divisores con los múltiplos'),
    ('Todo número primo es impar.', 'se olvidó del 2')])
def _():
    bruta = {'El 1 no es primo ni compuesto.': len(divisores(1)) == 1,          # primo: dos; compuesto: más
             'El 1 es primo.': len(divisores(1)) == 2,
             'El 0 no es múltiplo de 7.': 0 % 7 != 0,
             'El 7 tiene infinitos divisores.': len(divisores(7)) > 7,
             'Todo número primo es impar.': all(p % 2 for p in range(2, 200) if es_primo(p))}
    regla = {'El 1 no es primo ni compuesto.': not sp.isprime(1) and sp.divisor_count(1) == 1,
             'El 1 es primo.': sp.isprime(1), 'El 0 no es múltiplo de 7.': sp.Mod(0, 7) != 0,   # 0 = 7 · 0
             'El 7 tiene infinitos divisores.': sp.divisor_count(7) > 7, 'Todo número primo es impar.': not sp.isprime(2)}
    return bruta, regla


@item('N3', 3, 'Si 7 ∣ A y 7 ∣ B, entonces seguro:', [
    ('7 ∣ (A − B)', None),
    ('14 ∣ (A + B)', 'sumó los divisores'),
    ('49 ∣ (A + B)', 'multiplicó los divisores'),
    ('7 ∣ (A : B)', 'creyó que el principio vale también para la división'),
    ('7 ∣ (A + B + 1)', 'creyó que sumar 1 no cambia nada')])
def _():
    pares = [(a, b) for a in range(7, 300, 7) for b in range(7, 300, 7)]
    bruta = {'7 ∣ (A − B)': all((a - b) % 7 == 0 for a, b in pares),
             '14 ∣ (A + B)': all((a + b) % 14 == 0 for a, b in pares),
             '49 ∣ (A + B)': all((a + b) % 49 == 0 for a, b in pares),
             '7 ∣ (A : B)': all((a // b) % 7 == 0 for a, b in pares if a % b == 0),
             '7 ∣ (A + B + 1)': all((a + b + 1) % 7 == 0 for a, b in pares)}
    # la regla: A = 7a y B = 7b, así que A − B = 7(a − b); los contraejemplos, con A = B = 7
    regla = {'7 ∣ (A − B)': True, '14 ∣ (A + B)': (7 + 14) % 14 == 0, '49 ∣ (A + B)': (7 + 7) % 49 == 0,
             '7 ∣ (A : B)': (14 // 7) % 7 == 0, '7 ∣ (A + B + 1)': (7 + 7 + 1) % 7 == 0}
    return bruta, regla


@item('N4', 4, '¿Cuál de estos números es divisible por 12?', [
    ('132', None),
    ('126', 'lo tomó como divisible por 2 y por 6: hace falta 3 y 4'),
    ('128', 'miró el 4 y no el 3'),
    ('134', 'miró solo que es par'),
    ('135', 'miró el 3 y no que es impar')])
def _():
    t = ['132', '126', '128', '134', '135']
    bruta = {x: int(x) % 12 == 0 for x in t}
    regla = {x: sum(map(int, x)) % 3 == 0 and int(x[-2:]) % 4 == 0 for x in t}      # 12 = 3 · 4
    return bruta, regla


@item('N5', 5, 'Si 2ᵃ · 3ᵇ · 7ᶜ = 72, entonces a + b + c es:', [
    ('5', None),
    ('6', 'le puso exponente 1 al 7'),
    ('2', 'tomó 72 = 8 · 9 como si 8 y 9 fueran primos'),
    ('3', 'dejó el 9 sin descomponer'),
    ('NDA', 'creyó que no se puede porque 72 no es múltiplo de 7')])
def _():
    s = [a + b + c for a in range(8) for b in range(8) for c in range(8) if 2 ** a * 3 ** b * 7 ** c == 72]
    f = sp.factorint(72)
    return {'valor': s}, {'valor': [f.get(2, 0) + f.get(3, 0) + f.get(7, 0)]}


@item('N6', 6, '2ⁿ⁺³ − 2ⁿ es igual a:', [
    ('7 · 2ⁿ', None),
    ('2³', 'restó los exponentes'),
    ('8 · 2ⁿ', 'sacó factor común y no le restó el 1'),
    ('9 · 2ⁿ', 'sumó adentro del paréntesis en vez de restar'),
    ('6 · 2ⁿ', 'tomó 2³ como 2 · 3')])
def _():
    k = {'7 · 2ⁿ': 7, '8 · 2ⁿ': 8, '9 · 2ⁿ': 9, '6 · 2ⁿ': 6}
    bruta = {t: all(2 ** (n + 3) - 2 ** n == c * 2 ** n for n in range(0, 15)) for t, c in k.items()}
    bruta['2³'] = all(2 ** (n + 3) - 2 ** n == 8 for n in range(0, 15))
    n = sp.symbols('n', integer=True, nonnegative=True)
    e = sp.simplify(2 ** (n + 3) - 2 ** n)
    regla = {t: sp.simplify(e - c * 2 ** n) == 0 for t, c in k.items()}
    regla['2³'] = sp.simplify(e - 8) == 0
    return bruta, regla


@item('N7', 7, '¿Cuántos divisores tiene 2³ · 5²?', [
    ('12', None),
    ('6', 'multiplicó los exponentes sin sumarles 1'),
    ('5', 'sumó los exponentes'),
    ('7', 'sumó los exponentes más uno, en vez de multiplicarlos'),
    ('10', 'no contó el 1 ni el número')])
def _():
    return {'valor': [len(divisores(200))]}, {'valor': [(3 + 1) * (2 + 1)]}


@item('N8', 8, '¿Cuántos divisores de 2³ · 3² son múltiplos de 6?', [
    ('6', None),
    ('12', 'contó todos los divisores'),
    ('2', 'contó solo los primos'),
    ('9', 'contó los múltiplos de 2'),
    ('8', 'contó los múltiplos de 3')])
def _():
    return ({'valor': [sum(1 for d in divisores(72) if d % 6 == 0)]},
            {'valor': [sp.divisor_count(72 // 6)]})                      # 6 por un divisor de 72 : 6


@item('N9', 9, 'La suma de los divisores de 2² · 3 es:', [
    ('28', None),
    ('18', 'multiplicó las sumas sin el 1 en cada una'),
    ('11', 'sumó las dos sumas en vez de multiplicarlas'),
    ('6', 'dio la cantidad de divisores'),
    ('16', 'no contó el número mismo')])
def _():
    return {'valor': [sum(divisores(12))]}, {'valor': [(1 + 2 + 4) * (1 + 3)]}


@item('N10', 10, 'Si A = 2³ · 3 · 5² y B = 2 · 3² · 7, el MCD(A, B) es:', [
    ('6', None),
    ('72', 'tomó el mayor exponente de cada primo común'),
    ('210', 'tomó también los primos que no son comunes'),
    (miles(12600), 'dio el MCM'),
    ('432', 'sumó los exponentes de los primos comunes')])
def _():
    A, B = 2 ** 3 * 3 * 5 ** 2, 2 * 3 ** 2 * 7
    fa, fb = sp.factorint(A), sp.factorint(B)
    return {'valor': [mcd(A, B)]}, {'valor': [sp.prod(p ** min(fa[p], fb[p]) for p in fa if p in fb)]}


@item('N11', 11, 'Si MCD(A, B) = 4 y MCM(A, B) = 60, entonces A · B es:', [
    ('240', None),
    ('15', 'dividió el MCM por el MCD'),
    ('64', 'sumó el MCD y el MCM'),
    ('56', 'restó el MCD al MCM'),
    ('60', 'creyó que el producto es siempre el MCM')])
def _():
    prods = {a * b for a in range(1, 61) for b in range(1, 61) if mcd(a, b) == 4 and mcm(a, b) == 60}
    return {'valor': sorted(prods)}, {'valor': [4 * 60]}


@item('N12', 12, 'Dos cintas de 24 cm y 36 cm se cortan en pedazos iguales, lo más largos posible, sin que sobre nada. '
      'El largo de cada pedazo es:', [
    ('el MCD de 24 y 36', None),
    ('el MCM de 24 y 36', 'confundió el reparto con la coincidencia'),
    ('el producto 24 · 36', 'multiplicó las dos medidas'),
    ('24 cm, el largo de la cinta más corta', 'tomó la cinta más corta como pedazo'),
    ('30 cm, el promedio', 'sacó el promedio de las dos')])
def _():
    pedazo = max(k for k in range(1, 37) if 24 % k == 0 and 36 % k == 0)
    val = {'el MCD de 24 y 36': mcd(24, 36), 'el MCM de 24 y 36': mcm(24, 36), 'el producto 24 · 36': 24 * 36,
           '24 cm, el largo de la cinta más corta': 24, '30 cm, el promedio': 30}
    regla = {t: v == sp.gcd(24, 36) for t, v in val.items()}
    return {t: v == pedazo for t, v in val.items()}, regla


@item('N13', 13, 'Un número N dividido por 4, por 6 y por 9 da resto 3 en los tres casos. Entonces seguro:', [
    ('N − 3 es múltiplo de 36', None),
    ('N + 3 es múltiplo de 36', 'sumó el resto en vez de restarlo'),
    ('N − 3 es múltiplo de 216', 'multiplicó los divisores en vez de buscar el MCM'),
    ('N es múltiplo de 36', 'se olvidó del resto'),
    ('N − 3 es divisor de 36', 'confundió múltiplo con divisor')])
def _():
    Ns = [n for n in range(4, 3000) if n % 4 == 3 and n % 6 == 3 and n % 9 == 3]
    bruta = {'N − 3 es múltiplo de 36': all((n - 3) % 36 == 0 for n in Ns),
             'N + 3 es múltiplo de 36': all((n + 3) % 36 == 0 for n in Ns),
             'N − 3 es múltiplo de 216': all((n - 3) % 216 == 0 for n in Ns),
             'N es múltiplo de 36': all(n % 36 == 0 for n in Ns),
             'N − 3 es divisor de 36': all(36 % (n - 3) == 0 for n in Ns)}
    L = sp.ilcm(4, 6, 9)
    regla = {'N − 3 es múltiplo de 36': L == 36, 'N + 3 es múltiplo de 36': (L + 3 + 3) % 36 == 0,
             'N − 3 es múltiplo de 216': L % 216 == 0, 'N es múltiplo de 36': (L + 3) % 36 == 0,
             'N − 3 es divisor de 36': 36 % (2 * L) == 0}
    return bruta, regla


@item('N14', 14, 'Se reparten 48 lápices rojos y 36 azules en cajas, sin mezclar los colores y con 12 lápices en cada '
      'caja. ¿Cuántas cajas se necesitan?', [
    ('7', None),
    ('12', 'dio los lápices de cada caja'),
    ('84', 'dio el total de lápices'),
    ('4', 'contó solo las cajas de rojos'),
    ('3', 'contó solo las cajas de azules')])
def _():
    cajas, r, a = 0, 48, 36
    while r > 0:
        r -= 12
        cajas += 1
    while a > 0:
        a -= 12
        cajas += 1
    return {'valor': [cajas]}, {'valor': [(48 + 36) // 12]}


# los valores de cada error, rehechos desde su error
ERRORES = {
    'N5': {'6': 3 + 2 + 1, '2': 1 + 1, '3': 3 + 0},
    'N7': {'6': 3 * 2, '5': 3 + 2, '7': (3 + 1) + (2 + 1), '10': len(divisores(200)) - 2},
    'N8': {'12': len(divisores(72)), '2': len([d for d in divisores(72) if es_primo(d)]),
           '9': sum(1 for d in divisores(72) if d % 2 == 0), '8': sum(1 for d in divisores(72) if d % 3 == 0)},
    'N9': {'18': (2 + 4) * 3, '11': (1 + 2 + 4) + (1 + 3), '6': len(divisores(12)), '16': sum(divisores(12)) - 12},
    'N10': {'72': 2 ** 3 * 3 ** 2, '210': 2 * 3 * 5 * 7, miles(12600): mcm(2 ** 3 * 3 * 5 ** 2, 2 * 3 ** 2 * 7),
            '432': 2 ** (3 + 1) * 3 ** (1 + 2)},
    'N11': {'15': 60 // 4, '64': 60 + 4, '56': 60 - 4, '60': 60},
    'N14': {'12': 12, '84': 48 + 36, '4': 48 // 12, '3': 36 // 12},
}


def numero(t):
    return int(t.replace('.', ''))


def controla():
    for cod, it in ITEMS.items():
        textos = [t for t, _ in it['opciones']]
        correcta = textos[[e for _, e in it['opciones']].index(None)]
        if len(set(textos)) != 5:
            mal(f'{cod}: dos opciones iguales')
        if sum(e is None for _, e in it['opciones']) != 1:
            mal(f'{cod}: tiene que haber una sola correcta')
        bruta, regla = it['resuelve']()
        if 'valor' in bruta:
            # un número: los dos caminos dan uno solo y el mismo, y es la correcta
            if len(bruta['valor']) != 1 or bruta['valor'] != [int(x) for x in regla['valor']]:
                mal(f'{cod}: la fuerza bruta da {bruta["valor"]} y la regla {regla["valor"]}')
            v = bruta['valor'][0]
            if correcta == 'NDA' or numero(correcta) != v:
                mal(f'{cod}: la correcta dice {correcta} y la cuenta da {v}')
            for t, e in it['opciones']:
                if e is None or t == 'NDA':
                    continue
                if cod in ERRORES:
                    if t not in ERRORES[cod] or ERRORES[cod][t] != numero(t):
                        mal(f'{cod}: el error «{e}» no da {t}')
                if numero(t) == v:
                    mal(f'{cod}: la opción {t} es también la respuesta')
        else:
            # afirmaciones: la correcta vale por los dos caminos y ninguna otra
            for t in textos:
                if bruta[t] != regla[t]:
                    mal(f'{cod}: «{t}» da distinto por los dos caminos')
                if bruta[t] != (t == correcta):
                    mal(f'{cod}: «{t}» {"vale" if bruta[t] else "no vale"} y la clave dice lo contrario')
        # el ítem mide una idea, y sus ejercicios salen de la matriz
        print(f'  {cod} · idea {it["idea"]} ({IDEAS[it["idea"]]}): la {LETRAS[textos.index(correcta)]} si va primera; '
              f'ejercicios {", ".join(map(str, ejercicios_de(it["idea"])))}')
    if sorted(it['idea'] for it in ITEMS.values()) != sorted(IDEAS):
        mal('no hay un ítem por idea')
    if sorted(MATRIZ) != [n for n in range(1, 40) if n != 35]:
        mal('la matriz no tiene los 38 ejercicios (el 35 es el 26)')
    if any(not ejercicios_de(i) for i in IDEAS):
        mal('hay una idea sin ejercicios')


# ══════════════ la página ══════════════
PAGINA = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-niveles.html'   # el nivel 1 vive en la clase por niveles
DATOS_DIV = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-ejercicios.js'
SUPER = {'^(n + 3)': 'ⁿ⁺³', '^n': 'ⁿ', '^a': 'ᵃ', '^b': 'ᵇ', '^c': 'ᶜ', '^2': '²', '^3': '³'}


def plano(t):
    """el texto de una expresión de la página: M('…') sin la llamada y los exponentes como superíndice"""
    t = re.sub(r"\$\{M\('([^']*)'\)\}", r'\1', t)
    t = re.sub(r"^M\('([^']*)'\)$", r'\1', t)
    for a, b in SUPER.items():
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()


def cod_de(datos, n):
    """el código que tiene el ejercicio n del ejercitario del cursillo en divisibilidad-ejercicios.js"""
    for b in re.split(r"\n    \{ cod:'", datos)[1:]:
        for grupo in re.findall(r"EC\(([\d, ]+)\)", b):
            if n in [int(x) for x in grupo.split(',')]:
                return b[:b.index("'")]
    return None


def controla_pagina():
    print('\nLa página')
    html = PAGINA.read_text(encoding='utf-8')
    if '—' in html:
        mal('la página tiene una raya (—)')
    if 'Content-Security-Policy' not in html or 'assets/acceso.js' not in html:
        mal('la página no tiene la CSP o la pantalla de acceso')
    g = html[html.index('const DIAGNOSTICO'):html.index('const tarjetas')]
    vistos, letras = set(), ''
    for m in re.finditer(r"\{ cod:'(N\d+)', tema:'ideas', enun:(`[^`]*`|'[^']*'), opciones:\[(.*?)\n\s*\] \}", g, re.S):
        cod, enun, ops = m.groups()
        vistos.add(cod)
        if cod not in ITEMS:
            mal(f'{cod}: está en la página y no en el verificador')
            continue
        it = ITEMS[cod]
        if plano(enun[1:-1]) != plano(it['enun']):
            mal(f'{cod}: el enunciado no es el del verificador: «{plano(enun[1:-1])}»')
        opciones = []
        for o in re.finditer(r"\{ t:(M\('[^']*'\)|'[^']*'), (ok:true|error:'([^']*)') \}", ops):
            t = plano(o.group(1).strip("'") if o.group(1).startswith("'") else o.group(1))
            opciones.append((t, None if o.group(2) == 'ok:true' else o.group(3)))
        if sorted(opciones, key=str) != sorted(((plano(t), e) for t, e in it['opciones']), key=str):
            mal(f'{cod}: las opciones de la página no son las del verificador: {opciones}')
        letras += LETRAS[[e for _, e in opciones].index(None)] if any(e is None for _, e in opciones) else '?'
    if vistos != set(ITEMS):
        mal(f'faltan en la página: {sorted(set(ITEMS) - vistos)}')
    if any(a == b == c for a, b, c in zip(letras, letras[1:], letras[2:])):
        mal(f'la correcta queda en la misma letra tres ítems seguidos: {letras}')
    # las ideas de la página son las de la matriz
    for m in re.finditer(r"\{ n:(\d+), nombre:'([^']*)', item:'(N\d+)', ejs:\[([\d, ]*)\] \}", html):
        n, nombre, cod, ejs = int(m.group(1)), m.group(2), m.group(3), [int(x) for x in m.group(4).split(',')]
        if nombre != IDEAS[n] or ITEMS[cod]['idea'] != n or ejs != ejercicios_de(n):
            mal(f'idea {n}: en la página dice «{nombre}», {cod}, {ejs}')
    # los códigos de la lámina salen de los datos de la clase de ejercicios
    s = DATOS_DIV.read_text(encoding='utf-8')
    ref = {}
    for b in re.split(r"\n    \{ cod:'", s)[1:]:
        r = re.search(r"ref:'([^']+)'", b).group(1)
        for grupo in re.findall(r"EC\(([\d, ]+)\)", b):
            for x in grupo.split(','):
                ref[int(x)] = r
    pagina = {int(a): b for a, b in re.findall(r"(\d+):'([\w.-]+)'", html[html.index('const EN_LAMINA'):html.index('const ej =')])}
    quiero = {n: r for n, r in ref.items() if not r.startswith('EC-')}
    if pagina != quiero:
        mal(f'los códigos de la lámina no son los de divisibilidad-ejercicios.js: {sorted(set(pagina.items()) ^ set(quiero.items()))}')
    # lo raro del ejercitario, en las Notas de la unidad
    un = html[html.index('const UNIDAD'):]
    for clave in ('<li>15:', '<li>18:', '<li>26 y 35:', '<li>39:', '<li>2-III:'):
        if clave not in un:
            mal(f'las Notas de la unidad no dicen lo raro de {clave[4:-1]}')
    # los 39 del ejercitario, uno por diapositiva: cada número con el código que le da
    # divisibilidad-ejercicios.js (el 35 es el 26), y la respuesta de los conceptuales
    orden = {int(a): b for a, b in re.findall(r"(\d+):'([\w-]+)'", html[html.index('const ORDEN'):html.index('const CONCEPTUALES')])}
    quiero = {n: c for n, c in ((n, cod_de(s, n)) for n in range(1, 40)) if n != 35}
    if orden != quiero:
        mal(f'el orden de los 39 no es el del ejercitario: {sorted(set(orden.items()) ^ set(quiero.items()))}')
    import cursillo_divisibilidad_ejercicios as otro
    conc = dict(re.findall(r"'([\w-]+)':'([A-E])'", html[html.index('const CONCEPTUALES'):html.index('const PORCOD')]))
    for cod, e in otro.EJ.items():
        if e['conceptual'] and cod in orden.values() and cod != 'EC-12':
            L = ''.join(sorted(e['resuelve']()[0]))
            if conc.get(cod) != L:
                mal(f'{cod}: las Notas dicen la {conc.get(cod)} y el verificador de la clase de ejercicios da la {L}')
    if 'problemas:EJERCICIOS' not in html or '.problema-diapo' not in html[html.index('data-diapos'):html.index('data-diapos') + 120]:
        mal('los 39 ejercicios no están en el recorrido')
    print(f'  {len(vistos)} ítems, correctas en {letras}; las ideas, los códigos de la lámina y los {len(orden)} ejercicios, controlados')


def main():
    print('El diagnóstico de prerrequisitos de divisibilidad')
    controla()
    controla_pagina()
    if fallos:
        print(f'\n{len(fallos)} fallas.')
        sys.exit(1)
    print('\nTodo en orden.')


if __name__ == '__main__':
    main()
