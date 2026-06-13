from queue import Queue
import random

from pelicula import Pelicula
from sala import Sala
from cliente import Cliente


class Cine:
    def __init__(self):
        self.cola_clientes = Queue()
        self.pila_boletos = []

        self.sala = Sala(1, 12)

        self.pelicula = Pelicula(
            "Misión Espacial",
            120
        )

        self.ganancias = 0

    def llegada_clientes(self):
        nombres = [
            "Ana", "Luis", "Pedro", "Sofia",
            "Carlos", "Valeria", "Miguel",
            "Fernanda", "Jorge", "Diego"
        ]

        tipos = ["Adulto", "Niño", "Estudiante"]

        cantidad = random.randint(8, 15)

        print("=== LLEGADA DE CLIENTES ===\n")

        for i in range(cantidad):
            cliente = Cliente(
                random.choice(nombres) + str(i + 1),
                random.choice(tipos)
            )

            self.cola_clientes.put(cliente)

            print(f"Llega {cliente}")

        print(f"\nTotal de clientes: {cantidad}\n")

    def vender_boletos(self):
        print("=== VENTA DE BOLETOS ===\n")

        while not self.cola_clientes.empty():

            cliente = self.cola_clientes.get()

            if self.sala.hay_espacio():

                if cliente.tipo_boleto == "Adulto":
                    precio = 80
                elif cliente.tipo_boleto == "Niño":
                    precio = 50
                else:
                    precio = 60

                self.ganancias += precio

                self.sala.ocupar_asiento()

                boleto = {
                    "cliente": cliente.nombre,
                    "precio": precio
                }

                self.pila_boletos.append(boleto)

                print(
                    f"{cliente.nombre} compra boleto "
                    f"(${precio}) y entra a la sala."
                )

            else:
                print(
                    f"{cliente.nombre} no pudo entrar. "
                    f"Sala llena."
                )

    def mostrar_boletos(self):
        print("\n=== BOLETOS VENDIDOS (PILA) ===\n")

        while self.pila_boletos:

            boleto = self.pila_boletos.pop()

            print(
                f"Boleto -> "
                f"{boleto['cliente']} "
                f"${boleto['precio']}"
            )

    def iniciar_funcion(self):
        print("\n=== INICIO DE FUNCIÓN ===\n")

        print(f"Película: {self.pelicula.nombre}")
        print(f"Duración: {self.pelicula.duracion} minutos")

        print(
            f"Asientos ocupados: "
            f"{self.sala.asientos_ocupados}/"
            f"{self.sala.capacidad}"
        )

        print(f"Ganancias: ${self.ganancias}")

        print("\n¡La película comienza!\n")


if __name__ == "__main__":
    cine = Cine()

    cine.llegada_clientes()

    print("\n-------------------------\n")

    cine.vender_boletos()

    print("\n-------------------------\n")

    cine.iniciar_funcion()

    print("\n-------------------------\n")

    cine.mostrar_boletos()