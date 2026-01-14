# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea una classe Producte
# Especificacions Atributs: nom, preu. Mètode: aplicar un descompte (donat com a percentatge)


# Codi class Producte
class Producte:
    def __init__(self, nom, preu):
        self.nom = nom
        self.preu = preu

    def aplicar_descompte(self, percentatge):
        # percentatge és un valor com 4, 10, 21
        descompte = self.preu * (percentatge / 100)
        self.preu -= descompte