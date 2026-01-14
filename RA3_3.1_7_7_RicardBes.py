# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea una classe Gos que hereti d’Animal i sobreescrigui fer_soroll() per dir “Bup bup!”.
# Especificacions Atributs: nom, espècie Mètode fer_soroll() que mostri un text genèric (“fa un soroll”)

from Animal import Animal

# Exemple d'us
a = Animal("Max", "gos")

print(a.nom, "-", a.especie)
a.fer_soroll()