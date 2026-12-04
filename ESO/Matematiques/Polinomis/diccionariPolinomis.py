"""
Model de dades i lògica matemàtica per a Operacions amb Polinomis.
Genera exercicis aleatoris i estructures pas a pas alineades per grau per a:
1. Sumes de polinomis
2. Restes de polinomis
3. Multiplicacions de polinomis
4. Divisions de polinomis (divisió tradicional amb caixa amb prova pas a pas i regla de Ruffini)
"""
import random

_MAP_SUPERINDEX = {
    2: "²",
    3: "³",
    4: "⁴",
    5: "⁵",
}


def _normalitzar_superindex(text):
    """
    Garanteix que es faci servir notació de superíndex (x², x³, x⁴, x⁵)
    i mai '^2', '^3', etc.
    """
    for exp, sup in _MAP_SUPERINDEX.items():
        text = text.replace(f"^{exp}", sup)
    return text


def _terme_str(coef, grau, es_primer=False):
    """Formata un monomi individual en notació de superíndex (ex: '3x³', '-x²', '+ 5x', '- 4')."""
    if coef == 0:
        return ""
    signe = "-" if coef < 0 else ("+" if not es_primer else "")
    abs_c = abs(coef)

    if grau == 0:
        cos = str(abs_c)
    elif grau == 1:
        cos = "x" if abs_c == 1 else f"{abs_c}x"
    else:
        sup = _MAP_SUPERINDEX.get(grau, f"^{grau}")
        cos = f"x{sup}" if abs_c == 1 else f"{abs_c}x{sup}"

    resultat = f"-{cos}" if (es_primer and coef < 0) else (cos if es_primer else f" {signe} {cos}")
    return _normalitzar_superindex(resultat)


def _polinomi_str(coefs):
    """
    Converteix una llista de coeficients ordenada de major a menor grau
    [a_n, ..., a_1, a_0] en una cadena llegible amb superíndexs (ex: '2x³ - x + 4').
    """
    grau_max = len(coefs) - 1
    parts = []
    for idx, c in enumerate(coefs):
        if c == 0:
            continue
        grau = grau_max - idx
        parts.append(_terme_str(c, grau, es_primer=(len(parts) == 0)))
    return _normalitzar_superindex("".join(parts) if parts else "0")


def _etiqueta_grau(grau):
    if grau == 0:
        return "terme independent"
    if grau == 1:
        return "terme en x"
    sup = _MAP_SUPERINDEX.get(grau, f"^{grau}")
    return _normalitzar_superindex(f"terme en x{sup}")


def _cel_la_monomi(coef, grau, forcar_signe=False, mostrar_zero=False):
    """Text curt per a una cel·la de taula alineada per columnes amb superíndexs."""
    if coef == 0:
        return "0" if mostrar_zero else ""
    if grau == 0:
        base = str(abs(coef))
    elif grau == 1:
        base = "x" if abs(coef) == 1 else f"{abs(coef)}x"
    else:
        sup = _MAP_SUPERINDEX.get(grau, f"^{grau}")
        base = f"x{sup}" if abs(coef) == 1 else f"{abs(coef)}x{sup}"

    if coef < 0:
        cel = f"- {base}" if forcar_signe else f"-{base}"
    else:
        cel = f"+ {base}" if forcar_signe else base
    return _normalitzar_superindex(cel)


def _capcaleres_grau(grau_max):
    caps = []
    for g in range(grau_max, -1, -1):
        if g == 0:
            caps.append("Indep.")
        elif g == 1:
            caps.append("x")
        else:
            sup = _MAP_SUPERINDEX.get(g, f"^{g}")
            caps.append(_normalitzar_superindex(f"x{sup}"))
    return caps


