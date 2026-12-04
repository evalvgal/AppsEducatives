"""
Model de dades i lògica matemàtica per a Sistemes d'Equacions Lineals amb 2 Incògnites.
Genera sistemes aleatoris (fàcils i difícils) amb solucions enteres exactes i
construeix la resolució pedagògica pas a pas per als tres mètodes:
- Mètode de substitució
- Mètode d'igualació
- Mètode de reducció

Totes les divisions intermedies i finals s'estructuren perquè la vista les dibuixi
en format de fracció vertical (numerador / barra horitzontal / denominador).
"""
import math
import random


def _format_coef_terme(coef, var, es_primer=False):
    """Formata un terme com '3x', '-x', '+ 2y', '- y'."""
    if coef == 0:
        return ""
    abs_c = abs(coef)
    num_str = "" if abs_c == 1 else str(abs_c)
    if es_primer:
        return f"-{num_str}{var}" if coef < 0 else f"{num_str}{var}"
    signe = "+" if coef > 0 else "-"
    return f" {signe} {num_str}{var}"


def _format_equacio_lineal(a, b, c):
    """Construeix 'ax + by = c' de manera neta."""
    parts = []
    if a != 0:
        parts.append(_format_coef_terme(a, "x", es_primer=True))
    if b != 0:
        parts.append(_format_coef_terme(b, "y", es_primer=(len(parts) == 0)))
    esq = "".join(parts) if parts else "0"
    return f"{esq} = {c}"


def _format_numerador_aillat(c, terme_altre_coef, var_altre):
    """
    Formata el numerador quan aïllem una incògnita: c - terme_altre_coef * var_altre.
    Exemple: si 2x + 3y = 12 i aïllem x -> '12 - 3y'.
    """
    coef_passat = -terme_altre_coef
    if coef_passat == 0:
        return str(c)
    signe = "+" if coef_passat > 0 else "-"
    abs_c = abs(coef_passat)
    num_str = "" if abs_c == 1 else str(abs_c)
    if c == 0:
        return f"-{num_str}{var_altre}" if coef_passat < 0 else f"{num_str}{var_altre}"
    return f"{c} {signe} {num_str}{var_altre}"


def generar_sistema(ultim_sistema_id=None):
    """
    Genera un sistema d'equacions lineals amb 2 incògnites:
      a1·x + b1·y = c1
      a2·x + b2·y = c2
    garantint determinant != 0 i solucions enteres (x_sol, y_sol).
    """
    for _ in range(300):
        dificultat = random.choice(["facil", "dificil"])
        x_sol = random.choice([n for n in range(-7, 8) if n != 0])
        y_sol = random.choice([n for n in range(-7, 8) if n != 0])

        if dificultat == "facil":
            # Almenys un coeficient de x és 1 o -1 perquè sigui amable per començar
            a1 = random.choice([-1, 1])
            b1 = random.choice([n for n in range(-5, 6) if n != 0])
            a2 = random.choice([n for n in range(-5, 6) if n not in (0, a1)])
            b2 = random.choice([n for n in range(-5, 6) if n != 0])
            nivell = "Nivell Bàsic"
        else:
            a1 = random.choice([n for n in range(-6, 7) if n not in (-1, 0, 1)])
            b1 = random.choice([n for n in range(-6, 7) if n != 0])
            a2 = random.choice([n for n in range(-6, 7) if n not in (0, a1)])
            b2 = random.choice([n for n in range(-6, 7) if n not in (0, b1)])
            nivell = "Nivell Avançat"

        det = a1 * b2 - a2 * b1
        if det == 0:
            continue

        c1 = a1 * x_sol + b1 * y_sol
        c2 = a2 * x_sol + b2 * y_sol

        eq1 = _format_equacio_lineal(a1, b1, c1)
        eq2 = _format_equacio_lineal(a2, b2, c2)
        sistema_id = f"{eq1} | {eq2}"

        if sistema_id == ultim_sistema_id:
            continue

        return {
            "id": sistema_id,
            "nivell": nivell,
            "a1": a1,
            "b1": b1,
            "c1": c1,
            "a2": a2,
            "b2": b2,
            "c2": c2,
            "eq1": eq1,
            "eq2": eq2,
            "x_sol": x_sol,
            "y_sol": y_sol,
            "solucio_text": f"x = {x_sol} ,   y = {y_sol}",
        }

    return generar_sistema(ultim_sistema_id=None)


