"""SeraWeb · Cursillo · Divisibilidad, nivel 1: los 39 del ejercitario en seis categorías.

El nivel 1 de divisibilidad-niveles.html son los 39 ejercicios del ejercitario del
cursillo (Matemáticas esenciales), en seis categorías con su color (los datos, en
divisibilidad-nivel1.js), con un autodiagnóstico inicial de seis ítems, uno por
categoría, y uno final con su par.

Controla:
  · los doce ítems de los autodiagnósticos: cada uno se resuelve por dos caminos
    (fuerza bruta y la regla), cada opción incorrecta se rehace desde su error, y el
    final de cada par tiene exactamente los mismos errores que el inicial;
  · los catorce ítems de antes, uno por idea, que siguen en las Notas;
  · el reparto: cada ejercicio en una sola categoría, la de la idea más avanzada que
    usa en la matriz sin contar «leer qué se pide» (el 11 y el 28, a Lenguaje y
    principios, por decisión de Juan); las ideas de cada categoría y los colores (los
    compartidos, iguales a los del nivel 2; los nuevos, distintos de todos);
  · la página y la lámina contra los datos, y que en pantalla no quede ningún título.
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


# ══════════════ los autodiagnósticos: un ítem por categoría ══════════════
# Cada opción incorrecta lleva una clase de error (la misma en los dos ítems de un
# par) y el texto que se escribe en la página. Cada opción se rehace desde su clase.
ERR_TXT = {
    'suma': 'sumó los divisores', 'producto': 'multiplicó los divisores',
    'division': 'creyó que el principio vale también para la división', 'mas1': 'creyó que sumar 1 no cambia nada',
    'no_coprimos': None, 'uno_solo': None, 'par': 'miró solo que es par', 'impar': None,
    'exp1': 'le puso exponente 1 al 7', 'compuestos': None, 'sin9': 'dejó el 9 sin descomponer', 'nda': None,
    'mult': 'multiplicó los exponentes sin sumarles 1', 'sumaexp': 'sumó los exponentes',
    'sumamas1': 'sumó los exponentes más uno, en vez de multiplicarlos', 'sin1n': 'no contó el 1 ni el número',
    'mayor': 'tomó el mayor exponente de cada primo común', 'nocomunes': 'tomó también los primos que no son comunes',
    'mcm': 'dio el MCM', 'sumaexpc': 'sumó los exponentes de los primos comunes',
    't_mcd': 'usó el MCD en vez del MCM', 't_producto': 'multiplicó los tiempos en vez de buscar el MCM',
    't_mayor': 'tomó el tiempo mayor', 't_suma': 'sumó los tiempos',
}


def factores(n):
    f, p = {}, 2
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    return f


def hora(minutos):
    h, m = divmod(8 * 60 + minutos, 60)
    return f'{h}:{m:02d}'


def principio(k, correcta):
    """si k ∣ A y k ∣ B: la correcta (A − B o A + B) vale siempre; cada error tiene contraejemplo"""
    textos = {None: f'{k} ∣ (A {correcta} B)', 'suma': f'{2 * k} ∣ (A + B)', 'producto': f'{k * k} ∣ (A + B)',
              'division': f'{k} ∣ (A : B)', 'mas1': f'{k} ∣ (A + B + 1)'}
    pares = [(a, b) for a in range(k, 40 * k, k) for b in range(k, 40 * k, k)]
    vale = {None: all(((a - b) if correcta == '−' else (a + b)) % k == 0 for a, b in pares),
            'suma': all((a + b) % (2 * k) == 0 for a, b in pares), 'producto': all((a + b) % (k * k) == 0 for a, b in pares),
            'division': all((a // b) % k == 0 for a, b in pares if a % b == 0),
            'mas1': all((a + b + 1) % k == 0 for a, b in pares)}
    # por la regla: A = kx y B = ky, así que A ∓ B = k(x ∓ y); los contraejemplos, con A = B = k o A = 2k, B = k
    regla = {None: True, 'suma': (k + k * 2) % (2 * k) == 0, 'producto': (k + k) % (k * k) == 0,
             'division': (2 * k // k) % k == 0, 'mas1': (k + k + 1) % k == 0}
    return textos, vale, regla


def criterio(d, malo, bueno):
    """divisible por d = f · g (primos entre sí: el criterio bueno); malo, el par que no son primos entre sí"""
    f, g = bueno
    def clase(x):
        if x % d == 0:
            return None
        if x % malo[0] == 0 and x % malo[1] == 0:
            return 'no_coprimos'
        if x % f == 0 and x % g:
            return 'uno_solo' if x % 2 == 0 else '?'
        if x % g == 0 and x % 2:
            return 'impar'
        if x % 2 == 0 and x % f and x % g:
            return 'par'
        return '?'
    # por los criterios: la suma de las cifras para el 3 y el 9, las dos últimas para el 4
    def regla(x):
        crit = {3: sum(map(int, str(x))) % 3 == 0, 9: sum(map(int, str(x))) % 9 == 0, 4: int(str(x)[-2:]) % 4 == 0}
        return crit[f] and crit[g]
    return clase, regla


DIAG = {}


def diag(cod, enun, opciones, par=None):
    DIAG[cod] = dict(enun=enun, opciones=opciones, par=par)


# I1 y F3: los principios
for cod, k, sig, orden, par in (('D1-I1', 7, '−', ['suma', None, 'producto', 'division', 'mas1'], None),
                                ('D1-F3', 5, '+', ['suma', 'producto', 'division', 'mas1', None], 'D1-I1')):
    txt, vale, regla = principio(k, sig)
    for c in txt:
        if vale[c] != regla[c] or vale[c] != (c is None):
            mal(f'{cod}: «{txt[c]}» {"vale" if vale[c] else "no vale"} siempre y la clave dice lo contrario')
    diag(cod, f'Si {k} ∣ A y {k} ∣ B, entonces seguro:', [(txt[c], c) for c in orden], par)

# I2 y F6: los criterios
ERR_CRIT = {
    'D1-I2': {'no_coprimos': 'lo tomó como divisible por 2 y por 6: hace falta 3 y 4', 'uno_solo': 'miró el 4 y no el 3',
              'impar': 'miró el 3 y no que es impar'},
    'D1-F6': {'no_coprimos': 'lo tomó como divisible por 4 y por 6: hace falta 4 y 9', 'uno_solo': 'miró el 4 y no el 9',
              'impar': 'miró el 9 y no que es impar'},
}
for cod, d, malo, bueno, nums, par in (('D1-I2', 12, (2, 6), (4, 3), [126, 128, 134, 132, 135], None),
                                       ('D1-F6', 36, (4, 6), (4, 9), [132, 252, 256, 254, 243], 'D1-I2')):
    clase, regla = criterio(d, malo, bueno)
    ops = []
    for x in nums:
        c = clase(x)
        if c == '?':
            mal(f'{cod}: {x} no sale de ningún error')
        if (x % d == 0) != regla(x):
            mal(f'{cod}: {x} da distinto por la división y por los criterios')
        ops.append((str(x), c))
    if sum(c is None for _, c in ops) != 1:
        mal(f'{cod}: tiene que haber un solo divisible por {d}')
    diag(cod, f'¿Cuál de estos números es divisible por {d}?', ops, par)

# I3 y F5: llevar a primos
for cod, N, x, y, orden, par in (('D1-I3', 72, 8, 9, [None, 'exp1', 'compuestos', 'sin9', 'nda'], None),
                                 ('D1-F5', 144, 16, 9, ['exp1', 'compuestos', None, 'nda', 'sin9'], 'D1-I3')):
    bruta = [a + b + c for a in range(9) for b in range(9) for c in range(4) if 2 ** a * 3 ** b * 7 ** c == N]
    f = factores(N)
    v = f.get(2, 0) + f.get(3, 0) + f.get(7, 0)
    if bruta != [v]:
        mal(f'{cod}: la fuerza bruta da {bruta} y la descomposición {v}')
    if x * y != N or es_primo(x) or es_primo(y):
        mal(f'{cod}: {N} = {x} · {y} no es un producto de dos compuestos')
    val = {None: v, 'exp1': v + 1, 'compuestos': 2, 'sin9': factores(N // 9).get(2, 0), 'nda': 'NDA'}
    if len({str(t) for t in val.values()}) != 5:
        mal(f'{cod}: dos errores dan la misma opción')
    ERR_TXT_I = {'compuestos': f'tomó {N} = {x} · {y} como si {x} y {y} fueran primos',
                 'nda': f'creyó que no se puede porque {N} no es múltiplo de 7'}
    diag(cod, f'Si 2ᵃ · 3ᵇ · 7ᶜ = {N}, entonces a + b + c es:', [(str(val[c]), c) for c in orden], par)
    DIAG[cod]['txt'] = ERR_TXT_I

# I4 y F1: contar divisores
for cod, base, orden, par in (('D1-I4', {2: 3, 5: 2}, ['mult', 'sumaexp', 'sumamas1', 'sin1n', None], None),
                              ('D1-F1', {3: 4, 7: 1}, ['mult', None, 'sumaexp', 'sin1n', 'sumamas1'], 'D1-I4')):
    N = 1
    for p_, e in base.items():
        N *= p_ ** e
    es = list(base.values())
    regla = 1
    for e in es:
        regla *= e + 1
    if len(divisores(N)) != regla:
        mal(f'{cod}: contando da {len(divisores(N))} y por la regla {regla}')
    val = {None: regla, 'mult': es[0] * es[1], 'sumaexp': sum(es), 'sumamas1': sum(e + 1 for e in es),
           'sin1n': len(divisores(N)) - 2}
    if len(set(val.values())) != 5:
        mal(f'{cod}: dos errores dan la misma opción')
    enun = '¿Cuántos divisores tiene ' + ' · '.join(f'{p_}{"" if e == 1 else "²³⁴"[e - 2]}' for p_, e in base.items()) + '?'
    diag(cod, enun, [(str(val[c]), c) for c in orden], par)

# I5 y F4: el MCD por exponentes
for cod, fa, fb, orden, par in (('D1-I5', {2: 3, 3: 1, 5: 2}, {2: 1, 3: 2, 7: 1}, [None, 'mayor', 'nocomunes', 'mcm', 'sumaexpc'], None),
                                ('D1-F4', {2: 2, 3: 3, 5: 1}, {2: 3, 3: 1, 7: 1}, ['mayor', None, 'mcm', 'nocomunes', 'sumaexpc'], 'D1-I5')):
    A = B = 1
    for p_, e in fa.items():
        A *= p_ ** e
    for p_, e in fb.items():
        B *= p_ ** e
    comunes = [p_ for p_ in fa if p_ in fb]
    regla = 1
    for p_ in comunes:
        regla *= p_ ** min(fa[p_], fb[p_])
    if mcd(A, B) != regla:
        mal(f'{cod}: buscando da {mcd(A, B)} y por exponentes {regla}')
    otros = 1
    for p_ in set(fa) ^ set(fb):
        otros *= p_
    val = {None: regla, 'mayor': 1, 'nocomunes': regla * otros, 'mcm': A * B // regla, 'sumaexpc': 1}
    for p_ in comunes:
        val['mayor'] *= p_ ** max(fa[p_], fb[p_])
        val['sumaexpc'] *= p_ ** (fa[p_] + fb[p_])
    if val['mcm'] != sp.ilcm(A, B) or len(set(val.values())) != 5:
        mal(f'{cod}: el MCM no da o dos errores dan la misma opción')
    sup = lambda f: ' · '.join(f'{p_}{"" if e == 1 else "²³⁴"[e - 2]}' for p_, e in f.items())
    diag(cod, f'Si A = {sup(fa)} y B = {sup(fb)}, el MCD(A, B) es:', [(miles(val[c]), c) for c in orden], par)

# I6 y F2: coincidir, el MCM
ENUN_T = {
    'D1-I6': 'Tres luces se encienden juntas. Después, una se enciende cada 4 segundos, otra cada 6 y otra cada 9. '
             '¿Dentro de cuántos segundos vuelven a encenderse las tres juntas por primera vez?',
    'D1-F2': 'Dos colectivos salen juntos de la terminal a las 8:00. Uno sale cada 12 minutos y el otro, cada 18. '
             '¿A qué hora vuelven a salir juntos por primera vez?',
}
for cod, ts, fmt, orden, par in (('D1-I6', (4, 6, 9), str, ['t_mcd', 't_producto', None, 't_mayor', 't_suma'], None),
                                 ('D1-F2', (12, 18), hora, ['t_mcd', 't_suma', 't_producto', None, 't_mayor'], 'D1-I6')):
    # a fuerza bruta: el primer instante, después del 0, en que todas se encienden
    t = 1
    while any(t % x for x in ts):
        t += 1
    if t != sp.ilcm(*ts):
        mal(f'{cod}: recorriendo da {t} y el MCM {sp.ilcm(*ts)}')
    prod = 1
    for x in ts:
        prod *= x
    val = {None: t, 't_mcd': sp.igcd(*ts), 't_producto': prod, 't_mayor': max(ts), 't_suma': sum(ts)}
    if len(set(val.values())) != 5:
        mal(f'{cod}: dos errores dan la misma opción')
    diag(cod, ENUN_T[cod], [(fmt(val[c]), c) for c in orden], par)


def texto_error(cod, c):
    it = DIAG[cod]
    if c in it.get('txt', {}):
        return it['txt'][c]
    if cod in ERR_CRIT and c in ERR_CRIT[cod]:
        return ERR_CRIT[cod][c]
    return ERR_TXT[c]


def controla_diag():
    print('\nLos autodiagnósticos del nivel 1')
    for cod, it in DIAG.items():
        textos = [t for t, _ in it['opciones']]
        if len(set(textos)) != 5:
            mal(f'{cod}: dos opciones iguales')
        if [c for _, c in it['opciones']].count(None) != 1:
            mal(f'{cod}: tiene que haber una sola correcta')
        if it['par']:
            a = sorted(str(c) for _, c in it['opciones'])
            b = sorted(str(c) for _, c in DIAG[it['par']]['opciones'])
            if a != b:
                mal(f'{cod}: no tiene los mismos errores que su par {it["par"]}')
        letra = LETRAS[[c for _, c in it['opciones']].index(None)]
        print(f'  {cod}{" (par del " + it["par"] + ")" if it["par"] else ""}: la {letra}')
    for serie in ('I', 'F'):
        cods = [c for c in DIAG if c[3] == serie]
        if sorted(int(c[-1]) for c in cods) != list(range(1, 7)):
            mal(f'los ítems {serie} no son seis')
    if sorted(DIAG[c]['par'] for c in DIAG if c[3] == 'F') != [f'D1-I{k}' for k in range(1, 7)]:
        mal('cada ítem inicial tiene que tener un solo par en el final')
    if [DIAG[c]['par'] for c in sorted(c for c in DIAG if c[3] == 'F')] == [f'D1-I{k}' for k in range(1, 7)]:
        mal('el final va en el mismo orden que el inicial')


# ══════════════ las categorías ══════════════
CATEGORIA_DE_IDEA = {1: 'lenguaje', 2: 'lenguaje', 3: 'lenguaje', 4: 'criterios', 5: 'primos', 6: 'primos',
                     7: 'contar', 8: 'contar', 9: 'contar', 10: 'mcd', 11: 'mcd', 12: 'problemas', 13: 'problemas',
                     14: 'problemas'}
ORDEN_CAT = ['lenguaje', 'criterios', 'primos', 'contar', 'mcd', 'problemas']
EXCEPCIONES = {11: 'lenguaje', 28: 'lenguaje'}          # afirmaciones: lo decidió Juan (3/12/2026)
DEL_NIVEL2 = {'primos': 'primos', 'contar': 'contar', 'mcd': 'entresi', 'problemas': 'problemas'}


def categoria_de(n):
    """la de la idea más avanzada que usa, sin contar «leer qué se pide»"""
    if n in EXCEPCIONES:
        return EXCEPCIONES[n]
    ids = [i for i in MATRIZ[n] if i != 14] or [14]
    return max((CATEGORIA_DE_IDEA[i] for i in ids), key=ORDEN_CAT.index)


DATOS1 = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-nivel1.js'
DATOS2 = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-nivel2.js'
LAMINA = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-niveles-lamina.html'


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


def luminancia(c):
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lin = lambda x: x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def controla_categorias():
    print('\nLas categorías del nivel 1')
    s = DATOS1.read_text(encoding='utf-8')
    if '—' in s:
        mal('divisibilidad-nivel1.js tiene una raya (—)')
    # la matriz y las 14 ideas del archivo de datos son las del verificador
    matriz = {int(a): [int(x) for x in b.split(',')] for a, b in
              re.findall(r'(\d+):\[([\d, ]+)\]', s[s.index('const MATRIZ'):s.index('const POR_COD_DIVI')])}
    if matriz != MATRIZ:
        mal('la matriz de divisibilidad-nivel1.js no es la del verificador')
    ideas = {int(a): b for a, b in re.findall(r"(\d+):'([^']*)'", s[s.index('const IDEAS14'):s.index('const MATRIZ')])}
    if ideas != IDEAS:
        mal('las 14 ideas de divisibilidad-nivel1.js no son las del verificador')
    colores2 = dict(re.findall(r"id:'(\w+)', color:'(#[0-9A-Fa-f]{6})'", DATOS2.read_text(encoding='utf-8')))
    cats = re.findall(r"\{ id:'(\w+)', nav:'[^']*', n:(\d), color:(?:'(#[0-9A-Fa-f]{6})'|colorN2\('(\w+)'\)), "
                      r".*?ideas:\[([\d, ]+)\], nums:\[([\d, ]+)\]", s, re.S)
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
        todos += nums
        # los colores: los compartidos, el del nivel 2; los nuevos, propios
        if cid in DEL_NIVEL2:
            if de2 != DEL_NIVEL2[cid]:
                mal(f'{cid}: tiene que llevar el color de «{DEL_NIVEL2[cid]}» del nivel 2')
            colores[cid] = colores2.get(de2)
        else:
            if not propio or propio.upper() in {c.upper() for c in colores2.values()}:
                mal(f'{cid}: su color tiene que ser nuevo, distinto de los del nivel 2')
            colores[cid] = propio
        print(f'  {n}. {cid} ({colores[cid]}): {", ".join(map(str, nums))}')
    if sorted(todos) != sorted(MATRIZ):
        mal(f'los ejercicios no están una sola vez cada uno: {sorted(todos)}')
    if len({c.upper() for c in colores.values()}) != 6:
        mal('dos categorías tienen el mismo color')
    # los nuevos se ven distintos de los seis del nivel 2 y entre sí: diferencia de color
    # perceptual (ΔE en CIELAB) de 25 o más
    for cid in ('lenguaje', 'criterios'):
        for otro in [*colores2.values(), *(colores[c] for c in ('lenguaje', 'criterios') if c != cid)]:
            if delta_e(colores[cid], otro) < 25:
                mal(f'{cid} ({colores[cid]}) se parece demasiado a {otro}: ΔE {delta_e(colores[cid], otro):.0f}')
    print('  ΔE mínimo de los nuevos contra los del nivel 2: ' + ', '.join(
        f'{cid} {min(delta_e(colores[cid], o) for o in colores2.values()):.0f}' for cid in ('lenguaje', 'criterios')))
    if [c[0] for c in cats] and colores['criterios'] and luminancia(colores['criterios']) <= .35:
        print('  (el amarillo va mezclado con blanco de fondo)')


# ══════════════ la página ══════════════
PAGINA = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-niveles.html'   # el nivel 1 vive en la clase por niveles
DATOS_DIV = RAIZ / 'cursillo' / 'clases' / 'divisibilidad-ejercicios.js'
SUPER = {'^(n + 3)': 'ⁿ⁺³', '^n': 'ⁿ', '^a': 'ᵃ', '^b': 'ᵇ', '^c': 'ᶜ', '^2': '²', '^3': '³', '^4': '⁴'}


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


def items_de(bloque, patron):
    """los ítems de un bloque de la página: código, par, enunciado y opciones (texto, error)"""
    out = {}
    for m in re.finditer(r"\{ cod:'(" + patron + r")'(?:, par:'([^']+)')?, enun:(`[^`]*`|'[^']*'), opciones:\[(.*?)\]\s*\}", bloque, re.S):
        cod, par, enun, ops = m.groups()
        opciones = []
        for o in re.finditer(r"\{ t:(M\('[^']*'\)|'[^']*'), (ok:true|error:'([^']*)') \}", ops):
            t = plano(o.group(1).strip("'") if o.group(1).startswith("'") else o.group(1))
            opciones.append((t, None if o.group(2) == 'ok:true' else o.group(3)))
        out[cod] = dict(par=par, enun=plano(enun[1:-1]), opciones=opciones)
    return out


def controla_pagina():
    print('\nLa página')
    html = PAGINA.read_text(encoding='utf-8')
    if '—' in html:
        mal('la página tiene una raya (—)')
    if 'Content-Security-Policy' not in html or 'assets/acceso.js' not in html:
        mal('la página no tiene la CSP o la pantalla de acceso')
    if 'divisibilidad-nivel1.js' not in html:
        mal('la página no carga divisibilidad-nivel1.js')
    # los autodiagnósticos de la página son los del verificador, con el mismo texto de cada error
    g = html[html.index('const DIAG_N1 ='):html.index('const ITEMS_IDEAS')]
    pag = items_de(g, r'D1-[IF]\d')
    if set(pag) != set(DIAG):
        mal(f'los ítems de la página no son los del verificador: {sorted(set(pag) ^ set(DIAG))}')
    letras = {'I': '', 'F': ''}
    for cod in sorted(pag, key=lambda c: (c[3], c[-1])):
        if cod not in DIAG:
            continue
        it, p = DIAG[cod], pag[cod]
        if p['enun'] != plano(it['enun']):
            mal(f'{cod}: el enunciado no es el del verificador: «{p["enun"]}»')
        if p['par'] != it['par']:
            mal(f'{cod}: su par en la página es {p["par"]}')
        quiero = [(plano(t), None if c is None else texto_error(cod, c)) for t, c in it['opciones']]
        if p['opciones'] != quiero:
            mal(f'{cod}: las opciones de la página no son las del verificador:\n      {p["opciones"]}\n      {quiero}')
        if any(e is None for _, e in p['opciones']):
            letras[cod[3]] += LETRAS[[e for _, e in p['opciones']].index(None)]
    for serie, ls in letras.items():
        if any(a == b == c for a, b, c in zip(ls, ls[1:], ls[2:])):
            mal(f'la correcta queda en la misma letra tres ítems seguidos ({serie}): {ls}')
    # los catorce de antes siguen en las Notas, tal cual
    g = html[html.index('const ITEMS_IDEAS'):html.index('const claveVieja')]
    viejos = items_de(g, r'N\d+')
    if set(viejos) != set(ITEMS):
        mal(f'faltan en las Notas ítems de antes: {sorted(set(ITEMS) - set(viejos))}')
    for cod, p in viejos.items():
        if cod in ITEMS:
            it = ITEMS[cod]
            if p['enun'] != plano(it['enun']) or sorted(p['opciones'], key=str) != sorted(((plano(t), e) for t, e in it['opciones']), key=str):
                mal(f'{cod}: no es el del verificador')
    # los códigos de la lámina de divisibilidad salen de los datos de la clase de ejercicios
    s = DATOS_DIV.read_text(encoding='utf-8')
    ref = {}
    for b in re.split(r"\n    \{ cod:'", s)[1:]:
        r = re.search(r"ref:'([^']+)'", b).group(1)
        for grupo in re.findall(r"EC\(([\d, ]+)\)", b):
            for x in grupo.split(','):
                ref[int(x)] = r
    pagina = {int(a): b for a, b in re.findall(r"(\d+):'([\w.-]+)'", html[html.index('const EN_LAMINA'):html.index('const yLista')])}
    quiero = {n: r for n, r in ref.items() if not r.startswith('EC-')}
    if pagina != quiero:
        mal(f'los códigos de la lámina no son los de divisibilidad-ejercicios.js: {sorted(set(pagina.items()) ^ set(quiero.items()))}')
    # lo raro del ejercitario, en las Notas de la unidad
    un = html[html.index('const UNIDAD'):]
    for clave in ('<li>15:', '<li>18:', '<li>26 y 35:', '<li>39:', '<li>2-III:'):
        if clave not in un:
            mal(f'las Notas de la unidad no dicen lo raro de {clave[4:-1]}')
    # el orden: cada número con el código que le da divisibilidad-ejercicios.js (el 35 es el 26)
    d1 = DATOS1.read_text(encoding='utf-8')
    orden = {int(a): b for a, b in re.findall(r"(\d+):'([\w-]+)'", d1[d1.index('const ORDEN'):d1.index('const CONCEPTUALES')])}
    quiero = {n: c for n, c in ((n, cod_de(s, n)) for n in range(1, 40)) if n != 35}
    if orden != quiero:
        mal(f'el orden de los 39 no es el del ejercitario: {sorted(set(orden.items()) ^ set(quiero.items()))}')
    import cursillo_divisibilidad_ejercicios as otro
    conc = dict(re.findall(r"'([\w-]+)':'([A-E])'", d1[d1.index('const CONCEPTUALES'):d1.index('const IDEAS14')]))
    for cod, e in otro.EJ.items():
        if e['conceptual'] and cod in orden.values() and cod != 'EC-12':
            L = ''.join(sorted(e['resuelve']()[0]))
            if conc.get(cod) != L:
                mal(f'{cod}: las Notas dicen la {conc.get(cod)} y el verificador de la clase de ejercicios da la {L}')
    # en pantalla, cada ejercicio por su número: sin títulos ni ideas
    if 'problemas:c.ejercicios.map(e => ({ ...e, titulo:tituloDe(e) }))' not in html:
        mal('los ejercicios del nivel 1 no se llaman solo por su número')
    if "const tituloDe = e => `Ejercicio${e.n === 26 ? 's' : ''} ${e.num}`;" not in html:
        mal('el título de los ejercicios no es «Ejercicio N»')
    if 'class="usa"' in html:
        mal('quedó el rótulo de las ideas en pantalla')
    for frase in ('diagnostico:DIAG_N1,', 'diagnosticoFinal:i === CAT1.length - 1 ? DIAG_N1_FINAL : undefined',
                  "pinta(document.getElementById('mc-' + it.cod), CAT1[", 'cortoNav:c.nav, color:c.color'):
        if frase not in html:
            mal(f'la página no tiene «{frase}»')
    if not re.search(r'6 ítems cada uno|autodiagnóstico inicial y final \(6 ítems', html):
        mal('la tarjeta del nivel 1 no dice los ítems')
    if '.problema-diapo' not in html[html.index('data-diapos'):html.index('data-diapos') + 120]:
        mal('los ejercicios no están en el recorrido')
    print(f'  {len(pag)} ítems de los autodiagnósticos (correctas: {letras["I"]} y {letras["F"]}), los {len(viejos)} de antes en las Notas, '
          f'los códigos de la lámina y los {len(orden)} ejercicios, controlados')


def controla_lamina():
    print('\nLa lámina')
    s = LAMINA.read_text(encoding='utf-8')
    if '—' in s:
        mal('la lámina tiene una raya (—)')
    if 'divisibilidad-nivel1.js' not in s or 'NIVEL1.categorias.map' not in s:
        mal('la lámina no arma el nivel 1 por categorías')
    guion = s[s.index('<script src="divisibilidad-nivel1.js">'):]
    for campo in ('letra', 'res', 'pistas', 'dudoso', 'error', 'ok', 'conceptual', 'data-ok'):
        if re.search(r'\.' + re.escape(campo) + r'\b', guion) or 'data-ok' in guion:
            mal(f'la lámina lee «{campo}», que es de la clave')
    print('  el nivel 1 por categorías, sin nada de la clave')


def main():
    print('Divisibilidad, nivel 1')
    print('\nLos catorce ítems de antes (en las Notas)')
    controla()
    controla_diag()
    controla_categorias()
    controla_pagina()
    controla_lamina()
    for f in (RAIZ / 'cursillo').rglob('*'):
        if re.search(r'CLAVE|RESPUESTA', f.name, re.I):
            mal(f'hay un archivo de claves en cursillo/: {f.name}')
    if fallos:
        print(f'\n{len(fallos)} fallas.')
        sys.exit(1)
    print('\nTodo en orden.')


if __name__ == '__main__':
    main()
