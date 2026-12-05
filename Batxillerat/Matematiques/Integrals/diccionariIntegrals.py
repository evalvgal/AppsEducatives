"""
Model de dades i generador d'exercicis pas a pas per a la Integració Indefinida de Funcions.
Inclou tres blocs clarament diferenciats:
- Integrals Nivell Fàcil
- Integrals Nivell Intermig
- Integrals Nivell Difícil

Totes les potències s'estructuren amb base i exponent perquè la vista gràfica les dibuixi
sempre com a superíndexs elevats reals (sense mostrar '^' ni quadrats) i totes les divisions
es representen com a fraccions verticals reals (mai 'a/b').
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


def _simplificar_fraccio_entera(num, den):
    """Simplifica num/den i retorna (num_simp, den_simp, signe_str)."""
    if num == 0:
        return 0, 1, ""
    signe = "-" if (num < 0) ^ (den < 0) else ""
    a, b = abs(num), abs(den)
    g = math.gcd(a, b)
    return a // g, b // g, signe


def _potencia_x_element(exp):
    """Retorna un element visual per a x^exp amb superíndex elevat."""
    if exp == 0:
        return [{"tipus": "text", "text": "1"}]
    if exp == 1:
        return [{"tipus": "text", "text": "x"}]
    return [{"tipus": "superindex", "base": "x", "exp": str(exp)}]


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


def _terme_integral_potencia(coef, grau, es_primer=False, color=None):
    """
    Construeix la primitiva de coef * x^grau, és a dir (coef / (grau + 1)) * x^(grau + 1),
    simplificant la fracció i mostrant-la verticalment si el denominador > 1.
    """
    nou_exp = grau + 1
    num_s, den_s, signe_s = _simplificar_fraccio_entera(coef, nou_exp)
    elements = []

    if es_primer:
        if signe_s == "-":
            elements.append({"tipus": "text", "text": "-"})
    else:
        if signe_s == "-":
            elements.append({"tipus": "text", "text": "- "})
        else:
            elements.append({"tipus": "text", "text": "+ "})

    if den_s == 1:
        if nou_exp == 1:
            txt = "x" if num_s == 1 else f"{num_s}x"
            elements.append({"tipus": "text", "text": txt})
        else:
            base_txt = "x" if num_s == 1 else f"{num_s}x"
            elements.append({"tipus": "superindex", "base": base_txt, "exp": str(nou_exp)})
    else:
        num_elems = _potencia_x_element(nou_exp) if num_s == 1 else (
            [{"tipus": "text", "text": str(num_s)}] + _potencia_x_element(nou_exp)
        )
        elements.append(_fraccio(num_elems, [{"tipus": "text", "text": str(den_s)}]))

    if color:
        for el in elements:
            el["color"] = color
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


# ==============================================================================
# Integrals Nivell Fàcil
# ==============================================================================
def _generar_facil_constant(ultima_id):
    k = random.choice([2, 3, 4, 5, 6, 7, 8, 9, -2, -3, -5, -7])
    ex_id = f"FACIL_CONST:{k}"
    if ex_id == ultima_id:
        return None

    int_elems = [{"tipus": "text", "text": f"∫ {k} dx"}]
    sol_elems = [{"tipus": "text", "text": f"F(x) = {k}x + C", "color": "verd"}]

    return {
        "id": ex_id,
        "nivell": "facil",
        "titol_nivell": "Integrals · Nivell Fàcil",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Identifiquem la constant a integrar",
                "explicacio": (
                    f"Tenim la integral d'una constant k = {k}. La integració és l'operació inversa "
                    "de la derivació: busquem una funció la derivada de la qual sigui {0}.".format(k)
                ),
                "pissarra": [
                    [{"tipus": "text", "text": f"∫ {k} dx", "destacat": True}],
                    [{"tipus": "text", "text": f"Constant: k = {k}"}],
                ],
                "detall": [{"tipus": "text", "text": "Regla bàsica: ∫ k dx = k·x + C"}],
            },
            {
                "titol": "2. Multipliquem per x i afegim la constant C",
                "explicacio": (
                    f"Com que la derivada de {k}x és {k}, la primitiva és {k}x. "
                    "Sempre afegim + C al final per representar totes les constants possibles."
                ),
                "pissarra": [
                    [{"tipus": "text", "text": f"∫ {k} dx = {k}x + C"}],
                    [{"tipus": "text", "text": f"F(x) = {k}x + C", "destacat": True, "color": "verd"}],
                ],
                "detall": [{"tipus": "text", "text": f"Resultat final: F(x) = {k}x + C"}],
            },
        ],
    }


def _generar_facil_potencia_directa(ultima_id):
    n = random.choice([1, 2, 3, 4, 5])
    ex_id = f"FACIL_POT:{n}"
    if ex_id == ultima_id:
        return None

    x_n = _potencia_x_element(n)
    x_n1 = _potencia_x_element(n + 1)
    int_elems = [{"tipus": "text", "text": "∫"}] + x_n + [{"tipus": "text", "text": "dx"}]
    frac_sol = _fraccio(x_n1, [{"tipus": "text", "text": str(n + 1)}])
    sol_elems = [
        {"tipus": "text", "text": "F(x) =", "color": "verd"},
        frac_sol,
        {"tipus": "text", "text": "+ C", "color": "verd"},
    ]

    return {
        "id": ex_id,
        "nivell": "facil",
        "titol_nivell": "Integrals · Nivell Fàcil",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Sumem 1 a l'exponent de la x",
                "explicacio": (
                    f"Per integrar una potència amb exponent {n}, fem el pas contrari a derivar: "
                    f"sumem 1 a l'exponent ({n} + 1 = {n + 1})."
                ),
                "pissarra": [
                    int_elems,
                    [{"tipus": "text", "text": f"Nou exponent: {n} + 1 = {n + 1}"}],
                ],
                "detall": [{"tipus": "text", "text": f"Potència resultant al numerador: exponent {n + 1}"}],
            },
            {
                "titol": "2. Dividim pel nou exponent i sumem C",
                "explicacio": (
                    f"Col·loquem el nou exponent ({n + 1}) al denominador de la fracció "
                    "i afegim la constant d'integració + C."
                ),
                "pissarra": [
                    int_elems,
                    sol_elems,
                ],
                "detall": [{"tipus": "text", "text": "Resultat:"}] + sol_elems,
            },
        ],
    }


def _generar_facil_monomi_exacte(ultima_id):
    """Genera ∫ (k * n) * x^(n-1) dx = k * x^n + C (simplificació exacta)."""
    n = random.choice([2, 3, 4, 5])
    k = random.choice([2, 3, 4, -2, -3])
    coef = k * n
    ex_id = f"FACIL_MON_EX:{coef}:{n - 1}"
    if ex_id == ultima_id:
        return None

    monomi_in = _monomi_elements(coef, n - 1, es_primer=True)
    int_elems = [{"tipus": "text", "text": "∫"}] + monomi_in + [{"tipus": "text", "text": "dx"}]

    x_n = _potencia_x_element(n)
    frac_inter = _fraccio([{"tipus": "text", "text": str(coef)}] + x_n, [{"tipus": "text", "text": str(n)}])
    sol_monomi = _monomi_elements(k, n, es_primer=True)
    for el in sol_monomi:
        el["color"] = "verd"
    sol_elems = [{"tipus": "text", "text": "F(x) =", "color": "verd"}] + sol_monomi + [
        {"tipus": "text", "text": "+ C", "color": "verd"}
    ]

    return {
        "id": ex_id,
        "nivell": "facil",
        "titol_nivell": "Integrals · Nivell Fàcil",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Apliquem la regla de la potència mantenint el coeficient",
                "explicacio": (
                    f"Deixem el coeficient {coef} multiplicant, sumem 1 a l'exponent "
                    f"({n - 1} + 1 = {n}) i dividim per {n}."
                ),
                "pissarra": [
                    int_elems,
                    [{"tipus": "text", "text": "Sense simplificar:"}, frac_inter, {"tipus": "text", "text": "+ C"}],
                ],
                "detall": [{"tipus": "text", "text": f"Divisió de coeficients: {coef} ÷ {n} = {k}"}],
            },
            {
                "titol": "2. Simplifiquem la fracció numèrica",
                "explicacio": (
                    f"Com que {coef} entre {n} dona exacte ({k}), escrivim el resultat "
                    "simplificat i afegim + C."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Primitiva simplificada:"}] + sol_elems,
            },
        ],
    }


def _generar_facil_lineal(ultima_id):
    """Genera ∫ (ax + b) dx."""
    a = random.choice([2, 4, 6, 3, 5, -2, -4])
    b = random.choice([1, 2, 3, 4, 5, -1, -3, -6])
    ex_id = f"FACIL_LIN:{a}:{b}"
    if ex_id == ultima_id:
        return None

    pol_in = _polinomi_elements([a, b])
    int_elems = [{"tipus": "text", "text": "∫ ("}] + pol_in + [{"tipus": "text", "text": ") dx"}]

    t1 = _terme_integral_potencia(a, 1, es_primer=True, color="verd")
    t2 = _terme_integral_potencia(b, 0, es_primer=False, color="verd")
    sol_elems = [{"tipus": "text", "text": "F(x) =", "color": "verd"}] + t1 + t2 + [
        {"tipus": "text", "text": "+ C", "color": "verd"}
    ]

    return {
        "id": ex_id,
        "nivell": "facil",
        "titol_nivell": "Integrals · Nivell Fàcil",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Separem la integral de cada terme",
                "explicacio": (
                    "La integral d'una suma o resta és la suma o resta de les integrals "
                    "de cada terme per separat."
                ),
                "pissarra": [
                    int_elems,
                    [{"tipus": "text", "text": "1r terme:"}] + _monomi_elements(a, 1, es_primer=True),
                    [{"tipus": "text", "text": f"2n terme: {b}"}],
                ],
                "detall": [{"tipus": "text", "text": "Integrem primer el terme amb x i després el nombre sol."}],
            },
            {
                "titol": "2. Integrem cada part, simplifiquem i afegim + C",
                "explicacio": (
                    "Sumem 1 a l'exponent de la x (passa a grau 2 i dividim per 2) i multipliquem "
                    f"la constant {b} per x."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Resultat final:"}] + sol_elems,
            },
        ],
    }


def generar_integral_facil(ultima_id=None):
    """Genera una integral del Nivell Fàcil amb resolució pas a pas."""
    generadors = [
        _generar_facil_constant,
        _generar_facil_potencia_directa,
        _generar_facil_monomi_exacte,
        _generar_facil_lineal,
    ]
    if ultima_id is None:
        return _generar_facil_potencia_directa(None)

    for _ in range(200):
        fn = random.choice(generadors)
        exercici = fn(ultima_id)
        if exercici is not None:
            return exercici

    return _generar_facil_potencia_directa(None)


# ==============================================================================
# Integrals Nivell Intermig
# ==============================================================================
def _generar_intermig_polinomi_grau2(ultima_id):
    """Genera ∫ (ax^2 + bx + c) dx amb simplificació de fraccions."""
    a = random.choice([3, 6, 2, 4, -3, -6])
    b = random.choice([2, 4, 3, 5, -2, -4])
    c = random.choice([1, 3, 4, 5, -2, -7])
    coefs = [a, b, c]
    ex_id = f"INT_POL2:{coefs}"
    if ex_id == ultima_id:
        return None

    pol_in = _polinomi_elements(coefs)
    int_elems = [{"tipus": "text", "text": "∫ ("}] + pol_in + [{"tipus": "text", "text": ") dx"}]

    t2 = _terme_integral_potencia(a, 2, es_primer=True, color="verd")
    t1 = _terme_integral_potencia(b, 1, es_primer=False, color="verd")
    t0 = _terme_integral_potencia(c, 0, es_primer=False, color="verd")
    sol_elems = [{"tipus": "text", "text": "F(x) =", "color": "verd"}] + t2 + t1 + t0 + [
        {"tipus": "text", "text": "+ C", "color": "verd"}
    ]

    return {
        "id": ex_id,
        "nivell": "intermig",
        "titol_nivell": "Integrals · Nivell Intermig",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Apliquem la regla de la potència a cada terme",
                "explicacio": (
                    "Augmentem en 1 l'exponent de cada terme del polinomi: "
                    "el terme de grau 2 passa a grau 3 (dividit per 3), el de grau 1 a grau 2 (dividit per 2) "
                    "i la constant es multiplica per x."
                ),
                "pissarra": [
                    int_elems,
                    [{"tipus": "text", "text": "Nous exponents: 2→3,  1→2,  0→1"}],
                ],
                "detall": [{"tipus": "text", "text": "Simplifiquem cada fracció numèrica si té divisors comuns."}],
            },
            {
                "titol": "2. Escrivim la primitiva simplificada + C",
                "explicacio": (
                    "Ajuntem tots els termes simplificats i afegim la constant d'integració + C."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Primitiva:"}] + sol_elems,
            },
        ],
    }


def _generar_intermig_logaritme_simple(ultima_id):
    """Genera ∫ (k / x) dx = k · ln|x| + C."""
    k = random.choice([1, 2, 3, 4, 5, 7, -2, -3, -4])
    ex_id = f"INT_LN_X:{k}"
    if ex_id == ultima_id:
        return None

    frac_in = _fraccio([{"tipus": "text", "text": str(abs(k))}], [{"tipus": "text", "text": "x"}],
                       signe="-" if k < 0 else "")
    int_elems = [{"tipus": "text", "text": "∫"}, frac_in, {"tipus": "text", "text": "dx"}]

    if k == 1:
        sol_txt = "F(x) = ln|x| + C"
    elif k == -1:
        sol_txt = "F(x) = -ln|x| + C"
    else:
        sol_txt = f"F(x) = {k}·ln|x| + C"

    sol_elems = [{"tipus": "text", "text": sol_txt, "color": "verd"}]

    return {
        "id": ex_id,
        "nivell": "intermig",
        "titol_nivell": "Integrals · Nivell Intermig",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Identifiquem el cas especial d'exponent -1",
                "explicacio": (
                    "Si intentéssim aplicar la regla de la potència a x al denominador (exponent -1), "
                    "dividiríem per -1 + 1 = 0, que no es pot! Aquesta integral és immediata: és el logaritme neperi."
                ),
                "pissarra": [
                    int_elems,
                    [
                        {"tipus": "text", "text": f"{k} · ∫"},
                        _fraccio([{"tipus": "text", "text": "1"}], [{"tipus": "text", "text": "x"}]),
                        {"tipus": "text", "text": "dx"},
                    ],
                ],
                "detall": [
                    {"tipus": "text", "text": "Integral immediata:"},
                    _fraccio([{"tipus": "text", "text": "1"}], [{"tipus": "text", "text": "x"}]),
                    {"tipus": "text", "text": "→ ln|x|"},
                ],
            },
            {
                "titol": "2. Multipliquem pel coeficient constant i sumem C",
                "explicacio": (
                    f"Traiem la constant {k} fora de la integral, escrivim ln|x| (amb valor absolut) "
                    "i afegim + C."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": f"Resultat: {sol_txt}"}],
            },
        ],
    }


def _generar_intermig_potencia_denominador(ultima_id):
    """Genera ∫ (k / x^n) dx amb n >= 2 -> -k / ((n-1) * x^(n-1)) + C."""
    n = random.choice([2, 3, 4])
    m = n - 1
    mult = random.choice([1, 2, 3])
    k = mult * m
    ex_id = f"INT_INV_N:{k}:{n}"
    if ex_id == ultima_id:
        return None

    x_n = _potencia_x_element(n)
    x_m = _potencia_x_element(m)
    int_elems = [
        {"tipus": "text", "text": "∫"},
        _fraccio([{"tipus": "text", "text": str(k)}], x_n),
        {"tipus": "text", "text": "dx"},
    ]

    sol_elems = [
        {"tipus": "text", "text": "F(x) =", "color": "verd"},
        _fraccio([{"tipus": "text", "text": str(mult)}], x_m, signe="-"),
        {"tipus": "text", "text": "+ C", "color": "verd"},
    ]

    return {
        "id": ex_id,
        "nivell": "intermig",
        "titol_nivell": "Integrals · Nivell Intermig",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Passem la potència al numerador amb exponent negatiu",
                "explicacio": (
                    f"Com que la x està elevada a {n} al denominador, la pugem al numerador "
                    f"canviant el signe de l'exponent (-{n}) per aplicar la regla de la potència."
                ),
                "pissarra": [
                    int_elems,
                    [
                        {"tipus": "text", "text": f"= ∫ {k}·"},
                        {"tipus": "superindex", "base": "x", "exp": f"-{n}"},
                        {"tipus": "text", "text": "dx"},
                    ],
                ],
                "detall": [{"tipus": "text", "text": f"Nou exponent: -{n} + 1 = -{m}"}],
            },
            {
                "titol": "2. Dividim pel nou exponent i tornem al denominador",
                "explicacio": (
                    f"Dividim {k} entre -{m} (dona -{mult}) i tornem a baixar la potència "
                    f"amb exponent positiu ({m}) al denominador."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Primitiva:"}] + sol_elems,
            },
        ],
    }


def _generar_intermig_exponencial_lineal(ultima_id):
    """Genera ∫ e^(ax) dx = (1/a) * e^(ax) + C."""
    a = random.choice([2, 3, 4, 5, -2, -3])
    ex_id = f"INT_EXP_AX:{a}"
    if ex_id == ultima_id:
        return None

    exp_str = f"{a}x"
    int_elems = [
        {"tipus": "text", "text": "∫"},
        {"tipus": "superindex", "base": "e", "exp": exp_str},
        {"tipus": "text", "text": "dx"},
    ]

    num_s, den_s, signe_s = _simplificar_fraccio_entera(1, a)
    sol_elems = [
        {"tipus": "text", "text": "F(x) =", "color": "verd"},
        _fraccio([{"tipus": "text", "text": str(num_s)}], [{"tipus": "text", "text": str(den_s)}], signe=signe_s),
        {"tipus": "text", "text": "·", "color": "verd"},
        {"tipus": "superindex", "base": "e", "exp": exp_str, "color": "verd"},
        {"tipus": "text", "text": "+ C", "color": "verd"},
    ]

    return {
        "id": ex_id,
        "nivell": "intermig",
        "titol_nivell": "Integrals · Nivell Intermig",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Identifiquem la derivada de l'exponent",
                "explicacio": (
                    f"En derivar l'exponencial multiplicaríem per la derivada de l'exponent ({a}). "
                    f"Per tant, en integrar fem l'operació inversa: dividim per {a}."
                ),
                "pissarra": [
                    int_elems,
                    [{"tipus": "text", "text": f"Exponent: {exp_str}  →  Derivada: {a}"}],
                ],
                "detall": [
                    {"tipus": "text", "text": "Factor invers que surt davant:"},
                    _fraccio([{"tipus": "text", "text": str(num_s)}], [{"tipus": "text", "text": str(den_s)}],
                             signe=signe_s),
                ],
            },
            {
                "titol": "2. Escrivim la primitiva exponencial + C",
                "explicacio": (
                    "Mantenim la mateixa exponencial multiplicada per la fracció inversa "
                    "i afegim la constant + C."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Resultat:"}] + sol_elems,
            },
        ],
    }


def generar_integral_intermig(ultima_id=None):
    """Genera una integral del Nivell Intermig amb resolució pas a pas."""
    generadors = [
        _generar_intermig_polinomi_grau2,
        _generar_intermig_logaritme_simple,
        _generar_intermig_potencia_denominador,
        _generar_intermig_exponencial_lineal,
    ]
    if ultima_id is None:
        return _generar_intermig_polinomi_grau2(None)

    for _ in range(200):
        fn = random.choice(generadors)
        exercici = fn(ultima_id)
        if exercici is not None:
            return exercici

    return _generar_intermig_polinomi_grau2(None)


# ==============================================================================
# Integrals Nivell Difícil
# ==============================================================================
def _generar_dificil_logaritme_compost(ultima_id):
    """Genera ∫ k / (ax + b) dx = (k/a) * ln|ax + b| + C."""
    a = random.choice([2, 3, 4, 5])
    b = random.choice([1, 2, 3, 5, -1, -2, -4])
    k = random.choice([1, 2, 3, 4, 5, 6])
    ex_id = f"DIF_LN_COMP:{k}:{a}:{b}"
    if ex_id == ultima_id:
        return None

    den_str = f"{a}x + {b}" if b >= 0 else f"{a}x - {abs(b)}"
    int_elems = [
        {"tipus": "text", "text": "∫"},
        _fraccio([{"tipus": "text", "text": str(k)}], [{"tipus": "text", "text": den_str}]),
        {"tipus": "text", "text": "dx"},
    ]

    num_s, den_s, signe_s = _simplificar_fraccio_entera(k, a)
    if den_s == 1:
        coef_ln = f"{num_s}·" if num_s != 1 else ""
        sol_elems = [{"tipus": "text", "text": f"F(x) = {signe_s}{coef_ln}ln|{den_str}| + C", "color": "verd"}]
    else:
        sol_elems = [
            {"tipus": "text", "text": "F(x) =", "color": "verd"},
            _fraccio([{"tipus": "text", "text": str(num_s)}], [{"tipus": "text", "text": str(den_s)}], signe=signe_s),
            {"tipus": "text", "text": f"· ln|{den_str}| + C", "color": "verd"},
        ]

    return {
        "id": ex_id,
        "nivell": "dificil",
        "titol_nivell": "Integrals · Nivell Difícil",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Ajustem la derivada del denominador al numerador",
                "explicacio": (
                    f"La derivada del denominador u(x) = {den_str} és {a}. "
                    f"Traiem la constant {k} fora i dividim per {a} per tenir la forma ∫ (u'/u) dx."
                ),
                "pissarra": [
                    int_elems,
                    [
                        {"tipus": "text", "text": "Coeficient ajustat:"},
                        _fraccio([{"tipus": "text", "text": str(k)}], [{"tipus": "text", "text": str(a)}]),
                        {"tipus": "text", "text": "· ∫"},
                        _fraccio([{"tipus": "text", "text": str(a)}], [{"tipus": "text", "text": den_str}]),
                        {"tipus": "text", "text": "dx"},
                    ],
                ],
                "detall": [
                    {"tipus": "text", "text": "Fórmula logarítmica:"},
                    _fraccio([{"tipus": "text", "text": "u'"}], [{"tipus": "text", "text": "u"}]),
                    {"tipus": "text", "text": "→ ln|u|"},
                ],
            },
            {
                "titol": "2. Simplifiquem la fracció i escrivim ln|ax + b| + C",
                "explicacio": (
                    f"Simplifiquem {k}/{a} si és possible i substituïm la integral pel logaritme "
                    f"neperi del valor absolut del denominador: ln|{den_str}|."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Resultat final:"}] + sol_elems,
            },
        ],
    }


def _generar_dificil_substitucio_potencia(ultima_id):
    """Genera ∫ (ax + b)^n dx = (ax + b)^(n+1) / (a * (n+1)) + C."""
    a = random.choice([2, 3, 4])
    b = random.choice([1, 2, 3, -1, -2])
    n = random.choice([2, 3, 4])
    ex_id = f"DIF_SUB_POT:{a}:{b}:{n}"
    if ex_id == ultima_id:
        return None

    base_str = f"({a}x + {b})" if b >= 0 else f"({a}x - {abs(b)})"
    nou_exp = n + 1
    den_total = a * nou_exp

    int_elems = [
        {"tipus": "text", "text": "∫"},
        {"tipus": "superindex", "base": base_str, "exp": str(n)},
        {"tipus": "text", "text": "dx"},
    ]

    num_pot = {"tipus": "superindex", "base": base_str, "exp": str(nou_exp)}
    sol_elems = [
        {"tipus": "text", "text": "F(x) =", "color": "verd"},
        _fraccio([num_pot], [{"tipus": "text", "text": str(den_total)}]),
        {"tipus": "text", "text": "+ C", "color": "verd"},
    ]

    return {
        "id": ex_id,
        "nivell": "dificil",
        "titol_nivell": "Integrals · Nivell Difícil",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Apliquem la regla de la potència composta",
                "explicacio": (
                    f"Tenim una potència d'exponent {n} sobre una expressió lineal. "
                    f"Sumem 1 a l'exponent ({n} + 1 = {nou_exp}) i dividim tant pel nou exponent ({nou_exp}) "
                    f"com per la derivada interior ({a})."
                ),
                "pissarra": [
                    int_elems,
                    [{"tipus": "text", "text": f"Nou exponent: {nou_exp}  ·  Derivada interior: {a}"}],
                ],
                "detall": [{"tipus": "text", "text": f"Denominador resultant: {a} · {nou_exp} = {den_total}"}],
            },
            {
                "titol": "2. Construïm la fracció amb el superíndex elevat + C",
                "explicacio": (
                    f"Posem el binomi elevat a {nou_exp} al numerador i {den_total} al denominador, "
                    "i afegim la constant d'integració + C."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Primitiva:"}] + sol_elems,
            },
        ],
    }


def _generar_dificil_exponencial_quadratica(ultima_id):
    """Genera ∫ k * x * e^(a * x^2) dx = (k / (2a)) * e^(a * x^2) + C."""
    a = random.choice([1, 2, 3])
    mult = random.choice([1, 2, 3])
    k = mult * (2 * a)
    ex_id = f"DIF_EXP_QUAD:{k}:{a}"
    if ex_id == ultima_id:
        return None

    exp_txt = "x²" if a == 1 else f"{a}x²"
    int_elems = [
        {"tipus": "text", "text": f"∫ {k}x ·"},
        {"tipus": "superindex", "base": "e", "exp": exp_txt},
        {"tipus": "text", "text": "dx"},
    ]

    coef_sol = "" if mult == 1 else f"{mult} · "
    sol_elems = [
        {"tipus": "text", "text": f"F(x) = {coef_sol}", "color": "verd"},
        {"tipus": "superindex", "base": "e", "exp": exp_txt, "color": "verd"},
        {"tipus": "text", "text": "+ C", "color": "verd"},
    ]

    return {
        "id": ex_id,
        "nivell": "dificil",
        "titol_nivell": "Integrals · Nivell Difícil",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Comprovem la derivada de l'exponent",
                "explicacio": (
                    f"L'exponent és u = {exp_txt}, i la seva derivada és u' = {2 * a}x. "
                    f"Al davant tenim {k}x, que és exactament {mult} vegades la derivada de l'exponent."
                ),
                "pissarra": [
                    int_elems,
                    [{"tipus": "text", "text": f"Derivada exponent: {2 * a}x  |  Factor sobrant: {k} ÷ {2 * a} = {mult}"}],
                ],
                "detall": [{"tipus": "text", "text": "Regla composta: ∫ u' · e^u dx = e^u + C"}],
            },
            {
                "titol": "2. Escrivim la primitiva exponencial + C",
                "explicacio": (
                    "Un cop identificada l'estructura u' · e^u, la integral és directa: "
                    "la mateixa exponencial multiplicada pel factor constant i + C."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Resultat final:"}] + sol_elems,
            },
        ],
    }


def _generar_dificil_divisio_polinomica(ultima_id):
    """Genera ∫ (a*x^2 + b*x + c) / x dx = ∫ (a*x + b + c/x) dx."""
    a = random.choice([2, 4, 6])
    b = random.choice([3, 5, -2, -4])
    c = random.choice([2, 3, 5, -3])
    ex_id = f"DIF_DIV_X:{a}:{b}:{c}"
    if ex_id == ultima_id:
        return None

    num_pol = _polinomi_elements([a, b, c])
    int_elems = [
        {"tipus": "text", "text": "∫"},
        _fraccio(num_pol, [{"tipus": "text", "text": "x"}]),
        {"tipus": "text", "text": "dx"},
    ]

    t1 = _terme_integral_potencia(a, 1, es_primer=True, color="verd")
    t2 = _terme_integral_potencia(b, 0, es_primer=False, color="verd")
    signe_ln = "+ " if c > 0 else "- "
    t3 = [{"tipus": "text", "text": f"{signe_ln}{abs(c)}·ln|x|", "color": "verd"}]

    sol_elems = [{"tipus": "text", "text": "F(x) =", "color": "verd"}] + t1 + t2 + t3 + [
        {"tipus": "text", "text": "+ C", "color": "verd"}
    ]

    return {
        "id": ex_id,
        "nivell": "dificil",
        "titol_nivell": "Integrals · Nivell Difícil",
        "integral_elements": int_elems,
        "solucio_elements": sol_elems,
        "passos": [
            {
                "titol": "1. Descomponem la fracció dividint cada terme entre x",
                "explicacio": (
                    "Abans d'integrar un quocient amb un monomi al denominador, separem la fracció "
                    "en tres sumands senzills dividint cada terme del numerador per x."
                ),
                "pissarra": [
                    int_elems,
                    [
                        {"tipus": "text", "text": "= ∫ ("},
                    ] + _polinomi_elements([a, b]) + [
                        {"tipus": "text", "text": "+ " if c > 0 else "- "},
                        _fraccio([{"tipus": "text", "text": str(abs(c))}], [{"tipus": "text", "text": "x"}]),
                        {"tipus": "text", "text": ") dx"},
                    ],
                ],
                "detall": [{"tipus": "text", "text": "Ara tenim dos termes polinòmics i una fracció logarítmica."}],
            },
            {
                "titol": "2. Integrem cada sumand i afegim + C",
                "explicacio": (
                    f"Integrem {a}x (donant {a // 2}x²), la constant {b} (donant {b}x) "
                    f"i el terme fraccional amb x al denominador (donant {c}·ln|x|)."
                ),
                "pissarra": [sol_elems],
                "detall": [{"tipus": "text", "text": "Primitiva completa:"}] + sol_elems,
            },
        ],
    }


def generar_integral_dificil(ultima_id=None):
    """Genera una integral del Nivell Difícil amb resolució pas a pas."""
    generadors = [
        _generar_dificil_logaritme_compost,
        _generar_dificil_substitucio_potencia,
        _generar_dificil_exponencial_quadratica,
        _generar_dificil_divisio_polinomica,
    ]
    if ultima_id is None:
        return _generar_dificil_logaritme_compost(None)

    for _ in range(200):
        fn = random.choice(generadors)
        exercici = fn(ultima_id)
        if exercici is not None:
            return exercici

    return _generar_dificil_logaritme_compost(None)