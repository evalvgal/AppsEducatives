"""
Model de dades i generador gramatical per a l'Anàlisi Sintàctica en Català
amb el mètode de l'arbre sintàctic descendent (Art., Sust., Verb, Adj., Det., C.N, C.D, C.C., Subj., Pred., O).

Inclou dos blocs clarament diferenciats:
- Frases Nivell Fàcil
- Frases Nivell Difícil (amb complements circumstancials de lloc, temps, mode, companyia, instrument i quantitat)
"""
import random


def _construir_arbre_oracio(subjecte_spec, verb_text, complements_spec, nivell_nom, ex_id):
    """
    Construeix l'estructura completa de tokens, línies ortogonals (claus descendents)
    i passos pedagògics per dibuixar l'arbre sintàctic exactament com a la pissarra:
      Paraules -> Categories -> Det. / C.N -> C.D / C.C. -> Subj. i Pred. -> O
    """
    tokens = []
    passos = []

    # ------------------------------------------------------------------
    # 1. SUBJECTE: [Art, Sust] o [Art, Sust, Adj]
    # ------------------------------------------------------------------
    idx_art_s = len(tokens)
    tokens.append({"text": subjecte_spec["art"], "cat": "Art.", "rol": "subj"})
    idx_sust_s = len(tokens)
    tokens.append({"text": subjecte_spec["sust"], "cat": "Sust.", "rol": "subj"})

    idx_adj_s = None
    if subjecte_spec.get("adj"):
        idx_adj_s = len(tokens)
        tokens.append({"text": subjecte_spec["adj"], "cat": "Adj.", "rol": "subj"})

    # ------------------------------------------------------------------
    # 2. VERB (Nucli del Predicat)
    # ------------------------------------------------------------------
    idx_verb = len(tokens)
    tokens.append({"text": verb_text, "cat": "Verb", "rol": "pred"})

    # ------------------------------------------------------------------
    # 3. COMPLEMENTS DEL PREDICAT (C.D, C.C.Lloc, C.C.Temps, C.C.Mode, etc.)
    # ------------------------------------------------------------------
    blocs_complements = []
    for comp in complements_spec:
        inici_idx = len(tokens)
        for paraula, cat in comp["paraules"]:
            tokens.append({"text": paraula, "cat": cat, "rol": "pred"})
        fi_idx = len(tokens) - 1
        blocs_complements.append({
            "funcio": comp["funcio"],
            "nom_llarg": comp["nom_llarg"],
            "estructura": comp["estructura"],
            "inici": inici_idx,
            "fi": fi_idx,
            "text_complet": " ".join(p for p, _ in comp["paraules"]),
        })

    frase_completa = " ".join(t["text"] for t in tokens)

    # ------------------------------------------------------------------
    # CONSTRUCCIÓ DELS PASSOS DE L'ARBRE SINTÀCTIC
    # ------------------------------------------------------------------
    resum_cats = ",  ".join(f"{t['text']} ({t['cat']})" for t in tokens)
    passos.append({
        "titol": "1. Identifiquem la categoria de cada paraula",
        "mostrar_categories": True,
        "connectors": [],
        "explicacio": (
            "Escrivim a sota de cada paraula la seva categoria gramatical: "
            "Article (Art.), Substantiu (Sust.), Verb, Adjectiu (Adj.), Preposició (Prep.) o Adverbi (Adv.)."
        ),
        "detall": resum_cats,
    })

    connectors_acumulats = []

    detalls_pas2 = []
    connectors_acumulats.append({
        "tipus": "branca",
        "x1_idx": idx_art_s,
        "x2_idx": idx_sust_s,
        "x_tronc_idx": idx_sust_s,
        "y_nivell": 1,
        "y_fi_tronc": 3,
        "etiqueta_branca": "Det.",
        "etiqueta_branca_idx": idx_art_s,
        "color_rol": "det",
    })
    detalls_pas2.append(f"«{subjecte_spec['art']}» fa de Determinant (Det.) del nucli «{subjecte_spec['sust']}»")

    if idx_adj_s is not None:
        connectors_acumulats.append({
            "tipus": "branca",
            "x1_idx": idx_sust_s,
            "x2_idx": idx_adj_s,
            "x_tronc_idx": idx_sust_s,
            "y_nivell": 1.45,
            "y_fi_tronc": 3,
            "etiqueta_branca": "C.N / S.Adj.",
            "etiqueta_branca_idx": idx_adj_s,
            "color_rol": "cn",
        })
        detalls_pas2.append(f"«{subjecte_spec['adj']}» fa de Complement del Nom (C.N / S.Adj.)")

    for bloc in blocs_complements:
        est = bloc["estructura"]
        i0 = bloc["inici"]
        if est == "det_sust":
            connectors_acumulats.append({
                "tipus": "branca",
                "x1_idx": i0,
                "x2_idx": i0 + 1,
                "x_tronc_idx": i0 + 1,
                "y_nivell": 1,
                "y_fi_tronc": 2.2,
                "etiqueta_branca": "Det.",
                "etiqueta_branca_idx": i0,
                "color_rol": "det",
            })
            bloc["nucli_idx"] = i0 + 1
            detalls_pas2.append(f"«{tokens[i0]['text']}» és Det. de «{tokens[i0 + 1]['text']}»")

        elif est == "det_sust_adj":
            connectors_acumulats.append({
                "tipus": "branca",
                "x1_idx": i0,
                "x2_idx": i0 + 1,
                "x_tronc_idx": i0 + 1,
                "y_nivell": 1,
                "y_fi_tronc": 2.2,
                "etiqueta_branca": "Det.",
                "etiqueta_branca_idx": i0,
                "color_rol": "det",
            })
            connectors_acumulats.append({
                "tipus": "branca",
                "x1_idx": i0 + 1,
                "x2_idx": i0 + 2,
                "x_tronc_idx": i0 + 1,
                "y_nivell": 1.45,
                "y_fi_tronc": 2.2,
                "etiqueta_branca": "C.N / S.Adj.",
                "etiqueta_branca_idx": i0 + 2,
                "color_rol": "cn",
            })
            bloc["nucli_idx"] = i0 + 1
            detalls_pas2.append(
                f"«{tokens[i0]['text']}» és Det. i «{tokens[i0 + 2]['text']}» és C.N / S.Adj. de «{tokens[i0 + 1]['text']}»"
            )

        elif est == "prep_det_sust":
            connectors_acumulats.append({
                "tipus": "branca",
                "x1_idx": i0 + 1,
                "x2_idx": i0 + 2,
                "x_tronc_idx": i0 + 2,
                "y_nivell": 1,
                "y_fi_tronc": 1.75,
                "etiqueta_branca": "Det.",
                "etiqueta_branca_idx": i0 + 1,
                "color_rol": "det",
            })
            connectors_acumulats.append({
                "tipus": "branca",
                "x1_idx": i0,
                "x2_idx": i0 + 2,
                "x_tronc_idx": i0 + 1,
                "y_nivell": 1.75,
                "y_fi_tronc": 2.35,
                "etiqueta_branca": "Enllaç",
                "etiqueta_branca_idx": i0,
                "color_rol": "cn",
            })
            bloc["nucli_idx"] = i0 + 1
            detalls_pas2.append(
                f"«{tokens[i0]['text']}» (Enllaç) introdueix el sintagma preposicional «{bloc['text_complet']}»"
            )

        elif est == "prep_sust":
            connectors_acumulats.append({
                "tipus": "branca",
                "x1_idx": i0,
                "x2_idx": i0 + 1,
                "x_tronc_idx": i0 + 1,
                "y_nivell": 1.25,
                "y_fi_tronc": 2.2,
                "etiqueta_branca": "Enllaç",
                "etiqueta_branca_idx": i0,
                "color_rol": "cn",
            })
            bloc["nucli_idx"] = i0 + 1
            detalls_pas2.append(
                f"«{tokens[i0]['text']}» (Enllaç) s'uneix al nucli «{tokens[i0 + 1]['text']}»"
            )

        else:
            connectors_acumulats.append({
                "tipus": "tronc",
                "x_idx": i0,
                "y_inici": 0,
                "y_fi": 2.2,
                "color_rol": "cn",
            })
            bloc["nucli_idx"] = i0
            detalls_pas2.append(f"«{tokens[i0]['text']}» és un adverbi que funciona com a nucli directe")

    passos.append({
        "titol": "2. Agrupem determinants, enllaços i complements del nom",
        "mostrar_categories": True,
        "connectors": list(connectors_acumulats),
        "explicacio": (
            "Unim cada article amb el seu substantiu indicant «Det.», els adjectius amb «C.N / S.Adj.» "
            "i les preposicions amb «Enllaç» mitjançant línies rectes descendents."
        ),
        "detall": " · ".join(detalls_pas2[:3]),
    })

    y_eix_verb_actual = 0.0
    for idx_b, bloc in enumerate(blocs_complements):
        y_conn = 2.2 + idx_b * 0.48
        y_eix_verb_actual = max(y_eix_verb_actual, y_conn)
        connectors_acumulats.append({
            "tipus": "complement_verb",
            "x_verb_idx": idx_verb,
            "x_comp_idx": bloc["nucli_idx"],
            "y_inici_verb": 0 if idx_b == 0 else (2.2 + (idx_b - 1) * 0.48),
            "y_inici_comp": 2.2,
            "y_conn": y_conn,
            "etiqueta": bloc["funcio"],
            "color_rol": "comp",
        })

        passos.append({
            "titol": f"{len(passos) + 1}. Identifiquem el {bloc['funcio']} ({bloc['nom_llarg']})",
            "mostrar_categories": True,
            "connectors": list(connectors_acumulats),
            "explicacio": (
                f"El grup «{bloc['text_complet']}» complementa el verb «{verb_text}» i fa la funció "
                f"de {bloc['nom_llarg']} ({bloc['funcio']}). L'unim a l'eix del verb."
            ),
            "detall": f"Funció sintàctica: {bloc['funcio']} = «{bloc['text_complet']}»",
        })

    y_oracio = max(3.15, 2.2 + len(blocs_complements) * 0.48 + 0.35)
    connectors_acumulats.append({
        "tipus": "oracio_final",
        "x_subj_idx": idx_sust_s,
        "x_pred_idx": idx_verb,
        "y_inici_subj": 3,
        "y_inici_pred": y_eix_verb_actual if blocs_complements else 0,
        "y_oracio": y_oracio,
        "color_rol": "oracio",
    })

    subj_txt = " ".join(
        [subjecte_spec["art"], subjecte_spec["sust"]]
        + ([subjecte_spec["adj"]] if subjecte_spec.get("adj") else [])
    )
    pred_txt = " ".join([verb_text] + [b["text_complet"] for b in blocs_complements])

    passos.append({
        "titol": f"{len(passos) + 1}. Unim Subjecte (Subj.) i Predicat (Pred.) en l'Oració (O)",
        "mostrar_categories": True,
        "connectors": list(connectors_acumulats),
        "explicacio": (
            "Finalment, prolonguem l'eix principal del substantiu nucli com a Subjecte (Subj.) "
            "i l'eix del verb com a Predicat (Pred.), i els unim a la base en el node O (Oració)."
        ),
        "detall": f"Subj.: «{subj_txt}»   |   Pred.: «{pred_txt}»",
    })

    return {
        "id": ex_id,
        "nivell": nivell_nom,
        "frase": frase_completa,
        "tokens": tokens,
        "y_max_arbre": y_oracio + 0.65,
        "solucio_resum": f"Subj.: {subj_txt}  |  Pred.: {pred_txt}",
        "passos": passos,
    }


