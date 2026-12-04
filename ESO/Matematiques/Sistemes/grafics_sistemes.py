"""
Vista gràfica amb Pygame per a l'aplicació de Sistemes d'Equacions amb 2 Incògnites.
Disseny de pantalla única:
- Part superior central: 3 botons (Mètode de substitució, Mètode d'igualació, Mètode de reducció)
- Part superior dreta: botó Sortir
- Part central: sistema d'equacions amb clau gran, pissarra pas a pas amb fraccions verticals
  i panell d'explicació pedagògica
- Part inferior: botons 'Pas següent' (es transforma en 'Completat' en acabar) i 'Nou exercici'
- Cantonada inferior dreta: versió i autora
"""
import pygame
from versio_sistemes import VERSIO, AUTORA


class VistaSistemes:
    def __init__(self):
        pygame.init()

        info = pygame.display.Info()
        self.amplada = info.current_w if info.current_w > 0 else 1280
        self.alcada = info.current_h if info.current_h > 0 else 800

        self.pantalla_completa = True
        self.pantalla = pygame.display.set_mode((self.amplada, self.alcada), pygame.FULLSCREEN)
        pygame.display.set_caption(f"Sistemes d'Equacions amb 2 Incògnites ({VERSIO})")

        self.rellotge = pygame.time.Clock()

        # Paleta coherent amb tota la col·lecció AppsEducatives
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

        m_titol = int(34 * escala)
        m_subtitol = int(26 * escala)
        m_mitjana = int(22 * escala)
        m_text = int(19 * escala)
        m_petita = int(16 * escala)
        m_mini = max(13, int(14 * escala))
        m_clau = int(58 * escala)
        m_credits = max(13, int(15 * escala))

        try:
            self.font_titol = pygame.font.SysFont("Arial", m_titol, bold=True)
            self.font_subtitol = pygame.font.SysFont("Arial", m_subtitol, bold=True)
            self.font_mitjana = pygame.font.SysFont("Arial", m_mitjana, bold=True)
            self.font_text = pygame.font.SysFont("Arial", m_text)
            self.font_text_negreta = pygame.font.SysFont("Arial", m_text, bold=True)
            self.font_petita = pygame.font.SysFont("Arial", m_petita, bold=True)
            self.font_mini = pygame.font.SysFont("Arial", m_mini, bold=True)
            self.font_clau = pygame.font.SysFont("Arial", m_clau)
            self.font_credits = pygame.font.SysFont("Arial", m_credits)
        except Exception:
            self.font_titol = pygame.font.Font(None, m_titol + 6)
            self.font_subtitol = pygame.font.Font(None, m_subtitol + 4)
            self.font_mitjana = pygame.font.Font(None, m_mitjana + 4)
            self.font_text = pygame.font.Font(None, m_text + 4)
            self.font_text_negreta = pygame.font.Font(None, m_text + 4)
            self.font_petita = pygame.font.Font(None, m_petita + 4)
            self.font_mini = pygame.font.Font(None, m_mini + 4)
            self.font_clau = pygame.font.Font(None, m_clau + 6)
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
            self.amplada = max(1024, nova_amplada)
            self.alcada = max(700, nova_alcada)
            self.pantalla = pygame.display.set_mode((self.amplada, self.alcada), pygame.RESIZABLE)
            self._carregar_fonts()

    def obtenir_rect_sortir(self):
        return pygame.Rect(self.amplada - 165, 22, 138, 50)

    def _dibuixar_boto(self, rect, text, color_base, color_hover, font=None, color_text=None, seleccionat=False):
        font_usada = font or self.font_text_negreta
        color_txt = color_text or self.BLANC
        pos_ratoli = pygame.mouse.get_pos()

        sobre = rect.collidepoint(pos_ratoli)
        r_dib = rect.inflate(4, 4) if (sobre or seleccionat) else rect
        color = color_hover if (sobre or seleccionat) else color_base

        pygame.draw.rect(self.pantalla, color, r_dib, border_radius=12)
        if seleccionat:
            pygame.draw.rect(self.pantalla, self.TEXT, r_dib, 3, border_radius=12)

        surf = font_usada.render(text, True, color_txt)
        if surf.get_width() > r_dib.width - 14:
            surf = self.font_petita.render(text, True, color_txt)
        self.pantalla.blit(surf, surf.get_rect(center=r_dib.center))
        return rect

    def _calcular_linies_ajustades(self, text, font, max_ample):
        paraules = text.split(" ")
        linia = []
        linies = []

        for paraula in paraules:
            prova = " ".join(linia + [paraula])
            if font.size(prova)[0] <= max_ample:
                linia.append(paraula)
            else:
                if linia:
                    linies.append(" ".join(linia))
                linia = [paraula]

        if linia:
            linies.append(" ".join(linia))

        return linies

    def _renderitzar_text_ajustat(self, text, font, color, x, y, max_ample, interlineat=4):
        linies = self._calcular_linies_ajustades(text, font, max_ample)
        y_act = y
        pas_linia = font.get_linesize() + interlineat

        for linia in linies:
            surf = font.render(linia, True, color)
            self.pantalla.blit(surf, (x, y_act))
            y_act += pas_linia

        return y_act

    def _dibuixar_blocs_pas(self, rect, blocs, font_text, font_frac):
        """
        Renderitza una seqüència horitzontal de blocs dins `rect` on cada bloc pot ser:
        - {'tipus': 'text', 'valor': '...'}
        - {'tipus': 'text_verd', 'valor': '...'}
        - {'tipus': 'fraccio', 'num': '...', 'den': '...'}
        Tot dibuixat amb fraccions verticals reals (numerador / línia / denominador).
        """
        x_act = rect.x + 12
        y_mid = rect.centery
        max_x = rect.right - 10

        for idx, bloc in enumerate(blocs):
            if idx > 0:
                x_act += 8

            tipus = bloc["tipus"]
            if tipus in ("text", "text_verd"):
                color = self.VERD if tipus == "text_verd" else self.TEXT
                surf = font_text.render(bloc["valor"], True, color)
                if x_act + surf.get_width() > max_x:
                    surf = self.font_mini.render(bloc["valor"], True, color)
                self.pantalla.blit(surf, surf.get_rect(midleft=(x_act, y_mid)))
                x_act += surf.get_width()

            elif tipus == "fraccio":
                s_num = font_frac.render(bloc["num"], True, self.TEXT)
                s_den = font_frac.render(bloc["den"], True, self.TEXT)
                ample_f = max(s_num.get_width(), s_den.get_width()) + 10

                if x_act + ample_f > max_x:
                    s_num = self.font_mini.render(bloc["num"], True, self.TEXT)
                    s_den = self.font_mini.render(bloc["den"], True, self.TEXT)
                    ample_f = max(s_num.get_width(), s_den.get_width()) + 8

                cx_f = x_act + ample_f // 2
                self.pantalla.blit(s_num, s_num.get_rect(midbottom=(cx_f, y_mid - 2)))
                pygame.draw.line(self.pantalla, self.TEXT, (x_act, y_mid), (x_act + ample_f, y_mid), 2)
                self.pantalla.blit(s_den, s_den.get_rect(midtop=(cx_f, y_mid + 2)))
                x_act += ample_f

    def dibuixar_pantalla_unica(self, sistema, metode_actual, passos, pas_actual):
        self.pantalla.fill(self.FONS)
        rects = {}

        # 1. Títol a dalt a l'esquerra + Botó Sortir a dalt a la dreta
        txt_titol = self.font_titol.render("Sistemes d'Equacions", True, self.TEXT)
        self.pantalla.blit(txt_titol, (36, 26))

        r_sortir = self.obtenir_rect_sortir()
        self._dibuixar_boto(r_sortir, "Sortir", self.VERMELL, self.VERMELL_HOVER, font=self.font_mitjana)
        rects["sortir"] = r_sortir

        # 2. Part superior central: 3 botons de selecció de mètode
        metodes_info = [
            ("substitucio", "Mètode de substitució", self.BLAU, self.BLAU_HOVER),
            ("igualacio", "Mètode d'igualació", self.LILA, (165, 92, 196)),
            ("reduccio", "Mètode de reducció", self.TARONJA, (242, 150, 62)),
        ]
        zona_esq_m = 36 + txt_titol.get_width() + 24
        zona_drt_m = r_sortir.left - 24
        ample_disp_m = max(620, zona_drt_m - zona_esq_m)
        espai_m = 14
        ample_boto_m = min(255, (ample_disp_m - 2 * espai_m) // 3)
        total_w_m = 3 * ample_boto_m + 2 * espai_m
        x_m = max(zona_esq_m, (self.amplada - total_w_m) // 2)

        for clau_m, etiqueta_m, c_base, c_hov in metodes_info:
            r_m = pygame.Rect(x_m, 22, ample_boto_m, 50)
            self._dibuixar_boto(
                r_m,
                etiqueta_m,
                c_base,
                c_hov,
                font=self.font_petita,
                seleccionat=(metode_actual == clau_m),
            )
            rects[f"metode_{clau_m}"] = r_m
            x_m += ample_boto_m + espai_m

        # 3. Contenidor central principal
        caixa = pygame.Rect(36, 86, self.amplada - 72, self.alcada - 188)
        pygame.draw.rect(self.pantalla, self.CAIXA, caixa, border_radius=16)
        pygame.draw.rect(self.pantalla, self.VORA, caixa, 2, border_radius=16)

        total_passos = len(passos)
        completat = pas_actual >= total_passos

        # Capçalera interior: Sistema amb clau '{' + nivell + comptador de passos
        s_clau = self.font_clau.render("{", True, self.BLAU)
        self.pantalla.blit(s_clau, (caixa.x + 24, caixa.y + 8))

        x_eqs = caixa.x + 24 + s_clau.get_width() + 8
        s_eq1 = self.font_mitjana.render(sistema["eq1"], True, self.TEXT)
        s_eq2 = self.font_mitjana.render(sistema["eq2"], True, self.TEXT)
        self.pantalla.blit(s_eq1, (x_eqs, caixa.y + 12))
        self.pantalla.blit(s_eq2, (x_eqs, caixa.y + 42))

        x_info_sis = x_eqs + max(s_eq1.get_width(), s_eq2.get_width()) + 30
        noms_metode = {
            "substitucio": "Mètode de Substitució",
            "igualacio": "Mètode d'Igualació",
            "reduccio": "Mètode de Reducció",
        }
        s_met = self.font_subtitol.render(noms_metode[metode_actual], True, self.BLAU)
        self.pantalla.blit(s_met, (x_info_sis, caixa.y + 14))

        s_niv = self.font_mini.render(f"{sistema['nivell']}   ·   2 equacions amb 2 incògnites (x, y)", True, self.TEXT_SUAU)
        self.pantalla.blit(s_niv, (x_info_sis, caixa.y + 48))

        estat_txt = f"Pas {pas_actual} de {total_passos}"
        estat_color = self.VERD if completat else self.BLAU
        s_estat = self.font_mitjana.render(estat_txt, True, estat_color)
        self.pantalla.blit(s_estat, s_estat.get_rect(topright=(caixa.right - 24, caixa.y + 22)))

        y_linia = caixa.y + 78
        pygame.draw.line(self.pantalla, self.VORA, (caixa.x + 24, y_linia), (caixa.right - 24, y_linia), 2)
        y_contingut = y_linia + 14

        ample_util = caixa.width - 48
        ample_esq = int(ample_util * 0.54)
        ample_drt = ample_util - ample_esq - 20
        x_esq = caixa.x + 24
        x_drt = x_esq + ample_esq + 20
        alcada_zona = caixa.bottom - y_contingut - 16

        # --- COLUMNA ESQUERRA: PISSARRA DE RESOLUCIÓ PAS A PAS ---
        rect_pissarra = pygame.Rect(x_esq, y_contingut, ample_esq, alcada_zona)
        pygame.draw.rect(self.pantalla, (248, 250, 252), rect_pissarra, border_radius=12)
        pygame.draw.rect(self.pantalla, self.VORA, rect_pissarra, 2, border_radius=12)

        tit_pis = self.font_mini.render("RESOLUCIÓ GRÀFICA PAS A PAS (AMB FRACCIONS):", True, self.BLAU)
        self.pantalla.blit(tit_pis, (rect_pissarra.x + 16, rect_pissarra.y + 10))

        y_pas = rect_pissarra.y + 34
        espai_disponible = rect_pissarra.bottom - y_pas - 10
        pas_slot = max(42, espai_disponible // max(1, total_passos))
        alt_targeta = max(36, pas_slot - 6)

        for idx in range(pas_actual):
            p = passos[idx]
            es_ultim = idx == pas_actual - 1
            fons_p = self.VERD_SUAU if (es_ultim and completat) else (self.BLAU_SUAU if es_ultim else self.BLANC)
            vora_p = self.VERD if (es_ultim and completat) else (self.BLAU if es_ultim else self.VORA)
            gruix_p = 2 if es_ultim else 1

            r_p = pygame.Rect(rect_pissarra.x + 14, y_pas, rect_pissarra.width - 28, alt_targeta)
            pygame.draw.rect(self.pantalla, fons_p, r_p, border_radius=8)
            pygame.draw.rect(self.pantalla, vora_p, r_p, gruix_p, border_radius=8)

            font_txt_b = self.font_petita if alt_targeta >= 46 else self.font_mini
            font_frc_b = self.font_mini
            self._dibuixar_blocs_pas(r_p, p["blocs"], font_txt_b, font_frc_b)

            y_pas += pas_slot

        # --- COLUMNA DRETA: EXPLICACIÓ AMB PARAULES ---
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
                "Observa el sistema d'equacions de dalt. Pots triar qualsevol dels 3 mètodes "
                "(substitució, igualació o reducció) i prémer «Pas següent» per veure "
                "com es resol pas a pas."
            )
            y_e = self._renderitzar_text_ajustat(
                intro, self.font_petita, self.TEXT, x_txt_exp, y_e, ample_txt_exp, interlineat=4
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
            alt_nota = max(46, len(linies_detall) * (self.font_mini.get_linesize() + 3) + 14)
            if y_e + alt_nota > limit_y_exp:
                alt_nota = max(36, limit_y_exp - y_e)
            if alt_nota >= 34:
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
                s_fi = self.font_mitjana.render(f"Completat!   {sistema['solucio_text']}", True, self.VERD)
                if s_fi.get_width() > r_fi.width - 18:
                    s_fi = self.font_petita.render(f"Completat!   {sistema['solucio_text']}", True, self.VERD)
                self.pantalla.blit(s_fi, s_fi.get_rect(center=r_fi.center))

        # 4. Part inferior: 2 botons centrats ('Pas següent' / 'Completat' i 'Nou exercici')
        y_peu = self.alcada - 90
        ample_b = 250
        espai_b = 26
        total_b = 2 * ample_b + espai_b
        x_b = (self.amplada - total_b) // 2

        text_boto_pas = "Completat" if completat else "Pas següent"
        r_pas = pygame.Rect(x_b, y_peu, ample_b, 50)
        r_nou = pygame.Rect(x_b + ample_b + espai_b, y_peu, ample_b, 50)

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