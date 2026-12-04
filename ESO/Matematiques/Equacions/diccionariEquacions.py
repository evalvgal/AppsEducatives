"""
Model de dades i lògica matemàtica per a l'aplicació d'Equacions de 1r i 2n Grau.
Genera equacions aleatòries (fàcils i difícils) amb solucions enteres exactes i
construeix la seqüència pedagògica pas a pas per a cada modalitat.
"""
import math
import random


def _format_terme_x(coef, es_primer=False):
    """Formata un terme amb x (ex: 3x, -x, + 2x, - 4x)."""
    if coef == 0:
        return ""
    signe = "-" if coef < 0 else ("+" if not es_primer else "")
    abs_c = abs(coef)
    num_str = "" if abs_c == 1 else str(abs_c)
    if es_primer:
        return f"-{num_str}x" if coef < 0 else f"{num_str}x"
    return f" {signe} {num_str}x"


def _format_terme_indep(val, es_primer=False):
    """Formata un terme independent (ex: + 5, - 3, 7)."""
    if val == 0:
        return ""
    if es_primer:
        return str(val)
    signe = "+" if val > 0 else "-"
    return f" {signe} {abs(val)}"


def _format_membre(coef_x, indep):
    """Construeix una expressió del tipus '3x - 5' o '7'."""
    parts = []
    if coef_x != 0:
        parts.append(_format_terme_x(coef_x, es_primer=True))
    if indep != 0:
        parts.append(_format_terme_indep(indep, es_primer=(len(parts) == 0)))
    if not parts:
        return "0"
    return "".join(parts)


def _format_equacio_2n_grau(a, b, c):
    """Construeix la cadena ax² + bx + c = 0 de manera neta."""
    parts = []
    if a == 1:
        parts.append("x²")
    elif a == -1:
        parts.append("-x²")
    else:
        parts.append(f"{a}x²")

    if b != 0:
        parts.append(_format_terme_x(b, es_primer=False))

    if c != 0:
        parts.append(_format_terme_indep(c, es_primer=False))

    return f"{''.join(parts)} = 0"