def obtenir_passos_metode(sistema, metode):
    """
    Retorna la llista de passos didàctics per resoldre `sistema` segons `metode`:
    'substitucio', 'igualacio' o 'reduccio'.
    Cada pas inclou 'titol', 'blocs' (elements visuals amb text i fraccions verticals),
    'explicacio' i 'detall'.
    """
    if metode == "substitucio":
        return _passos_substitucio(sistema)
    elif metode == "igualacio":
        return _passos_igualacio(sistema)
    return _passos_reduccio(sistema)


def _passos_substitucio(s):
    a1, b1, c1 = s["a1"], s["b1"], s["c1"]
    a2, b2, c2 = s["a2"], s["b2"], s["c2"]
    x_sol, y_sol = s["x_sol"], s["y_sol"]

    num_x = _format_numerador_aillat(c1, b1, "y")
    passos = []

    # Pas 1: Aïllem x a la primera equació
    if a1 == 1:
        blocs_p1 = [{"tipus": "text", "valor": f"x = {num_x}"}]
        detall_p1 = f"Com que la 'x' té coeficient 1, queda aïllada directament: x = {num_x}"
    else:
        blocs_p1 = [
            {"tipus": "text", "valor": "x ="},
            {"tipus": "fraccio", "num": num_x, "den": str(a1)},
        ]
        detall_p1 = f"Passem {_format_coef_terme(b1, 'y', True)} a la dreta i dividim per {a1} en forma de fracció."

    passos.append({
        "titol": "1. Aïllem la 'x' a la 1a equació",
        "blocs": blocs_p1,
        "explicacio": (
            f"Agafem la primera equació ({s['eq1']}) i deixem la incògnita 'x' sola a l'esquerra."
        ),
        "detall": detall_p1,
    })

    # Pas 2: Substituïm x a la segona equació
    if a1 == 1:
        blocs_p2 = [
            {"tipus": "text", "valor": f"{a2}·({num_x}) {_format_coef_terme(b2, 'y', False)} = {c2}"},
        ]
    else:
        blocs_p2 = [
            {"tipus": "text", "valor": f"{a2} ·"},
            {"tipus": "fraccio", "num": num_x, "den": str(a1)},
            {"tipus": "text", "valor": f"{_format_coef_terme(b2, 'y', False)} = {c2}"},
        ]

    passos.append({
        "titol": "2. Substituïm 'x' a la 2a equació",
        "blocs": blocs_p2,
        "explicacio": (
            f"A la segona equació ({s['eq2']}), canviem la 'x' per l'expressió que hem trobat al pas 1. "
            "Ara ja només tenim una única incògnita: la 'y'."
        ),
        "detall": "Posem parèntesis per multiplicar tot el numerador pel coeficient de davant.",
    })

    # Pas 3: Eliminem el denominador (si n'hi ha) i agrupem termes amb 'y'
    # Multiplicant tota la 2a equació per a1:
    # a2*(c1 - b1*y) + a1*b2*y = a1*c2  -->  (-a2*b1 + a1*b2)*y = a1*c2 - a2*c1
    coef_y = a1 * b2 - a2 * b1
    indep_y = a1 * c2 - a2 * c1

    terme_a2c1 = a2 * c1
    terme_a2b1 = -a2 * b1
    terme_a1b2 = a1 * b2
    terme_a1c2 = a1 * c2

    expr_desenvolupada = (
        f"{terme_a2c1}{_format_coef_terme(terme_a2b1, 'y', False)}"
        f"{_format_coef_terme(terme_a1b2, 'y', False)} = {terme_a1c2}"
    )
    passos.append({
        "titol": "3. Operem parèntesis i denominadors",
        "blocs": [
            {"tipus": "text", "valor": f"{expr_desenvolupada}   →   {_format_coef_terme(coef_y, 'y', True)} = {indep_y}"},
        ],
        "explicacio": (
            (
                "Multipliquem el parèntesi i agrupem les 'y' a l'esquerra i els nombres a la dreta."
                if a1 == 1
                else f"Multipliquem tota l'equació per {a1} per treure el denominador, operem i agrupem les 'y'."
            )
        ),
        "detall": f"Ens queda una equació de 1r grau molt senzilla: {_format_coef_terme(coef_y, 'y', True)} = {indep_y}",
    })

    # Pas 4: Trobem el valor de 'y' en format fracció
    passos.append({
        "titol": "4. Calculem el valor de 'y' en fracció",
        "blocs": [
            {"tipus": "text", "valor": "y ="},
            {"tipus": "fraccio", "num": str(indep_y), "den": str(coef_y)},
            {"tipus": "text_verd", "valor": f"→   y = {y_sol}"},
        ],
        "explicacio": (
            f"El coeficient {coef_y} passa dividint a sota de {indep_y} en forma de fracció. "
            f"En simplificar la divisió obtenim y = {y_sol}."
        ),
        "detall": f"Ja tenim la primera incògnita: y = {y_sol}",
    })

    # Pas 5: Substituïm y = y_sol per trobar 'x' (també en format fracció)
    num_x_val = c1 - b1 * y_sol
    if a1 == 1:
        y_par = f"({y_sol})" if y_sol < 0 else str(y_sol)
        blocs_p5 = [
            {"tipus": "text", "valor": f"x = {c1} {'-' if b1 > 0 else '+'} {abs(b1)}·{y_par}"},
            {"tipus": "text_verd", "valor": f"→   x = {x_sol}"},
        ]
    else:
        blocs_p5 = [
            {"tipus": "text", "valor": "x ="},
            {"tipus": "fraccio", "num": str(num_x_val), "den": str(a1)},
            {"tipus": "text_verd", "valor": f"→   x = {x_sol}"},
        ]

    passos.append({
        "titol": "5. Substituïm 'y' i trobem 'x'",
        "blocs": blocs_p5,
        "explicacio": (
            f"Tornem a l'expressió aïllada del pas 1 i substituïm y = {y_sol} per obtenir el valor de 'x'."
        ),
        "detall": f"Solució del sistema: x = {x_sol} ,  y = {y_sol}",
    })

    return passos


