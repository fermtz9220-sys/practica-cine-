class Cliente:
    def __init__(self, nombre, tipo_boleto):
        self.nombre = nombre
        self.tipo_boleto = tipo_boleto

    def __str__(self):
        return f"{self.nombre} ({self.tipo_boleto})"