# ==============================================================================
# Polinomis per sumar
# ==============================================================================
def generar_suma_polinomis(ultim_id=None):
    """
    Genera dos polinomis P(x) i Q(x) de grau 2 o 3 i construeix
    la resolució vertical columna a columna (de major a menor grau).
    """
    for _ in range(200):
        grau = random.choice([2, 3])
        p = [random.choice([n for n in range(-6, 7) if n != 0])] + [
            random.randint(-6, 6) for _ in range(grau)
        ]
        q = [random.choice([n for n in range(-6, 7) if n != 0])] + [
            random.randint(-6, 6) for _ in range(grau)
        ]

        p_str = _polinomi_str(p)
        q_str = _polinomi_str(q)
        ex_id = f"SUMA:{p_str}|{q_str}"
        if ex_id == ultim_id:
            continue

        res = [p[i] + q[i] for i in range(grau + 1)]
        caps = _capcaleres_grau(grau)
        fila_p = [_cel_la_monomi(p[i], grau - i, forcar_signe=(i > 0), mostrar_zero=True) for i in range(grau + 1)]
        fila_q = [_cel_la_monomi(q[i], grau - i, forcar_signe=(i > 0), mostrar_zero=True) for i in range(grau + 1)]
        fila_r = [_cel_la_monomi(res[i], grau - i, forcar_signe=(i > 0), mostrar_zero=True) for i in range(grau + 1)]

        passos = []
        passos.append({
            "titol": "1. Ordenem i col·loquem un polinomi sota l'altre",
            "files_visibles": 2,
            "cols_resultat": 0,
            "explicacio": (
                "Escrivim P(x) a dalt i Q(x) just a sota, alineant cada monomi a la seva columna "
                "segons el grau (x³, x², x i terme independent). Si falta algun grau posem 0."
            ),
            "detall": f"P(x) = {p_str}   |   Q(x) = {q_str}",
        })

        for idx in range(grau + 1):
            g_actual = grau - idx
            c1, c2, cr = p[idx], q[idx], res[idx]
            passos.append({
                "titol": f"{idx + 2}. Sumem la columna del {_etiqueta_grau(g_actual)}",
                "files_visibles": 3,
                "cols_resultat": idx + 1,
                "col_destacada": idx,
                "explicacio": (
                    f"Sumem els coeficients del {_etiqueta_grau(g_actual)}: "
                    f"({c1}) + ({c2}) = {cr}."
                ),
                "detall": f"Resultat a aquesta columna: {fila_r[idx]}",
            })

        return {
            "id": ex_id,
            "tipus": "suma",
            "titol_mode": "Suma de Polinomis:  P(x) + Q(x)",
            "enunciat": f"({p_str})  +  ({q_str})",
            "solucio_text": f"P(x) + Q(x) = {_polinomi_str(res)}",
            "graella": {
                "capcaleres": caps,
                "operador": "+",
                "files": [
                    {"etiqueta": "P(x)", "cel_les": fila_p},
                    {"etiqueta": "Q(x)", "cel_les": fila_q},
                    {"etiqueta": "Suma", "cel_les": fila_r, "es_resultat": True},
                ],
            },
            "passos": passos,
        }

    return generar_suma_polinomis(ultim_id=None)


