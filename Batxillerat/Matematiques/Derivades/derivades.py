"""
Controlador principal (MVC) de l'aplicació de Derivades pas a pas.
Gestiona:
- Menú principal amb 3 nivells: Nivell fàcil, Nivell intermig i Nivell difícil
- Avançament pas a pas ('Pas següent' -> 'Completat')
- Generació aleatòria d'exercicis ('Nova funció')
- Sortida immediata amb la tecla ESC i canvi de pantalla completa amb F11
"""
import sys
import pygame

from diccionariDerivades import (
    generar_derivada_facil,
    generar_derivada_intermig,
    generar_derivada_dificil,
)
from grafics_derivades import VistaDerivades


class ControladorDerivades:
    def __init__(self):
        self.vista = VistaDerivades()
        self.estat = "menu"
        self.nivell_actual = None
        self.exercici_actual = None
        self.pas_actual = 0
        self.rects_actius = {}

    def _crear_exercici(self, nivell, ultima_id=None):
        if nivell == "facil":
            return generar_derivada_facil(ultima_id)
        if nivell == "intermig":
            return generar_derivada_intermig(ultima_id)
        return generar_derivada_dificil(ultima_id)

    def iniciar_nivell(self, nivell):
        self.nivell_actual = nivell
        self.exercici_actual = self._crear_exercici(nivell)
        self.pas_actual = 0
        self.estat = "exercici"

    def nova_funcio(self):
        if self.nivell_actual:
            ultima_id = self.exercici_actual["id"] if self.exercici_actual else None
            self.exercici_actual = self._crear_exercici(self.nivell_actual, ultima_id=ultima_id)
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
                        self.iniciar_nivell("facil")
                    elif event.key == pygame.K_2:
                        self.iniciar_nivell("intermig")
                    elif event.key == pygame.K_3:
                        self.iniciar_nivell("dificil")
                elif self.estat == "exercici":
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                        self.avancar_pas()
                    elif event.key == pygame.K_n:
                        self.nova_funcio()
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
                    if "facil" in self.rects_actius and self.rects_actius["facil"].collidepoint(pos):
                        self.iniciar_nivell("facil")
                    elif "intermig" in self.rects_actius and self.rects_actius["intermig"].collidepoint(pos):
                        self.iniciar_nivell("intermig")
                    elif "dificil" in self.rects_actius and self.rects_actius["dificil"].collidepoint(pos):
                        self.iniciar_nivell("dificil")

                elif self.estat == "exercici":
                    if "enrere" in self.rects_actius and self.rects_actius["enrere"].collidepoint(pos):
                        self.tornar_menu()
                    elif "pas_seguent" in self.rects_actius and self.rects_actius["pas_seguent"].collidepoint(pos):
                        self.avancar_pas()
                    elif "nova_funcio" in self.rects_actius and self.rects_actius["nova_funcio"].collidepoint(pos):
                        self.nova_funcio()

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
    app = ControladorDerivades()
    app.executar()