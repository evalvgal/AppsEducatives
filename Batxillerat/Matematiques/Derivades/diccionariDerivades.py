"""
Model de dades i generador d'exercicis pas a pas per a la Derivació de Funcions.
Inclou tres blocs clarament diferenciats:
- Funcions Nivell Fàcil
- Funcions Nivell Intermig
- Funcions Nivell Difícil

Les potències s'estructuren amb base i exponent perquè la vista gràfica les dibuixi
sempre com a superíndexs elevats reals (sense caràcters Unicode que puguin fallar
a la font del sistema, sense mostrar '^' i sense mostrar divisions com a 'a/b').
"""
import math
import random


def _fraccio(num, den, signe=""):
    """Crea un element de fracció vertical real (mai 'a/b')."""
    return {
        "tipus": "fraccio",
        "signe": signe,
        "num": num,
        "den": den,
    }


def _monomi_elements(coef, grau, es_primer=False, incloure_signe_si_positiu=False):
    """
    Retorna una llista d'elements visuals per a un monomi coef * x^grau,
    amb exponent en superíndex elevat si grau >= 2.
    """
    if coef == 0:
        return []

    es_neg = coef < 0
    abs_c = abs(coef)
    elements = []

    if es_primer:
        if es_neg:
            elements.append({"tipus": "text", "text": "-"})
    else:
        if es_neg:
            elements.append({"tipus": "text", "text": "- "})
        elif incloure_signe_si_positiu:
            elements.append({"tipus": "text", "text": "+ "})

    if grau == 0:
        elements.append({"tipus": "text", "text": str(abs_c)})
    elif grau == 1:
        text_x = "x" if abs_c == 1 else f"{abs_c}x"
        elements.append({"tipus": "text", "text": text_x})
    else:
        base_txt = "x" if abs_c == 1 else f"{abs_c}x"
        elements.append({"tipus": "superindex", "base": base_txt, "exp": str(grau)})

    return elements


def _polinomi_elements(coefs):
    """Converteix una llista de coeficients de major a menor grau en elements visuals."""
    grau_max = len(coefs) - 1
    elements = []
    for idx, c in enumerate(coefs):
        if c == 0:
            continue
        grau = grau_max - idx
        elements.extend(
            _monomi_elements(
                c,
                grau,
                es_primer=(len(elements) == 0),
                incloure_signe_si_positiu=(len(elements) > 0),
            )
        )
    if not elements:
        return [{"tipus": "text", "text": "0"}]
    return elements


def _derivar_polinomi_coefs(coefs):
    """Retorna la llista de coeficients de la derivada d'un polinomi."""
    grau_max = len(coefs) - 1
    if grau_max == 0:
        return [0]
    deriv = []
    for idx in range(grau_max):
        grau = grau_max - idx
        deriv.append(coefs[idx] * grau)
    return deriv


def _simplificar_fraccio_entera(num, den):
    """Simplifica num/den i retorna (num_simp, den_simp, signe_str)."""
    if num == 0:
        return 0, 1, ""
    signe = "-" if (num < 0) ^ (den < 0) else ""
    a, b = abs(num), abs(den)
    g = math.gcd(a, b)
    return a // g, b // g, signe


def _potencia_x_element(exp):
    """Retorna un element per a x^exp amb superíndex elevat."""
    if exp == 0:
        return {"tipus": "text", "text": "1"}
    if exp == 1:
        return {"tipus": "text", "text": "x"}
    return {"tipus": "superindex", "base": "x", "exp": str(exp)}


