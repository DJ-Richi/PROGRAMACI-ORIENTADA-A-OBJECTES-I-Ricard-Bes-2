# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea una classe CompteBancari
# Especificacions Atributs: Atributs: saldo Mètodes: ingressar, retirar, veure saldo

class CompteBancari:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def ingressar(self, quantitat):
        self.saldo += quantitat

    def retirar(self, quantitat):
        if quantitat <= self.saldo:
            self.saldo -= quantitat
        else:
            print("Vols mes del que tens? taballa mes!!")

    def veure_saldo(self):
        return self.saldo