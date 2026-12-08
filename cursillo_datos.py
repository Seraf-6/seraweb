"""SeraWeb · Cursillo de ingreso: LA FUENTE del módulo.

El cursillo no se recorre de principio a fin: cada jueves se carga la
disponibilidad, el fin de semana llega la grilla de la semana siguiente y las
clases se arman según lo que toque. Por eso hay dos cosas:

  · TEMAS, el banco: un tema por id, con su clase para proyectar (si ya
    existe), la teoría en PDF y los ejercicios del libro. Crece a pedido.
  · SEMANAS, el horario: una entrada por semana (identificada por su lunes),
    con SOLO las clases de Juan. Nunca los nombres de otros docentes.

`build.py` arma `cursillo/index.html` con `cursillo_generar.py`. El
verificador es `verificacion/cursillo.py`.
"""

# El grupo se escribe como en la grilla: 'POLI INT 3' = Politécnica, intensivo 3.
INSTITUCIONES = {
    'POLI': 'Politécnica',
    'FIUNA': 'FIUNA',
    'FCQ': 'FCQ',
    'CT': 'Colegios Técnicos',
    'UPTP': 'UPTP',
}
MODALIDADES = {'INT': 'intensivo', 'EXT': 'extensivo'}

TURNOS = {
    'TM': ('Mañana', '8:00 a 12:00'),
    'TT': ('Tarde', '14:00 a 18:00'),
}

DIAS = ['lun', 'mar', 'mie', 'jue', 'vie', 'sab']

# ══════════════════════════════════════════════════════════════════
#  El programa de Matemática 1 (lo pasó Juan el 8/12/2026): cada tema dice
#  su 'unidad' y la página lo muestra «U3 · Números fraccionarios».
#  No es la numeración del material del Poli (esa va en 'fuente').
# ══════════════════════════════════════════════════════════════════
UNIDADES = {
    1: 'Numeración y operaciones básicas',
    2: 'Divisibilidad, números primos, MCD y MCM',
    3: 'Números fraccionarios',
    4: 'Sistema métrico decimal',
    5: 'Expresiones algebraicas',
    6: 'Divisibilidad de polinomios y factorización',
    7: 'Ecuaciones',
    8: 'Potenciación y radicación',
    9: 'Logaritmación',
    10: 'Razones y proporciones',
    11: 'Progresiones',
}

