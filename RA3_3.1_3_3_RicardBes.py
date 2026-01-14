# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea una llista d’estudiants. Mostra només els que han aprovat.
# Especificacions Atributs: Atributs: nom, edat. Mètode presentar_se() que imprimeixi “Hola, soc X i tinc Y anys”

from Estudiant import Estudiant


# Estudiant 1
e = Estudiant("Daniel", 5)

print(e.nom, e.nota)

if e.ha_aprovat():
    print("Ha aprovat")
else:
    print("No ha aprovat")

# Estudiant 2
e = Estudiant("Gerard", 8.5)

print(e.nom, e.nota)

if e.ha_aprovat():
    print("Ha aprovat")
else:
    print("No ha aprovat")

# Estudiant 3
e = Estudiant("Aleix", 4)

print(e.nom, e.nota)

if e.ha_aprovat():
    print("Ha aprovat")
else:
    print("No ha aprovat")