def generar_equacio_1r_grau(ultim_enunciat=None):
    """
    Genera una equació de 1r grau aleatòria (50% fàcil: ax + b = c, 50% difícil: ax + b = cx + d)
    garantint sempre una solució entera neta.
    """
    for _ in range(200):
        dificultat = random.choice(["facil", "dificil"])
        solucio_x = random.choice([n for n in range(-9, 10) if n != 0])

        if dificultat == "facil":
            a = random.choice([n for n in range(-7, 8) if n not in (0, 1)])
            b = random.choice([n for n in range(-12, 13) if n != 0])
            c = 0
            d = a * solucio_x + b
            etiqueta_nivell = "Nivell Bàsic (incògnita a un costat)"
        else:
            a = random.choice([n for n in range(-7, 8) if n != 0])
            c = random.choice([n for n in range(-6, 7) if n != 0 and n != a and (a - n) != 1])
            b = random.choice([n for n in range(-12, 13) if n != 0])
            d = (a - c) * solucio_x + b
            etiqueta_nivell = "Nivell Avançat (incògnites a tots dos costats)"

        membre_esq = _format_membre(a, b)
        membre_drt = _format_membre(c, d)
        enunciat = f"{membre_esq} = {membre_drt}"

        if enunciat == ultim_enunciat:
            continue

        passos = []

        passos.append({
            "titol": "1. Observem l'equació",
            "expressio": enunciat,
            "explicacio": (
                f"Tenim una equació de 1r grau ({etiqueta_nivell.lower()}). "
                "L'objectiu és deixar la incògnita 'x' sola a l'esquerra del signe '=' "
                "i agrupar tots els nombres sense 'x' a la dreta."
            ),
            "detall": f"Primer membre (esquerra): {membre_esq}   |   Segon membre (dreta): {membre_drt}",
        })

        if dificultat == "facil":
            op_b = f"- {b}" if b > 0 else f"+ {abs(b)}"
            expr_agrupada = f"{_format_terme_x(a, True)} = {d} {op_b}"
            passos.append({
                "titol": "2. Passem els nombres a la dreta",
                "expressio": expr_agrupada,
                "explicacio": (
                    f"El nombre {b:+d} que acompanya la 'x' passa a l'altre costat fent l'operació "
                    f"contrària ({op_b})."
                ),
                "detall": "Recorda: el que està sumant passa restant, i el que està restant passa sumant.",
            })
        else:
            op_c = f"- {c}x" if c > 0 else f"+ {abs(c)}x"
            op_b = f"- {b}" if b > 0 else f"+ {abs(b)}"
            terme_d_inicial = str(d) if d != 0 else ""
            drt_mou = f"{terme_d_inicial} {op_b}".strip()
            if drt_mou.startswith("+ "):
                drt_mou = drt_mou[2:]
            expr_agrupada = f"{_format_terme_x(a, True)} {op_c} = {drt_mou}"
            passos.append({
                "titol": "2. Agrupem les 'x' a l'esquerra i els nombres a la dreta",
                "expressio": expr_agrupada,
                "explicacio": (
                    f"Passem {_format_terme_x(c, True)} a l'esquerra canviant-li el signe ({op_c}), "
                    f"i passem {b:+d} a la dreta també canviant-li el signe ({op_b})."
                ),
                "detall": "Tots els termes amb 'x' queden junts a l'esquerra, i els nombres sols a la dreta.",
            })

        coef_final = a - c
        indep_final = d - b
        expr_reduida = f"{_format_terme_x(coef_final, True)} = {indep_final}"
        passos.append({
            "titol": "3. Operem i reduïm cada costat",
            "expressio": expr_reduida,
            "explicacio": (
                f"Calculem les operacions de cada costat: "
                + (
                    f"a la dreta fem {d} {'-' if b > 0 else '+'} {abs(b)} = {indep_final}."
                    if dificultat == "facil"
                    else f"a l'esquerra ({a} - {c})x = {_format_terme_x(coef_final, True)}, "
                         f"i a la dreta {d} {'-' if b > 0 else '+'} {abs(b)} = {indep_final}."
                )
            ),
            "detall": f"Ara tenim una expressió molt més senzilla: {expr_reduida}",
        })

        if coef_final == -1:
            passos.append({
                "titol": "4. Canviem el signe per deixar 'x' positiva",
                "expressio": f"x = {solucio_x}",
                "explicacio": (
                    f"Com que tenim -x = {indep_final}, dividim per -1 (canviem el signe a tots dos costats) "
                    f"i obtenim x = {solucio_x}."
                ),
                "detall": f"Comprovació ràpida: substituint x = {solucio_x} a l'equació inicial es compleix la igualtat.",
            })
        else:
            passos.append({
                "titol": "4. Aïllem la 'x' dividint",
                "expressio": f"x = {indep_final} / {coef_final}   →   x = {solucio_x}",
                "fraccio": {
                    "incognita": "x",
                    "num": str(indep_final),
                    "den": str(coef_final),
                    "resultat": f"x = {solucio_x}",
                },
                "explicacio": (
                    f"El coeficient {coef_final} que multiplica la 'x' passa a la dreta dividint "
                    f"(conservant el seu signe). Dividim {indep_final} entre {coef_final} i dona {solucio_x}."
                ),
                "detall": f"Solució final: x = {solucio_x}",
            })

        return {
            "tipus": "1r_grau",
            "enunciat": enunciat,
            "nivell": etiqueta_nivell,
            "solucio_text": f"x = {solucio_x}",
            "passos": passos,
        }

    return generar_equacio_1r_grau(ultim_enunciat=None)