# ==============================================================================
# Funcions Nivell Fàcil
# ==============================================================================
def _generar_facil_constant(ultima_id):
    k = random.choice([2, 3, 4, 5, 7, 8, 9, -3, -4, -6])
    ex_id = f"FACIL_CONST:{k}"
    if ex_id == ultima_id:
        return None
    f_elems = [{"tipus": "text", "text": f"f(x) = {k}"}]
    return {
        "id": ex_id,
        "nivell": "facil",
        "titol_nivell": "Derivades · Nivell Fàcil",
        "funcio_elements": f_elems,
        "solucio_elements": [{"tipus": "text", "text": "f'(x) = 0"}],
        "passos": [
            {
                "titol": "1. Identifiquem el tipus de funció",
                "explicacio": (
                    f"La funció f(x) = {k} és una funció constant: el seu valor no canvia "
                    "encara que canviï la x."
                ),
                "pissarra": [
                    [{"tipus": "text", "text": f"f(x) = {k}", "destacat": True}],
                    [{"tipus": "text", "text": f"Funció constant (k = {k})"}],
                ],
                "detall": [{"tipus": "text", "text": "Regla: la derivada d'una constant sempre és 0."}],
            },
            {
                "titol": "2. Apliquem la regla de derivació",
                "explicacio": (
                    "Com que no hi ha cap canvi quan varia x, la taxa de variació és zero. "
                    "Per tant, f'(x) = 0."
                ),
                "pissarra": [
                    [{"tipus": "text", "text": f"f(x) = {k}"}],
                    [{"tipus": "text", "text": "f'(x) = 0", "destacat": True, "color": "verd"}],
                ],
                "detall": [{"tipus": "text", "text": "Resultat final: f'(x) = 0"}],
            },
        ],
    }


def _generar_facil_lineal(ultima_id):
    a = random.choice([2, 3, 4, 5, 6, 7, -2, -3, -5])
    b = random.choice([0, 1, 2, 3, 4, 5, -1, -2, -4, 7])
    ex_id = f"FACIL_LIN:{a}:{b}"
    if ex_id == ultima_id:
        return None

    f_elems = [{"tipus": "text", "text": "f(x) ="}] + _polinomi_elements([a, b])
    terme_x = _monomi_elements(a, 1, es_primer=True)
    return {
        "id": ex_id,
        "nivell": "facil",
        "titol_nivell": "Derivades · Nivell Fàcil",
        "funcio_elements": f_elems,
        "solucio_elements": [{"tipus": "text", "text": f"f'(x) = {a}"}],
        "passos": [
            {
                "titol": "1. Separem els termes de la funció",
                "explicacio": (
                    "Derivem cada terme per separat: el terme lineal en x i el terme independent "
                    "(si n'hi ha)."
                ),
                "pissarra": [
                    f_elems,
                    [{"tipus": "text", "text": "Terme en x:"}] + terme_x,
                    [{"tipus": "text", "text": f"Terme independent: {b}"}],
                ],
                "detall": [{"tipus": "text", "text": "Recorda: la derivada de x és 1, i la d'un nombre sol és 0."}],
            },
            {
                "titol": "2. Calculem la derivada de cada terme",
                "explicacio": (
                    f"La derivada del terme en x és {a}, i la derivada de {b} és 0. "
                    f"Sumant-ho obtenim f'(x) = {a}."
                ),
                "pissarra": [
                    f_elems,
                    [{"tipus": "text", "text": f"f'(x) = {a}", "destacat": True, "color": "verd"}],
                ],
                "detall": [{"tipus": "text", "text": f"Derivada: f'(x) = {a}"}],
            },
        ],
    }


def _generar_facil_potencia(ultima_id):
    n = random.choice([2, 3, 4, 5])
    coef = random.choice([1, 1, 2, 3, 4, -2, -3])
    ex_id = f"FACIL_POT:{coef}:{n}"
    if ex_id == ultima_id:
        return None

    f_elems = [{"tipus": "text", "text": "f(x) ="}] + _monomi_elements(coef, n, es_primer=True)
    nou_coef = coef * n
    nou_grau = n - 1
    deriv_elems = [{"tipus": "text", "text": "f'(x) =", "color": "verd"}] + _monomi_elements(
        nou_coef, nou_grau, es_primer=True
    )
    for el in deriv_elems:
        el["color"] = "verd"

    return {
        "id": ex_id,
        "nivell": "facil",
        "titol_nivell": "Derivades · Nivell Fàcil",
        "funcio_elements": f_elems,
        "solucio_elements": deriv_elems,
        "passos": [
            {
                "titol": "1. Baixem l'exponent davant a multiplicar",
                "explicacio": (
                    f"En una potència amb exponent {n}, baixem l'{n} davant "
                    "per multiplicar-lo pel coeficient."
                ),
                "pissarra": [
                    f_elems,
                    [{"tipus": "text", "text": f"Exponent: {n}  ·  Coeficient: {coef}"}],
                ],
                "detall": [{"tipus": "text", "text": f"Multiplicació de coeficients: {coef} · {n} = {nou_coef}"}],
            },
            {
                "titol": "2. Restem 1 a l'exponent de la x",
                "explicacio": (
                    f"Restem 1 a l'exponent {n}, de manera que el nou exponent és {n} - 1 = {nou_grau}."
                ),
                "pissarra": [
                    f_elems,
                    [{"tipus": "text", "text": f"Nou exponent: {n} - 1 = {nou_grau}"}],
                    deriv_elems,
                ],
                "detall": [{"tipus": "text", "text": "Resultat:"}] + deriv_elems,
            },
        ],
    }


