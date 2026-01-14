# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea una classe Persona
# Especificacions Atributs: Atributs: nom, edat. Mètode presentar_se() que imprimeixi “Hola, soc X i tinc Y anys”

# Codi class Persona
class Persona:
    def __init__(self, nom, edat):
        self.nom = nom
        self.edat = edat

    def presentar_se(self):
        print(f"Hola, soc {self.nom} i tinc {self.edat} anys")


# Exemple d'ús
persona1 = Persona("Ricard", "18")
persona1.presentar_se()