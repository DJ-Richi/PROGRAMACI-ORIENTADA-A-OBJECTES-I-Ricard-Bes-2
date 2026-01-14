# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea una classe Estudiant
# Especificacions Atributs: nom, nota. Mètode: dir si ha aprovat o no (nota ≥ 5)

class Estudiant:
    def __init__(self, nom, nota):
        self.nom = nom
        self.nota = nota

    def ha_aprovat(self):
        if self.nota >= 5:
            return True
        else:
            return False