class motor:
    def __init__(self, tipo, potencia):
        self.tipo = tipo
        self.potencia = potencia

    def des_motor(self):
        return f"Motor de tipo: {self.tipo},de {self.potencia} HP"