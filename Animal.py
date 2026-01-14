# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: 7. Crea una classe Animal
# Especificacions Atributs: nom, espècie Mètode fer_soroll() que mostri un text genèric (“fa un soroll”)

class Animal:
    def __init__(self, nom, especie):
        self.nom = nom
        self.especie = especie

    def fer_soroll(self):
        return f"{self.nom} diu: Bup Bup!"