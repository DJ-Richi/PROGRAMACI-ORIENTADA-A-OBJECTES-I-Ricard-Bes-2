# Administració de Sistemes Informàtics en Xarxa
# 
# Autor: Ricard Bes Guimerà
# Data: 12/01/2026
# Versió: 1
#
# Descripció: Fes una classe Biblioteca que pugui afegir llibres (objectes Llibre) i mostrar-los tots.
# Especificacions Atributs: títol, autor, any. Mètode mostrar_info() per imprimir les dades

class Biblioteca:
    def __init__(self):
        self.llista_llibres = []

    def afegir_llibre(self, llibre):
        self.llista_llibres.append(llibre)

    def mostrar_llibres(self):
        if not self.llista_llibres:
            print("La biblioteca està buida.")
        else:
            print("Llibres a la biblioteca:")
            for llibre in self.llista_llibres:
                llibre.mostrar_info()
                print("-----")

from Llibre import Llibre

# Crear biblioteca
biblio = Biblioteca()

# Crear llibres
llibre1 = Llibre("Respuestas Sorprendentes a Preguntas Cotidianas", "Jordi Pereyra", 2020)
llibre2 = Llibre("Como Sobrevivir en el Espacio", "Jordi Pereyra", 2022)

# Afegir llibres
biblio.afegir_llibre(llibre1)
biblio.afegir_llibre(llibre2)

# Mostrar tots els llibres
biblio.mostrar_llibres()