# ══════════════════════════════════════════════════════════════════
#  El banco de temas
#  'clases':     cada unidad tiene dos clases, la de teoría y la de ejercicios:
#                [('Teoría', 'cursillo/clases/<id>.html' o None), ('Ejercicios', …)]
#                (un repaso lleva 'repaso': True y solo [('Ejercicios', …)])
#                None es una clase que todavía no está: sale punteada, sin enlace.
#                Puede haber una más (el refuerzo de divisibilidad).
#  'unidad':     el número de la unidad en UNIDADES (los de Matemática 1)
#  'fuente':     de qué unidad del material del Poli sale (la carpeta y la
#                unidad): es la fuente para armar la clase propia, no se publica
#  'teoria':     [('Título', 'cursillo/<archivo>'), …] material propio, si hay
#  'ejercicios': [('Material', 'dónde', None), …] los que los alumnos ya tienen
# ══════════════════════════════════════════════════════════════════
TEMAS = {
    'numeracion': {
        'titulo': 'Numeración y operaciones básicas: numeración',
        'unidad': 1,
        'materia': 'Matemática 1', 'bloque': 'Aritmética',
        # en el material son una sola carpeta, «Unidad 1 y 2»
        'fuente': 'Aritmética y Álgebra · Unidad 1 y 2',
        # ejercicios por niveles (3/12/2026): una sola clase con la unidad 1 y la de operaciones
        'clases': [('Teoría', None),
                   ('Ejercicios', 'cursillo/clases/numeracion-niveles.html')],
        'teoria': [],
        'ejercicios': [('La lámina por niveles', 'para imprimir', 'cursillo/clases/numeracion-niveles-lamina.html'),
                       ('Ejercitario', '1.1, 1.2, 2.1 y 2.2', None),
                       ('Cuestionario', 'Unidades I y II', None)],
    },
    'operaciones': {
        'titulo': 'Numeración y operaciones básicas: operaciones',
        'unidad': 1,
        'materia': 'Matemática 1', 'bloque': 'Aritmética',
        'fuente': 'Aritmética y Álgebra · Unidad 3',
        'clases': [('Teoría', 'cursillo/clases/operaciones.html'),
                   # la misma clase por niveles que numeración: sus categorías 7 a 11
                   ('Ejercicios', 'cursillo/clases/numeracion-niveles.html')],
        'teoria': [],
        'ejercicios': [('La lámina por niveles', 'para imprimir', 'cursillo/clases/numeracion-niveles-lamina.html'),
                       ('Ejercitario', '2.1 y 2.2', None),
                       ('Matemáticas esenciales', 'Capítulo 1', None)],
    },
    'divisibilidad': {
        'titulo': 'Divisibilidad, números primos, MCD y MCM',
        'unidad': 2,
        'materia': 'Matemática 1', 'bloque': 'Aritmética',
        'fuente': 'Aritmética y Álgebra · Unidad 4',
        'clases': [('Teoría', 'cursillo/clases/divisibilidad.html'),
                   ('Ejercicios', 'cursillo/clases/divisibilidad-ejercicios.html'),
                   ('Refuerzo', 'cursillo/clases/divisibilidad-refuerzo.html'),
                   # por niveles (1/12/2026): el nivel 1, el ejercitario del cursillo; el 2, los Ejercicios Extra
                   ('Ejercicios por niveles', 'cursillo/clases/divisibilidad-niveles.html')],
        'teoria': [],
        'ejercicios': [('La lámina', 'para imprimir', 'cursillo/clases/divisibilidad-lamina.html'),
                       ('La lámina por niveles', 'para imprimir', 'cursillo/clases/divisibilidad-niveles-lamina.html'),
                       ('Ejercitario', '3.1 y 3.2', None),
                       ('Cuestionario', 'Unidad 4', None)],
    },
    'fracciones': {
        'titulo': 'Números fraccionarios',
        'unidad': 3,
        'materia': 'Matemática 1', 'bloque': 'Aritmética',
        'fuente': 'Aritmética y Álgebra · Unidad 5',
        'clases': [('Teoría', 'cursillo/clases/fracciones.html'),
                   ('Ejercicios', 'cursillo/clases/fracciones-ejercicios.html'),
                   # por niveles (2/12/2026): el nivel 1, los 40 de Matemáticas esenciales; el 2, los 5 del Poli que faltan
                   ('Ejercicios por niveles', 'cursillo/clases/fracciones-niveles.html')],
        'teoria': [],
        'ejercicios': [('La lámina', 'para imprimir', 'cursillo/clases/fracciones-lamina.html'),
                       ('La lámina por niveles', 'para imprimir', 'cursillo/clases/fracciones-niveles-lamina.html'),
                       ('Ejercitario', '4.1 y 4.2', None),
                       ('Cuestionario', 'Unidad 5', None)],
    },
    'sistema-metrico': {
        'titulo': 'Sistema métrico decimal',
        'unidad': 4,
        'materia': 'Matemática 1', 'bloque': 'Aritmética',
        'fuente': 'Aritmética y Álgebra · Unidad 6',
        'clases': [('Teoría', 'cursillo/clases/sistema-metrico.html'),
                   ('Ejercicios', None)],
        'teoria': [],
        'ejercicios': [('Ejercitario', '5.1 y 5.2', None),
                       ('Cuestionario', 'Unidad 6', None)],
    },
    'expresiones': {
        'titulo': 'Expresiones algebraicas',
        'unidad': 5,
        'materia': 'Matemática 1', 'bloque': 'Álgebra',
        'fuente': 'Aritmética y Álgebra · Unidad 7',
        # la teoría (7/12/2026): la presentación del cursillo y, por tema, lo que la completa
        # los ejercicios (7/12/2026), por niveles: los 40 de Matemáticas esenciales y los 15 del Poli
        'clases': [('Teoría', 'cursillo/clases/expresiones.html'),
                   ('Ejercicios por niveles', 'cursillo/clases/expresiones-niveles.html')],
        'teoria': [],
        'ejercicios': [('La lámina', 'para imprimir', 'cursillo/clases/expresiones-lamina.html'),
                       ('La lámina por niveles', 'para imprimir', 'cursillo/clases/expresiones-niveles-lamina.html'),
                       ('Cuestionario', 'Unidad 7', None)],
    },
    'ecuaciones': {
        'titulo': 'Ecuaciones',
        'unidad': 7,
        'materia': 'Matemática 1', 'bloque': 'Álgebra',
        'fuente': 'Aritmética y Álgebra · Unidad 9',
        'clases': [('Teoría', None),
                   ('Ejercicios', None),
                   # por niveles (3/12/2026): el nivel 1, los 79 de Matemáticas esenciales
                   ('Ejercicios por niveles', 'cursillo/clases/ecuaciones-niveles.html')],
        'teoria': [],
        'ejercicios': [('La lámina por niveles', 'para imprimir', 'cursillo/clases/ecuaciones-niveles-lamina.html'),
                       ('Ejercitario', '8.1 y 8.2', None),
                       ('Cuestionario', 'Unidad 9', None)],
    },
    'repaso-aritmetica': {
        'titulo': 'Repaso general de Aritmética (misceláneas)',
        'materia': 'Matemática 1', 'bloque': 'Aritmética',
        'fuente': 'Misceláneas de Aritmética · Varios (370 a 410)',
        # un repaso (7/12/2026): solo la clase de ejercicios, los 41 de «Varios» en seis categorías
        'repaso': True,
        'clases': [('Ejercicios', 'cursillo/clases/repaso-aritmetica.html')],
        'teoria': [],
        'ejercicios': [('La lámina', 'para imprimir', 'cursillo/clases/repaso-aritmetica-lamina.html')],
    },
    'vectores': {
        'titulo': 'Vectores',
        'materia': 'Analítica', 'bloque': 'Geometría analítica',
        'fuente': 'Geometría Analítica y Cálculo · Unidad 2',
        'clases': [('Teoría', 'cursillo/clases/vectores.html'),
                   ('Ejercicios', 'cursillo/clases/vectores-ejercicios.html')],
        'teoria': [],
        'ejercicios': [('La lámina', 'para imprimir', 'cursillo/clases/vectores-lamina.html'),
                       ('Ejercitario', '2.1 y 2.2 de fijación', None),
                       ('Ejercitario Principia', 'Capítulo 2', None)],
    },
}

