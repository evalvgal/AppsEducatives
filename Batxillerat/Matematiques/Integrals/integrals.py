"""
Controlador principal de l'aplicació d'Integrals pas a pas (Patró MVC).
Connecta la vista gràfica (`grafics_integrals.py`) amb el generador de funcions
i passos del model (`diccionariIntegrals.py`).
"""
import sys
import pygame

from diccionariIntegrals import (
    generar_integral_facil,
    generar_integral_intermig,
    generar_integral_dificil,
)
from grafics_integrals import VistaIntegrals


class ControladorIntegrals:
    def __init__(self):
        self.vista = VistaIntegrals()
        self.estat = "MENU"  # MENU, FACIL, INTERMIG, DIFICIL
        self.exercici_actual = None
        self.pas_actual = 0
        self.ultimes_ids = {
            "FACIL": None,
            "INTERMIG": None,
            "DIFICIL": None,
        }

    def _carregar_nova_integral(self, nivell):
        ultima = self.ultimes_ids.get(nivell)
        if nivell == "FACIL":
            self.exercici_actual = generar_integral_facil(ultima)
        elif nivell == "INTERMIG":
            self.exercici_actual = generar_integral_intermig(ultima)
        elif nivell == "DIFICIL":
            self.exercici_actual = generar_integral_dificil(ultima)

        if self.exercici_actual:
            self.ultimes_ids[nivell] = self.exercici_actual["id"]
        self.pas_actual = 0

    def _iniciar_nivell(self, nivell):
        self.estat = nivell
        self._carregar_nova_integral(nivell)

    def _avancar_pas(self):
        if not self.exercici_actual:
            return
        total = len(self.exercici_actual["passos"])
        if self.pas_actual < total:
            self.pas_actual += 1

    def executar(self):
        executant = True
        rects_actius = {}

        while executant:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    executant = False

                elif event.type == pygame.VIDEORESIZE:
                    self.vista.gestionar_redimensio(event.w, event.h)

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        executant = False

                    elif event.key == pygame.K_F11:
                        self.vista.alternar_pantalla_completa()

                    elif self.estat == "MENU":
                        if event.key in (pygame.K_1, pygame.K_KP1):
                            self._iniciar_nivell("FACIL")
                        elif event.key in (pygame.K_2, pygame.K_KP2):
                            self._iniciar_nivell("INTERMIG")
                        elif event.key in (pygame.K_3, pygame.K_KP3):
                            self._iniciar_nivell("DIFICIL")

                    elif self.estat in ("FACIL", "INTERMIG", "DIFICIL"):
                        if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                            self._avancar_pas()
                        elif event.key == pygame.K_n:
                            self._carregar_nova_integral(self.estat)
                        elif event.key == pygame.K_BACKSPACE:
                            self.estat = "MENU"

                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    pos = event.pos

                    if self.vista.obtenir_rect_sortir().collidepoint(pos):
                        executant = False
                        continue

                    if self.estat == "MENU":
                        if "facil" in rects_actius and rects_actius["facil"].collidepoint(pos):
                            self._iniciar_nivell("FACIL")
                        elif "intermig" in rects_actius and rects_actius["intermig"].collidepoint(pos):
                            self._iniciar_nivell("INTERMIG")
                        elif "dificil" in rects_actius and rects_actius["dificil"].collidepoint(pos):
                            self._iniciar_nivell("DIFICIL")

                    elif self.estat in ("FACIL", "INTERMIG", "DIFICIL"):
                        if "enrere" in rects_actius and rects_actius["enrere"].collidepoint(pos):
                            self.estat = "MENU"
                        elif "pas_seguent" in rects_actius and rects_actius["pas_seguent"].collidepoint(pos):
                            self._avancar_pas()
                        elif "nova_integral" in rects_actius and rects_actius["nova_integral"].collidepoint(pos):
                            self._carregar_nova_integral(self.estat)

            if self.estat == "MENU":
                rects_actius = self.vista.dibuixar_menu_principal()
            elif self.estat in ("FACIL", "INTERMIG", "DIFICIL") and self.exercici_actual:
                rects_actius = self.vista.dibuixar_exercici(self.exercici_actual, self.pas_actual)

            self.vista.actualitzar()

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    app = ControladorIntegrals()
    app.executar()