# ==============================================================================
# Frases Nivell Fàcil
# ==============================================================================
_SUBJECTES_FACILS = [
    {"art": "El", "sust": "gat", "adj": None},
    {"art": "La", "sust": "nena", "adj": None},
    {"art": "El", "sust": "nen", "adj": None},
    {"art": "El", "sust": "gos", "adj": None},
    {"art": "La", "sust": "mestra", "adj": None},
    {"art": "L'", "sust": "avi", "adj": None},
    {"art": "La", "sust": "mare", "adj": None},
    {"art": "El", "sust": "pare", "adj": None},
    {"art": "El", "sust": "forner", "adj": None},
    {"art": "La", "sust": "pintora", "adj": None},
]

_PREDICATS_FACILS = [
    {
        "verb": "menja",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust_adj",
                "paraules": [("un", "Art."), ("peix", "Sust."), ("blau", "Adj.")],
            }
        ],
    },
    {
        "verb": "llegeix",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust_adj",
                "paraules": [("un", "Art."), ("llibre", "Sust."), ("nou", "Adj.")],
            }
        ],
    },
    {
        "verb": "compra",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust_adj",
                "paraules": [("una", "Art."), ("poma", "Sust."), ("vermella", "Adj.")],
            }
        ],
    },
    {
        "verb": "dibuixa",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust_adj",
                "paraules": [("una", "Art."), ("casa", "Sust."), ("gran", "Adj.")],
            }
        ],
    },
    {
        "verb": "mira",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust",
                "paraules": [("la", "Art."), ("lluna", "Sust.")],
            }
        ],
    },
    {
        "verb": "porta",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust_adj",
                "paraules": [("una", "Art."), ("motxilla", "Sust."), ("verda", "Adj.")],
            }
        ],
    },
    {
        "verb": "escriu",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust_adj",
                "paraules": [("una", "Art."), ("carta", "Sust."), ("llarga", "Adj.")],
            }
        ],
    },
    {
        "verb": "obre",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust_adj",
                "paraules": [("la", "Art."), ("finestra", "Sust."), ("petita", "Adj.")],
            }
        ],
    },
]