# ══════════════════════════════════════════════════════════════════
#  El horario: solo las clases de Juan
#  dia: lun mar mie jue vie sab · turno: TM o TT
#  consigna: tal como la manda la coordinación · temas: ids del banco
# ══════════════════════════════════════════════════════════════════
SEMANAS = [
    {'lunes': '2026-11-23', 'clases': [
        {'dia': 'mar', 'turno': 'TM', 'grupo': 'POLI INT 3', 'materia': 'Matemática 1',
         'consigna': 'Teoría de Sistema Métrico Decimal. Ejemplos.',
         'temas': ['sistema-metrico']},
        {'dia': 'mie', 'turno': 'TM', 'grupo': 'POLI INT 4', 'materia': 'Matemática 1',
         'consigna': 'Ejercicios de Sistema métrico decimal. Completar pendientes de aritmética.',
         'temas': ['sistema-metrico']},
        {'dia': 'mie', 'turno': 'TT', 'grupo': 'POLI INT 8', 'materia': 'Matemática 1',
         'consigna': 'Teoría de Operaciones fundamentales. Ejemplos.',
         'temas': ['operaciones']},
        {'dia': 'jue', 'turno': 'TT', 'grupo': 'POLI INT 1', 'materia': 'Matemática 1',
         'consigna': 'Terminar ejercicios pendientes del libro Matemáticas esenciales. '
                     'Teoría de Divisibilidad con ejemplos.',
         'temas': ['divisibilidad']},
        {'dia': 'vie', 'turno': 'TM', 'grupo': 'POLI EXT 3', 'materia': 'Analítica',
         'consigna': 'Ejercitario Principia, Capítulo 2: Vectores.',
         'temas': ['vectores']},
    ]},
    {'lunes': '2026-11-30', 'clases': [
        {'dia': 'lun', 'turno': 'TM', 'grupo': 'POLI EXT 3', 'materia': 'Analítica',
         'consigna': 'Ejercitario Principia, Capítulo 2: Vectores.',
         'temas': ['vectores']},
        {'dia': 'lun', 'turno': 'TT', 'grupo': 'POLI INT 6', 'materia': 'Matemática 1',
         'consigna': 'Repaso. Teoría de Divisibilidad, MCD y MCM. Ejemplos.',
         'temas': ['divisibilidad']},
        {'dia': 'mar', 'turno': 'TM', 'grupo': 'POLI INT 8', 'materia': 'Matemática 1',
         'consigna': 'Ejercitario de Divisibilidad, MCD y MCM. Libro Matemáticas esenciales.',
         'temas': ['divisibilidad']},
        {'dia': 'mie', 'turno': 'TM', 'grupo': 'POLI INT 5', 'materia': 'Matemática 1',
         'consigna': 'Continuar el ejercitario de Divisibilidad, MCD y MCM. Consultas y ejercicios.',
         'temas': ['divisibilidad']},
        {'dia': 'jue', 'turno': 'TT', 'grupo': 'POLI INT 7', 'materia': 'Matemática 1',
         'consigna': 'Ejercitario de Fracciones. Libro Matemáticas esenciales.',
         'temas': ['fracciones']},
        {'dia': 'vie', 'turno': 'TM', 'grupo': 'POLI INT 9', 'materia': 'Matemática 1',
         'consigna': 'Terminar los ejercicios pendientes del libro Matemáticas esenciales.',
         'temas': ['numeracion']},
        {'dia': 'vie', 'turno': 'TT', 'grupo': 'POLI INT 4', 'materia': 'Matemática 1',
         'consigna': 'Ejercitario de Ecuaciones.',
         'temas': ['ecuaciones']},
    ]},
    {'lunes': '2026-12-07', 'clases': [
        {'dia': 'mie', 'turno': 'TM', 'grupo': 'POLI INT 3', 'materia': 'Matemática 1',
         'consigna': 'Continuar ejercitario de Ecuaciones. Consultas y ejercicios pendientes.',
         'temas': ['ecuaciones']},
        {'dia': 'mie', 'turno': 'TT', 'grupo': 'POLI INT 6', 'materia': 'Matemática 1',
         'consigna': 'Repaso general de Aritmética. Miscelánea de ejercicios.',
         'temas': ['repaso-aritmetica']},
        {'dia': 'jue', 'turno': 'TT', 'grupo': 'POLI INT 7', 'materia': 'Matemática 1',
         'consigna': 'Test de Aritmética.',
         # el test ya está hecho: la clase sale sola, sin material
         'temas': [], 'sinMaterial': True},
        {'dia': 'vie', 'turno': 'TT', 'grupo': 'POLI INT 1', 'materia': 'Matemática 1',
         'consigna': 'Teoría completa de Introducción al Álgebra. Ejemplos.',
         'temas': ['expresiones']},
    ]},
]