# ==============================================================================
# Polinomis per restar
# ==============================================================================
def generar_resta_polinomis(ultim_id=None):
    """
    Genera dos polinomis P(x) i Q(x) i mostra pas a pas com canviar el signe
    a Q(x) per col·locar -Q(x) sota P(x) i sumar per columnes.
    """
    for _ in range(200):
        grau = random.choice([2, 3])
        p = [random.choice([n for n in range(-6, 7) if n != 0])] + [
            random.randint(-6, 6) for _ in range(grau)
        ]
        q = [random.choice([n for n in range(-6, 7) if n != 0])] + [
            random.randint(-6, 6) for _ in range(grau)
        ]

        p_str = _polinomi_str(p)
        q_str = _polinomi_str(q)
        ex_id = f"RESTA:{p_str}|{q_str}"
        if ex_id == ultim_id:
            continue

        q_oposat = [-c for c in q]
        res = [p[i] + q_oposat[i] for i in range(grau + 1)]
        caps = _capcaleres_grau(grau)

        fila_p = [_cel_la_monomi(p[i], grau - i, forcar_signe=(i > 0), mostrar_zero=True) for i in range(grau + 1)]
        fila_q_orig = [_cel_la_monomi(q[i], grau - i, forcar_signe=(i > 0), mostrar_zero=True) for i in range(grau + 1)]
        fila_q_opos = [_cel_la_monomi(q_oposat[i], grau - i, forcar_signe=(i > 0), mostrar_zero=True) for i in range(grau + 1)]
        fila_r = [_cel_la_monomi(res[i], grau - i, forcar_signe=(i > 0), mostrar_zero=True) for i in range(grau + 1)]

        passos = []
        passos.append({
            "titol": "1. Col·loquem els polinomis alineats per grau",
            "usar_oposat": False,
            "files_visibles": 2,
            "cols_resultat": 0,
            "explicacio": (
                "Col·loquem P(x) a dalt i Q(x) a sota ordenats per columnes segons el seu grau."
            ),
            "detall": f"Volem calcular P(x) - Q(x) = ({p_str}) - ({q_str})",
        })

        passos.append({
            "titol": "2. Canviem el signe a tot el segon polinomi (-Q(x))",
            "usar_oposat": True,
            "files_visibles": 2,
            "cols_resultat": 0,
            "explicacio": (
                "Restar Q(x) és el mateix que sumar el seu oposat -Q(x): canviem '+' per '-' i '-' per '+' "
                "a cada terme del polinomi de sota."
            ),
            "detall": f"-Q(x) = {_polinomi_str(q_oposat)}",
        })

        for idx in range(grau + 1):
            g_actual = grau - idx
            c1, c2, cr = p[idx], q_oposat[idx], res[idx]
            passos.append({
                "titol": f"{idx + 3}. Operem la columna del {_etiqueta_grau(g_actual)}",
                "usar_oposat": True,
                "files_visibles": 3,
                "cols_resultat": idx + 1,
                "col_destacada": idx,
                "explicacio": (
                    f"Ara sumem els coeficients del {_etiqueta_grau(g_actual)}: "
                    f"({c1}) + ({c2}) = {cr}."
                ),
                "detall": f"Terme resultant: {fila_r[idx]}",
            })

        return {
            "id": ex_id,
            "tipus": "resta",
            "titol_mode": "Resta de Polinomis:  P(x) - Q(x)",
            "enunciat": f"({p_str})  -  ({q_str})",
            "solucio_text": f"P(x) - Q(x) = {_polinomi_str(res)}",
            "graella_inicial": {
                "capcaleres": caps,
                "operador": "-",
                "files": [
                    {"etiqueta": "P(x)", "cel_les": fila_p},
                    {"etiqueta": "Q(x)", "cel_les": fila_q_orig},
                    {"etiqueta": "Resta", "cel_les": fila_r, "es_resultat": True},
                ],
            },
            "graella_oposat": {
                "capcaleres": caps,
                "operador": "+",
                "files": [
                    {"etiqueta": "P(x)", "cel_les": fila_p},
                    {"etiqueta": "-Q(x)", "cel_les": fila_q_opos},
                    {"etiqueta": "Resta", "cel_les": fila_r, "es_resultat": True},
                ],
            },
            "passos": passos,
        }

    return generar_resta_polinomis(ultim_id=None)


