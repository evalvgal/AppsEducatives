"""
Vista gràfica amb Pygame per a l'aplicació d'Anàlisi Sintàctica en Català.
Dibuixa pas a pas l'arbre sintàctic descendent (com a la pissarra escolar):
- Paraules a la part superior
- Categories morfològiques sota cada paraula (Art., Sust., Verb, Adj., Prep., Adv.)
- Branques descendents ortogonals per a Det., C.N / S.Adj., Enllaç, C.D i C.C.
- Eixos principals del Subjecte (Subj.) i del Predicat (Pred.) units en el node O (Oració)
- Explicacions pas a pas i requadres finals ajustats dinàmicament (multilínia i sense desbordaments)
- Botons 'Pas següent' (que canvia a 'Completat') i 'Nova frase'
- Versió i autora a la cantonada inferior dreta
"""
import pygame
from versio_analisisSintactic import VERSIO, AUTORA


class VistaAnalisisSintactic:
    def __init__(self):
        pygame.init()

        info = pygame.display.Info()
        self.amplada = info.current_w if info.current_w > 0 else 1280
        self.alcada = info.current_h if info.current_h > 0 else 800

        self.pantalla_completa = True
        self.pantalla = pygame.display.set_mode((self.amplada, self.alcada), pygame.FULLSCREEN)
        pygame.display.set_caption(f"Anàlisi Sintàctica · Arbre Sintàctic ({VERSIO})")

        self.rellotge = pygame.time.Clock()

        # Paleta visual coherent amb AppsEducatives
        self.BLANC = (255, 255, 255)
        self.FONS = (242, 247, 252)
        self.CAIXA = (255, 255, 255)
        self.VORA = (195, 207, 220)
        self.TEXT = (33, 47, 61)
        self.TEXT_SUAU = (100, 116, 139)

        self.BLAU = (36, 123, 179)
        self.BLAU_HOVER = (66, 149, 204)
        self.BLAU_SUAU = (232, 244, 253)

        self.VERD = (67, 160, 71)
        self.VERD_HOVER = (92, 184, 96)
        self.VERD_SUAU = (232, 245, 233)

        self.TARONJA = (230, 126, 34)
        self.TARONJA_HOVER = (243, 156, 75)
        self.TARONJA_SUAU = (254, 243, 226)

        self.LILA = (142, 68, 173)
        self.LILA_SUAU = (245, 236, 250)

        self.VERMELL = (229, 67, 53)
        self.VERMELL_HOVER = (239, 95, 82)

        self.GRIS_BOTO = (213, 219, 226)
        self.GRIS_HOVER = (195, 203, 212)

        self._carregar_fonts()

    def _carregar_fonts(self):
        escala = min(self.amplada / 1440.0, self.alcada / 900.0)
        escala = max(0.75, min(escala, 1.35))

        m_titol = int(38 * escala)
        m_subtitol = int(28 * escala)
        m_mitjana = int(22 * escala)
        m_text = int(19 * escala)
        m_petita = int(17 * escala)
        m_mini = max(13, int(15 * escala))
        m_micro = max(11, int(13 * escala))
        m_credits = max(13, int(15 * escala))

        try:
            self.font_titol = pygame.font.SysFont("Arial", m_titol, bold=True)
            self.font_subtitol = pygame.font.SysFont("Arial", m_subtitol, bold=True)
            self.font_mitjana = pygame.font.SysFont("Arial", m_mitjana, bold=True)
            self.font_text = pygame.font.SysFont("Arial", m_text)
            self.font_text_negreta = pygame.font.SysFont("Arial", m_text, bold=True)
            self.font_petita = pygame.font.SysFont("Arial", m_petita, bold=True)
            self.font_mini = pygame.font.SysFont("Arial", m_mini, bold=True)
            self.font_micro = pygame.font.SysFont("Arial", m_micro, bold=True)
            self.font_credits = pygame.font.SysFont("Arial", m_credits)
        except Exception:
            self.font_titol = pygame.font.Font(None, m_titol + 6)
            self.font_subtitol = pygame.font.Font(None, m_subtitol + 4)
            self.font_mitjana = pygame.font.Font(None, m_mitjana + 4)
            self.font_text = pygame.font.Font(None, m_text + 4)
            self.font_text_negreta = pygame.font.Font(None, m_text + 4)
            self.font_petita = pygame.font.Font(None, m_petita + 4)
            self.font_mini = pygame.font.Font(None, m_mini + 4)
            self.font_micro = pygame.font.Font(None, m_micro + 4)
            self.font_credits = pygame.font.Font(None, m_credits + 4)

    def alternar_pantalla_completa(self):
        self.pantalla_completa = not self.pantalla_completa
        if self.pantalla_completa:
            info = pygame.display.Info()
            self.amplada = info.current_w if info.current_w > 0 else 1280
            self.alcada = info.current_h if info.current_h > 0 else 800
            self.pantalla = pygame.display.set_mode((self.amplada, self.alcada), pygame.FULLSCREEN)
        else:
            self.amplada = 1280
            self.alcada = 800
            self.pantalla = pygame.display.set_mode((self.amplada, self.alcada), pygame.RESIZABLE)
        self._carregar_fonts()

    def gestionar_redimensio(self, nova_amplada, nova_alcada):
        if not self.pantalla_completa:
            self.amplada = max(1000, nova_amplada)
            self.alcada = max(700, nova_alcada)
            self.pantalla = pygame.display.set_mode((self.amplada, self.alcada), pygame.RESIZABLE)
            self._carregar_fonts()

    def obtenir_rect_sortir(self):
        return pygame.Rect(self.amplada - 165, 24, 138, 50)

    def _dibuixar_boto(self, rect, text, color_base, color_hover, font=None, color_text=None):
        font_usada = font or self.font_mitjana
        color_txt = color_text or self.BLANC
        pos_ratoli = pygame.mouse.get_pos()

        sobre = rect.collidepoint(pos_ratoli)
        r_dib = rect.inflate(6, 6) if sobre else rect
        color = color_hover if sobre else color_base

        pygame.draw.rect(self.pantalla, color, r_dib, border_radius=14)
        surf = font_usada.render(text, True, color_txt)
        if surf.get_width() > r_dib.width - 16:
            surf = self.font_petita.render(text, True, color_txt)
        self.pantalla.blit(surf, surf.get_rect(center=r_dib.center))
        return rect

    def _pintar_capcalera(self, titol):
        self.pantalla.fill(self.FONS)
        r_sortir = self.obtenir_rect_sortir()
        max_ample_titol = r_sortir.x - 60
        txt_titol = self.font_titol.render(titol, True, self.TEXT)
        if txt_titol.get_width() > max_ample_titol:
            txt_titol = self.font_subtitol.render(titol, True, self.TEXT)
        self.pantalla.blit(txt_titol, (40, 28))
        self._dibuixar_boto(r_sortir, "Sortir", self.VERMELL, self.VERMELL_HOVER, font=self.font_mitjana)
        return r_sortir

    def _calcular_linies_ajustades(self, text, font, max_ample):
        """
        Divideix un text en línies respectant `max_ample`.
        Si una sola paraula és més llarga que `max_ample`, la parteix caràcter a caràcter
        per garantir que mai sobresurti del requadre.
        """
        if max_ample <= 20:
            return [text]

        linies = []
        for paragraf in text.split("\n"):
            paraules = paragraf.split(" ")
            linia = []

            for paraula in paraules:
                if not paraula:
                    continue
                if font.size(paraula)[0] > max_ample:
                    if linia:
                        linies.append(" ".join(linia))
                        linia = []
                    tros = ""
                    for ch in paraula:
                        if font.size(tros + ch)[0] <= max_ample:
                            tros += ch
                        else:
                            if tros:
                                linies.append(tros)
                            tros = ch
                    if tros:
                        linia = [tros]
                    continue

                prova = " ".join(linia + [paraula])
                if font.size(prova)[0] <= max_ample:
                    linia.append(paraula)
                else:
                    if linia:
                        linies.append(" ".join(linia))
                    linia = [paraula]

            if linia:
                linies.append(" ".join(linia))

        return linies if linies else [""]

    def _renderitzar_text_ajustat(self, text, font, color, x, y, max_ample, interlineat=4, max_y=None):
        linies = self._calcular_linies_ajustades(text, font, max_ample)
        y_act = y
        pas_linia = font.get_linesize() + interlineat

        for linia in linies:
            if max_y is not None and y_act + font.get_height() > max_y:
                break
            surf = font.render(linia, True, color)
            self.pantalla.blit(surf, (x, y_act))
            y_act += pas_linia

        return y_act

    def _renderitzar_text_centrat_ajustat(self, text, font, color, rect, interlineat=3):
        """
        Renderitza un bloc de text ajustat i centrat horitzontalment i verticalment
        dins d'un `pygame.Rect`, garantint que cap línia surti dels seus marges.
        """
        max_ample = rect.width - 20
        linies = self._calcular_linies_ajustades(text, font, max_ample)
        pas_linia = font.get_linesize() + interlineat
        alcada_total = len(linies) * pas_linia - interlineat
        y_act = rect.y + max(6, (rect.height - alcada_total) // 2)

        for linia in linies:
            if y_act + font.get_height() > rect.bottom - 4:
                break
            surf = font.render(linia, True, color)
            self.pantalla.blit(surf, surf.get_rect(centerx=rect.centerx, top=y_act))
            y_act += pas_linia

    def dibuixar_menu_principal(self):
        r_sortir = self._pintar_capcalera("Anàlisi Sintàctica · Arbre Sintàctic")

        cx = self.amplada // 2
        cy = self.alcada // 2 + 10
        w_boto = min(460, int(self.amplada * 0.36))
        h_boto = 128
        gap = 40

        r_facil = pygame.Rect(cx - w_boto - gap // 2, cy - h_boto // 2, w_boto, h_boto)
        r_dificil = pygame.Rect(cx + gap // 2, cy - h_boto // 2, w_boto, h_boto)

        self._dibuixar_boto(r_facil, "1. Nivell fàcil", self.VERD, self.VERD_HOVER)
        self._dibuixar_boto(r_dificil, "2. Nivell difícil", self.TARONJA, self.TARONJA_HOVER)

        sub1 = self.font_petita.render("Oracions simples: Subjecte, Verb i C.D", True, self.TEXT_SUAU)
        sub2 = self.font_petita.render("Amb Complements Circumstancials (Lloc, Temps, Mode...)", True, self.TEXT_SUAU)
        self.pantalla.blit(sub1, sub1.get_rect(centerx=r_facil.centerx, top=r_facil.bottom + 14))
        self.pantalla.blit(sub2, sub2.get_rect(centerx=r_dificil.centerx, top=r_dificil.bottom + 14))

        return {"sortir": r_sortir, "facil": r_facil, "dificil": r_dificil}

    def _dibuixar_etiqueta_badge(self, text, font, color_txt, color_fons, center_pos, limits_rect=None):
        surf = font.render(text, True, color_txt)
        pad_x, pad_y = 6, 2
        r = pygame.Rect(0, 0, surf.get_width() + 2 * pad_x, surf.get_height() + 2 * pad_y)
        r.center = center_pos
        if limits_rect is not None:
            if r.left < limits_rect.left + 6:
                r.left = limits_rect.left + 6
            if r.right > limits_rect.right - 6:
                r.right = limits_rect.right - 6
            if r.top < limits_rect.top + 6:
                r.top = limits_rect.top + 6
            if r.bottom > limits_rect.bottom - 6:
                r.bottom = limits_rect.bottom - 6
        pygame.draw.rect(self.pantalla, color_fons, r, border_radius=5)
        self.pantalla.blit(surf, surf.get_rect(center=r.center))
        return r

    def _dibuixar_arbre_sintactic(self, rect_pissarra, exercici, pas_actual):
        tokens = exercici["tokens"]
        n_tok = len(tokens)
        pas_info = exercici["passos"][pas_actual - 1] if pas_actual > 0 else None

        mostrar_cats = pas_info["mostrar_categories"] if pas_info else False
        connectors = pas_info["connectors"] if pas_info else []

        marge_lat = 20
        ample_util = rect_pissarra.width - 2 * marge_lat

        font_paraula = (
            self.font_mitjana
            if n_tok <= 6
            else (self.font_text_negreta if n_tok <= 8 else self.font_petita)
        )
        font_cat = self.font_mini if n_tok <= 7 else self.font_micro
        font_etiq = self.font_micro

        pesos = []
        for t in tokens:
            w_p = max(font_paraula.size(t["text"])[0], font_cat.size(t["cat"])[0]) + 16
            pesos.append(w_p)
        suma_pesos = max(1, sum(pesos))

        centres_x = []
        x_cursor = rect_pissarra.x + marge_lat
        for p in pesos:
            w_col = (p / suma_pesos) * ample_util
            centres_x.append(int(x_cursor + w_col / 2))
            x_cursor += w_col

        y_paraules = rect_pissarra.y + 40
        y_cats = y_paraules + font_paraula.get_height() + 5
        y_base_arbre = y_cats + font_cat.get_height() + 8

        alcada_arbre_disp = rect_pissarra.bottom - y_base_arbre - 28
        y_max_logica = exercici["y_max_arbre"]
        escala_y = max(34.0, alcada_arbre_disp / max(3.5, y_max_logica))

        def y_px(nivell_y):
            return int(y_base_arbre + nivell_y * escala_y)

        for idx, tok in enumerate(tokens):
            cx = centres_x[idx]
            s_par = font_paraula.render(tok["text"], True, self.TEXT)
            self.pantalla.blit(s_par, s_par.get_rect(centerx=cx, top=y_paraules))

            if mostrar_cats:
                color_c = self.VERMELL if tok["cat"] == "Verb" else self.BLAU
                s_cat = font_cat.render(tok["cat"], True, color_c)
                self.pantalla.blit(s_cat, s_cat.get_rect(centerx=cx, top=y_cats))

        for conn in connectors:
            tipus = conn["tipus"]
            rol = conn.get("color_rol", "det")
            if rol == "det":
                col_linia = self.BLAU
                col_fons_et = self.BLAU_SUAU
            elif rol == "cn":
                col_linia = self.LILA
                col_fons_et = self.LILA_SUAU
            elif rol == "comp":
                col_linia = self.TARONJA
                col_fons_et = self.TARONJA_SUAU
            else:
                col_linia = self.VERD
                col_fons_et = self.VERD_SUAU

            if tipus == "branca":
                x1 = centres_x[conn["x1_idx"]]
                x2 = centres_x[conn["x2_idx"]]
                xt = centres_x[conn["x_tronc_idx"]]
                yn = y_px(conn["y_nivell"])
                y_fi = y_px(conn["y_fi_tronc"])

                pygame.draw.line(self.pantalla, col_linia, (x1, y_base_arbre), (x1, yn), 2)
                pygame.draw.line(self.pantalla, col_linia, (x2, y_base_arbre), (x2, yn), 2)
                pygame.draw.line(self.pantalla, col_linia, (min(x1, x2), yn), (max(x1, x2), yn), 2)
                pygame.draw.line(self.pantalla, col_linia, (xt, yn), (xt, y_fi), 2)

                if conn.get("etiqueta_branca"):
                    xe = centres_x[conn["etiqueta_branca_idx"]]
                    self._dibuixar_etiqueta_badge(
                        conn["etiqueta_branca"],
                        font_etiq,
                        col_linia,
                        col_fons_et,
                        (xe, yn + 14),
                        limits_rect=rect_pissarra,
                    )

            elif tipus == "tronc":
                xt = centres_x[conn["x_idx"]]
                yi = y_px(conn["y_inici"])
                yf = y_px(conn["y_fi"])
                pygame.draw.line(self.pantalla, col_linia, (xt, yi), (xt, yf), 2)

            elif tipus == "complement_verb":
                xv = centres_x[conn["x_verb_idx"]]
                xc = centres_x[conn["x_comp_idx"]]
                yiv = y_px(conn["y_inici_verb"])
                yic = y_px(conn["y_inici_comp"])
                yc = y_px(conn["y_conn"])

                pygame.draw.line(self.pantalla, self.VERMELL, (xv, yiv), (xv, yc), 3)
                pygame.draw.line(self.pantalla, col_linia, (xc, yic), (xc, yc), 2)
                pygame.draw.line(self.pantalla, col_linia, (min(xv, xc), yc), (max(xv, xc), yc), 2)

                self._dibuixar_etiqueta_badge(
                    conn["etiqueta"],
                    font_etiq,
                    col_linia,
                    col_fons_et,
                    (xc, yc + 14),
                    limits_rect=rect_pissarra,
                )

            elif tipus == "oracio_final":
                xs = centres_x[conn["x_subj_idx"]]
                xp = centres_x[conn["x_pred_idx"]]
                yis = y_px(conn["y_inici_subj"])
                yip = y_px(conn["y_inici_pred"])
                yo = y_px(conn["y_oracio"])

                pygame.draw.line(self.pantalla, self.BLAU, (xs, yis), (xs, yo), 3)
                pygame.draw.line(self.pantalla, self.VERMELL, (xp, yip), (xp, yo), 3)

                y_etiq_sp = yo - 18
                self._dibuixar_etiqueta_badge(
                    "Subj.", font_etiq, self.BLAU, self.BLAU_SUAU, (xs - 26, y_etiq_sp), limits_rect=rect_pissarra
                )
                self._dibuixar_etiqueta_badge(
                    "Pred.", font_etiq, self.VERMELL, (253, 237, 236), (xp + 28, y_etiq_sp), limits_rect=rect_pissarra
                )

                pygame.draw.line(self.pantalla, self.VERD, (xs, yo), (xp, yo), 3)
                xm = (xs + xp) // 2
                pygame.draw.line(self.pantalla, self.VERD, (xm, yo), (xm, yo + 14), 3)
                self._dibuixar_etiqueta_badge(
                    "O", self.font_petita, self.VERD, self.VERD_SUAU, (xm, yo + 26), limits_rect=rect_pissarra
                )

    def dibuixar_exercici(self, exercici, pas_actual):
        titol_mode = (
            "Anàlisi Sintàctica · Nivell Fàcil"
            if exercici["nivell"] == "facil"
            else "Anàlisi Sintàctica · Nivell Difícil (Complements Circumstancials)"
        )
        self._pintar_capcalera(titol_mode)

        caixa = pygame.Rect(36, 86, self.amplada - 72, self.alcada - 188)
        pygame.draw.rect(self.pantalla, self.CAIXA, caixa, border_radius=16)
        pygame.draw.rect(self.pantalla, self.VORA, caixa, 2, border_radius=16)

        passos = exercici["passos"]
        total_passos = len(passos)
        completat = pas_actual >= total_passos

        # Frase superior i comptador de passos
        estat_txt = f"Pas {pas_actual} de {total_passos}"
        estat_color = self.VERD if completat else self.BLAU
        s_estat = self.font_mitjana.render(estat_txt, True, estat_color)
        self.pantalla.blit(s_estat, s_estat.get_rect(topright=(caixa.right - 24, caixa.y + 18)))

        max_ample_enun = caixa.width - s_estat.get_width() - 68
        s_enun = self.font_mitjana.render(f"Analitza:   «{exercici['frase']}»", True, self.TEXT)
        if s_enun.get_width() > max_ample_enun:
            s_enun = self.font_text_negreta.render(f"Analitza:   «{exercici['frase']}»", True, self.TEXT)
        if s_enun.get_width() > max_ample_enun:
            s_enun = self.font_petita.render(f"Analitza:   «{exercici['frase']}»", True, self.TEXT)
        self.pantalla.blit(s_enun, (caixa.x + 24, caixa.y + 20))

        y_linia = caixa.y + 62
        pygame.draw.line(self.pantalla, self.VORA, (caixa.x + 24, y_linia), (caixa.right - 24, y_linia), 2)
        y_contingut = y_linia + 14

        ample_util = caixa.width - 48
        ample_esq = int(ample_util * 0.60)
        ample_drt = ample_util - ample_esq - 20
        x_esq = caixa.x + 24
        x_drt = x_esq + ample_esq + 20
        alcada_zona = caixa.bottom - y_contingut - 16

        # --- COLUMNA ESQUERRA: PISSARRA DE L'ARBRE SINTÀCTIC ---
        rect_pissarra = pygame.Rect(x_esq, y_contingut, ample_esq, alcada_zona)
        pygame.draw.rect(self.pantalla, (248, 250, 252), rect_pissarra, border_radius=12)
        pygame.draw.rect(self.pantalla, self.VORA, rect_pissarra, 2, border_radius=12)

        tit_pis = self.font_mini.render("ARBRE SINTÀCTIC PAS A PAS:", True, self.BLAU)
        self.pantalla.blit(tit_pis, (rect_pissarra.x + 16, rect_pissarra.y + 10))

        self._dibuixar_arbre_sintactic(rect_pissarra, exercici, pas_actual)

        # --- COLUMNA DRETA: EXPLICACIÓ DIDÀCTICA ---
        rect_exp = pygame.Rect(x_drt, y_contingut, ample_drt, alcada_zona)
        pygame.draw.rect(self.pantalla, self.BLANC, rect_exp, border_radius=12)
        pygame.draw.rect(self.pantalla, self.VORA, rect_exp, 2, border_radius=12)

        y_e = rect_exp.y + 14
        ample_txt_exp = rect_exp.width - 32
        x_txt_exp = rect_exp.x + 16
        limit_y_exp = rect_exp.bottom - 14

        # Calculem prèviament l'alçada del requadre verd final si està completat
        alt_fi = 0
        linies_fi = []
        font_fi = self.font_mini
        if completat:
            text_fi = f"Completat!  {exercici['solucio_resum']}"
            linies_fi = self._calcular_linies_ajustades(text_fi, font_fi, ample_txt_exp - 20)
            alt_fi = max(48, len(linies_fi) * (font_fi.get_linesize() + 3) + 14)

        if pas_actual == 0:
            y_e = self._renderitzar_text_ajustat(
                "Comencem!", self.font_mitjana, self.BLAU, x_txt_exp, y_e, ample_txt_exp, interlineat=3
            )
            y_e += 6
            intro = (
                "Llegeix atentament l'oració de l'esquerra. Prem «Pas següent» (o la barra espaiadora) "
                "per anar construint l'arbre sintàctic pas a pas: primer les categories, després els "
                "determinants i complements, i finalment el Subjecte, el Predicat i l'Oració (O)."
            )
            self._renderitzar_text_ajustat(
                intro, self.font_petita, self.TEXT, x_txt_exp, y_e, ample_txt_exp, interlineat=4, max_y=limit_y_exp
            )
        else:
            pas = passos[pas_actual - 1]
            y_e = self._renderitzar_text_ajustat(
                pas["titol"], self.font_mitjana, self.BLAU, x_txt_exp, y_e, ample_txt_exp, interlineat=3, max_y=limit_y_exp
            )
            y_e += 6

            ample_nota_txt = ample_txt_exp - 20
            linies_detall = self._calcular_linies_ajustades(pas["detall"], self.font_mini, ample_nota_txt)
            alt_nota = max(44, len(linies_detall) * (self.font_mini.get_linesize() + 3) + 14)

            espai_reservat_baix = alt_nota + 10 + (alt_fi + 10 if completat else 0)
            max_y_explicacio = max(y_e + 40, limit_y_exp - espai_reservat_baix)

            y_e = self._renderitzar_text_ajustat(
                pas["explicacio"],
                self.font_petita,
                self.TEXT,
                x_txt_exp,
                y_e,
                ample_txt_exp,
                interlineat=4,
                max_y=max_y_explicacio,
            )

            y_e += 8
            if y_e + alt_nota > limit_y_exp - (alt_fi + 8 if completat else 0):
                alt_nota = max(36, limit_y_exp - y_e - (alt_fi + 8 if completat else 0))

            if alt_nota >= 34:
                r_nota = pygame.Rect(x_txt_exp, y_e, ample_txt_exp, alt_nota)
                pygame.draw.rect(self.pantalla, self.TARONJA_SUAU, r_nota, border_radius=10)
                pygame.draw.rect(self.pantalla, self.TARONJA, r_nota, 1, border_radius=10)
                self._renderitzar_text_ajustat(
                    pas["detall"],
                    self.font_mini,
                    self.TEXT,
                    r_nota.x + 10,
                    r_nota.y + 7,
                    ample_nota_txt,
                    interlineat=3,
                    max_y=r_nota.bottom - 4,
                )
                y_e = r_nota.bottom + 10

        if completat and alt_fi > 0:
            y_fi = min(y_e, limit_y_exp - alt_fi)
            if y_fi >= rect_exp.y + 12:
                r_fi = pygame.Rect(x_txt_exp, y_fi, ample_txt_exp, alt_fi)
                pygame.draw.rect(self.pantalla, self.VERD_SUAU, r_fi, border_radius=10)
                pygame.draw.rect(self.pantalla, self.VERD, r_fi, 2, border_radius=10)
                text_fi = f"Completat!  {exercici['solucio_resum']}"
                self._renderitzar_text_centrat_ajustat(text_fi, font_fi, self.VERD, r_fi, interlineat=3)

        # --- PEU DE NAVEGACIÓ ---
        rects = {}
        y_peu = self.alcada - 90

        r_enrere = pygame.Rect(40, y_peu, 230, 50)
        self._dibuixar_boto(
            r_enrere,
            "← Menú principal",
            self.GRIS_BOTO,
            self.GRIS_HOVER,
            font=self.font_text_negreta,
            color_text=self.TEXT,
        )
        rects["enrere"] = r_enrere

        ample_b = 240
        espai = 20
        x_b = self.amplada - 40 - (2 * ample_b + espai)

        text_boto_pas = "Completat" if completat else "Pas següent"
        r_pas = pygame.Rect(x_b, y_peu, ample_b, 50)
        r_nova = pygame.Rect(x_b + ample_b + espai, y_peu, ample_b, 50)

        self._dibuixar_boto(r_pas, text_boto_pas, self.VERD, self.VERD_HOVER, font=self.font_text_negreta)
        self._dibuixar_boto(r_nova, "Nova frase", self.BLAU, self.BLAU_HOVER, font=self.font_text_negreta)

        rects["pas_seguent"] = r_pas
        rects["nova_frase"] = r_nova

        return rects

    def actualitzar(self):
        txt_credits = self.font_credits.render(f"{VERSIO} · {AUTORA}", True, self.TEXT_SUAU)
        self.pantalla.blit(txt_credits, txt_credits.get_rect(right=self.amplada - 22, bottom=self.alcada - 10))
        pygame.display.flip()
        self.rellotge.tick(60)