# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea un llistat de cercles i mostra quins tenen àrea superior a 50.
# Especificacions Atribut: radi. Mètodes: calcular àrea i perímetre

from Cercle import Cercle

print("Àrea:", c.area())
print("Perímetre:", c.perimetre())


# Crear un llistat de cercles
Cercles = [Cercle(2), Cercle(4), Cercle(5), Cercle(10), Cercle(3)]

# Mostrar només els cercles amb àrea superior a 50
print("Cercles amb àrea superior a 50:")
for c in cercles:
    if c.area() > 50:
        print(f"Radi: {c.radi}, Àrea: {c.area():.2f}")