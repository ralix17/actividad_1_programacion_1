class vehiculo:
    def __init__(self, new_velocidad = 0):
        self.velocidad = new_velocidad

    def acelerar(self, incremento):
        self.velocidad += incremento
        return(f"Velocidad actual: {self.velocidad} km/h")

    