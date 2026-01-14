# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Fes una funció que rebi una llista de productes i apliqui un descompte del 10% a tots.
# Especificacions Atributs: nom, preu. Mètode: aplicar un descompte (donat com a percentatge)

from Producte import Producte

# Exemple d'ús
p1 = Producte("Auriculars", 50)
p2 = Producte("Teclat", 20)
p3 = Producte("Ratoli", 10)
p4 = Producte("USB 1TB", 15)

print("Preu original:", p1.preu)
print("Preu original:", p2.preu)
print("Preu original:", p3.preu)
print("Preu original:", p4.preu)

p1.aplicar_descompte(20)
p2.aplicar_descompte(30)
p3.aplicar_descompte(40)
p4.aplicar_descompte(10)

print("Preu amb descompte:", p1.preu)
print("Preu amb descompte:", p2.preu)
print("Preu amb descompte:", p3.preu)
print("Preu amb descompte:", p4.preu)