def generar_frase_facil(ultima_id=None):
    """
    Genera una frase del Nivell Fàcil amb sentit gramatical i estructura
    d'arbre sintàctic senzilla (Subjecte + Verb + C.D).
    """
    if ultima_id is None:
        subj = _SUBJECTES_FACILS[0]
        pred = _PREDICATS_FACILS[0]
        ex_id = "FACIL:El gat menja un peix blau"
        return _construir_arbre_oracio(subj, pred["verb"], pred["complements"], "facil", ex_id)

    for _ in range(200):
        subj = random.choice(_SUBJECTES_FACILS)
        pred = random.choice(_PREDICATS_FACILS)
        frase_prov = f"{subj['art']} {subj['sust']} {pred['verb']} " + " ".join(
            p for c in pred["complements"] for p, _ in c["paraules"]
        )
        ex_id = f"FACIL:{frase_prov}"
        if ex_id == ultima_id:
            continue
        return _construir_arbre_oracio(subj, pred["verb"], pred["complements"], "facil", ex_id)

    return generar_frase_facil(ultima_id=None)


# ==============================================================================
# Frases Nivell Difícil
# ==============================================================================
_SUBJECTES_DIFICILS = [
    {"art": "El", "sust": "gat", "adj": "negre"},
    {"art": "La", "sust": "nena", "adj": "petita"},
    {"art": "El", "sust": "nen", "adj": "ros"},
    {"art": "La", "sust": "mestra", "adj": "nova"},
    {"art": "El", "sust": "gos", "adj": "blanc"},
    {"art": "El", "sust": "cuiner", "adj": "expert"},
    {"art": "La", "sust": "noia", "adj": "alegre"},
    {"art": "El", "sust": "germà", "adj": "gran"},
]

