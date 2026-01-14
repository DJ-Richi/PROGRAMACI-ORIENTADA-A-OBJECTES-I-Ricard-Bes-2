# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea dos punts i calcula la distància entre ells.
# Especificacions Atributs: x, y Mètode: calcular la distància a un altre punt

from Punt import Punt

# Exemple d'us
p1 = Punt(10, 20)
p2 = Punt(3, 4)

print("Distància:", p1.distancia(p2))