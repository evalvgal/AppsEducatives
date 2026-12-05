"""
Vista gràfica amb Pygame per a l'aplicació de Derivades pas a pas.
- Renderitza superíndexs elevats gràficament (mai quadrats ni notació '^').
- Renderitza fraccions verticals reals (numerador sobre barra i denominador) i mai 'a/b'.
- Ajusta dinàmicament textos, fraccions i requadres dins de la pantalla.
- Inclou els botons 'Pas següent' (que passa a 'Completat') i 'Nova funció'.
- Mostra la versió i l'autoria a la cantonada inferior dreta.
"""
import pygame
from versio_derivades import VERSIO, AUTORA


class VistaDerivades:
    def __init__(self):
        pygame.init()

        info = pygame.display.Info()
        self.amplada = info.current_w if info.current_w > 0 else 1280
        self.alcada = info.current_h if info.current_h > 0 else 800

        self.pantalla_completa = True
        self.pantalla = pygame.display.set_mode((self.amplada, self.alcada), pygame.FULLSCREEN)
        pygame.display.set_caption(f"Derivades Pas a Pas ({VERSIO})")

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
        m_mitjana = int(23 * escala)
        m_text = int(19 * escala)
        m_petita = int(17 * escala)
        m_mini = max(13, int(15 * escala))
        m_sup_gran = max(12, int(16 * escala))
        m_sup_petit = max(10, int(13 * escala))
        m_frac = max(13, int(16 * escala))
        m_credits = max(13, int(15 * escala))

        try:
            self.font_titol = pygame.font.SysFont("Arial", m_titol, bold=True)
            self.font_subtitol = pygame.font.SysFont("Arial", m_subtitol, bold=True)
            self.font_mitjana = pygame.font.SysFont("Arial", m_mitjana, bold=True)
            self.font_text = pygame.font.SysFont("Arial", m_text)
            self.font_text_negreta = pygame.font.SysFont("Arial", m_text, bold=True)
            self.font_petita = pygame.font.SysFont("Arial", m_petita, bold=True)
            self.font_mini = pygame.font.SysFont("Arial", m_mini, bold=True)
            self.font_sup_gran = pygame.font.SysFont("Arial", m_sup_gran, bold=True)
            self.font_sup_petit = pygame.font.SysFont("Arial", m_sup_petit, bold=True)
            self.font_frac = pygame.font.SysFont("Arial", m_frac, bold=True)
            self.font_credits = pygame.font.SysFont("Arial", m_credits)
        except Exception:
            self.font_titol = pygame.font.Font(None, m_titol + 6)
            self.font_subtitol = pygame.font.Font(None, m_subtitol + 4)
            self.font_mitjana = pygame.font.Font(None, m_mitjana + 4)
            self.font_text = pygame.font.Font(None, m_text + 4)
            self.font_text_negreta = pygame.font.Font(None, m_text + 4)
            self.font_petita = pygame.font.Font(None, m_petita + 4)
            self.font_mini = pygame.font.Font(None, m_mini + 4)
            self.font_sup_gran = pygame.font.Font(None, m_sup_gran + 4)
            self.font_sup_petit = pygame.font.Font(None, m_sup_petit + 4)
            self.font_frac = pygame.font.Font(None, m_frac + 4)
            self.font_credits = pygame.font.Font(None, m_credits + 4)

    def _font_superindex_per(self, font_base):
        if font_base == self.font_mitjana:
            return self.font_sup_gran
        return self.font_sup_petit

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
        if max_ample <= 20:
            return [text]
        paraules = text.split(" ")
        linia = []
        linies = []

        for paraula in paraules:
            if not paraula:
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

    def _mida_superindex(self, elem, font_base):
        font_exp = self._font_superindex_per(font_base)
        s_base = font_base.render(elem["base"], True, self.TEXT)
        s_exp = font_exp.render(elem["exp"], True, self.TEXT)
        ample = s_base.get_width() + s_exp.get_width() + 1
        alcada = max(s_base.get_height(), s_exp.get_height() + 6)
        return ample, alcada, s_base, s_exp

    def _dibuixar_superindex(self, elem, x, y_centre, font_base, color):
        font_exp = self._font_superindex_per(font_base)
        s_base = font_base.render(elem["base"], True, color)
        s_exp = font_exp.render(elem["exp"], True, color)

        rect_base = s_base.get_rect(midleft=(x, y_centre + 2))
        self.pantalla.blit(s_base, rect_base)

        x_exp = rect_base.right + 1
        y_exp = rect_base.top - max(1, s_exp.get_height() // 4)
        self.pantalla.blit(s_exp, (x_exp, y_exp))

        return x_exp + s_exp.get_width()

    def _mida_llista_elements(self, elems, font_txt):
        ample = 0
        alcada = font_txt.get_height()
        for el in elems:
            if el["tipus"] == "text":
                ample += font_txt.size(el["text"])[0] + 6
            elif el["tipus"] == "superindex":
                w_s, h_s, _, _ = self._mida_superindex(el, font_txt)
                ample += w_s + 6
                alcada = max(alcada, h_s)
        return max(0, ample - 6), alcada

    def _dibuixar_llista_elements(self, elems, x, y_centre, font_txt, color):
        x_act = x
        for el in elems:
            if el["tipus"] == "text":
                surf = font_txt.render(el["text"], True, color)
                self.pantalla.blit(surf, surf.get_rect(midleft=(x_act, y_centre)))
                x_act += surf.get_width() + 6
            elif el["tipus"] == "superindex":
                x_act = self._dibuixar_superindex(el, x_act, y_centre, font_txt, color) + 6
        return x_act

    def _mida_fraccio(self, frac, font_f):
        w_num, h_num = self._mida_llista_elements(frac["num"], font_f)
        w_den, h_den = self._mida_llista_elements(frac["den"], font_f)
        s_signe = font_f.render(frac["signe"], True, self.TEXT) if frac.get("signe") else None
        ample_signe = (s_signe.get_width() + 6) if s_signe else 0
        ample_barra = max(w_num, w_den) + 14
        alcada_total = h_num + h_den + 10
        return ample_signe + ample_barra, alcada_total, s_signe, w_num, h_num, w_den, h_den, ample_barra

    def _dibuixar_fraccio(self, frac, x, y_centre, font_f, color):
        _, _, s_signe, w_num, h_num, w_den, h_den, ample_barra = self._mida_fraccio(frac, font_f)
        x_act = x
        if s_signe:
            s_sig_col = font_f.render(frac["signe"], True, color)
            self.pantalla.blit(s_sig_col, s_sig_col.get_rect(midleft=(x_act, y_centre)))
            x_act += s_sig_col.get_width() + 6

        y_barra = y_centre
        x_mig = x_act + ample_barra // 2

        self._dibuixar_llista_elements(frac["num"], x_mig - w_num // 2, y_barra - 5 - h_num // 2, font_f, color)
        pygame.draw.line(self.pantalla, color, (x_act, y_barra), (x_act + ample_barra, y_barra), 2)
        self._dibuixar_llista_elements(frac["den"], x_mig - w_den // 2, y_barra + 5 + h_den // 2, font_f, color)

        return x_act + ample_barra

    def _dibuixar_elements_matematics(self, elements, x, y_centre, font_txt, color, max_x=None):
        """
        Dibuixa una seqüència d'elements (text, superíndex elevat o fracció vertical)
        alineats verticalment al voltant de `y_centre`.
        """
        x_act = x
        for elem in elements:
            tipus = elem["tipus"]
            col_elem = color
            if elem.get("color") == "verd":
                col_elem = self.VERD
            elif elem.get("color") == "blau":
                col_elem = self.BLAU

            if tipus == "text":
                surf = font_txt.render(elem["text"], True, col_elem)
                if max_x is not None and x_act + surf.get_width() > max_x:
                    break
                self.pantalla.blit(surf, surf.get_rect(midleft=(x_act, y_centre)))
                x_act += surf.get_width() + 7

            elif tipus == "superindex":
                w_s, _, _, _ = self._mida_superindex(elem, font_txt)
                if max_x is not None and x_act + w_s > max_x:
                    break
                x_act = self._dibuixar_superindex(elem, x_act, y_centre, font_txt, col_elem) + 7

            elif tipus == "fraccio":
                w_f, _, _, _, _, _, _, _ = self._mida_fraccio(elem, self.font_frac)
                if max_x is not None and x_act + w_f > max_x:
                    break
                x_act = self._dibuixar_fraccio(elem, x_act, y_centre, self.font_frac, col_elem) + 8

        return x_act

    def _alcada_elements_matematics(self, elements, font_txt):
        alt_max = font_txt.get_height()
        for elem in elements:
            if elem["tipus"] == "superindex":
                _, h_s, _, _ = self._mida_superindex(elem, font_txt)
                alt_max = max(alt_max, h_s)
            elif elem["tipus"] == "fraccio":
                _, h_f, _, _, _, _, _, _ = self._mida_fraccio(elem, self.font_frac)
                alt_max = max(alt_max, h_f)
        return alt_max

    def dibuixar_menu_principal(self):
        r_sortir = self._pintar_capcalera("Derivades Pas a Pas")

        cx = self.amplada // 2
        cy = self.alcada // 2 + 10
        w_boto = min(440, int(self.amplada * 0.34))
        h_boto = 112
        gap = 28

        r_facil = pygame.Rect(cx - w_boto - gap - w_boto // 2, cy - h_boto // 2, w_boto, h_boto)
        r_intermig = pygame.Rect(cx - w_boto // 2, cy - h_boto // 2, w_boto, h_boto)
        r_dificil = pygame.Rect(cx + w_boto // 2 + gap, cy - h_boto // 2, w_boto, h_boto)

        self._dibuixar_boto(r_facil, "1. Nivell fàcil", self.VERD, self.VERD_HOVER)
        self._dibuixar_boto(r_intermig, "2. Nivell intermig", self.BLAU, self.BLAU_HOVER)
        self._dibuixar_boto(r_dificil, "3. Nivell difícil", self.TARONJA, self.TARONJA_HOVER)

        s1 = self.font_mini.render("Constants, potències i polinomis senzills", True, self.TEXT_SUAU)
        s2 = self.font_mini.render("Grau superior, fraccions i arrels simples", True, self.TEXT_SUAU)
        s3 = self.font_mini.render("Regla de la cadena, quocients i exponencials", True, self.TEXT_SUAU)

        self.pantalla.blit(s1, s1.get_rect(centerx=r_facil.centerx, top=r_facil.bottom + 12))
        self.pantalla.blit(s2, s2.get_rect(centerx=r_intermig.centerx, top=r_intermig.bottom + 12))
        self.pantalla.blit(s3, s3.get_rect(centerx=r_dificil.centerx, top=r_dificil.bottom + 12))

        return {"sortir": r_sortir, "facil": r_facil, "intermig": r_intermig, "dificil": r_dificil}

    def _dibuixar_enunciat_superior(self, exercici, x, y_centre, max_x):
        elems = [{"tipus": "text", "text": "Deriva:"}] + exercici["funcio_elements"]
        self._dibuixar_elements_matematics(elems, x, y_centre, self.font_mitjana, self.TEXT, max_x=max_x)

    def dibuixar_exercici(self, exercici, pas_actual):
        self._pintar_capcalera(exercici["titol_nivell"])

        caixa = pygame.Rect(36, 86, self.amplada - 72, self.alcada - 188)
        pygame.draw.rect(self.pantalla, self.CAIXA, caixa, border_radius=16)
        pygame.draw.rect(self.pantalla, self.VORA, caixa, 2, border_radius=16)

        passos = exercici["passos"]
        total_passos = len(passos)
        completat = pas_actual >= total_passos

        estat_txt = f"Pas {pas_actual} de {total_passos}"
        estat_color = self.VERD if completat else self.BLAU
        s_estat = self.font_mitjana.render(estat_txt, True, estat_color)
        self.pantalla.blit(s_estat, s_estat.get_rect(topright=(caixa.right - 24, caixa.y + 18)))

        self._dibuixar_enunciat_superior(exercici, caixa.x + 24, caixa.y + 32, caixa.right - s_estat.get_width() - 48)

        y_linia = caixa.y + 64
        pygame.draw.line(self.pantalla, self.VORA, (caixa.x + 24, y_linia), (caixa.right - 24, y_linia), 2)
        y_contingut = y_linia + 14

        ample_util = caixa.width - 48
        ample_esq = int(ample_util * 0.52)
        ample_drt = ample_util - ample_esq - 20
        x_esq = caixa.x + 24
        x_drt = x_esq + ample_esq + 20
        alcada_zona = caixa.bottom - y_contingut - 16

        # --- PISSARRA ESQUERRA ---
        rect_pissarra = pygame.Rect(x_esq, y_contingut, ample_esq, alcada_zona)
        pygame.draw.rect(self.pantalla, (248, 250, 252), rect_pissarra, border_radius=12)
        pygame.draw.rect(self.pantalla, self.VORA, rect_pissarra, 2, border_radius=12)

        tit_pis = self.font_mini.render("RESOLUCIÓ GRÀFICA PAS A PAS:", True, self.BLAU)
        self.pantalla.blit(tit_pis, (rect_pissarra.x + 16, rect_pissarra.y + 12))

        y_p = rect_pissarra.y + 52
        if pas_actual == 0:
            self._dibuixar_elements_matematics(
                exercici["funcio_elements"],
                rect_pissarra.x + 24,
                y_p + 18,
                self.font_mitjana,
                self.TEXT,
                max_x=rect_pissarra.right - 20,
            )
        else:
            pas = passos[pas_actual - 1]
            for linia_elems in pas["pissarra"]:
                if y_p + 20 > rect_pissarra.bottom - 18:
                    break
                primer = linia_elems[0] if linia_elems else {}
                col_linia = (
                    self.VERD
                    if primer.get("color") == "verd"
                    else (self.BLAU if primer.get("destacat") else self.TEXT)
                )
                font_linia = self.font_mitjana if primer.get("destacat") else self.font_petita
                h_lin = max(28, self._alcada_elements_matematics(linia_elems, font_linia))
                if y_p + h_lin > rect_pissarra.bottom - 14:
                    break
                self._dibuixar_elements_matematics(
                    linia_elems,
                    rect_pissarra.x + 22,
                    y_p + h_lin // 2,
                    font_linia,
                    col_linia,
                    max_x=rect_pissarra.right - 20,
                )
                y_p += h_lin + 12

        # --- EXPLICACIÓ DRETA ---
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
                "Observa la funció a derivar. Prem «Pas següent» (o la barra espaiadora) "
                "per veure el procés pas a pas amb les regles de derivació i el resultat."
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
                max_y=limit_y_exp - 72,
            )

            y_e += 8
            h_det = max(46, self._alcada_elements_matematics(pas["detall"], self.font_mini) + 14)
            if y_e + h_det <= limit_y_exp:
                r_nota = pygame.Rect(x_txt_exp, y_e, ample_txt_exp, h_det)
                pygame.draw.rect(self.pantalla, self.TARONJA_SUAU, r_nota, border_radius=10)
                pygame.draw.rect(self.pantalla, self.TARONJA, r_nota, 1, border_radius=10)
                self._dibuixar_elements_matematics(
                    pas["detall"], r_nota.x + 12, r_nota.centery, self.font_mini, self.TEXT, max_x=r_nota.right - 12
                )
                y_e = r_nota.bottom + 10

        if completat:
            h_fi = max(54, self._alcada_elements_matematics(exercici["solucio_elements"], self.font_petita) + 16)
            y_fi = min(y_e, limit_y_exp - h_fi)
            if y_fi >= rect_exp.y + 12:
                r_fi = pygame.Rect(x_txt_exp, y_fi, ample_txt_exp, h_fi)
                pygame.draw.rect(self.pantalla, self.VERD_SUAU, r_fi, border_radius=10)
                pygame.draw.rect(self.pantalla, self.VERD, r_fi, 2, border_radius=10)
                elems_fi = [{"tipus": "text", "text": "Completat!"}] + exercici["solucio_elements"]
                self._dibuixar_elements_matematics(
                    elems_fi, r_fi.x + 14, r_fi.centery, self.font_petita, self.VERD, max_x=r_fi.right - 12
                )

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
        self._dibuixar_boto(r_nova, "Nova funció", self.BLAU, self.BLAU_HOVER, font=self.font_text_negreta)

        rects["pas_seguent"] = r_pas
        rects["nova_funcio"] = r_nova

        return rects

    def actualitzar(self):
        txt_credits = self.font_credits.render(f"{VERSIO} · {AUTORA}", True, self.TEXT_SUAU)
        self.pantalla.blit(txt_credits, txt_credits.get_rect(right=self.amplada - 22, bottom=self.alcada - 10))
        pygame.display.flip()
        self.rellotge.tick(60)