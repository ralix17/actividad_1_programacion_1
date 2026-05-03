from models import motor
from models.coche import coche
from models.bicicleta import bicicleta    
from models.perro import perro
from models.gato import gato
from models.avion import avion
from models.pajaro import pajaro
from models.motor import motor
from models.exceso_velocidad import excesoVelocidad 


#listado de motores
motor1 = motor("hibrido", 170)
motor2 = motor("turboalimentado", 200)
motor3 = motor("V8", 500)
motor4 = motor("sobrecargado", 650)

# crear objetos coche
Coche1 = coche("Toyota", "Corolla", 2020 , 170, motor1 )
Coche2 = coche("Honda", "Civic", 2019 , 180, motor2)
Coche3 = coche("Ford", "Mustang", 2018 ,70, motor3)
Coche4 = coche("Chevrolet", "Camaro", 2021 , 40, motor4)

#metdo describir
Coche1.describir()
Coche2.describir()
Coche3.describir()
Coche4.describir()

#metodo especificos para coche4
Coche4.describir()
Coche4.tocar_bocina()
Coche4.encender()
Coche4.acelerar(5)

#========================================================================

#crear objeto bicicleta
bici1 = bicicleta ("montaña", "Trek", 20)
bici2 = bicicleta ("carretera", "Specialized", 25)
bici3 = bicicleta ("urbana", "Cannondale", 15)
bici4 = bicicleta ("eléctrica", "Trek", 50)

#metodo describir bicicleta
bici1.describir()
bici2.describir()
bici3.describir()
bici4.describir()

#metodos especificos para bicicleta2
bici2.describir()
bici2.pedalear()
bici2.acelerar(5)
bici2.hacer_caballito()

#========================================================================

# listado de vehiculos
vehiculos = [Coche1, Coche2, Coche3, Coche4, bici1, bici2, bici3, bici4]   

#recorrer la lista de vehiculos y mostrar su descripcion
for v in vehiculos:
    v.acelerar(10)  # Acelerar cada vehículo en 10 km/h

#=========================================================================

#crear objetos animales
perro1 = perro()
perro2 = perro()
gato1 = gato()  
gato2 = gato()

#========================================================================

#listado de animales
animales = [perro1, perro2, gato1, gato2]

#recorrer la lista de animales y hacer que cada uno emita su sonido
for a in animales:
    a.hacer_sonido()    

#=========================================================================

#crear objetos voladores

avion1 = avion()
pajaro1 = pajaro()

#=========================================================================

#listado de voladores

voladores = [avion1, pajaro1]
#recorrer la lista de voladores y hacer que cada uno vuele

for volar in voladores:
    volar.volar()

#=========================================================================
#listado de motores
motor1 = motor("hibrido", 170)
motor2 = motor("turboalimentado", 200)
motor3 = motor("V8", 500)
motor4 = motor("sobrecargado", 650)

#=========================================================================

try:
    Coche1.incrementarVelocidad(10)   # 190 OK
    Coche4.incrementarVelocidad(15)   # 70 OK
    Coche2.incrementarVelocidad(20)   # 💥 se pasa de 200
    
except excesoVelocidad as e:
    print(e)