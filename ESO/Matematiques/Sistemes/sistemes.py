"""
Controlador principal (MVC) de l'aplicació de Sistemes d'Equacions amb 2 Incògnites.
Coordina la selecció dels 3 mètodes (substitució, igualació, reducció),
l'avanç pas a pas, la generació de nous sistemes aleatoris i els esdeveniments
de ratolí, tàctils i de teclat (ESC per sortir, F11 per pantalla completa).
"""
import sys
import pygame

from diccionariSistemes import generar_sistema, obtenir_passos_metode
from grafics_sistemes import VistaSistemes


class ControladorSistemes:
    def __init__(self):
        self.vista = VistaSistemes()
        self.metode_actual = "substitucio"  # 'substitucio', 'igualacio', 'reduccio'
        self.sistema_actual = generar_sistema()
        self.passos_actuals = obtenir_passos_metode(self.sistema_actual, self.metode_actual)
        self.pas_actual = 0
        self.rects_actius = {}

    def canviar_metode(self, nou_metode):
        if nou_metode != self.metode_actual:
            self.metode_actual = nou_metode
            self.passos_actuals = obtenir_passos_metode(self.sistema_actual, self.metode_actual)
            self.pas_actual = 0

    def nou_exercici(self):
        ultim_id = self.sistema_actual["id"] if self.sistema_actual else None
        self.sistema_actual = generar_sistema(ultim_sistema_id=ultim_id)
        self.passos_actuals = obtenir_passos_metode(self.sistema_actual, self.metode_actual)
        self.pas_actual = 0

    def avancar_pas(self):
        total = len(self.passos_actuals)
        if self.pas_actual < total:
            self.pas_actual += 1

    def sortir(self):
        pygame.quit()
        sys.exit()

    def gestionar_esdeveniments(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.sortir()

            elif event.type == pygame.VIDEORESIZE:
                self.vista.gestionar_redimensio(event.w, event.h)

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.sortir()
                elif event.key == pygame.K_F11:
                    self.vista.alternar_pantalla_completa()
                elif event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                    self.avancar_pas()
                elif event.key == pygame.K_n:
                    self.nou_exercici()
                elif event.key == pygame.K_1:
                    self.canviar_metode("substitucio")
                elif event.key == pygame.K_2:
                    self.canviar_metode("igualacio")
                elif event.key == pygame.K_3:
                    self.canviar_metode("reduccio")

            elif event.type in (pygame.MOUSEBUTTONDOWN, pygame.FINGERDOWN):
                if event.type == pygame.MOUSEBUTTONDOWN and event.button != 1:
                    continue

                pos = (
                    event.pos
                    if event.type == pygame.MOUSEBUTTONDOWN
                    else (int(event.x * self.vista.amplada), int(event.y * self.vista.alcada))
                )

                if "sortir" in self.rects_actius and self.rects_actius["sortir"].collidepoint(pos):
                    self.sortir()
                elif "metode_substitucio" in self.rects_actius and self.rects_actius["metode_substitucio"].collidepoint(pos):
                    self.canviar_metode("substitucio")
                elif "metode_igualacio" in self.rects_actius and self.rects_actius["metode_igualacio"].collidepoint(pos):
                    self.canviar_metode("igualacio")
                elif "metode_reduccio" in self.rects_actius and self.rects_actius["metode_reduccio"].collidepoint(pos):
                    self.canviar_metode("reduccio")
                elif "pas_seguent" in self.rects_actius and self.rects_actius["pas_seguent"].collidepoint(pos):
                    self.avancar_pas()
                elif "nou_exercici" in self.rects_actius and self.rects_actius["nou_exercici"].collidepoint(pos):
                    self.nou_exercici()

    def renderitzar(self):
        self.rects_actius = self.vista.dibuixar_pantalla_unica(
            self.sistema_actual,
            self.metode_actual,
            self.passos_actuals,
            self.pas_actual,
        )

    def executar(self):
        while True:
            self.gestionar_esdeveniments()
            self.renderitzar()
            self.vista.actualitzar()


if __name__ == "__main__":
    app = ControladorSistemes()
    app.executar()