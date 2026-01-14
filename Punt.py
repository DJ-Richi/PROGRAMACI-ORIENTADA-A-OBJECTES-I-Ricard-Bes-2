# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea una classe Punt 
# Especificacions Atributs: x, y Mètode: calcular la distància a un altre punt

import math

class Punt:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distancia(self, altre):
        return math.sqrt((self.x - altre.x)**2 + (self.y - altre.y)**2)