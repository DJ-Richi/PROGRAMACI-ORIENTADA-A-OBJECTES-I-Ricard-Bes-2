# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea un compte bancari i simula 3 operacions: ingrés, retirada vàlida i retirada superior al saldo.
# Especificacions Atributs: Atributs: saldo Mètodes: ingressar, retirar, veure saldo

from CompteBancari import CompteBancari

# Exemple d'us
compte = CompteBancari(100)

compte.ingressar(50)
print("Saldo després d'ingressar:", compte.veure_saldo())

compte.retirar(30)
print("Saldo després de retirar:", compte.veure_saldo())

compte.retirar(200)  # Intent Fallit