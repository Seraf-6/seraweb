"""Verificador de cursillo/clases/fracciones.html (unidad 5 de Aritmética y
Álgebra, la clase de teoría).

Por ahora, la fase 2: los dos diagnósticos (I1 a I5 al empezar, F1 a F5 al
terminar). Cada ítem se resuelve por dos caminos y cada opción incorrecta se
rehace desde su error. Los pares I y F tienen que usar los mismos errores.

    python verificacion/cursillo_fracciones.py          # controla
    python verificacion/cursillo_fracciones.py --diag   # imprime los ítems
"""
import re
import sys
from fractions import Fraction as F
from math import gcd

ERRORES = []


def error(msg):
    ERRORES.append(msg)


# ══════════════════════════════════════════════════════════════════
#  Herramientas
# ══════════════════════════════════════════════════════════════════
def factoriza(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def division_larga(a, b, cifras=60):
    """Las cifras decimales de a/b (0 < a/b < 1 no hace falta) y el lugar donde
    vuelve un resto: (cifras, inicio_del_periodo o None). Camino de los restos."""
    r = a % b
    vistos, cif = {}, []
    while r and r not in vistos and len(cif) < cifras:
        vistos[r] = len(cif)
        r *= 10
        cif.append(r // b)
        r %= b
    return cif, (vistos[r] if r else None)


def clase_decimal(a, b):
    """Por los restos (camino 1): ('exacto', n) / ('puro', 0) / ('mixto', k)."""
    cif, ini = division_larga(a, b)
    if ini is None:
        return ('exacto', len(cif))
    return ('puro', 0) if ini == 0 else ('mixto', ini)


def clase_por_denominador(a, b):
    """Por la tabla de exponentes (camino 2, la idea C)."""
    g = gcd(a, b)
    f = factoriza(b // g)
    e2, e5 = f.pop(2, 0), f.pop(5, 0)
    if not f:
        return ('exacto', max(e2, e5))
    return ('puro', 0) if max(e2, e5) == 0 else ('mixto', max(e2, e5))


def generatriz(entera, no_per, per):
    """La regla del material: (todo − lo que no se repite) / (9…9 0…0)."""
    todo = int(f'{entera}{no_per}{per}')
    antes = int(f'{entera}{no_per}')
    return todo, antes, int('9' * len(per) + '0' * len(no_per))


def generatriz_por_ecuacion(entera, no_per, per):
    """Camino 2: x · 10^(k+p) − x · 10^k, con decimales de 80 cifras."""
    from decimal import Decimal, getcontext
    getcontext().prec = 120
    x = Decimal(f'{entera}.{no_per}{per * 60}')
    k, p = len(no_per), len(per)
    dif = x * 10 ** (k + p) - x * 10 ** k
    return F(int(dif.to_integral_value()), 10 ** (k + p) - 10 ** k)


def mixto(n, d):
    return f'{n // d} {n % d}/{d}'


# ══════════════════════════════════════════════════════════════════
#  Los errores (los mismos en el ítem inicial y en su par)
# ══════════════════════════════════════════════════════════════════
# ── 1: pasar una impropia a número mixto ──
def m_bien(n, d):        return mixto(n, d)
def m_cambia(n, d):      return f'{n % d} {n // d}/{d}'
def m_divisor(n, d):     return f'{n // d} {d}/{n % d}'
def m_exceso(n, d):      q = n // d + 1; return f'{q} {q * d - n}/{d}'
def m_dividendo(n, d):   return f'{n // d} {n % d}/{n}'

# ── 2: la fracción irreducible ──
def i_bien(a, b):        g = gcd(a, b); return f'{a // g}/{b // g}'
def i_por(k):            return lambda a, b: f'{a // k}/{b // k}'
def i_invierte(a, b):    g = gcd(a, b); return f'{b // g}/{a // g}'
def i_resta(a, b):       g = gcd(a, b); return f'{a - g}/{b - g}'

# ── 3: qué decimal da (la parte no periódica) ──
def nombre_clase(c):
    t, k = c
    if t == 'exacto':
        return 'exacto'
    if t == 'puro':
        return 'periódico puro'
    return f'mixto, {k} cifra{"s" if k > 1 else ""} no periódica{"s" if k > 1 else ""}'
def d_bien(a, b):        return nombre_clase(clase_decimal(a, b))
def d_puro(a, b):        return 'periódico puro'
def d_exacto(a, b):      return 'exacto'
def d_menor(a, b):
    f = factoriza(b // gcd(a, b))
    return nombre_clase(('mixto', min(f.get(2, 0), f.get(5, 0))))
def d_no_per(a, b):      return 'no periódico'

# ── 4: la generatriz de un periódico mixto ──
def g_txt(n, d):         return f'{n}/{d}'
def g_bien(e, np, p):    t, a, d = generatriz(e, np, p); return g_txt(t - a, d)
def g_puro(e, np, p):    t = int(f'{e}{np}{p}'); return g_txt(t - e, int('9' * len(np + p)))
def g_entera(e, np, p):  t, a, d = generatriz(e, np, p); return g_txt(t - e, d)
def g_ceros(e, np, p):   t, a, d = generatriz(e, np, p); return g_txt(t - a, int('9' * len(np) + '0' * len(p)))
def g_sin_resta(e, np, p): t, a, d = generatriz(e, np, p); return g_txt(t, d)

# ── 5: fracción de lo que queda, hacia atrás ──
def q_bien(f1, f2, r):   return r / ((1 - f1) * (1 - f2))
def q_total(f1, f2, r):  return r / (1 - f1 - f2)
def q_vendido(f1, f2, r): return r / (f1 * f2)
def q_un_paso(f1, f2, r): return r / (1 - f2)
def q_suma_mal(f1, f2, r):
    s = F(f1.numerator + f2.numerator, f1.denominator + f2.denominator)
    return r / (1 - s)


# ══════════════════════════════════════════════════════════════════
#  Los ítems: (datos, [(función, error o None)], letra de la correcta)
# ══════════════════════════════════════════════════════════════════
E1 = [(m_cambia, 'intercambió el cociente y el resto'),
      (m_divisor, 'puso el divisor arriba y el resto abajo'),
      (m_exceso, 'dividió por exceso: tomó el cociente de más y su resto r′'),
      (m_dividendo, 'puso el dividendo de denominador')]
E2 = [(i_por(2), 'simplificó una sola vez, por 2: le quedan divisores comunes'),
      (None, 'dividió por {k}, un divisor común que no es el MCD'),
      (i_invierte, 'invirtió los términos'),
      (i_resta, 'restó el MCD a los dos términos en vez de dividir')]
E3 = [(d_puro, 'vio el 3 y no miró el 2 ni el 5'),
      (d_exacto, 'vio el 2 y el 5 y no miró el 3'),
      (d_menor, 'contó las cifras no periódicas con el menor exponente, no con el mayor'),
      (d_no_per, 'creyó que si la división no termina, no tiene período')]
E4 = [(g_puro, 'usó la regla del periódico puro: todo nueves y solo restó la parte entera'),
      (g_entera, 'restó solo la parte entera, no la entera seguida de la no periódica'),
      (g_ceros, 'cambió nueves por ceros: un 9 por cifra no periódica y un 0 por cifra del período'),
      (g_sin_resta, 'no restó nada en el numerador')]
E5 = [(q_total, 'tomó la segunda fracción del total y no del resto'),
      (q_vendido, 'multiplicó por las fracciones vendidas y no por las que quedan'),
      (q_un_paso, 'deshizo solo el último paso'),
      (q_suma_mal, 'sumó las fracciones vendidas numerador con numerador y denominador con denominador')]


def con_divisor(errs, k):
    out = list(errs)
    out[1] = (i_por(k), errs[1][1].format(k=k))
    return out


DIAG = [
    # cod, tema, enunciado, función correcta, datos, errores, letra
    ('I1', 1, 'Al escribir 23/4 como número mixto se obtiene:', m_bien, (23, 4), E1, 'B'),
    ('I2', 2, 'La fracción irreducible equivalente a 84/126 es:', i_bien, (84, 126), con_divisor(E2, 21), 'D'),
    ('I3', 3, 'Al dividir 7 entre 60, el número decimal que se obtiene es:', d_bien, (7, 60), E3, 'A'),
    ('I4', 5, 'La fracción generatriz de 1,2353535… es:', g_bien, (1, '2', '35'), E4, 'E'),
    ('I5', 6, 'Una vendedora vende 1/3 de sus huevos y después 1/4 del resto. Le quedan 30. '
              '¿Cuántos huevos tenía?', q_bien, (F(1, 3), F(1, 4), 30), E5, 'C'),
    ('F1', 1, 'Al escribir 29/6 como número mixto se obtiene:', m_bien, (29, 6), E1, 'D'),
    ('F2', 2, 'La fracción irreducible equivalente a 90/150 es:', i_bien, (90, 150), con_divisor(E2, 15), 'A'),
    ('F3', 3, 'Al dividir 7 entre 120, el número decimal que se obtiene es:', d_bien, (7, 120), E3, 'C'),
    ('F4', 5, 'La fracción generatriz de 2,4161616… es:', g_bien, (2, '4', '16'), E4, 'B'),
    ('F5', 6, 'Una persona gasta 2/5 de su dinero y después 1/3 del resto. Le quedan 40.000 ₲. '
              '¿Cuánto dinero tenía?', q_bien, (F(2, 5), F(1, 3), 40000), E5, 'E'),
]


def valor_txt(v):
    if isinstance(v, F):
        return f'{v.numerator:,}'.replace(',', '.') if v.denominator == 1 else str(v)
    return v


def opciones(item):
    cod, tema, enun, bien, datos, errs, letra = item
    ops = [(valor_txt(f(*datos)), e) for f, e in errs]
    k = 'ABCDE'.index(letra)
    ops.insert(k, (valor_txt(bien(*datos)), None))
    return ops


# ══════════════════════════════════════════════════════════════════
#  Los controles
# ══════════════════════════════════════════════════════════════════
def segundo_camino(item):
    cod, tema, enun, bien, datos, errs, letra = item
    v = bien(*datos)
    if bien is m_bien:
        n, d = datos
        e, resto = v.split(' ')
        a, b = resto.split('/')
        if int(e) * d + int(a) != n or not 0 <= int(a) < d or int(b) != d:
            error(f'{cod}: {v} no vuelve a {n}/{d}')
    elif bien is i_bien:
        a, b = datos
        x, y = map(int, v.split('/'))
        if a * y != b * x or gcd(x, y) != 1:
            error(f'{cod}: {v} no es la irreducible de {a}/{b}')
    elif bien is d_bien:
        a, b = datos
        if clase_decimal(a, b) != clase_por_denominador(a, b):
            error(f'{cod}: los restos y la tabla de exponentes no coinciden')
    elif bien is g_bien:
        x, y = map(int, v.split('/'))
        if F(x, y) != generatriz_por_ecuacion(*datos):
            error(f'{cod}: la regla y la ecuación no coinciden')
        dec = F(x, y)
        e, np, p = datos
        _, ini = division_larga(dec.numerator, dec.denominator)
        r, cif = dec.numerator % dec.denominator, []
        for _ in range(len(np + p * 3)):          # las cifras, sin cortar en el período
            r *= 10
            cif.append(r // dec.denominator)
            r %= dec.denominator
        esperado = [int(c) for c in np + p * 3]
        if dec.numerator // dec.denominator != e or cif != esperado or ini != len(np):
            error(f'{cod}: {v} no da {e},{np}{p}{p}…')
    elif bien is q_bien:
        f1, f2, r = datos
        x = v
        queda = x - f1 * x
        queda = queda - f2 * queda
        if queda != r or x.denominator != 1:
            error(f'{cod}: con {x} no quedan {r}')


def controla():
    letras = {}
    for item in DIAG:
        cod = item[0]
        ops = opciones(item)
        textos = [t for t, _ in ops]
        if len(set(textos)) != 5:
            error(f'{cod}: hay opciones repetidas: {textos}')
        if bien_val := item[3](*item[4]):
            for t, e in ops:
                if e and t == valor_txt(bien_val):
                    error(f'{cod}: el error «{e}» da la respuesta correcta')
        segundo_camino(item)
        letras[cod] = item[6]
    for i in range(1, 6):
        a, b = DIAG[i - 1], DIAG[i + 4]
        if a[1] != b[1]:
            error(f'I{i} y F{i} no miden el mismo tema')
        ea = [re.sub(r'\d+', 'k', e) for _, e in a[5]]
        eb = [re.sub(r'\d+', 'k', e) for _, e in b[5]]
        if ea != eb:
            error(f'I{i} y F{i} no usan los mismos errores')
        if letras[f'I{i}'] == letras[f'F{i}']:
            error(f'I{i} y F{i} tienen la misma letra')
    if len(set(letras[f'I{i}'] for i in range(1, 6))) < 4:
        error('las letras del inicial se repiten demasiado')


# ══════════════════════════════════════════════════════════════════
#  La página: lee el guion de fracciones.html con un intérprete chico de
#  las llamadas que usa (Q, M, N, mx, per…), sin ejecutar JavaScript.
# ══════════════════════════════════════════════════════════════════
import re
import ast
from pathlib import Path
from decimal import Decimal

RAIZ = Path(__file__).resolve().parent.parent
PAGINA = RAIZ / 'cursillo' / 'clases' / 'fracciones.html'


class Lector:
    """Lee una expresión de JavaScript del guion: cadenas, plantillas con
    ${…}, números, llamadas y concatenación con +. modo 'txt' escribe una
    fracción como a/b y un mixto como «e n/d»; modo 'val', como una cuenta."""
    def __init__(self, s, modo):
        self.s, self.modo = s, modo

    def blanco(self, i):
        while i < len(self.s) and self.s[i] in ' \n\t\r':
            i += 1
        return i

    def expr(self, i):
        v, i = self.primario(i)
        while True:
            j = self.blanco(i)
            if j < len(self.s) and self.s[j] == '+' and self.s[j + 1:j + 2] != '=':
                w, i = self.primario(self.blanco(j + 1))
                v += w
            else:
                return v, i

    def primario(self, i):
        s = self.s
        i = self.blanco(i)
        c = s[i]
        if c in '\'"':
            j, out = i + 1, ''
            while s[j] != c:
                if s[j] == '\\':
                    j += 1
                out += s[j]
                j += 1
            return out, j + 1
        if c == '`':
            j, out = i + 1, ''
            while s[j] != '`':
                if s.startswith('${', j):
                    v, j = self.expr(j + 2)
                    j = self.blanco(j)
                    assert s[j] == '}', s[j:j + 40]
                    out += v
                    j += 1
                else:
                    if s[j] == '\\':
                        j += 1
                    out += s[j]
                    j += 1
            return out, j + 1
        m = re.match(r'-?\d+', s[i:])
        if m:
            return m.group(), i + m.end()
        m = re.match(r'[A-Za-z_]\w*', s[i:])
        if not m:
            raise ValueError(f'no sé leer: {s[i:i + 40]!r}')
        nombre, j = m.group(), i + m.end()
        j = self.blanco(j)
        if s[j] != '(':
            raise ValueError(f'nombre suelto: {nombre}')
        args, j = self.argumentos(j + 1)
        return self.llamada(nombre, args), j

    def argumentos(self, i):
        args = []
        i = self.blanco(i)
        if self.s[i] == ')':
            return args, i + 1
        while True:
            v, i = self.expr(i)
            args.append(v)
            i = self.blanco(i)
            if self.s[i] == ',':
                i = self.blanco(i + 1)
                if self.s[i] == ')':
                    return args, i + 1
                continue
            assert self.s[i] == ')', self.s[i:i + 40]
            return args, i + 1

    def llamada(self, n, a):
        val = self.modo == 'val'
        if n == 'Q':
            return f'(({a[0]})/({a[1]}))' if val else f'{a[0]}/{a[1]}'
        if n in ('M', 'N', 'String'):
            return a[0]
        if n == 'mx':
            return f'({a[0]} + ({a[1]})/({a[2]}))' if val else f'{a[0]} {a[1]}/{a[2]}'
        if n == 'per':
            if not val:
                return f'{a[0]}‾{a[1]}'
            v = periodico(a[0], a[1])
            return f'({v.numerator})/({v.denominator})'
        if n == 'expr':
            return a[0]
        if n in ('E42', 'E41', 'CU'):
            return ''
        if n == 'A':
            return ' ¦ '.join(a)
        if n == 'P':
            return ' ¦ '.join(a)
        if n == 'fte':
            return ''
        raise ValueError(f'función desconocida: {n}')


def periodico(antes, per):
    """El valor exacto de un decimal periódico escrito como per(antes, per):
    per('0,41', '6') es 0,41666…  Camino 1: la suma de la serie, con la
    fórmula de la generatriz sale de la ecuación (ver generatriz_por_ecuacion)."""
    entera, no_per = antes.split(',')
    return F(int(entera)) + generatriz_por_ecuacion(0, no_per, per)


def llamadas(s, nombre):
    """Las llamadas nombre(…) del texto: (posición, [argumentos sin leer])."""
    for m in re.finditer(rf'(?<![\w.]){nombre}\(', s):
        yield m.start(), m.end()


def lee_args(s, i, modo):
    return Lector(s, modo).argumentos(i)[0]


def cuenta(txt, vars=None):
    """Una cuenta escrita como en la página, con fracciones exactas. Las letras
    sueltas (a, b, p′…) se reemplazan por los valores de vars; si queda alguna
    letra, devuelve None: no es una cuenta que se pueda hacer."""
    t = txt.replace('&#8239;', ' ').replace('✓', '').strip()
    t = re.sub(r'MCD\((\d+), (\d+)\)', lambda m: str(gcd(int(m.group(1)), int(m.group(2)))), t)
    if vars:
        def letra(m):
            k = m.group(0)
            return f'({vars[k]})' if k in vars else k
        t = re.sub(r'(?<![A-Za-z])[a-z]′?(?![A-Za-z])', letra, t)
    t = t.replace('·', '*').replace(':', '/').replace('−', '-').replace('^', '**')
    t = re.sub(r'(?<=\d)\.(?=\d{3})', '', t)           # 1.000 es mil
    t = re.sub(r'(?<=\d),(?=\d)', '.', t)              # 0,75
    t = re.sub(r'(?<![\d.])0+(?=\d)', '', t)           # 0692 es 692 (no toca 0.04)
    if re.search(r'[^\d\s()+\-*/.]', t) or not re.search(r'\d', t):
        return None
    arbol = ast.parse(t, mode='eval')

    def v(n):
        if isinstance(n, ast.Expression):
            return v(n.body)
        if isinstance(n, ast.Constant):
            return F(Decimal(str(n.value)))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -v(n.operand)
        if isinstance(n, ast.BinOp):
            a, b = v(n.left), v(n.right)
            op = type(n.op)
            if op is ast.Pow:
                return a ** int(b)
            if op is ast.Div:
                return a / b
            return {ast.Add: a + b, ast.Sub: a - b, ast.Mult: a * b}[op]
        raise ValueError(t)
    return v(arbol)


def tiene_letras(txt):
    t = re.sub(r'MCD\(', '(', txt.replace('&#8239;', ' '))
    return re.search(r'(?<![A-Za-z])[a-z]′?(?![A-Za-z])', t) is not None


def igualdad(txt, donde, izq=None, hip=None):
    """Controla un renglón «a = b» (o « = b», que sigue al anterior). Con
    letras, lo prueba con cada juego de valores de hip (los que cumplen la
    hipótesis de la demostración). Devuelve el miembro izquierdo, para el
    renglón que sigue."""
    partes = txt.split('=')
    if partes[0].strip() == '':
        if izq is None:
            error(f'{donde}: «{txt}» sigue a nada')
            return None
        partes[0] = izq
    for vs in (hip or [None]):
        vals = [cuenta(p, vs) for p in partes]
        if any(x is None for x in vals):
            return partes[0] if len(partes) > 1 else izq
        if len(set(vals)) != 1:
            error(f'{donde}: «{txt.strip()}» no es una igualdad verdadera ({", ".join(map(str, vals))})')
            break
    return partes[0]


# Las hipótesis de cada demostración: juegos de valores al azar que las
# cumplen. Cada renglón con letras tiene que valer con todos.
import random
random.seed(5)


def _cruzados():
    out = []
    for _ in range(40):
        a, b = random.randint(-30, 30) or 1, random.randint(1, 30)
        k = random.choice([x for x in range(-9, 10) if x])
        out.append({'a': a, 'b': b, 'c': a * k, 'd': b * k})
    return out


def _mcd():
    out = []
    for _ in range(40):
        g, k, p1, q1 = (random.randint(1, 20) for _ in range(4))
        p, q = k * p1, k * q1
        out.append({'g': g, 'k': k, 'p′': p1, 'q′': q1, 'p': p, 'q': q, 'a': g * p, 'b': g * q})
    return out


# Las historias de los problemas del tema 6, rehechas paso a paso: la x de
# cada ejemplo sale de buscar, entre 1 y 10.000 (o entre las fracciones de
# denominador hasta 60), el número con el que la historia termina bien.
def _busca(historia, desde=1, hasta=10000):
    xs = [x for x in range(desde, hasta + 1) if historia(F(x))]
    if len(xs) != 1:
        error(f'la historia tiene {len(xs)} soluciones: {xs[:5]}')
    return [{'x': xs[0]}] if xs else []


def _partes(x):
    return F(1, 3) * (F(3, 4) * x) + F(2, 3) * (F(3, 8) * x) - F(3, 4) * (x / 6) == 33


def _yerba(x):
    queda = x - x / 4
    queda = queda - F(2, 3) * queda
    return queda == 10


def _contesto():
    xs = {F(p, q) for q in range(1, 61) for p in range(0, q + 1) if F(p, q) == F(3, 4) * (1 - F(p, q))}
    if len(xs) != 1:
        error(f'«lo que contestó»: {len(xs)} soluciones')
    return [{'x': x} for x in xs]


def _cooperativa(x):
    # 0,1666… y 0,4 salen del decimal, no de la regla
    q = x - periodico('0,1', '6') * x
    q = q - F(4, 10) * q                    # 0,4 es exacto
    return q == 2250


HIPOTESIS = {
    'La cooperativa': _busca(_cooperativa),
    'Las partes de un número': _busca(_partes),
    'Vender de lo que queda': _busca(_yerba),
    'Lo que contestó y lo que no': _contesto(),
    # el número del que se parte, con su valor sacado del decimal (60 cifras),
    # no de la respuesta
    'El periódico puro: de dónde salen los nueves': [{'x': None, '_': ('14,', '27')}],
    'El periódico mixto: nueves y ceros': [{'x': None, '_': ('3,5', '27')}],
    '¿Por qué los productos cruzados son iguales?': _cruzados(),
    '¿Por qué dividir por el MCD deja una irreducible?': _mcd(),
}


# ══════════════════════════════════════════════════════════════════
#  Los ejercicios del material que se proyectan. Cada uno: la teoría tras la
#  que va, la letra (que sale de la prueba, no se escribe a mano: la prueba
#  devuelve la única opción que vale) y cómo empieza su resolución en las Notas.
# ══════════════════════════════════════════════════════════════════
def e42_7():
    """4.2-7: al dividir los dos términos por el MCD, ¿qué fracción resulta?
    Cada opción se prueba con todas las fracciones a/b, 1 ≤ a, b ≤ 60: vale
    la que se cumple siempre."""
    siempre = {L: True for L in 'ABCDE'}
    for a in range(1, 61):
        for b in range(1, 61):
            g = gcd(a, b)
            x, y = a // g, b // g
            siempre['A'] &= (x == y)                       # igual a la unidad
            siempre['B'] &= (F(x, y) == F(a, b))           # igual a la primitiva
            siempre['C'] &= (x > y)                        # impropia
            siempre['D'] &= (x < y)                        # propia
            siempre['E'] &= (x > y and x % y != 0)         # se escribe como mixta
    letras = [L for L, v in siempre.items() if v]
    if len(letras) != 1:
        error(f'4.2-7: valen {letras}')
    # y la que resulta es irreducible, siempre
    if any(gcd(a // gcd(a, b), b // gcd(a, b)) != 1 for a in range(1, 61) for b in range(1, 61)):
        error('4.2-7: dividir por el MCD no dejó una irreducible')
    return letras[0] if letras else '?'


def cu_1():
    """Cuestionario 1: (1 + (1/3 + 1/5)^(−1)) / (2 − 30/4) ÷ 23/4. Se calcula y
    se clasifica el decimal por los restos y por el denominador."""
    arriba = 1 + 1 / (F(1, 3) + F(1, 5))
    abajo = 2 - F(30, 4)
    x = arriba / abajo / F(23, 4)
    if x != F(-1, 11):
        error(f'Cu-1: da {x}')
    n, d = abs(x.numerator), x.denominator
    c1, c2 = clase_decimal(n, d), clase_por_denominador(n, d)
    if c1 != c2:
        error('Cu-1: los restos y el denominador no coinciden')
    vale = {
        'A': c1[0] == 'puro',
        'B': c1[0] == 'mixto',
        'C': set(factoriza(d)) <= {2, 5},           # se escribe con una potencia de 10 abajo
        'D': d == 1,
        'E': False,                                 # es una fracción: racional
    }
    # la B sale de olvidarse de dividir por 23/4: −23/44 sí da mixto
    olvido = arriba / abajo
    if clase_decimal(abs(olvido.numerator), olvido.denominator)[0] != 'mixto' or olvido != F(-23, 44):
        error('Cu-1: el error de la B no da mixto')
    letras = [L for L, v in vale.items() if v]
    return letras[0] if len(letras) == 1 else '?'


def e42_4():
    """4.2-4. Las generatrices por la ecuación (60 cifras), no por la regla."""
    g = lambda a, p: periodico(a, p)
    arriba = (g('0,7', '3') + F(34, 45) / g('0,', '3')) * F(18, 10)
    abajo = g('1,', '1') / F(5, 3) + F(7, 30)
    x = arriba / abajo
    vale = {'A': x.denominator != 1, 'B': x.denominator == 1 and x < 0,
            'C': x.denominator == 1 and x > 10 and all(x.numerator % k for k in range(2, x.numerator)),
            'D': x.denominator == 1 and x % 2 == 0 and 20 < x < 50, 'E': x == 6}
    # la A: el que suma antes de dividir
    mal = ((g('0,7', '3') + F(34, 45)) / g('0,', '3')) * F(18, 10) / abajo
    if mal != F(134, 15) or mal.denominator == 1:
        error(f'4.2-4: el error de la A da {mal}')
    letras = [L for L, v in vale.items() if v]
    return letras[0] if len(letras) == 1 else '?'


def e42_9():
    """4.2-9: la suma de los términos de la fracción simple."""
    g = lambda a, p: periodico(a, p)
    arriba = (1 + F(2, 3) + F(2, 5) - g('1,2', '5')) / (3 / F(12, 10))
    abajo = (2 + g('0,2', '4') + g('0,', '2')) / (4 - g('2,', '3'))
    x = arriba / abajo
    if x != F(73, 333):
        error(f'4.2-9: da {x}')
    ops = {'A': 73, 'B': 406, 'C': 333, 'D': 812, 'E': 410}
    letras = [L for L, v in ops.items() if v == x.numerator + x.denominator]
    if ops['A'] != x.numerator or ops['C'] != x.denominator:
        error('4.2-9: la A y la C no son el numerador y el denominador')
    return letras[0] if len(letras) == 1 else '?'


def _letra(valor, ops):
    letras = [L for L, v in ops.items() if v == valor]
    return letras[0] if len(letras) == 1 else '?'


def _unico(historia, hasta=200000):
    xs = [x for x in range(1, hasta + 1) if historia(x)]
    if len(xs) != 1:
        error(f'una historia tiene {len(xs)} soluciones')
    return xs[0] if xs else None


def cu_4():
    """Cuestionario 4: la mitad, la cuarta parte, la quinta parte, y 7 vacas.
    Por fuerza bruta: el total que se reparte entero, con vacas enteras."""
    def h(x):
        partes = [F(x, 2), F(x, 4), F(x, 5)]
        return all(p.denominator == 1 for p in partes) and sum(partes) + 7 == x
    return _letra(_unico(h, 5000), {'A': 100, 'B': 70, 'C': 140, 'D': 150, 'E': 160})


def e42_8():
    """4.2-8: vende 2/5, la mitad del resto, 2/3 del nuevo resto; quedan 15."""
    def h(x, ultima=F(2, 3)):
        q = F(x) - F(2, 5) * x
        q = q - q / 2
        q = q - ultima * q
        return q == 15
    x = _unico(h, 5000)
    # la A: el que deja 2/3 en vez de 1/3 (como si vendiera 1/3)
    if _unico(lambda y: h(y, F(1, 3)), 5000) != 75:
        error('4.2-8: el error de la A no da 75')
    return _letra(x, {'A': 75, 'B': 150, 'C': 300, 'D': 80, 'E': 124})


def e41_7():
    """4.1-7: paga 86.000, recibe otro tanto, presta 20.000; tiene 232.000."""
    def h(x):
        d = x - 86000
        d = d + d
        return d - 20000 == 232000
    return _letra(_unico(h, 1000000), {'A': 200000, 'B': 225000, 'C': 212000, 'D': 200500, 'E': 172000})


def e42_2():
    """4.2-2: vende 1/3, 1/7, 1/9 y 1/12 de lo que le queda; le quedan 792.
    Pregunta las que vendió."""
    def h(x):
        q = F(x)
        for f in (F(1, 3), F(1, 7), F(1, 9), F(1, 12)):
            v = f * q
            if v.denominator != 1:
                return False
            q -= v
        return q == 792
    x = _unico(h, 20000)
    if x != 1701:
        error(f'4.2-2: tenía {x}')
    return _letra(x - 792, {'A': 9072, 'B': 909, 'C': 720, 'D': 920, 'E': 1701})


# ── los de tarea: no se proyectan; su resolución va en las Notas de su tema ──
def cu_2():
    """Cuestionario 2: P = 6 · A, y cuántas afirmaciones son falsas."""
    g = periodico
    arriba = (g('0,', '25') + g('0,', '09') + 2 + F(14, 33)) / F(137, 9)
    abajo = g('0,', '4') + F(5, 9) + F(1, 11)
    P = 6 * (arriba / abajo)
    if P != 1:
        error(f'Cu-2: P da {P}')
    n = int(P)
    divisores = [d for d in range(1, n + 1) if n % d == 0]
    afirm = {'I': len(divisores) == 2,                              # primo
             'II': all(k % n == 0 for k in range(1, 500)),         # divide a todos
             'III': P.denominator != 1 and abs(P.numerator) < P.denominator,
             'IV': len(divisores) == 1}
    falsas = sum(not v for v in afirm.values())
    return _letra(falsas, {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 0})


def e41_9():
    """4.1-9: el exceso de A sobre 1/2."""
    g = periodico
    arriba = 3 * ((g('0,0', '3') + g('0,', '7')) / (8 + F(1, 9)))
    abajo = 2 * ((F(125, 100) - F(9, 8)) * F(8, 10))
    A = arriba / abajo
    e = A - F(1, 2)
    if A != F(3, 2):
        error(f'4.1-9: A da {A}')
    vale = {'A': e.denominator != 1 and abs(e.numerator) < e.denominator,
            'B': e.denominator == 1 and e > 0,
            'C': e.denominator == 1 and e < 0,
            'D': e.denominator != 1 and abs(e.numerator - e.denominator) == 1,
            'E': e.denominator != 1 and e.numerator + e.denominator == 7}
    letras = [L for L, v in vale.items() if v]
    return letras[0] if len(letras) == 1 else '?'


def e42_5():
    """4.2-5: se presentan 3/4, aprueban 3/5 de los presentes, se aplazan 30."""
    def h(x):
        pres = F(3, 4) * x
        apr = F(3, 5) * pres
        return pres.denominator == 1 and apr.denominator == 1 and pres - apr == 30
    x = _unico(h, 5000)
    return _letra(sum(map(int, str(x))), {'A': 12, 'B': 9, 'C': 8, 'D': 3, 'E': 1})


def cu_6():
    """Cuestionario 6: 80, 4/7 de lo que falta, 6/11, 3/5, y 24 el último día."""
    def h(x):
        f = F(x - 80)
        if f <= 0:
            return False
        for k in (F(4, 7), F(6, 11), F(3, 5)):
            hecho = k * f
            if hecho.denominator != 1:
                return False
            f -= hecho
        return f == 24
    x = _unico(h, 5000)
    return _letra(sum(map(int, str(x))), {'A': 13, 'B': 17, 'C': 10, 'D': 12, 'E': 19})


# cod: (el tema en cuyas Notas va, la letra, la prueba, cómo empieza la resolución)
TAREA = {
    'Cu-2': ('5', 'B', cu_2, 'De tarea: cuestionario, tema 2.'),
    'E41-9': ('5', 'B', e41_9, 'De tarea: ejercicio 9 del 4.1.'),
    'E42-5': ('6', 'E', e42_5, 'De tarea: ejercicio 5 del 4.2.'),
    'Cu-6': ('6', 'E', cu_6, 'De tarea: cuestionario, tema 6.'),
}


PROBLEMAS = {
    'Cu-4': {'tras': 'queda', 'letra': 'C', 'prueba': cu_4, 'notas': 'Cuestionario, tema 4.'},
    'E42-8': {'tras': 'queda', 'letra': 'B', 'prueba': e42_8, 'notas': 'Ejercicio 8 del 4.2'},
    'E41-7': {'tras': 'atras', 'letra': 'C', 'prueba': e41_7, 'notas': 'Ejercicio 7 del 4.1'},
    'E42-2': {'tras': 'atras', 'letra': 'B', 'prueba': e42_2, 'notas': 'Ejercicio 2 del 4.2'},
    'E42-4': {'tras': 'reglas-gen', 'letra': 'E', 'prueba': e42_4, 'notas': 'Ejercicio 4 del 4.2'},
    'E42-9': {'tras': 'reglas-gen', 'letra': 'B', 'prueba': e42_9, 'notas': 'Ejercicio 9 del 4.2'},
    'Cu-1': {'tras': 'denominador', 'letra': 'A', 'prueba': cu_1, 'notas': 'Cuestionario, tema 1.'},
    'E42-7': {'tras': 'irreducible', 'letra': 'B', 'prueba': e42_7, 'notas': 'Ejercicio 7 del 4.2'},
}


def controla_pagina():
    html = PAGINA.read_text(encoding='utf-8')
    guion = html[html.index('const TEMAS'):html.index('Pizarra.unidad(')]
    temas = guion[:guion.index('const DIAGNOSTICO')]

    # ── nada de rayas, la CSP y la pantalla de acceso ──
    if '—' in html:
        error('la página tiene una raya (—)')
    if 'connect-src \'none\'' not in html or 'assets/acceso.js' not in html:
        error('falta la CSP o la pantalla de acceso')

    # ── los renglones de los ejemplos: cada uno, una igualdad verdadera ──
    for m in re.finditer(r'pasos:\[', temas):
        fin = temas.index('final:', m.end())
        bloque = temas[m.end():fin]
        titulo = re.findall(r"titulo:'([^']*)'", temas[:m.start()])[-1]
        izq = None
        n = 0
        hip = HIPOTESIS.get(titulo)
        if hip and hip[0].get('_'):
            hip = [{'x': periodico(*hip[0]['_'])}]
        for _, j in llamadas(bloque, 'P'):
            args = lee_args(bloque, j, 'val')
            for fila in args[1:]:
                if tiene_letras(fila) and not hip:
                    error(f'«{titulo}»: el renglón «{fila}» tiene letras y no hay hipótesis para probarlo')
                izq = igualdad(fila, f'«{titulo}»', izq, hip)
                n += 1
        if not n:
            error(f'«{titulo}»: no se leyó ningún renglón')
        # la respuesta final vale lo mismo que la cuenta
        final = Lector(temas, 'val').expr(fin + 6)[0]
        cabeza = final.split(':')[0] if final else ''
        if '=' in cabeza:
            igualdad(cabeza, f'«{titulo}», la respuesta')
        num = cuenta(cabeza) if '=' not in cabeza else None
        if num is not None and izq is not None and cuenta(izq) is not None and num != cuenta(izq):
            error(f'«{titulo}»: la respuesta final ({num}) no es lo que da la cuenta ({cuenta(izq)})')
        # el control
        c = temas.index('control:', fin)
        ctrl = Lector(temas, 'val').expr(c + 8)[0]
        for fila in re.findall(r'([^¦]*=[^¦]*)', ctrl):
            if cuenta(fila.split('=')[0]) is not None:
                igualdad(fila.split(':')[-1], f'«{titulo}», el control')

    # ── toda cuenta con números de la teoría (las M(…) sueltas) ──
    izq = None
    for i, j in llamadas(temas, 'M'):
        txt = lee_args(temas, j, 'val')[0]
        if '=' in txt and '≠' not in txt and '⇔' not in txt:
            izq = igualdad(txt, 'teoría', izq if txt.strip().startswith('=') else None)
    for i, j in llamadas(temas, 'A'):
        izq = None
        for fila in lee_args(temas, j, 'val'):
            if '=' in fila:
                izq = igualdad(fila, 'control', izq)

    # ── los ejercicios: tal cual, la letra por fuerza bruta, la resolución en las Notas ──
    datos = (RAIZ / 'cursillo' / 'clases' / 'fracciones-ejercicios.js').read_text(encoding='utf-8')
    vistos = set()
    for m in re.finditer(r"\{ cod:'([^']+)', tras:'([^']+)'", temas):
        cod = m.group(1)
        vistos.add(cod)
        if cod not in PROBLEMAS:
            error(f'{cod}: no está en PROBLEMAS del verificador')
            continue
        pr = PROBLEMAS[cod]
        trozo = temas[m.start():temas.index('} ]', temas.index('opciones:[', m.start())) + 1]
        enun = re.search(r'enun:(`(?:[^`\\]|\\.)*`)', trozo).group(1)
        k = datos.index(f"cod:'{cod}'")
        enun_d = re.search(r'enun:(`(?:[^`\\]|\\.)*`)', datos[k:]).group(1)
        if enun != enun_d:
            error(f'{cod}: el enunciado no es el mismo que en fracciones-ejercicios.js (la transcripción)')
        ops = re.findall(r"\{ t:('(?:[^'\\]|\\.)*'|`(?:[^`\\]|\\.)*`)([^}]*)\}", trozo)
        ops_d = re.findall(r"\{ t:('(?:[^'\\]|\\.)*'|`(?:[^`\\]|\\.)*`)", datos[datos.index('opciones:[', k):datos.index('} ]', datos.index('opciones:[', k)) + 1])
        if [o for o, _ in ops] != ops_d:
            error(f'{cod}: las opciones no son las de la transcripción')
        oks = [i for i, (_, r) in enumerate(ops) if 'ok:true' in r]
        letra = pr['prueba']()
        if oks != ['ABCDE'.index(letra)] or letra != pr['letra']:
            error(f'{cod}: la fuerza bruta da {letra}; la página marca {"".join("ABCDE"[i] for i in oks)}')
        if pr['tras'] != m.group(2):
            error(f'{cod}: va después de «{m.group(2)}» y no de «{pr["tras"]}»')
        # la resolución en las Notas del tema: la regla y la letra
        nt = temas.index('notas:', m.start())
        notas = Lector(temas, 'txt').expr(nt + 6)[0]
        if pr['notas'] not in notas or f'<b>la {letra}</b>' not in notas[notas.index(pr['notas']):]:
            error(f'{cod}: las Notas de su tema no traen la resolución con «la {letra}»')
    for cod in PROBLEMAS:
        if cod not in vistos:
            error(f'{cod}: está en PROBLEMAS y no en la página')

    # ── los de tarea: transcriptos en la clase de ejercicios, no proyectados acá,
    #    y resueltos en las Notas de su tema con la letra que da la fuerza bruta ──
    bloques = {}
    for m in re.finditer(r"\n\{\n  n:(\d+|'→'), (?:id:'(\w+)', )?", temas):
        bloques[m.group(2) or m.group(1)] = m.start()
    orden = sorted(bloques.items(), key=lambda kv: kv[1])
    for cod, (tema, letra_t, prueba, rotulo) in TAREA.items():
        if f"cod:'{cod}'" in temas:
            error(f'{cod}: es de tarea y se proyecta')
        if f"cod:'{cod}'" not in datos:
            error(f'{cod}: no está transcripto en fracciones-ejercicios.js')
        L = prueba()
        if L != letra_t:
            error(f'{cod}: la fuerza bruta da {L} y no {letra_t}')
        ini = bloques[tema]
        fin = min([v for _, v in orden if v > ini] + [len(temas)])
        trozo = temas[ini:fin]
        if rotulo not in trozo:
            error(f'{cod}: su resolución no está en las Notas del tema {tema}')
            continue
        despues = trozo[trozo.index(rotulo):]
        despues = despues[:despues.index('</p>')]
        if f'<b>la {L}</b>' not in despues:
            error(f'{cod}: la resolución de las Notas no termina en «la {L}»')

    # ── el desafío: está, y va de tarea ──
    if 'const DESAFIO' not in guion or 'DESAFIO,' not in html[html.index('Pizarra.unidad('):]:
        error('falta el desafío')
    elif 'Va de tarea' not in guion[guion.index('const DESAFIO'):guion.index('const DIAGNOSTICO')]:
        error('las Notas del desafío no dicen que va de tarea')
    if '.desafio' not in html[html.index('data-diapos'):html.index('data-diapos') + 200]:
        error('data-diapos no incluye .desafio')

    # ── el reparto de las cuatro horas, con una pausa ──
    un = guion[guion.index('const UNIDAD'):]
    rep_ = re.search(r'<p class="reparto">(.*?)</p>', un, re.S)
    if not rep_:
        error('las Notas de la unidad no traen el reparto')
    else:
        mins = [int(x) for x in re.findall(r', (\d+)', rep_.group(1))]
        if sum(mins) != 240 or 'Pausa' not in rep_.group(1):
            error(f'el reparto suma {sum(mins)} minutos (y tiene que tener una pausa)')
    if '<section class="intro"' in html:
        error('la clase no lleva introducción (lo pidió Juan)')

    # ── el diagnóstico de la página es el de este verificador ──
    diag = guion[guion.index('const DIAGNOSTICO'):]
    for item in DIAG:
        cod = item[0]
        k = diag.index(f"cod:'{cod}'")
        ops_i = diag.index('opciones:[', k) + len('opciones:[')
        cierre = diag.index('] }', ops_i)
        trozo = diag[ops_i:cierre]
        pag = []
        for m in re.finditer(r'\{ t:', trozo):
            t, j = Lector(trozo, 'txt').expr(m.end())
            resto = trozo[j:trozo.index('}', j)]
            e = re.search(r"error:'([^']*)'", resto)
            pag.append((t.replace('&#8239;', ' '), e.group(1) if e else None, 'ok:true' in resto))
        esperado = opciones(item)
        if len(pag) != 5:
            error(f'{cod}: la página tiene {len(pag)} opciones')
            continue
        for (t, e, ok), (te, ee) in zip(pag, esperado):
            if t != te:
                error(f'{cod}: la página dice «{t}» y el verificador «{te}»')
            if ok != (ee is None):
                error(f'{cod}: la correcta no está en la letra {item[6]}')
            if ee is not None and e != ee:
                error(f'{cod}: el error de «{t}» en la página no es «{ee}»')
        enun = Lector(diag, 'txt').expr(diag.index('enun:', k) + 5)[0]
        if enun.replace('&#8239;', ' ') != item[2]:
            error(f'{cod}: el enunciado de la página no es el del verificador')


def imprime():
    for item in DIAG:
        print(f'\n{item[0]} (tema {item[1]}) {item[2]}')
        for k, (t, e) in enumerate(opciones(item)):
            print(f'   {"ABCDE"[k]}) {t:<55} {"✓" if e is None else "(" + e + ")"}')


if __name__ == '__main__':
    controla()
    controla_pagina()
    if '--diag' in sys.argv:
        imprime()
    if ERRORES:
        print('\n'.join('ERROR: ' + e for e in ERRORES))
        sys.exit(1)
    print('Todo en orden.')
