from webbrowser import get

from models.vehiculo import vehiculo

class bicicleta(vehiculo):
    def __init__(self, new_tipo, new_marca, new_velocidad):
        super().__init__(new_velocidad)
        self._tipo = new_tipo
        self._marca = new_marca

#metodos diferentes a la clase bicicleta
    def describir(self):
        print(f"bICICLETA: Esta bicicleta es de {self.get_tipo()} de marca {self.get_marca()}." + "\n")

    def hacer_caballito(self):
        print("¡La bicicleta está haciendo un caballito!"+ "\n")

    def pedalear(self):
        print(f"La bicicleta de tipo {self.get_tipo()} está pedaleando a {self.velocidad} km/h"+ "\n")

#sobrescribir metodo acelerar de la clase vehiculo
    def acelerar(self, incremento):
        self.velocidad += incremento
        print(f"Bicicleta acelerando : a {self.velocidad} km/h"+ "\n")

#=================================getter y setter =========================================================

#getter tipo
    def get_tipo(self):
        return self._tipo

#setter tipo
    def set_tipo(self,new_tipo):
        if self._tipo != "":
            self._tipo = new_tipo
        else:
            print("El tipo no puede estar vacío.")

#getter marca
    def get_marca(self):
        return self._marca

#setter marca
    def set_marca(self, new_marca):
        if self._marca != "":
            self._marca = new_marca
        else:
            print("La marca no puede estar vacía.")