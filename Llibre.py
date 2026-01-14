# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: 7. Crea una classe Llibre
# Especificacions Atributs: títol, autor, any. Mètode mostrar_info() per imprimir les dades

class Llibre:
    def __init__(self, titol, autor, any):
        self.titol = titol
        self.autor = autor
        self.any = any

    def mostrar_info(self):
        print(f"Títol: {self.titol}")
        print(f"Autor: {self.autor}")
        print(f"Any: {self.any}")