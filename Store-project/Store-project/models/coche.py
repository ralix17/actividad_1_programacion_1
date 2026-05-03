from models.exceso_velocidad import excesoVelocidad
from models.vehiculo import vehiculo
from models.exceso_velocidad import excesoVelocidad  

class coche(vehiculo): 
    def __init__(self, new_marca, new_modelo, new_año, new_velocidad,motor):
        super().__init__(new_velocidad)  # hereda velocidad de la clase vehiculo
        super().__init__(motor) # hereda motor de la clase motor
        self.__marca = new_marca 
        self.__modelo = new_modelo
        self.__año = new_año
        self.velocidad = new_velocidad
        self.motor = motor

#metodos diferentes a la clase bicicleta    
    def describir(self):
        print(f"-Este coche es un {self.__marca} {self.__modelo} del año {self.__año}.")
        print(f"con un {self.motor.des_motor()}" + "\n")

    def tocar_bocina(self):
        print("¡BEEP BEEP!"+ "\n")

    def encender(self):
        print("El coche está encendido."+ "\n")

#sobrescribir metodo acelerar de la clase vehiculo   
    def acelerar(self, incremento):
        self.velocidad += incremento
        print(f"coche acelera mas rapido: a {self.velocidad} km/h"+ "\n")

#excepcion personalizada para exceso de velocidad
    def incrementarVelocidad(self, incremento):
        self.velocidad += incremento
        if self.velocidad > 200:
            raise excesoVelocidad("¡Exceso de velocidad! El coche no puede acelerar más.")
            
        print(f"Velocidad actual: {self.velocidad} km/h")

#=================================getter y setter =========================================================


#getter marca
    def get_marca(self):
        return self.__marca

#setter marca
    def set_marca(self, marca):
        self.__marca = marca
        if self._marca != "":
            self._marca = marca
        else:
            print("La marca no puede estar vacía.")
#getter modelo
    def get_modelo(self):
        return self.__modelo

#setter modelo
    def set_modelo(self, modelo):
        self.__modelo = modelo
        if self._modelo != "":
            self._modelo = modelo
        else:
            print("El modelo no puede estar vacío.")
#getter año
    def get_año(self):
        return self.__año

#setter año
    def set_año(self, new_año):
        self.__año = new_año
        if self._año != "":
            self._año = new_año
        else:
            print("El año no puede estar vacío.")