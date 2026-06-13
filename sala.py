class Sala:
    def __init__(self, numero, capacidad):
        self.numero = numero
        self.capacidad = capacidad
        self.asientos_ocupados = 0

    def hay_espacio(self):
        return self.asientos_ocupados < self.capacidad

    def ocupar_asiento(self):
        self.asientos_ocupados += 1