# ==============================================================================
# Polinomis per multiplicar
# ==============================================================================
def generar_multiplicacio_polinomis(ultim_id=None):
    """
    Genera P(x) (grau 2) i Q(x) (grau 1 o 2) i mostra la multiplicació vertical
    amb files parcials esglaonades per grau i suma final per columnes.
    """
    for _ in range(200):
        g_p = 2
        g_q = random.choice([1, 2])
        p = [random.choice([n for n in range(-4, 5) if n != 0])] + [
            random.choice([n for n in range(-4, 5) if n != 0]) for _ in range(g_p)
        ]
        q = [random.choice([n for n in range(-4, 5) if n != 0])] + [
            random.choice([n for n in range(-4, 5) if n != 0]) for _ in range(g_q)
        ]

        p_str = _polinomi_str(p)
        q_str = _polinomi_str(q)
        ex_id = f"MULT:{p_str}|{q_str}"
        if ex_id == ultim_id:
            continue

        g_total = g_p + g_q
        caps = _capcaleres_grau(g_total)

        def _alinear_a_grau_total(coefs_petits, grau_petit):
            pad = g_total - grau_petit
            complets = [0] * pad + coefs_petits
            return [
                _cel_la_monomi(complets[i], g_total - i, forcar_signe=(complets[i] > 0 and i > pad), mostrar_zero=False)
                for i in range(g_total + 1)
            ]

        fila_p = _alinear_a_grau_total(p, g_p)
        fila_q = _alinear_a_grau_total(q, g_q)

        files_parcials = []
        acumulat = [0] * (g_total + 1)
        passos = []

        passos.append({
            "titol": "1. Col·loquem P(x) a dalt i Q(x) a sota",
            "files_visibles": 2,
            "mostrar_total": False,
            "explicacio": (
                "Escrivim el polinomi P(x) a dalt i Q(x) a sota, reservant columnes a l'esquerra "
                f"fins al grau {g_total} (que és la suma dels graus {g_p} + {g_q})."
            ),
            "detall": "Multiplicarem cada terme de Q(x) (de dreta a esquerra) per tot P(x).",
        })

        for pas_idx, g_terme_q in enumerate(range(0, g_q + 1)):
            coef_q = q[g_q - g_terme_q]
            parcial = [0] * (g_total + 1)
            for idx_p, coef_p in enumerate(p):
                g_terme_p = g_p - idx_p
                g_res = g_terme_p + g_terme_q
                parcial[g_total - g_res] = coef_p * coef_q

            for k in range(g_total + 1):
                acumulat[k] += parcial[k]

            cel_les_parc = [
                _cel_la_monomi(parcial[k], g_total - k, forcar_signe=True, mostrar_zero=False)
                for k in range(g_total + 1)
            ]
            terme_q_txt = _terme_str(coef_q, g_terme_q, es_primer=True)
            files_parcials.append({"etiqueta": f"× ({terme_q_txt})", "cel_les": cel_les_parc})

            passos.append({
                "titol": f"{pas_idx + 2}. Multipliquem P(x) per {terme_q_txt}",
                "files_visibles": 2 + len(files_parcials),
                "mostrar_total": False,
                "explicacio": (
                    f"Multipliquem cada terme de P(x) per {terme_q_txt} (recorda: es multipliquen els coeficients "
                    "i se sumen els exponents de la 'x') i col·loquem cada resultat a la seva columna."
                ),
                "detall": f"Fila parcial: {_polinomi_str(parcial)}",
            })

        fila_total = [
            _cel_la_monomi(acumulat[k], g_total - k, forcar_signe=(k > 0), mostrar_zero=True)
            for k in range(g_total + 1)
        ]

        passos.append({
            "titol": f"{len(passos) + 1}. Sumem les columnes per obtenir el producte",
            "files_visibles": 2 + len(files_parcials) + 1,
            "mostrar_total": True,
            "explicacio": (
                "Sumem verticalment tots els termes semblants de cada columna per obtenir el polinomi final."
            ),
            "detall": f"Resultat final: P(x) · Q(x) = {_polinomi_str(acumulat)}",
        })

        totes_les_files = [
            {"etiqueta": "P(x)", "cel_les": fila_p},
            {"etiqueta": "Q(x)", "cel_les": fila_q, "linia_sota": True},
        ] + files_parcials + [
            {"etiqueta": "Total", "cel_les": fila_total, "es_resultat": True}
        ]

        return {
            "id": ex_id,
            "tipus": "multiplicacio",
            "titol_mode": "Multiplicació de Polinomis:  P(x) · Q(x)",
            "enunciat": f"({p_str})  ·  ({q_str})",
            "solucio_text": f"P(x) · Q(x) = {_polinomi_str(acumulat)}",
            "graella": {
                "capcaleres": caps,
                "operador": "×",
                "files": totes_les_files,
            },
            "passos": passos,
        }

    return generar_multiplicacio_polinomis(ultim_id=None)


# ==============================================================================
# Polinomis per dividir (Divisió Tradicional amb Caixa i Regla de Ruffini)
# ==============================================================================
def generar_divisio_polinomis(ultim_id=None):
    """
    Genera alternativament (50% / 50%):
    - Divisió per la Regla de Ruffini: P(x) entre (x - r) o (x + r)
    - Divisió tradicional amb caixa: P(x) de grau 3 entre D(x) de grau 2 (amb prova pas a pas)
    """
    if random.choice(["ruffini", "caixa"]) == "ruffini":
        return _generar_divisio_ruffini(ultim_id)
    return _generar_divisio_caixa(ultim_id)