def _passos_igualacio(s):
    a1, b1, c1 = s["a1"], s["b1"], s["c1"]
    a2, b2, c2 = s["a2"], s["b2"], s["c2"]
    x_sol, y_sol = s["x_sol"], s["y_sol"]

    num_x1 = _format_numerador_aillat(c1, b1, "y")
    num_x2 = _format_numerador_aillat(c2, b2, "y")
    passos = []

    # Pas 1: Aïllem 'x' a totes dues equacions en format fracció
    blocs_p1 = [{"tipus": "text", "valor": "x ="}]
    if a1 == 1:
        blocs_p1.append({"tipus": "text", "valor": num_x1})
    else:
        blocs_p1.append({"tipus": "fraccio", "num": num_x1, "den": str(a1)})

    blocs_p1.append({"tipus": "text", "valor": "   |   x ="})
    if a2 == 1:
        blocs_p1.append({"tipus": "text", "valor": num_x2})
    else:
        blocs_p1.append({"tipus": "fraccio", "num": num_x2, "den": str(a2)})

    passos.append({
        "titol": "1. Aïllem la mateixa incògnita ('x') a les 2 equacions",
        "blocs": blocs_p1,
        "explicacio": (
            "Deixem sola la 'x' tant a la primera equació com a la segona, "
            "escrivint els divisors en format de fracció."
        ),
        "detall": "Si x és igual a la 1a expressió i també a la 2a, totes dues expressions han de ser iguals entre si.",
    })

    # Pas 2: Igualem les dues fraccions
    blocs_p2 = []
    if a1 == 1:
        blocs_p2.append({"tipus": "text", "valor": num_x1})
    else:
        blocs_p2.append({"tipus": "fraccio", "num": num_x1, "den": str(a1)})

    blocs_p2.append({"tipus": "text", "valor": " = "})

    if a2 == 1:
        blocs_p2.append({"tipus": "text", "valor": num_x2})
    else:
        blocs_p2.append({"tipus": "fraccio", "num": num_x2, "den": str(a2)})

    passos.append({
        "titol": "2. Igualem les dues expressions obtingudes",
        "blocs": blocs_p2,
        "explicacio": (
            "Escrivim la igualtat entre les dues expressions de la 'x'. "
            "D'aquesta manera desapareix la 'x' i ens queda una equació només amb 'y'."
        ),
        "detall": "Per treure els denominadors de les fraccions, multipliquem en creu!",
    })

    # Pas 3: Multipliquem en creu i agrupem les 'y'
    # a2*(c1 - b1*y) = a1*(c2 - b2*y)  -->  (a1*b2 - a2*b1)*y = a1*c2 - a2*c1
    coef_y = a1 * b2 - a2 * b1
    indep_y = a1 * c2 - a2 * c1

    esq_creu = f"{a2}·({num_x1})" if a2 != 1 else num_x1
    drt_creu = f"{a1}·({num_x2})" if a1 != 1 else num_x2

    passos.append({
        "titol": "3. Multipliquem en creu i agrupem les 'y'",
        "blocs": [
            {"tipus": "text", "valor": f"{esq_creu} = {drt_creu}   →   {_format_coef_terme(coef_y, 'y', True)} = {indep_y}"},
        ],
        "explicacio": (
            "Multipliquem cada denominador pel numerador contrari, operem els parèntesis "
            "i passem les 'y' a l'esquerra i els nombres a la dreta."
        ),
        "detall": f"Reduïm els termes semblants i obtenim: {_format_coef_terme(coef_y, 'y', True)} = {indep_y}",
    })

    # Pas 4: Calculem 'y' en format fracció
    passos.append({
        "titol": "4. Aïllem la 'y' en format fracció",
        "blocs": [
            {"tipus": "text", "valor": "y ="},
            {"tipus": "fraccio", "num": str(indep_y), "den": str(coef_y)},
            {"tipus": "text_verd", "valor": f"→   y = {y_sol}"},
        ],
        "explicacio": (
            f"Passem el coeficient {coef_y} dividint sota {indep_y} en format fracció "
            f"i calculem el resultat: y = {y_sol}."
        ),
        "detall": f"Ja coneixem el valor de y: y = {y_sol}",
    })

    # Pas 5: Substituïm 'y' per obtenir 'x'
    num_x_val = c1 - b1 * y_sol
    if a1 == 1:
        y_par = f"({y_sol})" if y_sol < 0 else str(y_sol)
        blocs_p5 = [
            {"tipus": "text", "valor": f"x = {c1} {'-' if b1 > 0 else '+'} {abs(b1)}·{y_par}"},
            {"tipus": "text_verd", "valor": f"→   x = {x_sol}"},
        ]
    else:
        blocs_p5 = [
            {"tipus": "text", "valor": "x ="},
            {"tipus": "fraccio", "num": str(num_x_val), "den": str(a1)},
            {"tipus": "text_verd", "valor": f"→   x = {x_sol}"},
        ]

    passos.append({
        "titol": "5. Substituïm 'y' per trobar 'x'",
        "blocs": blocs_p5,
        "explicacio": (
            f"Substituïm y = {y_sol} a qualsevol de les dues expressions aïllades del pas 1 "
            f"per calcular el valor de 'x'."
        ),
        "detall": f"Solució del sistema: x = {x_sol} ,  y = {y_sol}",
    })

    return passos