def _generar_facil_polinomi_curt(ultima_id):
    c2 = random.choice([1, 2, 3, -2])
    c1 = random.choice([2, 3, 4, 5, -3, -4])
    c0 = random.choice([1, 2, 3, 5, 7, -4, -6])
    coefs = [c2, c1, c0]
    ex_id = f"FACIL_POL:{coefs}"
    if ex_id == ultima_id:
        return None

    f_elems = [{"tipus": "text", "text": "f(x) ="}] + _polinomi_elements(coefs)
    d_coefs = _derivar_polinomi_coefs(coefs)
    d_elems = [{"tipus": "text", "text": "f'(x) =", "color": "verd"}] + _polinomi_elements(d_coefs)
    for el in d_elems:
        el["color"] = "verd"

    return {
        "id": ex_id,
        "nivell": "facil",
        "titol_nivell": "Derivades · Nivell Fàcil",
        "funcio_elements": f_elems,
        "solucio_elements": d_elems,
        "passos": [
            {
                "titol": "1. Derivem terme a terme",
                "explicacio": (
                    "La derivada d'una suma o resta de termes és la suma o resta de les derivades "
                    "de cada terme per separat."
                ),
                "pissarra": [
                    f_elems,
                    [{"tipus": "text", "text": "1r terme:"}] + _monomi_elements(c2, 2, es_primer=True),
                    [{"tipus": "text", "text": "2n terme:"}] + _monomi_elements(c1, 1, es_primer=True),
                    [{"tipus": "text", "text": f"3r terme: {c0}"}],
                ],
                "detall": [{"tipus": "text", "text": "Apliquem la regla de la potència a cada monomi."}],
            },
            {
                "titol": "2. Agrupem les derivades obtingudes",
                "explicacio": (
                    f"Apliquem la regla a cada terme (recordant que la constant {c0} té derivada 0) "
                    "i unim els resultats."
                ),
                "pissarra": [
                    f_elems,
                    d_elems,
                ],
                "detall": [{"tipus": "text", "text": "Funció derivada:"}] + d_elems,
            },
        ],
    }


def generar_derivada_facil(ultima_id=None):
    """Genera una funció del Nivell Fàcil amb resolució pas a pas."""
    generadors = [
        _generar_facil_constant,
        _generar_facil_lineal,
        _generar_facil_potencia,
        _generar_facil_polinomi_curt,
    ]
    if ultima_id is None:
        return _generar_facil_potencia(None)

    for _ in range(200):
        fn = random.choice(generadors)
        exercici = fn(ultima_id)
        if exercici is not None:
            return exercici

    return _generar_facil_potencia(None)


