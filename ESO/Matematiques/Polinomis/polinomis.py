"""
Controlador principal (MVC) de l'aplicació d'Operacions amb Polinomis.
Gestiona:
- El menú principal amb les 4 operacions (Sumes, Restes, Multiplicacions, Divisions)
- L'avanç pas a pas ('Pas següent' -> 'Completat')
- La generació aleatòria d'exercicis ('Nou exercici')
- Els esdeveniments de ratolí, pantalla tàctil i teclat (ESC per sortir, F11 pantalla completa)
"""
import sys
import pygame

from diccionariPolinomis import (
    generar_suma_polinomis,
    generar_resta_polinomis,
    generar_multiplicacio_polinomis,
    generar_divisio_polinomis,
)
from grafics_polinomis import VistaPolinomis


class ControladorPolinomis:
    def __init__(self):
        self.vista = VistaPolinomis()
        self.estat = "menu"
        self.mode_actual = None
        self.exercici_actual = None
        self.pas_actual = 0
        self.rects_actius = {}

    def _crear_exercici(self, mode, ultim_id=None):
        if mode == "suma":
            return generar_suma_polinomis(ultim_id)
        elif mode == "resta":
            return generar_resta_polinomis(ultim_id)
        elif mode == "multiplicacio":
            return generar_multiplicacio_polinomis(ultim_id)
        return generar_divisio_polinomis(ultim_id)

    def iniciar_mode(self, mode):
        self.mode_actual = mode
        self.exercici_actual = self._crear_exercici(mode)
        self.pas_actual = 0
        self.estat = "exercici"

    def nou_exercici(self):
        if self.mode_actual:
            ultim_id = self.exercici_actual["id"] if self.exercici_actual else None
            self.exercici_actual = self._crear_exercici(self.mode_actual, ultim_id=ultim_id)
            self.pas_actual = 0

    def avancar_pas(self):
        if self.estat == "exercici" and self.exercici_actual:
            total = len(self.exercici_actual["passos"])
            if self.pas_actual < total:
                self.pas_actual += 1

    def tornar_menu(self):
        self.estat = "menu"
        self.exercici_actual = None
        self.pas_actual = 0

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
                elif self.estat == "menu":
                    if event.key == pygame.K_1:
                        self.iniciar_mode("suma")
                    elif event.key == pygame.K_2:
                        self.iniciar_mode("resta")
                    elif event.key == pygame.K_3:
                        self.iniciar_mode("multiplicacio")
                    elif event.key == pygame.K_4:
                        self.iniciar_mode("divisio")
                elif self.estat == "exercici":
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                        self.avancar_pas()
                    elif event.key == pygame.K_n:
                        self.nou_exercici()
                    elif event.key == pygame.K_BACKSPACE:
                        self.tornar_menu()

            elif event.type in (pygame.MOUSEBUTTONDOWN, pygame.FINGERDOWN):
                if event.type == pygame.MOUSEBUTTONDOWN and event.button != 1:
                    continue

                pos = (
                    event.pos
                    if event.type == pygame.MOUSEBUTTONDOWN
                    else (int(event.x * self.vista.amplada), int(event.y * self.vista.alcada))
                )

                if self.vista.obtenir_rect_sortir().collidepoint(pos):
                    self.sortir()

                if self.estat == "menu":
                    for clau in ("suma", "resta", "multiplicacio", "divisio"):
                        if clau in self.rects_actius and self.rects_actius[clau].collidepoint(pos):
                            self.iniciar_mode(clau)
                            break

                elif self.estat == "exercici":
                    if "enrere" in self.rects_actius and self.rects_actius["enrere"].collidepoint(pos):
                        self.tornar_menu()
                    elif "pas_seguent" in self.rects_actius and self.rects_actius["pas_seguent"].collidepoint(pos):
                        self.avancar_pas()
                    elif "nou_exercici" in self.rects_actius and self.rects_actius["nou_exercici"].collidepoint(pos):
                        self.nou_exercici()

    def renderitzar(self):
        if self.estat == "menu":
            self.rects_actius = self.vista.dibuixar_menu_principal()
        else:
            self.rects_actius = self.vista.dibuixar_exercici(self.exercici_actual, self.pas_actual)

    def executar(self):
        while True:
            self.gestionar_esdeveniments()
            self.renderitzar()
            self.vista.actualitzar()


if __name__ == "__main__":
    app = ControladorPolinomis()
    app.executar()