def generar_equacio_2n_grau(ultim_enunciat=None):
    """
    Genera una equació de 2n grau completa ax² + bx + c = 0 amb solucions enteres
    exactes (ja siguin dues arrels diferents o una arrel doble) i dificultat variada.
    """
    for _ in range(200):
        dificultat = random.choice(["facil", "dificil"])
        if dificultat == "facil":
            a = 1
            x1 = random.choice([n for n in range(-6, 7) if n != 0])
            x2 = random.choice([n for n in range(-6, 7) if n != 0])
            etiqueta_nivell = "Nivell Bàsic (a = 1)"
        else:
            a = random.choice([-2, 2, 3])
            x1 = random.choice([n for n in range(-5, 6) if n != 0])
            x2 = random.choice([n for n in range(-5, 6) if n != 0])
            etiqueta_nivell = f"Nivell Avançat (a = {a})"

        b = -a * (x1 + x2)
        c = a * x1 * x2

        if b == 0 or c == 0:
            continue

        enunciat = _format_equacio_2n_grau(a, b, c)
        if enunciat == ultim_enunciat:
            continue

        discriminant = b * b - 4 * a * c
        arrel_disc = int(math.isqrt(discriminant))
        menys_b = -b
        dos_a = 2 * a

        sol1 = (menys_b + arrel_disc) // dos_a
        sol2 = (menys_b - arrel_disc) // dos_a

        passos = []

        # Pas 1: Identificar coeficients a, b, c
        passos.append({
            "titol": "1. Identifiquem els coeficients a, b i c",
            "expressio": f"a = {a}      b = {b}      c = {c}",
            "explicacio": (
                "Comparem la nostra equació amb la forma general ax² + bx + c = 0 "
                "fixant-nos molt bé en el signe de cada nombre."
            ),
            "detall": (
                f"• 'a' acompanya x² → a = {a}   |   "
                f"• 'b' acompanya x → b = {b}   |   "
                f"• 'c' és el terme sol → c = {c}"
            ),
        })

        # Pas 2: Substituir a la fórmula general (en format fracció vertical)
        b_par = f"({b})" if b < 0 else str(b)
        a_par = f"({a})" if a < 0 else str(a)
        c_par = f"({c})" if c < 0 else str(c)
        dos_a_expr = f"2·{a_par}" if a < 0 else f"2·{a}"
        passos.append({
            "titol": "2. Substituïm a, b i c a la fórmula",
            "expressio": f"x = [ -({b}) ± √({b_par}² - 4·{a_par}·{c_par}) ] / ({dos_a_expr})",
            "fraccio_pas": {
                "esquerra": "x =",
                "num": f"-({b}) ± √({b_par}² - 4·{a_par}·{c_par})",
                "den": dos_a_expr,
            },
            "explicacio": (
                "Canviem cada lletra de la fórmula pel seu valor numèric. "
                "Posem parèntesis als nombres negatius per no equivocar-nos amb els signes."
            ),
            "detall": f"Fixa't que -b vol dir canviar el signe de b: -({b}) = {menys_b}",
        })

        # Pas 3: Calcular l'interior de l'arrel (discriminant, en format fracció vertical)
        b_quadrat = b * b
        quatre_ac = 4 * a * c
        signe_4ac = f"- {quatre_ac}" if quatre_ac >= 0 else f"+ {abs(quatre_ac)}"
        passos.append({
            "titol": "3. Calculem l'interior de l'arrel (discriminant)",
            "expressio": f"x = ( {menys_b} ± √({b_quadrat} {signe_4ac}) ) / {dos_a}",
            "fraccio_pas": {
                "esquerra": "x =",
                "num": f"{menys_b} ± √({b_quadrat} {signe_4ac})",
                "den": str(dos_a),
                "fletxa_num": f"{menys_b} ± √{discriminant}",
                "fletxa_den": str(dos_a),
            },
            "explicacio": (
                f"Calculem b² = {b_quadrat} i 4·a·c = {quatre_ac}. "
                f"En fer la resta obtenim el discriminant Δ = {discriminant}."
            ),
            "detall": (
                f"Com que Δ = {discriminant} > 0, l'equació té dues solucions reals."
                if discriminant > 0
                else "Com que Δ = 0, l'equació té una única solució doble."
            ),
        })

        # Pas 4: Resoldre l'arrel quadrada (en format fracció vertical)
        passos.append({
            "titol": "4. Calculem l'arrel quadrada",
            "expressio": f"x = ( {menys_b} ± {arrel_disc} ) / {dos_a}",
            "fraccio_pas": {
                "esquerra": "x =",
                "num": f"{menys_b} ± {arrel_disc}",
                "den": str(dos_a),
            },
            "explicacio": (
                f"L'arrel quadrada de {discriminant} és {arrel_disc} (perquè {arrel_disc} × {arrel_disc} = {discriminant}). "
                "Ara separem l'operació en dos camins: un amb el signe '+' i l'altre amb el signe '-'."
            ),
            "detall": f"Camí 1 (amb +): ({menys_b} + {arrel_disc}) / {dos_a}   |   Camí 2 (amb -): ({menys_b} - {arrel_disc}) / {dos_a}",
        })

        # Pas 5: Obtenir les dues solucions x1 i x2 (amb fraccions verticals)
        num1 = menys_b + arrel_disc
        num2 = menys_b - arrel_disc
        expr_sols = f"x1 = {num1}/{dos_a} = {sol1}        |        x2 = {num2}/{dos_a} = {sol2}"
        solucio_resum = f"x1 = {sol1} ,  x2 = {sol2}" if sol1 != sol2 else f"x = {sol1} (solució doble)"
        passos.append({
            "titol": "5. Calculem les solucions finals (x1 i x2)",
            "expressio": expr_sols,
            "fraccions_solucio": [
                {"var": "x1", "num": str(num1), "den": str(dos_a), "valor": str(sol1)},
                {"var": "x2", "num": str(num2), "den": str(dos_a), "valor": str(sol2)},
            ],
            "explicacio": (
                f"Sumem a dalt per trobar x1 = {sol1}, i restem a dalt per trobar x2 = {sol2}."
            ),
            "detall": f"Resultat final: {solucio_resum}",
        })

        return {
            "tipus": "2n_grau",
            "enunciat": enunciat,
            "nivell": etiqueta_nivell,
            "coeficients": (a, b, c),
            "solucio_text": solucio_resum,
            "passos": passos,
        }

    return generar_equacio_2n_grau(ultim_enunciat=None)