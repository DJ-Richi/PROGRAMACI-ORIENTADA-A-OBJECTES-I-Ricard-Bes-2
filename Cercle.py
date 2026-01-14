# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: 7. Crea una classe Cercle
# Especificacions Atribut: radi. Mètodes: calcular àrea i perímetre

import math

class Cercle:
    def __init__(self, radi):
        self.radi = radi

    def area(self):
        return math.pi * (self.radi ** 2)

    def perimetre(self):
        return 2 * math.pi * self.radi