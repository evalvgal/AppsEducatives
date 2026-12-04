"""
Vista gràfica amb Pygame per a l'aplicació d'Equacions de 1r i 2n Grau.
Segueix el disseny visual unificat de la col·lecció AppsEducatives:
menú principal de 2 opcions, botó Sortir a dalt a la dreta, targetes
didàctiques pas a pas, recordatori visual de la fórmula de 2n grau i
crèdits de versió i autoria a la part inferior dreta.
"""
import pygame
from versio_equacions import VERSIO, AUTORA


class VistaEquacions:
    def __init__(self):
        pygame.init()

        info = pygame.display.Info()
        self.amplada = info.current_w if info.current_w > 0 else 1280
        self.alcada = info.current_h if info.current_h > 0 else 800

        self.pantalla_completa = True
        self.pantalla = pygame.display.set_mode((self.amplada, self.alcada), pygame.FULLSCREEN)
        pygame.display.set_caption(f"Equacions de 1r i 2n Grau - Matemàtiques ({VERSIO})")

        self.rellotge = pygame.time.Clock()

        # Paleta visual coherent amb la resta d'aplicacions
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

        m_titol = int(42 * escala)
        m_subtitol = int(30 * escala)
        m_mitjana = int(25 * escala)
        m_text = int(20 * escala)
        m_petita = int(17 * escala)
        m_mini = max(13, int(15 * escala))
        m_sub = max(12, int(14 * escala))
        m_credits = max(13, int(15 * escala))

        try:
            self.font_titol = pygame.font.SysFont("Arial", m_titol, bold=True)
            self.font_subtitol = pygame.font.SysFont("Arial", m_subtitol, bold=True)
            self.font_mitjana = pygame.font.SysFont("Arial", m_mitjana, bold=True)
            self.font_text = pygame.font.SysFont("Arial", m_text)
            self.font_text_negreta = pygame.font.SysFont("Arial", m_text, bold=True)
            self.font_petita = pygame.font.SysFont("Arial", m_petita, bold=True)
            self.font_mini = pygame.font.SysFont("Arial", m_mini, bold=True)
            self.font_sub = pygame.font.SysFont("Arial", m_sub, bold=True)
            self.font_credits = pygame.font.SysFont("Arial", m_credits)
        except Exception:
            self.font_titol = pygame.font.Font(None, m_titol + 6)
            self.font_subtitol = pygame.font.Font(None, m_subtitol + 4)
            self.font_mitjana = pygame.font.Font(None, m_mitjana + 4)
            self.font_text = pygame.font.Font(None, m_text + 4)
            self.font_text_negreta = pygame.font.Font(None, m_text + 4)
            self.font_petita = pygame.font.Font(None, m_petita + 4)
            self.font_mini = pygame.font.Font(None, m_mini + 4)
            self.font_sub = pygame.font.Font(None, m_sub + 4)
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
            self.amplada = max(960, nova_amplada)
            self.alcada = max(680, nova_alcada)
            self.pantalla = pygame.display.set_mode((self.amplada, self.alcada), pygame.RESIZABLE)
            self._carregar_fonts()

    def obtenir_rect_sortir(self):
        return pygame.Rect(self.amplada - 165, 28, 138, 52)

    def _dibuixar_boto(self, rect, text, color_base, color_hover, font=None, color_text=None):
        font_usada = font or self.font_mitjana
        color_txt = color_text or self.BLANC
        pos_ratoli = pygame.mouse.get_pos()

        sobre = rect.collidepoint(pos_ratoli)
        r_dib = rect.inflate(6, 6) if sobre else rect
        color = color_hover if sobre else color_base

        pygame.draw.rect(self.pantalla, color, r_dib, border_radius=14)
        surf = font_usada.render(text, True, color_txt)
        self.pantalla.blit(surf, surf.get_rect(center=r_dib.center))
        return rect

    def _pintar_capcalera(self, titol):
        self.pantalla.fill(self.FONS)
        txt_titol = self.font_titol.render(titol, True, self.TEXT)
        self.pantalla.blit(txt_titol, (40, 30))
        self._dibuixar_boto(
            self.obtenir_rect_sortir(),
            "Sortir",
            self.VERMELL,
            self.VERMELL_HOVER,
            font=self.font_mitjana,
        )

    def _dibuixar_peu_navegacio(self, botons_extra=None):
        rects = {}
        y_peu = self.alcada - 92

        r_enrere = pygame.Rect(40, y_peu, 230, 52)
        self._dibuixar_boto(
            r_enrere,
            "← Menú principal",
            self.GRIS_BOTO,
            self.GRIS_HOVER,
            font=self.font_text_negreta,
            color_text=self.TEXT,
        )
        rects["enrere"] = r_enrere

        if botons_extra:
            ample_b = 240
            espai = 20
            total = len(botons_extra) * ample_b + (len(botons_extra) - 1) * espai
            x_actual = self.amplada - 40 - total
            for clau, text, c_base, c_hover in botons_extra:
                r_b = pygame.Rect(x_actual, y_peu, ample_b, 52)
                self._dibuixar_boto(r_b, text, c_base, c_hover, font=self.font_text_negreta)
                rects[clau] = r_b
                x_actual += ample_b + espai

        return rects

    def _tokens_amb_subindex(self, text):
        """
        Converteix patrons com 'x1' o 'x2' en tokens ('sub', 'x', '1')
        per evitar que cap tipografia mostri un quadrat en el subíndex.
        """
        tokens = []
        i = 0
        n = len(text)
        while i < n:
            if (
                text[i] == "x"
                and i + 1 < n
                and text[i + 1] in ("1", "2")
                and (i + 2 == n or not text[i + 2].isalnum())
            ):
                tokens.append(("sub", "x", text[i + 1]))
                i += 2
            else:
                tokens.append(("txt", text[i]))
                i += 1
        return tokens

    def _amplada_text(self, text, font):
        ample = 0
        for tok in self._tokens_amb_subindex(text):
            if tok[0] == "txt":
                ample += font.size(tok[1])[0]
            else:
                ample += font.size(tok[1])[0] + self.font_sub.size(tok[2])[0]
        return ample

    def _dibuixar_text_amb_subindex(self, text, font, color, x, y):
        """Dibuixa una línia de text renderitzant 'x1' i 'x2' amb subíndex gràfic real."""
        x_act = x
        for tok in self._tokens_amb_subindex(text):
            if tok[0] == "txt":
                surf = font.render(tok[1], True, color)
                self.pantalla.blit(surf, (x_act, y))
                x_act += surf.get_width()
            else:
                s_base = font.render(tok[1], True, color)
                s_sub = self.font_sub.render(tok[2], True, color)
                self.pantalla.blit(s_base, (x_act, y))
                y_sub = y + s_base.get_height() - s_sub.get_height() - 1
                self.pantalla.blit(s_sub, (x_act + s_base.get_width() - 1, y_sub))
                x_act += s_base.get_width() + s_sub.get_width() - 1

    def _calcular_linies_ajustades(self, text, font, max_ample):
        """Divideix un text en línies que caben dins de `max_ample`."""
        paraules = text.split(" ")
        linia = []
        linies = []

        for paraula in paraules:
            prova = " ".join(linia + [paraula])
            if self._amplada_text(prova, font) <= max_ample:
                linia.append(paraula)
            else:
                if linia:
                    linies.append(" ".join(linia))
                linia = [paraula]

        if linia:
            linies.append(" ".join(linia))

        return linies

    def _renderitzar_text_ajustat(self, text, font, color, x, y, max_ample, interlineat=5):
        """Renderitza text dividit en línies dins `max_ample` i retorna la coordenada Y final."""
        linies = self._calcular_linies_ajustades(text, font, max_ample)
        y_act = y
        pas_linia = font.get_linesize() + interlineat

        for linia in linies:
            self._dibuixar_text_amb_subindex(linia, font, color, x, y_act)
            y_act += pas_linia

        return y_act

    def _dibuixar_fraccio_vertical(self, num_txt, den_txt, font_frac, color, x_left, y_mid, max_x):
        """Dibuixa una fracció vertical (numerador / barra / denominador) dins `max_x`."""
        s_num = font_frac.render(num_txt, True, color)
        s_den = font_frac.render(den_txt, True, color)
        ample_f = max(s_num.get_width(), s_den.get_width()) + 10

        if x_left + ample_f > max_x:
            font_frac = self.font_mini
            s_num = font_frac.render(num_txt, True, color)
            s_den = font_frac.render(den_txt, True, color)
            ample_f = max(s_num.get_width(), s_den.get_width()) + 8

        cx_f = x_left + ample_f // 2
        self.pantalla.blit(s_num, s_num.get_rect(midbottom=(cx_f, y_mid - 2)))
        pygame.draw.line(self.pantalla, color, (x_left, y_mid), (x_left + ample_f, y_mid), 2)
        self.pantalla.blit(s_den, s_den.get_rect(midtop=(cx_f, y_mid + 2)))
        return x_left + ample_f

    def _dibuixar_fraccio_en_targeta(self, rect, dades_fraccio, font, color):
        """Dibuixa una igualtat del tipus 'x = num / den -> x = res' amb fracció vertical."""
        x_act = rect.x + 12
        y_mid = rect.centery
        max_x = rect.right - 12

        etiq = f"{dades_fraccio['incognita']} ="
        self._dibuixar_text_amb_subindex(etiq, font, color, x_act, y_mid - font.get_height() // 2)
        x_act += self._amplada_text(etiq, font) + 8

        x_act = self._dibuixar_fraccio_vertical(
            dades_fraccio["num"], dades_fraccio["den"], self.font_petita, color, x_act, y_mid, max_x - 110
        )
        x_act += 12

        fi_txt = f"→  {dades_fraccio['resultat']}"
        self._dibuixar_text_amb_subindex(fi_txt, font, self.VERD, x_act, y_mid - font.get_height() // 2)

    def _dibuixar_fraccio_pas_2n_grau(self, rect, dades_frac, font, color):
        """Dibuixa un pas intermedi de 2n grau amb fracció vertical (i opcionalment '→ fracció')."""
        x_act = rect.x + 12
        y_mid = rect.centery
        max_x = rect.right - 12

        esq_txt = dades_frac["esquerra"]
        self._dibuixar_text_amb_subindex(esq_txt, font, color, x_act, y_mid - font.get_height() // 2)
        x_act += self._amplada_text(esq_txt, font) + 8

        te_fletxa = "fletxa_num" in dades_frac and "fletxa_den" in dades_frac
        limit_f1 = (x_act + (max_x - x_act) // 2 - 14) if te_fletxa else max_x

        x_act = self._dibuixar_fraccio_vertical(
            dades_frac["num"], dades_frac["den"], self.font_mini, color, x_act, y_mid, limit_f1
        )

        if te_fletxa:
            x_act += 8
            s_arr = font.render("→", True, self.TEXT_SUAU)
            self.pantalla.blit(s_arr, s_arr.get_rect(midleft=(x_act, y_mid)))
            x_act += s_arr.get_width() + 8
            self._dibuixar_fraccio_vertical(
                dades_frac["fletxa_num"], dades_frac["fletxa_den"], self.font_mini, color, x_act, y_mid, max_x
            )

    def _dibuixar_solucions_2n_grau_en_targeta(self, rect, fraccions_sol, font, color):
        """Dibuixa 'x1 = num/den = val  |  x2 = num/den = val' amb fraccions verticals."""
        x_act = rect.x + 12
        y_mid = rect.centery
        max_x = rect.right - 12
        h_font = font.get_height()

        for idx, item in enumerate(fraccions_sol):
            if idx > 0:
                x_act += 8
                surf_sep = font.render("|", True, self.TEXT_SUAU)
                self.pantalla.blit(surf_sep, surf_sep.get_rect(midleft=(x_act, y_mid)))
                x_act += surf_sep.get_width() + 14

            etiq = f"{item['var']} ="
            self._dibuixar_text_amb_subindex(etiq, font, color, x_act, y_mid - h_font // 2)
            x_act += self._amplada_text(etiq, font) + 6

            x_act = self._dibuixar_fraccio_vertical(
                item["num"], item["den"], self.font_mini, color, x_act, y_mid, max_x - 45
            )
            x_act += 8

            res_txt = f"= {item['valor']}"
            self._dibuixar_text_amb_subindex(res_txt, font, self.VERD, x_act, y_mid - h_font // 2)
            x_act += self._amplada_text(res_txt, font) + 8

    def dibuixar_menu_principal(self):
        self._pintar_capcalera("Resolució d'Equacions")

        cx = self.amplada // 2
        cy = self.alcada // 2
        w_boto = min(760, int(self.amplada * 0.56))
        h_boto = 104

        r_1r = pygame.Rect(cx - w_boto // 2, cy - 115, w_boto, h_boto)
        r_2n = pygame.Rect(cx - w_boto // 2, cy + 25, w_boto, h_boto)

        self._dibuixar_boto(r_1r, "1. Equacions de 1r grau", self.BLAU, self.BLAU_HOVER)
        self._dibuixar_boto(r_2n, "2. Equacions de 2n grau", self.VERD, self.VERD_HOVER)

        return {"grau_1": r_1r, "grau_2": r_2n}

    def _dibuixar_recordatori_formula_2n_grau(self, caixa):
        """
        Dibuixa una targeta destacada recordant la fórmula general de les equacions de 2n grau:
        ax² + bx + c = 0   →   x = (-b ± √(b² - 4ac)) / 2a
        """
        banner = pygame.Rect(caixa.x + 24, caixa.y + 74, caixa.width - 48, 66)
        pygame.draw.rect(self.pantalla, self.LILA_SUAU, banner, border_radius=12)
        pygame.draw.rect(self.pantalla, self.LILA, banner, 2, border_radius=12)

        lbl = self.font_mini.render("FÓRMULA GENERAL (ax² + bx + c = 0):", True, self.LILA)
        self.pantalla.blit(lbl, (banner.x + 16, banner.y + 7))

        x_eq = banner.x + 20
        y_center = banner.y + 42
        surf_x = self.font_text_negreta.render("x =", True, self.TEXT)
        self.pantalla.blit(surf_x, surf_x.get_rect(midleft=(x_eq, y_center)))

        x_frac = x_eq + surf_x.get_width() + 12
        surf_num = self.font_mini.render("-b ± √(b² - 4·a·c)", True, self.TEXT)
        surf_den = self.font_mini.render("2·a", True, self.TEXT)
        ample_frac = max(surf_num.get_width(), surf_den.get_width()) + 16

        self.pantalla.blit(surf_num, surf_num.get_rect(midbottom=(x_frac + ample_frac // 2, y_center - 2)))
        pygame.draw.line(self.pantalla, self.TEXT, (x_frac, y_center), (x_frac + ample_frac, y_center), 2)
        self.pantalla.blit(surf_den, surf_den.get_rect(midtop=(x_frac + ample_frac // 2, y_center + 2)))

        nota_x = x_frac + ample_frac + 28
        if nota_x < banner.right - 220:
            nota = self.font_petita.render("Resol primer l'interior de l'arrel (b² - 4ac)", True, self.TEXT_SUAU)
            self.pantalla.blit(nota, nota.get_rect(midleft=(nota_x, y_center)))

        return banner.bottom + 10

    def dibuixar_exercici(self, exercici, pas_actual):
        es_segon_grau = exercici["tipus"] == "2n_grau"
        titol_cap = "Equacions de 2n Grau" if es_segon_grau else "Equacions de 1r Grau"
        self._pintar_capcalera(titol_cap)

        caixa = pygame.Rect(36, 88, self.amplada - 72, self.alcada - 190)
        pygame.draw.rect(self.pantalla, self.CAIXA, caixa, border_radius=16)
        pygame.draw.rect(self.pantalla, self.VORA, caixa, 2, border_radius=16)

        passos = exercici["passos"]
        total_passos = len(passos)
        completat = pas_actual >= total_passos

        enunciat_surf = self.font_subtitol.render(f"Resol:   {exercici['enunciat']}", True, self.TEXT)
        self.pantalla.blit(enunciat_surf, (caixa.x + 24, caixa.y + 14))

        nivell_surf = self.font_mini.render(exercici["nivell"], True, self.TEXT_SUAU)
        self.pantalla.blit(nivell_surf, (caixa.x + 24, caixa.y + 48))

        estat_txt = f"Pas {pas_actual} de {total_passos}"
        estat_color = self.VERD if completat else self.BLAU
        surf_estat = self.font_mitjana.render(estat_txt, True, estat_color)
        self.pantalla.blit(surf_estat, surf_estat.get_rect(topright=(caixa.right - 24, caixa.y + 20)))

        if es_segon_grau:
            y_contingut = self._dibuixar_recordatori_formula_2n_grau(caixa)
        else:
            y_linia = caixa.y + 72
            pygame.draw.line(self.pantalla, self.VORA, (caixa.x + 24, y_linia), (caixa.right - 24, y_linia), 2)
            y_contingut = y_linia + 12

        ample_util = caixa.width - 48
        ample_esq = int(ample_util * 0.52)
        ample_drt = ample_util - ample_esq - 20
        x_esq = caixa.x + 24
        x_drt = x_esq + ample_esq + 20
        alcada_zona = caixa.bottom - y_contingut - 16

        # --- COLUMNA ESQUERRA: PISSARRA DE PASSOS ---
        rect_pissarra = pygame.Rect(x_esq, y_contingut, ample_esq, alcada_zona)
        pygame.draw.rect(self.pantalla, (248, 250, 252), rect_pissarra, border_radius=12)
        pygame.draw.rect(self.pantalla, self.VORA, rect_pissarra, 2, border_radius=12)

        tit_pis = self.font_mini.render("DESENVOLUPAMENT PAS A PAS:", True, self.BLAU)
        self.pantalla.blit(tit_pis, (rect_pissarra.x + 16, rect_pissarra.y + 10))

        y_pas = rect_pissarra.y + 34
        alt_ini = 36
        r_ini = pygame.Rect(rect_pissarra.x + 14, y_pas, rect_pissarra.width - 28, alt_ini)
        pygame.draw.rect(self.pantalla, self.BLANC, r_ini, border_radius=8)
        pygame.draw.rect(self.pantalla, self.VORA, r_ini, 1, border_radius=8)
        s_ini = self.font_petita.render(f"Equació inicial:   {exercici['enunciat']}", True, self.TEXT)
        self.pantalla.blit(s_ini, s_ini.get_rect(midleft=(r_ini.x + 12, r_ini.centery)))
        y_pas += alt_ini + 6

        espai_disponible_passos = rect_pissarra.bottom - y_pas - 10
        pas_slot = max(36, espai_disponible_passos // max(1, total_passos))
        alt_targeta = max(30, pas_slot - 5)

        for idx in range(pas_actual):
            p = passos[idx]
            es_ultim = idx == pas_actual - 1
            fons_p = self.VERD_SUAU if (es_ultim and completat) else (self.BLAU_SUAU if es_ultim else self.BLANC)
            vora_p = self.VERD if (es_ultim and completat) else (self.BLAU if es_ultim else self.VORA)
            gruix_p = 2 if es_ultim else 1

            r_p = pygame.Rect(rect_pissarra.x + 14, y_pas, rect_pissarra.width - 28, alt_targeta)
            pygame.draw.rect(self.pantalla, fons_p, r_p, border_radius=8)
            pygame.draw.rect(self.pantalla, vora_p, r_p, gruix_p, border_radius=8)

            font_expr = self.font_petita if alt_targeta >= 42 else self.font_mini
            if "fraccio" in p:
                self._dibuixar_fraccio_en_targeta(r_p, p["fraccio"], font_expr, self.TEXT)
            elif "fraccio_pas" in p:
                self._dibuixar_fraccio_pas_2n_grau(r_p, p["fraccio_pas"], font_expr, self.TEXT)
            elif "fraccions_solucio" in p:
                self._dibuixar_solucions_2n_grau_en_targeta(r_p, p["fraccions_solucio"], font_expr, self.TEXT)
            else:
                if self._amplada_text(p["expressio"], font_expr) > r_p.width - 24:
                    font_expr = self.font_mini
                self._dibuixar_text_amb_subindex(
                    p["expressio"], font_expr, self.TEXT, r_p.x + 12, r_p.centery - font_expr.get_height() // 2
                )

            y_pas += pas_slot

        # --- COLUMNA DRETA: EXPLICACIÓ DIDÀCTICA ---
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
                "Observa l'equació de l'esquerra. Prem el botó verd «Pas següent» "
                "(o la barra espaiadora) per anar veient cada pas de la resolució "
                "amb la seva explicació."
            )
            y_e = self._renderitzar_text_ajustat(
                intro, self.font_petita, self.TEXT, x_txt_exp, y_e, ample_txt_exp, interlineat=4
            )

            if es_segon_grau:
                y_e += 8
                a, b, c = exercici["coeficients"]
                pista = f"Pista inicial: fixa't en els coeficients a = {a}, b = {b} i c = {c}."
                self._renderitzar_text_ajustat(
                    pista, self.font_petita, self.LILA, x_txt_exp, y_e, ample_txt_exp, interlineat=4
                )
        else:
            pas = passos[pas_actual - 1]
            y_e = self._renderitzar_text_ajustat(
                pas["titol"], self.font_mitjana, self.BLAU, x_txt_exp, y_e, ample_txt_exp, interlineat=3
            )
            y_e += 6

            y_e = self._renderitzar_text_ajustat(
                pas["explicacio"], self.font_petita, self.TEXT, x_txt_exp, y_e, ample_txt_exp, interlineat=4
            )

            y_e += 8
            ample_nota_txt = ample_txt_exp - 20
            linies_detall = self._calcular_linies_ajustades(pas["detall"], self.font_mini, ample_nota_txt)
            alt_nota = max(48, len(linies_detall) * (self.font_mini.get_linesize() + 3) + 14)
            if y_e + alt_nota > limit_y_exp:
                alt_nota = max(40, limit_y_exp - y_e)
            if alt_nota >= 36:
                r_nota = pygame.Rect(x_txt_exp, y_e, ample_txt_exp, alt_nota)
                pygame.draw.rect(self.pantalla, self.TARONJA_SUAU, r_nota, border_radius=10)
                pygame.draw.rect(self.pantalla, self.TARONJA, r_nota, 1, border_radius=10)
                self._renderitzar_text_ajustat(
                    pas["detall"], self.font_mini, self.TEXT, r_nota.x + 10, r_nota.y + 7, ample_nota_txt, interlineat=3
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
                if self._amplada_text(text_fi, font_fi) > r_fi.width - 18:
                    font_fi = self.font_mini
                self._dibuixar_text_amb_subindex(
                    text_fi,
                    font_fi,
                    self.VERD,
                    r_fi.centerx - self._amplada_text(text_fi, font_fi) // 2,
                    r_fi.centery - font_fi.get_height() // 2,
                )

        text_boto_pas = "Completat" if completat else "Pas següent"
        return self._dibuixar_peu_navegacio(
            botons_extra=[
                ("pas_seguent", text_boto_pas, self.VERD, self.VERD_HOVER),
                ("nou_exercici", "Nou exercici", self.BLAU, self.BLAU_HOVER),
            ]
        )

    def actualitzar(self):
        txt_credits = self.font_credits.render(f"{VERSIO} · {AUTORA}", True, self.TEXT_SUAU)
        self.pantalla.blit(txt_credits, txt_credits.get_rect(right=self.amplada - 22, bottom=self.alcada - 10))
        pygame.display.flip()
        self.rellotge.tick(60)