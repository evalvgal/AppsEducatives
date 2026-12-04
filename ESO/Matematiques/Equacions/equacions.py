# -*- coding: utf-8 -*-
"""
Controlador principal (MVC) de l'aplicació d'Equacions de 1r i 2n Grau.
Coordina la navegació entre el menú principal (2 parts) i la pantalla
d'exercicis pas a pas, així com els esdeveniments de ratolí, tàctils
i de teclat (ESC per sortir, F11 per alternar pantalla completa).
"""
import sys
import pygame

from diccionariEquacions import generar_equacio_1r_grau, generar_equacio_2n_grau
from grafics_equacions import VistaEquacions


class ControladorEquacions:
    def __init__(self):
        self.vista = VistaEquacions()
        self.estat = "MENU"  # MENU o EXERCICI
        self.grau_actual = 1  # 1 o 2
        self.exercici_actual = None
        self.pas_actual = 0
        self.rects_actius = {}

    def iniciar_modalitat(self, grau):
        self.grau_actual = grau
        self.exercici_actual = (
            generar_equacio_1r_grau() if grau == 1 else generar_equacio_2n_grau()
        )
        self.pas_actual = 0
        self.estat = "EXERCICI"

    def nou_exercici(self):
        ultim = self.exercici_actual["enunciat"] if self.exercici_actual else None
        if self.grau_actual == 1:
            self.exercici_actual = generar_equacio_1r_grau(ultim_enunciat=ultim)
        else:
            self.exercici_actual = generar_equacio_2n_grau(ultim_enunciat=ultim)
        self.pas_actual = 0

    def avancar_pas(self):
        if not self.exercici_actual:
            return
        total = len(self.exercici_actual["passos"])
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
                elif self.estat == "EXERCICI":
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                        self.avancar_pas()
                    elif event.key == pygame.K_n:
                        self.nou_exercici()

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

                if self.estat == "MENU":
                    if "grau_1" in self.rects_actius and self.rects_actius["grau_1"].collidepoint(pos):
                        self.iniciar_modalitat(1)
                    elif "grau_2" in self.rects_actius and self.rects_actius["grau_2"].collidepoint(pos):
                        self.iniciar_modalitat(2)

                elif self.estat == "EXERCICI":
                    if "enrere" in self.rects_actius and self.rects_actius["enrere"].collidepoint(pos):
                        self.estat = "MENU"
                    elif "pas_seguent" in self.rects_actius and self.rects_actius["pas_seguent"].collidepoint(pos):
                        self.avancar_pas()
                    elif "nou_exercici" in self.rects_actius and self.rects_actius["nou_exercici"].collidepoint(pos):
                        self.nou_exercici()

    def renderitzar(self):
        if self.estat == "MENU":
            self.rects_actius = self.vista.dibuixar_menu_principal()
        elif self.estat == "EXERCICI":
            self.rects_actius = self.vista.dibuixar_exercici(self.exercici_actual, self.pas_actual)

    def executar(self):
        while True:
            self.gestionar_esdeveniments()
            self.renderitzar()
            self.vista.actualitzar()


if __name__ == "__main__":
    app = ControladorEquacions()
    app.executar()