_PLANTILLES_DIFICILS = [
    {
        "verb": "menja",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust_adj",
                "paraules": [("un", "Art."), ("peix", "Sust."), ("blau", "Adj.")],
            },
            {
                "funcio": "C.C.Lloc",
                "nom_llarg": "Complement Circumstancial de Lloc",
                "estructura": "prep_det_sust",
                "paraules": [("a", "Prep."), ("la", "Art."), ("cuina", "Sust.")],
            },
        ],
    },
    {
        "verb": "llegeix",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust",
                "paraules": [("un", "Art."), ("conte", "Sust.")],
            },
            {
                "funcio": "C.C.Temps",
                "nom_llarg": "Complement Circumstancial de Temps",
                "estructura": "adv",
                "paraules": [("ahir", "Adv.")],
            },
        ],
    },
    {
        "verb": "juga",
        "complements": [
            {
                "funcio": "C.C.Lloc",
                "nom_llarg": "Complement Circumstancial de Lloc",
                "estructura": "prep_det_sust",
                "paraules": [("al", "Prep."), ("parc", "Sust.")],
            },
            {
                "funcio": "C.C.Temps",
                "nom_llarg": "Complement Circumstancial de Temps",
                "estructura": "adv",
                "paraules": [("avui", "Adv.")],
            },
        ],
    },
    {
        "verb": "escriu",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust",
                "paraules": [("la", "Art."), ("redacció", "Sust.")],
            },
            {
                "funcio": "C.C.Mode",
                "nom_llarg": "Complement Circumstancial de Mode",
                "estructura": "adv",
                "paraules": [("ràpidament", "Adv.")],
            },
        ],
    },
    {
        "verb": "passeja",
        "complements": [
            {
                "funcio": "C.C.Companyia",
                "nom_llarg": "Complement Circumstancial de Companyia",
                "estructura": "prep_det_sust",
                "paraules": [("amb", "Prep."), ("els", "Art."), ("amics", "Sust.")],
            },
            {
                "funcio": "C.C.Lloc",
                "nom_llarg": "Complement Circumstancial de Lloc",
                "estructura": "prep_det_sust",
                "paraules": [("per", "Prep."), ("la", "Art."), ("platja", "Sust.")],
            },
        ],
    },
    {
        "verb": "talla",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust",
                "paraules": [("el", "Art."), ("pa", "Sust.")],
            },
            {
                "funcio": "C.C.Instrument",
                "nom_llarg": "Complement Circumstancial d'Instrument",
                "estructura": "prep_det_sust",
                "paraules": [("amb", "Prep."), ("un", "Art."), ("ganivet", "Sust.")],
            },
        ],
    },
    {
        "verb": "estudia",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust",
                "paraules": [("la", "Art."), ("lliçó", "Sust.")],
            },
            {
                "funcio": "C.C.Quantitat",
                "nom_llarg": "Complement Circumstancial de Quantitat",
                "estructura": "adv",
                "paraules": [("molt", "Adv.")],
            },
        ],
    },
    {
        "verb": "pinta",
        "complements": [
            {
                "funcio": "C.D",
                "nom_llarg": "Complement Directe",
                "estructura": "det_sust",
                "paraules": [("un", "Art."), ("quadre", "Sust.")],
            },
            {
                "funcio": "C.C.Mode",
                "nom_llarg": "Complement Circumstancial de Mode",
                "estructura": "adv",
                "paraules": [("bé", "Adv.")],
            },
            {
                "funcio": "C.C.Temps",
                "nom_llarg": "Complement Circumstancial de Temps",
                "estructura": "adv",
                "paraules": [("demà", "Adv.")],
            },
        ],
    },
]


def generar_frase_dificil(ultima_id=None):
    """
    Genera una frase del Nivell Difícil amb sentit gramatical que incorpora
    complements circumstancials (C.C.Lloc, C.C.Temps, C.C.Mode, C.C.Companyia,
    C.C.Instrument, C.C.Quantitat) i complements del nom.
    """
    for _ in range(200):
        subj = random.choice(_SUBJECTES_DIFICILS)
        pred = random.choice(_PLANTILLES_DIFICILS)
        complements_ajustats = []
        for c in pred["complements"]:
            c_copia = dict(c)
            if len(c["paraules"]) == 2 and c["paraules"][0][1] == "Prep.":
                c_copia["estructura"] = "prep_sust"
            complements_ajustats.append(c_copia)

        frase_prov = f"{subj['art']} {subj['sust']} {subj['adj']} {pred['verb']} " + " ".join(
            p for c in complements_ajustats for p, _ in c["paraules"]
        )
        ex_id = f"DIFICIL:{frase_prov}"
        if ex_id == ultima_id:
            continue
        return _construir_arbre_oracio(subj, pred["verb"], complements_ajustats, "dificil", ex_id)

    return generar_frase_dificil(ultima_id=None)