# ==============================================================================
# Funcions Nivell Intermig
# ==============================================================================
def _generar_intermig_polinomi_grau3(ultima_id):
    c3 = random.choice([1, 2, 3, -2, -3])
    c2 = random.choice([2, 3, 4, 5, -4, -5])
    c1 = random.choice([1, 2, 3, 6, -3, -7])
    c0 = random.choice([2, 4, 6, 8, -5, -9])
    coefs = [c3, c2, c1, c0]
    ex_id = f"INT_POL3:{coefs}"
    if ex_id == ultima_id:
        return None

    f_elems = [{"tipus": "text", "text": "f(x) ="}] + _polinomi_elements(coefs)
    d_coefs = _derivar_polinomi_coefs(coefs)
    d_elems = [{"tipus": "text", "text": "f'(x) =", "color": "verd"}] + _polinomi_elements(d_coefs)
    for el in d_elems:
        el["color"] = "verd"

    return {
        "id": ex_id,
        "nivell": "intermig",
        "titol_nivell": "Derivades · Nivell Intermig",
        "funcio_elements": f_elems,
        "solucio_elements": d_elems,
        "passos": [
            {
                "titol": "1. Identifiquem els graus i coeficients de cada terme",
                "explicacio": (
                    "Tenim un polinomi de grau 3. Baixarem l'exponent de cada terme a multiplicar "
                    "pel coeficient corresponent i restarem 1 al grau."
                ),
                "pissarra": [
                    f_elems,
                    [{"tipus": "text", "text": f"Grau 3: {c3}·3 = {3*c3}  |  Grau 2: {c2}·2 = {2*c2}  |  Grau 1: {c1}·1 = {c1}"}],
                ],
                "detall": [{"tipus": "text", "text": f"El terme independent ({c0}) té derivada igual a 0."}],
            },
            {
                "titol": "2. Escrivim la funció derivada simplificada",
                "explicacio": (
                    "Enllacem els nous termes en ordre decreixent de grau per obtenir f'(x)."
                ),
                "pissarra": [
                    f_elems,
                    d_elems,
                ],
                "detall": [{"tipus": "text", "text": "Derivada:"}] + d_elems,
            },
        ],
    }


def _generar_intermig_fraccio_polinomi(ultima_id):
    """f(x) = x^n / k -> f'(x) = (n/k) * x^(n-1) en fracció vertical i superíndex elevat."""
    n = random.choice([2, 3, 4])
    k = random.choice([2, 3, 4, 5, 6])
    ex_id = f"INT_FRAC_POL:{n}:{k}"
    if ex_id == ultima_id:
        return None

    x_n = _potencia_x_element(n)
    x_n1 = _potencia_x_element(n - 1)
    num_s, den_s, signe_s = _simplificar_fraccio_entera(n, k)

    f_elems = [
        {"tipus": "text", "text": "f(x) ="},
        _fraccio([x_n], [{"tipus": "text", "text": str(k)}]),
    ]

    if den_s == 1:
        sol_elems = [{"tipus": "text", "text": "f'(x) =", "color": "verd"}] + _monomi_elements(
            -num_s if signe_s == "-" else num_s, n - 1, es_primer=True
        )
        for el in sol_elems:
            el["color"] = "verd"
    else:
        num_parte = [{"tipus": "text", "text": str(num_s)}]
        if n - 1 > 0:
            num_parte.append(x_n1)
        sol_elems = [
            {"tipus": "text", "text": "f'(x) =", "color": "verd"},
            _fraccio(num_parte, [{"tipus": "text", "text": str(den_s)}], signe=signe_s),
        ]

    return {
        "id": ex_id,
        "nivell": "intermig",
        "titol_nivell": "Derivades · Nivell Intermig",
        "funcio_elements": f_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Separem el coeficient fraccional de la potència",
                "explicacio": (
                    f"Dividir la potència entre {k} equival a multiplicar-la per la fracció constant."
                ),
                "pissarra": [
                    f_elems,
                    [
                        {"tipus": "text", "text": "Equival a:"},
                        _fraccio([{"tipus": "text", "text": "1"}], [{"tipus": "text", "text": str(k)}]),
                        {"tipus": "text", "text": "·"},
                        x_n,
                    ],
                ],
                "detall": [
                    {"tipus": "text", "text": "Factor constant:"},
                    _fraccio([{"tipus": "text", "text": "1"}], [{"tipus": "text", "text": str(k)}]),
                ],
            },
            {
                "titol": "2. Apliquem la regla de la potència i simplifiquem",
                "explicacio": (
                    f"Baixem l'exponent {n} i restem 1 a l'exponent de la x (queda {n - 1}). "
                    "Simplifiquem la fracció resultant si és possible."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Derivada simplificada:"}] + sol_elems,
            },
        ],
    }


