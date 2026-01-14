# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea dos cotxes amb la classe Cotxe i imprimeix-ne la informació.
# Especificacions Atributs: marca, model, any. Mètode per mostrar la informació del cotxe

from Cotxe import Cotxe

# Exemple d'ús
cotxe1 = Cotxe("Citroen", "C15", 1999)
cotxe1.mostrar_info()

cotxe2 = Cotxe("Merecedes", "AMG A45", 2020)
cotxe2.mostrar_info()