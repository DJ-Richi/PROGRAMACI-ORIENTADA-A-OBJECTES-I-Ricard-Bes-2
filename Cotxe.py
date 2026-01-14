# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Crea una classe Cotxe
# Especificacions Atributs: marca, model, any. Mètode per mostrar la informació del cotxe

# Codi class cotxe
class Cotxe:
    def __init__(self, marca, model, any):
        self.marca = marca
        self.model = model
        self.any = any

    def mostrar_info(self):
        print(f"Marca: {self.marca}, Model: {self.model}, Any: {self.any}")