def _generar_intermig_potencia_negativa(ultima_id):
    """f(x) = k / x^n -> f'(x) = -(k*n) / x^(n+1) en fracció vertical i superíndex."""
    k = random.choice([1, 2, 3, 4, 5])
    n = random.choice([1, 2, 3])
    ex_id = f"INT_INV:{k}:{n}"
    if ex_id == ultima_id:
        return None

    x_den_n = _potencia_x_element(n)
    x_den_n1 = _potencia_x_element(n + 1)
    num_deriv = k * n

    f_elems = [
        {"tipus": "text", "text": "f(x) ="},
        _fraccio([{"tipus": "text", "text": str(k)}], [x_den_n]),
    ]

    sol_elems = [
        {"tipus": "text", "text": "f'(x) =", "color": "verd"},
        _fraccio([{"tipus": "text", "text": str(num_deriv)}], [x_den_n1], signe="-"),
    ]

    return {
        "id": ex_id,
        "nivell": "intermig",
        "titol_nivell": "Derivades · Nivell Intermig",
        "funcio_elements": f_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Expressem la fracció com a potència d'exponent negatiu",
                "explicacio": (
                    "Quan la potència de x està al denominador, podem escriure-la amb exponent negatiu "
                    "per aplicar la regla de la potència fàcilment."
                ),
                "pissarra": [
                    f_elems,
                    [
                        {"tipus": "text", "text": f"f(x) = {k}·"},
                        {"tipus": "superindex", "base": "x", "exp": f"-{n}"},
                    ],
                ],
                "detall": [{"tipus": "text", "text": f"Baixem l'exponent -{n} i restem 1: queda exponent -({n + 1})."}],
            },
            {
                "titol": "2. Tornem a escriure el resultat en forma de fracció",
                "explicacio": (
                    "Passem la potència d'exponent negatiu al denominador perquè quedi en forma "
                    "de fracció vertical neta."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Resultat final:"}] + sol_elems,
            },
        ],
    }


def _generar_intermig_arrel_simple(ultima_id):
    """f(x) = √x -> f'(x) = 1 / (2√x)."""
    ex_id = "INT_ARREL_X"
    if ex_id == ultima_id:
        return None

    sol_elems = [
        {"tipus": "text", "text": "f'(x) =", "color": "verd"},
        _fraccio([{"tipus": "text", "text": "1"}], [{"tipus": "text", "text": "2√x"}]),
    ]

    return {
        "id": ex_id,
        "nivell": "intermig",
        "titol_nivell": "Derivades · Nivell Intermig",
        "funcio_elements": [{"tipus": "text", "text": "f(x) = √x"}],
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Recordem la regla directa de l'arrel quadrada",
                "explicacio": (
                    "La derivada de √x és sempre una fracció amb 1 al numerador i el doble de "
                    "l'arrel (2√x) al denominador."
                ),
                "pissarra": [
                    [{"tipus": "text", "text": "f(x) = √x", "destacat": True}],
                    sol_elems,
                ],
                "detall": [
                    {"tipus": "text", "text": "Fórmula directa:"},
                    _fraccio([{"tipus": "text", "text": "1"}], [{"tipus": "text", "text": "2√x"}]),
                ],
            },
            {
                "titol": "2. Verifiquem el resultat",
                "explicacio": (
                    "En forma de fracció vertical, el numerador és 1 i el denominador és 2√x."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Derivada de √x:"}] + sol_elems,
            },
        ],
    }


def generar_derivada_intermig(ultima_id=None):
    """Genera una funció del Nivell Intermig amb resolució pas a pas."""
    generadors = [
        _generar_intermig_polinomi_grau3,
        _generar_intermig_fraccio_polinomi,
        _generar_intermig_potencia_negativa,
        _generar_intermig_arrel_simple,
    ]
    if ultima_id is None:
        return _generar_intermig_polinomi_grau3(None)

    for _ in range(200):
        fn = random.choice(generadors)
        exercici = fn(ultima_id)
        if exercici is not None:
            return exercici

    return _generar_intermig_polinomi_grau3(None)