def _passos_reduccio(s):
    a1, b1, c1 = s["a1"], s["b1"], s["c1"]
    a2, b2, c2 = s["a2"], s["b2"], s["c2"]
    x_sol, y_sol = s["x_sol"], s["y_sol"]

    # Triem factors m1 i m2 perquè m1*a1 + m2*a2 == 0 (eliminem la 'x')
    mcm_a = math.lcm(abs(a1), abs(a2))
    m1 = mcm_a // abs(a1)
    m2 = mcm_a // abs(a2)
    # Volem signes oposats per sumar directament
    if (m1 * a1) * (m2 * a2) > 0:
        m2 = -m2

    na1, nb1, nc1 = m1 * a1, m1 * b1, m1 * c1
    na2, nb2, nc2 = m2 * a2, m2 * b2, m2 * c2

    neq1 = _format_equacio_lineal(na1, nb1, nc1)
    neq2 = _format_equacio_lineal(na2, nb2, nc2)

    passos = []

    # Pas 1: Preparem els coeficients oposats per eliminar 'x'
    passos.append({
        "titol": "1. Aconseguim coeficients oposats per a la 'x'",
        "blocs": [
            {"tipus": "text", "valor": f"1a eq. (× {m1}):  {neq1}     |     2a eq. (× {m2}):  {neq2}"},
        ],
        "explicacio": (
            f"Multipliquem la 1a equació per {m1} i la 2a equació per {m2} perquè els termes amb 'x' "
            f"tinguin el mateix nombre però signe contrari ({na1}x i {na2}x)."
        ),
        "detall": f"En sumar {na1}x + ({na2}x) obtindrem 0x i eliminarem la 'x'!",
    })

    # Pas 2: Sumem les dues equacions terme a terme
    coef_y = nb1 + nb2
    indep_y = nc1 + nc2
    passos.append({
        "titol": "2. Sumem les dues equacions verticalment",
        "blocs": [
            {"tipus": "text", "valor": f"({na1}x + {na2}x) + ({nb1}y + {nb2}y) = {nc1} + {nc2}   →   {_format_coef_terme(coef_y, 'y', True)} = {indep_y}"},
        ],
        "explicacio": (
            "Sumem les 'x' amb les 'x' (s'anul·len!), les 'y' amb les 'y' i els nombres sols entre si."
        ),
        "detall": f"Ens queda una equació amb una sola incògnita: {_format_coef_terme(coef_y, 'y', True)} = {indep_y}",
    })

    # Pas 3: Calculem 'y' en format fracció
    passos.append({
        "titol": "3. Aïllem la 'y' en format fracció",
        "blocs": [
            {"tipus": "text", "valor": "y ="},
            {"tipus": "fraccio", "num": str(indep_y), "den": str(coef_y)},
            {"tipus": "text_verd", "valor": f"→   y = {y_sol}"},
        ],
        "explicacio": (
            f"El coeficient {coef_y} passa dividint sota {indep_y} en format de fracció. "
            f"En resoldre la divisió obtenim y = {y_sol}."
        ),
        "detall": f"Primera incògnita resolta: y = {y_sol}",
    })

    # Pas 4: Substituïm y = y_sol a la 1a equació original per trobar 'x'
    y_par = f"({y_sol})" if y_sol < 0 else str(y_sol)
    b1_per_y = b1 * y_sol
    num_x = c1 - b1_per_y

    passos.append({
        "titol": "4. Substituïm 'y' a la 1a equació original",
        "blocs": [
            {"tipus": "text", "valor": f"{_format_coef_terme(a1, 'x', True)} {'+' if b1 >= 0 else '-'} {abs(b1)}·{y_par} = {c1}   →   {_format_coef_terme(a1, 'x', True)} = {num_x}"},
        ],
        "explicacio": (
            f"Canviem la 'y' per {y_sol} a la primera equació ({s['eq1']}), "
            f"calculem {b1}·{y_par} = {b1_per_y} i el passem a la dreta canviant el signe."
        ),
        "detall": f"Ara només falta aïllar la 'x' de {_format_coef_terme(a1, 'x', True)} = {num_x}",
    })

    # Pas 5: Calculem 'x' en format fracció
    if a1 == 1:
        blocs_p5 = [
            {"tipus": "text_verd", "valor": f"x = {x_sol}"},
        ]
    else:
        blocs_p5 = [
            {"tipus": "text", "valor": "x ="},
            {"tipus": "fraccio", "num": str(num_x), "den": str(a1)},
            {"tipus": "text_verd", "valor": f"→   x = {x_sol}"},
        ]

    passos.append({
        "titol": "5. Aïllem la 'x' en format fracció",
        "blocs": blocs_p5,
        "explicacio": (
            (
                f"Com que el coeficient de 'x' és 1, obtenim directament x = {x_sol}."
                if a1 == 1
                else f"Passem el coeficient {a1} dividint sota {num_x} en forma de fracció i obtenim x = {x_sol}."
            )
        ),
        "detall": f"Solució del sistema: x = {x_sol} ,  y = {y_sol}",
    })

    return passos