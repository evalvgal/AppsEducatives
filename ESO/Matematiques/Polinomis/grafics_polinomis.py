"""
Vista gràfica amb Pygame per a l'aplicació d'Operacions amb Polinomis.
Mostra sempre la notació de superíndex (x², x³, x⁴, x⁵) sense quadrats
ni símbols de potència confusos per a l'alumnat, i inclou la prova de la divisió
pas a pas (multiplicació vertical + suma del residu).
"""
import pygame
from versio_polinomis import VERSIO, AUTORA


class VistaPolinomis:
    _MAP_SUP_A_DIGIT = {
        "²": "2",
        "³": "3",
        "⁴": "4",
        "⁵": "5",
    }

    def __init__(self):
        pygame.init()

        info = pygame.display.Info()
        self.amplada = info.current_w if info.current_w > 0 else 1280
        self.alcada = info.current_h if info.current_h > 0 else 800

        self.pantalla_completa = True
        self.pantalla = pygame.display.set_mode((self.amplada, self.alcada), pygame.FULLSCREEN)
        pygame.display.set_caption(f"Operacions amb Polinomis ({VERSIO})")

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
        self.LILA_HOVER = (165, 92, 196)
        self.LILA_SUAU = (245, 236, 250)

        self.VERMELL = (229, 67, 53)
        self.VERMELL_HOVER = (239, 95, 82)

        self.GRIS_BOTO = (213, 219, 226)
        self.GRIS_HOVER = (195, 203, 212)

        self._carregar_fonts()

    def _carregar_fonts(self):
        escala = min(self.amplada / 1440.0, self.alcada / 900.0)
        escala = max(0.75, min(escala, 1.35))

        m_titol = int(40 * escala)
        m_subtitol = int(28 * escala)
        m_mitjana = int(24 * escala)
        m_text = int(20 * escala)
        m_petita = int(17 * escala)
        m_mini = max(13, int(15 * escala))
        m_micro = max(11, int(13 * escala))
        m_sup = max(10, int(12 * escala))
        m_credits = max(13, int(15 * escala))

        fonts_candidates = ["DejaVu Sans", "Liberation Sans", "Helvetica", "Arial"]

        def _triar_font(mida, bold=False):
            for nom in fonts_candidates:
                f = pygame.font.SysFont(nom, mida, bold=bold)
                if f is not None:
                    return f
            return pygame.font.Font(None, mida + 4)

        self.font_titol = _triar_font(m_titol, bold=True)
        self.font_subtitol = _triar_font(m_subtitol, bold=True)
        self.font_mitjana = _triar_font(m_mitjana, bold=True)
        self.font_text = _triar_font(m_text, bold=False)
        self.font_text_negreta = _triar_font(m_text, bold=True)
        self.font_petita = _triar_font(m_petita, bold=True)
        self.font_mini = _triar_font(m_mini, bold=True)
        self.font_micro = _triar_font(m_micro, bold=True)
        self.font_sup = _triar_font(m_sup, bold=True)
        self.font_credits = _triar_font(m_credits, bold=False)

    def _desglossar_superindex(self, text):
        """
        Separa un text en segments ('txt', cadena) i ('sup', lletra_base, exponent)
        per mostrar sempre notació de superíndex (x², x³, x⁴, x⁵).
        """
        segments = []
        i = 0
        n = len(text)
        while i < n:
            if text[i] == "x" and i + 1 < n:
                if text[i + 1] in self._MAP_SUP_A_DIGIT:
                    segments.append(("sup", "x", self._MAP_SUP_A_DIGIT[text[i + 1]]))
                    i += 2
                    continue
                if text[i + 1] == "^" and i + 2 < n:
                    j = i + 2
                    exp_chars = []
                    while j < n and text[j].isdigit():
                        exp_chars.append(text[j])
                        j += 1
                    if exp_chars:
                        segments.append(("sup", "x", "".join(exp_chars)))
                        i = j
                        continue
            segments.append(("txt", text[i]))
            i += 1
        return segments

    def _amplada_amb_superindex(self, text, font):
        ample = 0
        for seg in self._desglossar_superindex(text):
            if seg[0] == "txt":
                ample += font.size(seg[1])[0]
            else:
                ample += font.size(seg[1])[0] + self.font_sup.size(seg[2])[0]
        return ample

    def _dibuixar_amb_superindex(self, text, font, color, x, y):
        x_act = x
        for seg in self._desglossar_superindex(text):
            if seg[0] == "txt":
                surf = font.render(seg[1], True, color)
                self.pantalla.blit(surf, (x_act, y))
                x_act += surf.get_width()
            else:
                s_base = font.render(seg[1], True, color)
                s_exp = self.font_sup.render(seg[2], True, color)
                self.pantalla.blit(s_base, (x_act, y))
                y_exp = max(0, y - s_exp.get_height() // 3)
                self.pantalla.blit(s_exp, (x_act + s_base.get_width() - 1, y_exp))
                x_act += s_base.get_width() + s_exp.get_width() - 1

    def _dibuixar_centrat_superindex(self, text, font, color, rect):
        w_tot = self._amplada_amb_superindex(text, font)
        h_tot = font.get_height()
        x_ini = rect.centerx - w_tot // 2
        y_ini = rect.centery - h_tot // 2
        self._dibuixar_amb_superindex(text, font, color, x_ini, y_ini)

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
        txt_titol = self.font_titol.render(titol, True, self.TEXT)
        self.pantalla.blit(txt_titol, (40, 26))
        r_sortir = self.obtenir_rect_sortir()
        self._dibuixar_boto(r_sortir, "Sortir", self.VERMELL, self.VERMELL_HOVER, font=self.font_mitjana)
        return r_sortir

    def _calcular_linies_ajustades(self, text, font, max_ample):
        paraules = text.split(" ")
        linia = []
        linies = []

        for paraula in paraules:
            prova = " ".join(linia + [paraula])
            if self._amplada_amb_superindex(prova, font) <= max_ample:
                linia.append(paraula)
            else:
                if linia:
                    linies.append(" ".join(linia))
                linia = [paraula]

        if linia:
            linies.append(" ".join(linia))

        return linies

    def _renderitzar_text_ajustat(self, text, font, color, x, y, max_ample, interlineat=4, max_y=None):
        linies = self._calcular_linies_ajustades(text, font, max_ample)
        y_act = y
        pas_linia = font.get_linesize() + interlineat

        for linia in linies:
            if max_y is not None and y_act + font.get_height() > max_y:
                break
            self._dibuixar_amb_superindex(linia, font, color, x, y_act)
            y_act += pas_linia

        return y_act

    def dibuixar_menu_principal(self):
        r_sortir = self._pintar_capcalera("Operacions amb Polinomis")

        cx = self.amplada // 2
        cy = self.alcada // 2 + 10
        w_boto = min(440, int(self.amplada * 0.36))
        h_boto = 108
        gap_x = 34
        gap_y = 28

        r_suma = pygame.Rect(cx - w_boto - gap_x // 2, cy - h_boto - gap_y // 2, w_boto, h_boto)
        r_resta = pygame.Rect(cx + gap_x // 2, cy - h_boto - gap_y // 2, w_boto, h_boto)
        r_mult = pygame.Rect(cx - w_boto - gap_x // 2, cy + gap_y // 2, w_boto, h_boto)
        r_div = pygame.Rect(cx + gap_x // 2, cy + gap_y // 2, w_boto, h_boto)

        self._dibuixar_boto(r_suma, "1. Sumes de polinomis", self.BLAU, self.BLAU_HOVER)
        self._dibuixar_boto(r_resta, "2. Restes de polinomis", self.VERD, self.VERD_HOVER)
        self._dibuixar_boto(r_mult, "3. Multiplicacions de polinomis", self.TARONJA, self.TARONJA_HOVER)
        self._dibuixar_boto(r_div, "4. Divisions de polinomis", self.LILA, self.LILA_HOVER)

        return {
            "sortir": r_sortir,
            "suma": r_suma,
            "resta": r_resta,
            "multiplicacio": r_mult,
            "divisio": r_div,
        }

    def _dibuixar_graella_vertical(self, rect_pissarra, exercici, pas_actual):
        tipus = exercici["tipus"]
        pas_info = exercici["passos"][pas_actual - 1] if pas_actual > 0 else exercici["passos"][0]

        if tipus == "resta":
            usar_oposat = pas_info.get("usar_oposat", False) if pas_actual > 0 else False
            graella = exercici["graella_oposat"] if usar_oposat else exercici["graella_inicial"]
        else:
            graella = exercici["graella"]

        caps = graella["capcaleres"]
        files = graella["files"]
        operador = graella["operador"]
        num_cols = len(caps)

        if pas_actual == 0:
            files_visibles = 2
            cols_resultat = 0
            col_destacada = None
        else:
            files_visibles = pas_info.get("files_visibles", len(files))
            cols_resultat = pas_info.get("cols_resultat", num_cols)
            col_destacada = pas_info.get("col_destacada", None)

        x0 = rect_pissarra.x + 16
        y0 = rect_pissarra.y + 38
        ample_taula = rect_pissarra.width - 32
        alcada_taula = rect_pissarra.bottom - y0 - 14

        ample_etiq = min(96, int(ample_taula * 0.16))
        ample_col = (ample_taula - ample_etiq) // max(1, num_cols)
        total_files_dibuix = len(files) + 1
        alt_fila = min(56, max(36, alcada_taula // max(4, total_files_dibuix)))

        for c_idx, cap in enumerate(caps):
            rx = x0 + ample_etiq + c_idx * ample_col
            r_cap = pygame.Rect(rx + 2, y0, ample_col - 4, alt_fila - 6)
            color_fons = self.BLAU_SUAU if col_destacada == c_idx else (235, 241, 247)
            pygame.draw.rect(self.pantalla, color_fons, r_cap, border_radius=6)
            self._dibuixar_centrat_superindex(cap, self.font_mini, self.BLAU, r_cap)

        y_fila = y0 + alt_fila
        for f_idx in range(min(files_visibles, len(files))):
            fila = files[f_idx]
            es_resultat = fila.get("es_resultat", False)

            r_et = pygame.Rect(x0, y_fila, ample_etiq - 6, alt_fila - 6)
            etiq_txt = fila["etiqueta"]
            if f_idx == 1:
                etiq_txt = f"{operador}  {etiq_txt}"
            color_et = self.VERD if es_resultat else self.TEXT_SUAU
            w_et = self._amplada_amb_superindex(etiq_txt, self.font_mini)
            self._dibuixar_amb_superindex(
                etiq_txt,
                self.font_mini,
                color_et,
                r_et.right - 4 - w_et,
                r_et.centery - self.font_mini.get_height() // 2,
            )

            if es_resultat:
                pygame.draw.line(
                    self.pantalla,
                    self.TEXT,
                    (x0 + ample_etiq, y_fila - 4),
                    (x0 + ample_etiq + num_cols * ample_col, y_fila - 4),
                    3,
                )

            for c_idx, val_txt in enumerate(fila["cel_les"]):
                if es_resultat and c_idx >= cols_resultat:
                    continue

                rx = x0 + ample_etiq + c_idx * ample_col
                r_cel = pygame.Rect(rx + 2, y_fila, ample_col - 4, alt_fila - 6)

                if es_resultat:
                    fons_c = self.VERD_SUAU
                    vora_c = self.VERD
                    txt_c = self.VERD
                elif col_destacada == c_idx:
                    fons_c = self.BLAU_SUAU
                    vora_c = self.BLAU
                    txt_c = self.TEXT
                else:
                    fons_c = self.BLANC
                    vora_c = self.VORA
                    txt_c = self.TEXT

                pygame.draw.rect(self.pantalla, fons_c, r_cel, border_radius=6)
                pygame.draw.rect(
                    self.pantalla,
                    vora_c,
                    r_cel,
                    2 if (es_resultat or col_destacada == c_idx) else 1,
                    border_radius=6,
                )

                if val_txt:
                    font_c = self.font_petita if ample_col >= 86 else self.font_mini
                    if self._amplada_amb_superindex(val_txt, font_c) > r_cel.width - 6:
                        font_c = self.font_mini
                    self._dibuixar_centrat_superindex(val_txt, font_c, txt_c, r_cel)

            if fila.get("linia_sota", False):
                pygame.draw.line(
                    self.pantalla,
                    self.TEXT,
                    (x0 + ample_etiq, y_fila + alt_fila - 3),
                    (x0 + ample_etiq + num_cols * ample_col, y_fila + alt_fila - 3),
                    2,
                )

            y_fila += alt_fila

    def _dibuixar_divisio_ruffini(self, rect_pissarra, exercici, pas_actual):
        ruf = exercici["ruffini"]
        cols_fetes = 0 if pas_actual == 0 else exercici["passos"][pas_actual - 1]["cols_fetes"]

        x0 = rect_pissarra.x + 20
        y0 = rect_pissarra.y + 44
        ample_total = rect_pissarra.width - 40
        ample_arrel = 84
        ample_col = (ample_total - ample_arrel - 16) // 4
        alt_fila = 52

        for idx, cap in enumerate(ruf["capcaleres"]):
            cx = x0 + ample_arrel + 12 + idx * ample_col
            r_c = pygame.Rect(cx, y0 + 2, ample_col, 24)
            self._dibuixar_centrat_superindex(cap, self.font_mini, self.TEXT_SUAU, r_c)

        y_sup = y0 + 34
        y_mig = y_sup + alt_fila
        y_inf = y_mig + alt_fila + 8

        x_linia_v = x0 + ample_arrel + 4
        pygame.draw.line(self.pantalla, self.TEXT, (x_linia_v, y_sup), (x_linia_v, y_inf + alt_fila), 3)
        pygame.draw.line(
            self.pantalla,
            self.TEXT,
            (x0 + 8, y_inf - 4),
            (x_linia_v + 4 * ample_col + 8, y_inf - 4),
            3,
        )

        r_arr = pygame.Rect(x0 + 10, y_mig + 4, ample_arrel - 16, alt_fila - 8)
        pygame.draw.rect(self.pantalla, self.LILA_SUAU, r_arr, border_radius=8)
        pygame.draw.rect(self.pantalla, self.LILA, r_arr, 2, border_radius=8)
        s_arr = self.font_mitjana.render(str(ruf["arrel"]), True, self.LILA)
        self.pantalla.blit(s_arr, s_arr.get_rect(center=r_arr.center))

        for idx, val in enumerate(ruf["fila_sup"]):
            cx = x_linia_v + 8 + idx * ample_col
            s_v = self.font_mitjana.render(str(val), True, self.TEXT)
            self.pantalla.blit(s_v, s_v.get_rect(center=(cx + ample_col // 2, y_sup + alt_fila // 2)))

        for idx in range(1, min(cols_fetes, 4)):
            val = ruf["fila_mig"][idx]
            if val is not None:
                cx = x_linia_v + 8 + idx * ample_col
                s_v = self.font_text_negreta.render(str(val), True, self.BLAU)
                self.pantalla.blit(s_v, s_v.get_rect(center=(cx + ample_col // 2, y_mig + alt_fila // 2)))

        for idx in range(min(cols_fetes, 4)):
            val = ruf["fila_inf"][idx]
            if val is not None:
                cx = x_linia_v + 8 + idx * ample_col
                r_cel = pygame.Rect(cx + 6, y_inf + 4, ample_col - 12, alt_fila - 8)
                es_residu = idx == 3
                fons_c = self.TARONJA_SUAU if es_residu else self.VERD_SUAU
                vora_c = self.TARONJA if es_residu else self.VERD
                txt_c = self.TARONJA if es_residu else self.VERD
                pygame.draw.rect(self.pantalla, fons_c, r_cel, border_radius=8)
                pygame.draw.rect(self.pantalla, vora_c, r_cel, 2, border_radius=8)
                s_v = self.font_mitjana.render(str(val), True, txt_c)
                self.pantalla.blit(s_v, s_v.get_rect(center=r_cel.center))

        if cols_fetes >= 4:
            nota_y = y_inf + alt_fila + 18
            self._dibuixar_amb_superindex(exercici["solucio_text"], self.font_petita, self.VERD, x0 + 10, nota_y)

    def _dibuixar_graella_prova_divisio(self, rect_prova, prova_graella, files_visibles):
        """
        Dibuixa la taula vertical de la prova de la divisió pas a pas:
        d(x) * Q(x) (multiplicació per columnes) + R(x) = D(x).
        """
        caps = prova_graella["capcaleres"]
        files = prova_graella["files"]
        num_cols = len(caps)

        x0 = rect_prova.x + 12
        y0 = rect_prova.y + 28
        ample_taula = rect_prova.width - 24
        alcada_taula = rect_prova.bottom - y0 - 8

        ample_etiq = min(92, int(ample_taula * 0.17))
        ample_col = (ample_taula - ample_etiq) // max(1, num_cols)
        total_files = len(files) + 1
        alt_fila = min(34, max(23, alcada_taula // max(4, total_files)))

        # Capçalera de graus (x³, x², x, Indep.)
        for c_idx, cap in enumerate(caps):
            rx = x0 + ample_etiq + c_idx * ample_col
            r_cap = pygame.Rect(rx + 2, y0, ample_col - 4, alt_fila - 4)
            pygame.draw.rect(self.pantalla, (226, 236, 247), r_cap, border_radius=4)
            self._dibuixar_centrat_superindex(cap, self.font_micro, self.BLAU, r_cap)

        y_fila = y0 + alt_fila
        for f_idx in range(min(files_visibles, len(files))):
            fila = files[f_idx]
            es_resultat = fila.get("es_resultat", False)

            if fila.get("linia_sobre", False):
                pygame.draw.line(
                    self.pantalla,
                    self.TEXT,
                    (x0 + ample_etiq, y_fila - 2),
                    (x0 + ample_etiq + num_cols * ample_col, y_fila - 2),
                    2,
                )

            r_et = pygame.Rect(x0, y_fila, ample_etiq - 6, alt_fila - 4)
            color_et = self.VERD if es_resultat else self.TEXT_SUAU
            w_et = self._amplada_amb_superindex(fila["etiqueta"], self.font_micro)
            self._dibuixar_amb_superindex(
                fila["etiqueta"],
                self.font_micro,
                color_et,
                r_et.right - 2 - w_et,
                r_et.centery - self.font_micro.get_height() // 2,
            )

            for c_idx, val_txt in enumerate(fila["cel_les"]):
                rx = x0 + ample_etiq + c_idx * ample_col
                r_cel = pygame.Rect(rx + 2, y_fila, ample_col - 4, alt_fila - 4)

                fons_c = self.VERD_SUAU if es_resultat else self.BLANC
                vora_c = self.VERD if es_resultat else self.VORA
                txt_c = self.VERD if es_resultat else self.TEXT

                pygame.draw.rect(self.pantalla, fons_c, r_cel, border_radius=4)
                pygame.draw.rect(self.pantalla, vora_c, r_cel, 2 if es_resultat else 1, border_radius=4)

                if val_txt:
                    self._dibuixar_centrat_superindex(val_txt, self.font_micro, txt_c, r_cel)

            if fila.get("linia_sota", False):
                pygame.draw.line(
                    self.pantalla,
                    self.TEXT,
                    (x0 + ample_etiq, y_fila + alt_fila - 2),
                    (x0 + ample_etiq + num_cols * ample_col, y_fila + alt_fila - 2),
                    2,
                )

            y_fila += alt_fila

    def _dibuixar_divisio_caixa(self, rect_pissarra, exercici, pas_actual):
        cx_div = exercici["caixa_div"]
        pas_info = exercici["passos"][pas_actual - 1] if pas_actual > 0 else exercici["passos"][0]
        nivell = 0 if pas_actual == 0 else pas_info["nivell_caixa"]

        x0 = rect_pissarra.x + 20
        y0 = rect_pissarra.y + 38
        x_caixa = rect_pissarra.x + int(rect_pissarra.width * 0.56)

        self._dibuixar_amb_superindex(cx_div["dividend"], self.font_petita, self.TEXT, x0, y0 + 4)

        pygame.draw.line(self.pantalla, self.TEXT, (x_caixa, y0), (x_caixa, y0 + 68), 3)
        pygame.draw.line(self.pantalla, self.TEXT, (x_caixa, y0 + 32), (rect_pissarra.right - 18, y0 + 32), 3)

        self._dibuixar_amb_superindex(cx_div["divisor"], self.font_petita, self.TEXT, x_caixa + 12, y0 + 4)

        if nivell == 1:
            self._dibuixar_amb_superindex(cx_div["quocient_pas1"], self.font_petita, self.BLAU, x_caixa + 12, y0 + 38)
        elif nivell >= 2:
            self._dibuixar_amb_superindex(cx_div["quocient_complet"], self.font_petita, self.VERD, x_caixa + 12, y0 + 38)

        y_lin = y0 + 38
        if nivell >= 1:
            for idx_l, lin in enumerate(cx_div["linies_pas1"]):
                color_l = self.BLAU if idx_l == 0 else self.TEXT
                self._dibuixar_amb_superindex(lin, self.font_petita, color_l, x0, y_lin)
                if idx_l == 0:
                    pygame.draw.line(self.pantalla, self.VORA, (x0, y_lin + 24), (x_caixa - 16, y_lin + 24), 2)
                y_lin += 30

        if nivell >= 2:
            y_lin += 4
            for idx_l, lin in enumerate(cx_div["linies_pas2"]):
                color_l = self.TARONJA if idx_l == 1 else self.BLAU
                self._dibuixar_amb_superindex(lin, self.font_petita, color_l, x0, y_lin)
                if idx_l == 0:
                    pygame.draw.line(self.pantalla, self.VORA, (x0, y_lin + 24), (x_caixa - 16, y_lin + 24), 2)
                y_lin += 30

        if nivell >= 3 and "prova_graella" in cx_div:
            y_prova = y_lin + 8
            alt_prova = rect_pissarra.bottom - y_prova - 10
            if alt_prova >= 120:
                r_prova = pygame.Rect(rect_pissarra.x + 14, y_prova, rect_pissarra.width - 28, alt_prova)
                pygame.draw.rect(self.pantalla, self.BLAU_SUAU, r_prova, border_radius=10)
                pygame.draw.rect(self.pantalla, self.BLAU, r_prova, 1, border_radius=10)
                tit_pr = self.font_micro.render(
                    "PROVA DE LA DIVISIÓ:  d(x) · Q(x) + R(x) = D(x)", True, self.BLAU
                )
                self.pantalla.blit(tit_pr, (r_prova.x + 12, r_prova.y + 6))
                files_prova = pas_info.get("files_prova", 3)
                self._dibuixar_graella_prova_divisio(r_prova, cx_div["prova_graella"], files_prova)

    def dibuixar_exercici(self, exercici, pas_actual):
        self._pintar_capcalera(exercici["titol_mode"])

        caixa = pygame.Rect(36, 86, self.amplada - 72, self.alcada - 188)
        pygame.draw.rect(self.pantalla, self.CAIXA, caixa, border_radius=16)
        pygame.draw.rect(self.pantalla, self.VORA, caixa, 2, border_radius=16)

        passos = exercici["passos"]
        total_passos = len(passos)
        completat = pas_actual >= total_passos

        enun_txt = f"Calcula:   {exercici['enunciat']}"
        font_enun = self.font_mitjana
        if self._amplada_amb_superindex(enun_txt, font_enun) > caixa.width - 230:
            font_enun = self.font_text_negreta
        self._dibuixar_amb_superindex(enun_txt, font_enun, self.TEXT, caixa.x + 24, caixa.y + 18)

        estat_txt = f"Pas {pas_actual} de {total_passos}"
        estat_color = self.VERD if completat else self.BLAU
        s_estat = self.font_mitjana.render(estat_txt, True, estat_color)
        self.pantalla.blit(s_estat, s_estat.get_rect(topright=(caixa.right - 24, caixa.y + 18)))

        y_linia = caixa.y + 62
        pygame.draw.line(self.pantalla, self.VORA, (caixa.x + 24, y_linia), (caixa.right - 24, y_linia), 2)
        y_contingut = y_linia + 14

        ample_util = caixa.width - 48
        ample_esq = int(ample_util * 0.54)
        ample_drt = ample_util - ample_esq - 20
        x_esq = caixa.x + 24
        x_drt = x_esq + ample_esq + 20
        alcada_zona = caixa.bottom - y_contingut - 16

        rect_pissarra = pygame.Rect(x_esq, y_contingut, ample_esq, alcada_zona)
        pygame.draw.rect(self.pantalla, (248, 250, 252), rect_pissarra, border_radius=12)
        pygame.draw.rect(self.pantalla, self.VORA, rect_pissarra, 2, border_radius=12)

        tit_pis = self.font_mini.render("RESOLUCIÓ GRÀFICA PAS A PAS:", True, self.BLAU)
        self.pantalla.blit(tit_pis, (rect_pissarra.x + 16, rect_pissarra.y + 10))

        if exercici["tipus"] in ("suma", "resta", "multiplicacio"):
            self._dibuixar_graella_vertical(rect_pissarra, exercici, pas_actual)
        elif exercici.get("subtipus") == "ruffini":
            self._dibuixar_divisio_ruffini(rect_pissarra, exercici, pas_actual)
        else:
            self._dibuixar_divisio_caixa(rect_pissarra, exercici, pas_actual)

        rect_exp = pygame.Rect(x_drt, y_contingut, ample_drt, alcada_zona)
        pygame.draw.rect(self.pantalla, self.BLANC, rect_exp, border_radius=12)
        pygame.draw.rect(self.pantalla, self.VORA, rect_exp, 2, border_radius=12)

        y_e = rect_exp.y + 14
        ample_txt_exp = rect_exp.width - 32
        x_txt_exp = rect_exp.x + 16
        limit_y_exp = rect_exp.bottom - 14

        if pas_actual == 0:
            y_e = self._renderitzar_text_ajustat(
                "Comencem!", self.font_mitjana, self.BLAU, x_txt_exp, y_e, ample_txt_exp, interlineat=3
            )
            y_e += 6
            intro = (
                "Observa els polinomis de l'esquerra. Prem «Pas següent» (o la barra espaiadora) "
                "per veure com es col·loquen i es resolen pas a pas amb l'explicació detallada."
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

            y_e = self._renderitzar_text_ajustat(
                pas["explicacio"],
                self.font_petita,
                self.TEXT,
                x_txt_exp,
                y_e,
                ample_txt_exp,
                interlineat=4,
                max_y=limit_y_exp - 64,
            )

            y_e += 8
            ample_nota_txt = ample_txt_exp - 20
            linies_detall = self._calcular_linies_ajustades(pas["detall"], self.font_mini, ample_nota_txt)
            alt_nota = max(46, len(linies_detall) * (self.font_mini.get_linesize() + 3) + 14)
            if y_e + alt_nota > limit_y_exp:
                alt_nota = max(36, limit_y_exp - y_e)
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

        if completat:
            alt_fi = 54
            y_fi = min(y_e, rect_exp.bottom - alt_fi - 12)
            if y_fi >= rect_exp.y + 12:
                r_fi = pygame.Rect(x_txt_exp, y_fi, ample_txt_exp, alt_fi)
                pygame.draw.rect(self.pantalla, self.VERD_SUAU, r_fi, border_radius=10)
                pygame.draw.rect(self.pantalla, self.VERD, r_fi, 2, border_radius=10)
                text_fi = f"Completat!  {exercici['solucio_text']}"
                font_fi = self.font_petita
                if self._amplada_amb_superindex(text_fi, font_fi) > r_fi.width - 16:
                    font_fi = self.font_mini
                self._dibuixar_centrat_superindex(text_fi, font_fi, self.VERD, r_fi)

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
        r_nou = pygame.Rect(x_b + ample_b + espai, y_peu, ample_b, 50)

        self._dibuixar_boto(r_pas, text_boto_pas, self.VERD, self.VERD_HOVER, font=self.font_text_negreta)
        self._dibuixar_boto(r_nou, "Nou exercici", self.BLAU, self.BLAU_HOVER, font=self.font_text_negreta)

        rects["pas_seguent"] = r_pas
        rects["nou_exercici"] = r_nou

        return rects

    def actualitzar(self):
        txt_credits = self.font_credits.render(f"{VERSIO} · {AUTORA}", True, self.TEXT_SUAU)
        self.pantalla.blit(txt_credits, txt_credits.get_rect(right=self.amplada - 22, bottom=self.alcada - 10))
        pygame.display.flip()
        self.rellotge.tick(60)