# ==============================================================================
# Funcions Nivell Difícil
# ==============================================================================
def _generar_dificil_arrel_composta(ultima_id):
    """f(x) = √(ax + b) -> f'(x) = a / (2√(ax + b)) simplificat."""
    a = random.choice([2, 3, 4, 5, 6])
    b = random.choice([1, 2, 3, 4, 5, -1, -3])
    ex_id = f"DIF_ARREL_COMP:{a}:{b}"
    if ex_id == ultima_id:
        return None

    interior = f"{a}x + {b}" if b >= 0 else f"{a}x - {abs(b)}"
    f_elems = [{"tipus": "text", "text": f"f(x) = √({interior})"}]
    num_s, den_s, signe_s = _simplificar_fraccio_entera(a, 2)

    if den_s == 1:
        sol_elems = [
            {"tipus": "text", "text": "f'(x) =", "color": "verd"},
            _fraccio([{"tipus": "text", "text": str(num_s)}], [{"tipus": "text", "text": f"√({interior})"}], signe=signe_s),
        ]
    else:
        sol_elems = [
            {"tipus": "text", "text": "f'(x) =", "color": "verd"},
            _fraccio([{"tipus": "text", "text": str(num_s)}], [{"tipus": "text", "text": f"2√({interior})"}], signe=signe_s),
        ]

    return {
        "id": ex_id,
        "nivell": "dificil",
        "titol_nivell": "Derivades · Nivell Difícil",
        "funcio_elements": f_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Apliquem la regla de la cadena a l'arrel",
                "explicacio": (
                    f"Tenim una funció composta: l'arrel quadrada exterior i l'interior u(x) = {interior}. "
                    f"Primer derivem l'arrel i després multipliquem per la derivada interior u'(x) = {a}."
                ),
                "pissarra": [
                    f_elems,
                    [{"tipus": "text", "text": f"Interior: {interior}  →  Derivada interior: {a}"}],
                ],
                "detall": [
                    {"tipus": "text", "text": "Abans de simplificar:"},
                    _fraccio([{"tipus": "text", "text": str(a)}], [{"tipus": "text", "text": f"2√({interior})"}]),
                ],
            },
            {
                "titol": "2. Simplifiquem la fracció i obtenim f'(x)",
                "explicacio": (
                    f"Simplifiquem {a} i 2 si tenen divisors comuns per deixar la fracció "
                    "en la seva forma més senzilla."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Resultat final:"}] + sol_elems,
            },
        ],
    }


def _generar_dificil_exponencial(ultima_id):
    """f(x) = e^(ax + b) -> f'(x) = a · e^(ax + b) amb superíndex elevat."""
    a = random.choice([2, 3, 4, 5, -2, -3])
    b = random.choice([1, 2, 3, -1, -4, 0])
    ex_id = f"DIF_EXP:{a}:{b}"
    if ex_id == ultima_id:
        return None

    exp_str = f"{a}x + {b}" if b >= 0 else f"{a}x - {abs(b)}"
    if b == 0:
        exp_str = f"{a}x"

    f_elems = [
        {"tipus": "text", "text": "f(x) ="},
        {"tipus": "superindex", "base": "e", "exp": exp_str},
    ]
    sol_elems = [
        {"tipus": "text", "text": f"f'(x) = {a} ·", "color": "verd"},
        {"tipus": "superindex", "base": "e", "exp": exp_str, "color": "verd"},
    ]

    return {
        "id": ex_id,
        "nivell": "dificil",
        "titol_nivell": "Derivades · Nivell Difícil",
        "funcio_elements": f_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Identifiquem la funció exponencial composta",
                "explicacio": (
                    "La derivada d'una funció exponencial és la mateixa exponencial multiplicada "
                    f"per la derivada de l'exponent, que és {a}."
                ),
                "pissarra": [
                    f_elems,
                    [{"tipus": "text", "text": f"Exponent: {exp_str}  →  Derivada: {a}"}],
                ],
                "detall": [{"tipus": "text", "text": f"Multipliquem per la derivada de l'exponent ({a})."}],
            },
            {
                "titol": "2. Multipliquem per la derivada de l'exponent",
                "explicacio": (
                    f"Col·loquem {a} davant multiplicant l'exponencial per obtenir la derivada completa."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Resultat:"}] + sol_elems,
            },
        ],
    }


