# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Fes una funció que rebi una llista de persones i imprimeixi només les que tenen més de 30 anys.
# Especificacions Atributs: Atributs: nom, edat. Mètode presentar_se() que imprimeixi “Hola, soc X i tinc Y anys”


from Persona import Persona

# Codi per seleccionar a les personaes que tenen mes de 30 anys.
def mostrar_mes_30(persones):
    for p in persones:
        if p.edat > 30:
            p.presentar_se()

# llista de persones
persones = [
    Persona("Anna", 25),
    Persona("Marc", 40),
    Persona("Júlia", 31),
    Persona("Ricard", 18),
    Persona("Pau", 19)
]

# Mostrar només les que tenen més de 30 anys
mostrar_mes_30(persones)