def _generar_divisio_ruffini(ultim_id=None):
    """Genera una divisió de polinomi P(x) (grau 3) entre (x - arrel) aplicant Ruffini."""
    for _ in range(200):
        arrel = random.choice([n for n in range(-4, 5) if n != 0])
        c3 = random.choice([n for n in range(-3, 4) if n != 0])
        c2 = random.randint(-5, 5)
        c1 = random.randint(-6, 6)
        c0 = random.randint(-8, 8)
        p = [c3, c2, c1, c0]
        divisor = [1, -arrel]

        p_str = _polinomi_str(p)
        div_str = _polinomi_str(divisor)
        ex_id = f"RUFFINI:{p_str}|{div_str}"
        if ex_id == ultim_id:
            continue

        fila_sup = [c3, c2, c1, c0]
        fila_mig = [None, None, None, None]
        fila_inf = [c3, None, None, None]

        for i in range(1, 4):
            prod = fila_inf[i - 1] * arrel
            fila_mig[i] = prod
            fila_inf[i] = fila_sup[i] + prod

        quocient = fila_inf[:3]
        residu = fila_inf[3]
        q_str = _polinomi_str(quocient)

        passos = []
        passos.append({
            "titol": "1. Preparem la taula de Ruffini",
            "cols_fetes": 0,
            "explicacio": (
                f"Com que el divisor és ({div_str}), podem aplicar la regla de Ruffini! "
                f"Posem l'arrel r = {arrel} (el nombre canviat de signe) a l'esquerra, "
                "i els coeficients complets de P(x) a la fila superior."
            ),
            "detall": f"Coeficients de P(x): {c3},  {c2},  {c1},  {c0}   |   Arrel a l'esquerra: r = {arrel}",
        })

        passos.append({
            "titol": "2. Baixem el primer coeficient",
            "cols_fetes": 1,
            "explicacio": (
                f"Baixem directament el primer coeficient ({c3}) a sota de la línia horitzontal."
            ),
            "detall": f"Primer coeficient del quocient: {c3}",
        })

        noms_col = ["x²", "x", "terme independent (residu)"]
        for col in range(1, 4):
            prev = fila_inf[col - 1]
            prod = fila_mig[col]
            sup = fila_sup[col]
            suma = fila_inf[col]
            passos.append({
                "titol": f"{col + 2}. Multipliquem per {arrel} i sumem (columna {col + 1})",
                "cols_fetes": col + 1,
                "explicacio": (
                    f"Multipliquem {prev} · ({arrel}) = {prod} i ho posem sota {sup}. "
                    f"Després sumem verticalment: {sup} + ({prod}) = {suma}."
                ),
                "detall": (
                    f"Aquest últim nombre ({residu}) és el RESIDU de la divisió!"
                    if col == 3
                    else f"Obtenim el coeficient de {noms_col[col - 1]}: {suma}"
                ),
            })

        return {
            "id": ex_id,
            "tipus": "divisio",
            "subtipus": "ruffini",
            "titol_mode": "Divisió de Polinomis:  Regla de Ruffini",
            "enunciat": f"({p_str})  :  ({div_str})",
            "solucio_text": f"Quocient: {q_str}   |   Residu: {residu}",
            "ruffini": {
                "arrel": arrel,
                "capcaleres": ["x³", "x²", "x", "Indep."],
                "fila_sup": fila_sup,
                "fila_mig": fila_mig,
                "fila_inf": fila_inf,
            },
            "passos": passos,
        }

    return _generar_divisio_ruffini(ultim_id=None)


