# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 14/01/2026
# Versió: 1
#
# Descripció: Crea una classe Rectangle
# Especificacions Atributs: amplada, alçada. Mètodes: area() i perimetre()

# Codi class Rectangle
class Rectangle:
    def __init__(self, amplada, alçada):
        self.amplada = amplada
        self.alçada = alçada

    def area(self):
        return self.amplada * self.alçada

    def perimetre(self):
        return 2 * (self.amplada + self.alçada)

# Exemple d'ús
r = Rectangle(18, 3)
print("Àrea:", r.area())
print("Perímetre:", r.perimetre())
