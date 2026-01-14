# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 14/01/2026
# Versió: 1
#
# Descripció: Crea 3 rectangles amb diferents mides. Mostra l’àrea de cadascun.
# Especificacions Atributs: amplada, alçada. Mètodes: area() i perimetre()

from Rectangle import Rectangle

# Exemple d'ús Rectangle 1
r = Rectangle(18, 3)
print("Àrea:", r.area())
print("Perímetre:", r.perimetre())

# Exemple d'ús Rectangle 2
r = Rectangle(4, 2)
print("Àrea:", r.area())
print("Perímetre:", r.perimetre())

# Exemple d'ús Rectangle 3
r = Rectangle(50, 20)
print("Àrea:", r.area())
print("Perímetre:", r.perimetre())