def _generar_divisio_caixa(ultim_id=None):
    """
    Genera una divisió tradicional amb caixa de P(x) (grau 3) entre D(x) (grau 2),
    construïda a partir de P(x) = D(x)·Q(x) + R(x) perquè els coeficients siguin enters nets,
    i inclou la prova de la divisió pas a pas (multiplicació vertical + suma del residu).
    """
    for _ in range(200):
        d1 = random.choice([n for n in range(-4, 5) if n != 0])
        d0 = random.choice([n for n in range(-4, 5) if n != 0])
        divisor = [1, d1, d0]

        q1 = random.choice([n for n in range(-3, 4) if n != 0])
        q0 = random.choice([n for n in range(-4, 5) if n != 0])
        quocient = [q1, q0]

        r1 = random.randint(-5, 5)
        r0 = random.randint(-6, 6)
        residu = [r1, r0]

        p3 = 1 * q1
        p2 = 1 * q0 + d1 * q1
        p1 = d1 * q0 + d0 * q1 + r1
        p0 = d0 * q0 + r0
        dividend = [p3, p2, p1, p0]

        p_str = _polinomi_str(dividend)
        d_str = _polinomi_str(divisor)
        q_str = _polinomi_str(quocient)
        r_str = _polinomi_str(residu)

        ex_id = f"CAIXA:{p_str}|{d_str}"
        if ex_id == ultim_id:
            continue

        sub1 = [-q1, -q1 * d1, -q1 * d0]
        resta1 = [p2 + sub1[1], p1 + sub1[2], p0]

        sub2 = [-q0, -q0 * d1, -q0 * d0]

        blocs_pas1 = [
            _normalitzar_superindex(
                f"{_terme_str(sub1[0], 3, True)}{_terme_str(sub1[1], 2, False)}{_terme_str(sub1[2], 1, False)}"
            ),
            _normalitzar_superindex(f"   {_polinomi_str([resta1[0], resta1[1]])} {_terme_str(p0, 0, False)}"),
        ]
        blocs_pas2 = [
            _normalitzar_superindex(
                f"   {_terme_str(sub2[0], 2, True)}{_terme_str(sub2[1], 1, False)}{_terme_str(sub2[2], 0, False)}"
            ),
            _normalitzar_superindex(f"      Residu: {r_str}"),
        ]

        q1_txt = _terme_str(q1, 1, True)
        q0_txt = _terme_str(q0, 0, False).strip()

        # Càlculs de la prova pas a pas: d(x) * Q(x) + R(x) = D(x)
        # Producte 1: d(x) * q0 (graus 2, 1, 0) -> columnes [x³, x², x, Indep.]
        prod_q0 = [0, 1 * q0, d1 * q0, d0 * q0]
        # Producte 2: d(x) * (q1*x) (graus 3, 2, 1) -> columnes [x³, x², x, Indep.]
        prod_q1x = [1 * q1, d1 * q1, d0 * q1, 0]
        # Producte total: d(x) * Q(x)
        prod_total = [prod_q0[i] + prod_q1x[i] for i in range(4)]
        # Fila residu: [0, 0, r1, r0]
        fila_residu_nums = [0, 0, r1, r0]
        # Suma final: d(x) * Q(x) + R(x) == dividend
        suma_final = [prod_total[i] + fila_residu_nums[i] for i in range(4)]

        prova_graella = {
            "capcaleres": _capcaleres_grau(3),
            "files": [
                {
                    "etiqueta": "d(x)",
                    "cel_les": [
                        "",
                        _cel_la_monomi(1, 2, forcar_signe=False),
                        _cel_la_monomi(d1, 1, forcar_signe=True),
                        _cel_la_monomi(d0, 0, forcar_signe=True),
                    ],
                },
                {
                    "etiqueta": "× Q(x)",
                    "linia_sota": True,
                    "cel_les": [
                        "",
                        "",
                        _cel_la_monomi(q1, 1, forcar_signe=False),
                        _cel_la_monomi(q0, 0, forcar_signe=True),
                    ],
                },
                {
                    "etiqueta": f"× ({q0_txt})",
                    "cel_les": [
                        _cel_la_monomi(prod_q0[k], 3 - k, forcar_signe=True, mostrar_zero=False)
                        for k in range(4)
                    ],
                },
                {
                    "etiqueta": f"× ({q1_txt})",
                    "cel_les": [
                        _cel_la_monomi(prod_q1x[k], 3 - k, forcar_signe=True, mostrar_zero=False)
                        for k in range(4)
                    ],
                },
                {
                    "etiqueta": "Producte",
                    "linia_sobre": True,
                    "cel_les": [
                        _cel_la_monomi(prod_total[k], 3 - k, forcar_signe=(k > 0), mostrar_zero=True)
                        for k in range(4)
                    ],
                },
                {
                    "etiqueta": "+ R(x)",
                    "cel_les": [
                        _cel_la_monomi(fila_residu_nums[k], 3 - k, forcar_signe=True, mostrar_zero=False)
                        for k in range(4)
                    ],
                },
                {
                    "etiqueta": "D(x)",
                    "linia_sobre": True,
                    "es_resultat": True,
                    "cel_les": [
                        _cel_la_monomi(suma_final[k], 3 - k, forcar_signe=(k > 0), mostrar_zero=True)
                        for k in range(4)
                    ],
                },
            ],
        }

        passos = [
            {
                "titol": "1. Col·loquem el dividend a l'esquerra i el divisor a la caixa",
                "nivell_caixa": 0,
                "explicacio": (
                    "Ordenem el dividend D(x) i el divisor d(x) de major a menor grau. "
                    "Dividirem sempre el primer terme del dividend entre el primer terme del divisor."
                ),
                "detall": f"Dividend: {p_str}   |   Divisor: {d_str}",
            },
            {
                "titol": f"2. Dividim {_terme_str(p3, 3, True)} entre x² → {q1_txt}",
                "nivell_caixa": 1,
                "explicacio": (
                    f"El primer terme del quocient és {q1_txt}. Multipliquem ({q1_txt}) · ({d_str}), "
                    "canviem els signes per restar i baixem el terme següent."
                ),
                "detall": f"Quocient parcial: {q1_txt}   |   Resta parcial: {_polinomi_str(resta1)}",
            },
            {
                "titol": f"3. Dividim {_terme_str(resta1[0], 2, True)} entre x² → {q0_txt}",
                "nivell_caixa": 2,
                "explicacio": (
                    f"El segon terme del quocient és {q0_txt}. Multipliquem ({q0_txt}) · ({d_str}), "
                    "canviem els signes i sumem per obtenir el residu final."
                ),
                "detall": f"Com que el grau del residu ({r_str}) és menor que el del divisor (grau 2), la divisió acaba.",
            },
            {
                "titol": "4. Prova (pas 1): Multipliquem el divisor pel terme independent del quocient",
                "nivell_caixa": 3,
                "files_prova": 3,
                "explicacio": (
                    f"Comencem la prova col·locant d(x) = ({d_str}) a dalt i Q(x) = ({q_str}) a sota. "
                    f"Multipliquem tot el divisor per {q0_txt}."
                ),
                "detall": f"1r producte parcial: ({d_str}) · ({q0_txt}) = {_polinomi_str(prod_q0)}",
            },
            {
                "titol": "5. Prova (pas 2): Multipliquem pel terme en x i sumem el producte",
                "nivell_caixa": 3,
                "files_prova": 5,
                "explicacio": (
                    f"Ara multipliquem el divisor ({d_str}) per {q1_txt} i sumem les columnes "
                    "per obtenir el resultat complet de multiplicar d(x) · Q(x)."
                ),
                "detall": f"Producte d(x) · Q(x) = {_polinomi_str(prod_total)}",
            },
            {
                "titol": "6. Prova (pas 3): Sumem el residu R(x) al producte",
                "nivell_caixa": 3,
                "files_prova": 7,
                "explicacio": (
                    f"Finalment, col·loquem el residu R(x) = ({r_str}) a sota del producte i sumem per columnes. "
                    "Comprovem que obtenim exactament el dividend inicial D(x)!"
                ),
                "detall": f"Comprovat!  {_polinomi_str(prod_total)} + ({r_str}) = {p_str} = D(x)",
            },
        ]

        return {
            "id": ex_id,
            "tipus": "divisio",
            "subtipus": "caixa",
            "titol_mode": "Divisió de Polinomis:  Mètode Tradicional (Caixa)",
            "enunciat": f"({p_str})  :  ({d_str})",
            "solucio_text": f"Quocient: {q_str}   |   Residu: {r_str}",
            "caixa_div": {
                "dividend": p_str,
                "divisor": d_str,
                "quocient_pas1": q1_txt,
                "quocient_complet": q_str,
                "linies_pas1": blocs_pas1,
                "linies_pas2": blocs_pas2,
                "prova_graella": prova_graella,
            },
            "passos": passos,
        }

    return _generar_divisio_caixa(ultim_id=None)