def _generar_dificil_logaritme(ultima_id):
    """f(x) = ln(ax + b) -> f'(x) = a / (ax + b)."""
    a = random.choice([2, 3, 4, 5, 7])
    b = random.choice([1, 2, 3, 5, -1, -2])
    ex_id = f"DIF_LN:{a}:{b}"
    if ex_id == ultima_id:
        return None

    interior = f"{a}x + {b}" if b >= 0 else f"{a}x - {abs(b)}"
    f_elems = [{"tipus": "text", "text": f"f(x) = ln({interior})"}]
    sol_elems = [
        {"tipus": "text", "text": "f'(x) =", "color": "verd"},
        _fraccio([{"tipus": "text", "text": str(a)}], [{"tipus": "text", "text": interior}]),
    ]

    return {
        "id": ex_id,
        "nivell": "dificil",
        "titol_nivell": "Derivades · Nivell Difícil",
        "funcio_elements": f_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Apliquem la regla del logaritme neperi compost",
                "explicacio": (
                    "La derivada de ln(u) és una fracció on el numerador és la derivada de l'interior "
                    "i el denominador és el mateix interior."
                ),
                "pissarra": [
                    f_elems,
                    [{"tipus": "text", "text": f"Interior u = {interior}  →  Derivada interior = {a}"}],
                ],
                "detall": [
                    {"tipus": "text", "text": "Estructura:"},
                    _fraccio([{"tipus": "text", "text": "u'"}], [{"tipus": "text", "text": "u"}]),
                ],
            },
            {
                "titol": "2. Construïm la fracció de la derivada",
                "explicacio": (
                    f"Posem {a} al numerador i {interior} al denominador."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Resultat:"}] + sol_elems,
            },
        ],
    }


def _generar_dificil_quocient_simple(ultima_id):
    """f(x) = (ax + b) / (x + c) -> f'(x) = (a*c - b) / (x + c)²."""
    a = random.choice([2, 3, 4])
    b = random.choice([1, 2, 3, -1])
    c = random.choice([1, 2, 3, 4])
    num_deriv = a * c - b
    if num_deriv == 0:
        c += 1
        num_deriv = a * c - b

    ex_id = f"DIF_QUOC:{a}:{b}:{c}"
    if ex_id == ultima_id:
        return None

    num_f = f"{a}x + {b}" if b >= 0 else f"{a}x - {abs(b)}"
    den_f = f"x + {c}"
    den_quadrat_elem = {"tipus": "superindex", "base": f"({den_f})", "exp": "2"}

    f_elems = [
        {"tipus": "text", "text": "f(x) ="},
        _fraccio([{"tipus": "text", "text": num_f}], [{"tipus": "text", "text": den_f}]),
    ]

    sol_elems = [
        {"tipus": "text", "text": "f'(x) =", "color": "verd"},
        _fraccio([{"tipus": "text", "text": str(num_deriv)}], [den_quadrat_elem]),
    ]

    return {
        "id": ex_id,
        "nivell": "dificil",
        "titol_nivell": "Derivades · Nivell Difícil",
        "funcio_elements": f_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Apliquem la regla del quocient",
                "explicacio": (
                    f"Tenim el numerador {num_f} (derivada {a}) i el denominador {den_f} (derivada 1). "
                    f"En operar i simplificar el numerador obtenim {num_deriv}."
                ),
                "pissarra": [
                    f_elems,
                    [{"tipus": "text", "text": f"Numerador simplificat: {num_deriv}"}],
                ],
                "detall": [
                    {"tipus": "text", "text": "Denominador elevat al quadrat:"},
                    den_quadrat_elem,
                ],
            },
            {
                "titol": "2. Escrivim la fracció final de la derivada",
                "explicacio": (
                    "Col·loquem el resultat simplificat del numerador sobre el denominador al quadrat."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Derivada:"}] + sol_elems,
            },
        ],
    }


def generar_derivada_dificil(ultima_id=None):
    """Genera una funció del Nivell Difícil amb resolució pas a pas."""
    generadors = [
        _generar_dificil_arrel_composta,
        _generar_dificil_exponencial,
        _generar_dificil_logaritme,
        _generar_dificil_quocient_simple,
    ]
    if ultima_id is None:
        return _generar_dificil_arrel_composta(None)

    for _ in range(200):
        fn = random.choice(generadors)
        exercici = fn(ultima_id)
        if exercici is not None:
            return exercici

    return _generar_dificil_arrel_composta(None)