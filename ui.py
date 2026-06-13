import streamlit as st
import random
from queue import Queue


# =========================
# MODELOS
# =========================

class Cliente:
    def __init__(self, nombre, tipo_boleto):
        self.nombre = nombre
        self.tipo_boleto = tipo_boleto

    def __str__(self):
        return f"{self.nombre} ({self.tipo_boleto})"


class Pelicula:
    def __init__(self, nombre, duracion):
        self.nombre = nombre
        self.duracion = duracion


class Sala:
    def __init__(self, numero, capacidad):
        self.numero = numero
        self.capacidad = capacidad
        self.asientos_ocupados = 0

    def hay_espacio(self):
        return self.asientos_ocupados < self.capacidad

    def ocupar_asiento(self):
        self.asientos_ocupados += 1


# =========================
# ESTADO
# =========================

if "clientes" not in st.session_state:
    st.session_state.clientes = []

if "boletos" not in st.session_state:
    st.session_state.boletos = []

if "ganancias" not in st.session_state:
    st.session_state.ganancias = 0

if "sala" not in st.session_state:
    st.session_state.sala = Sala(1, 12)

if "pelicula" not in st.session_state:
    st.session_state.pelicula = Pelicula(
        "Misión Espacial",
        120
    )


# =========================
# INTERFAZ
# =========================

st.set_page_config(
    page_title="Sistema de Cine",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Sistema de Gestión de Cine")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Película")

    st.write(
        f"**Nombre:** {st.session_state.pelicula.nombre}"
    )

    st.write(
        f"**Duración:** {st.session_state.pelicula.duracion} min"
    )

with col2:
    st.subheader("Sala")

    st.write(
        f"**Sala:** {st.session_state.sala.numero}"
    )

    st.write(
        f"**Capacidad:** {st.session_state.sala.capacidad}"
    )

    st.write(
        f"**Ocupados:** "
        f"{st.session_state.sala.asientos_ocupados}"
    )

st.divider()

# =========================
# GENERAR CLIENTES
# =========================

if st.button("👥 Generar Clientes"):

    nombres = [
        "Ana",
        "Luis",
        "Pedro",
        "Sofia",
        "Carlos",
        "Valeria",
        "Miguel",
        "Fernanda",
        "Jorge",
        "Diego"
    ]

    tipos = [
        "Adulto",
        "Niño",
        "Estudiante"
    ]

    cantidad = random.randint(8, 15)

    st.session_state.clientes.clear()

    for i in range(cantidad):

        cliente = Cliente(
            random.choice(nombres) + str(i + 1),
            random.choice(tipos)
        )

        st.session_state.clientes.append(cliente)

    st.success(
        f"Se generaron {cantidad} clientes."
    )

# =========================
# CLIENTES
# =========================

st.subheader("Clientes en Cola")

if st.session_state.clientes:

    for cliente in st.session_state.clientes:
        st.write(cliente)

else:
    st.info("No hay clientes.")

# =========================
# VENDER BOLETOS
# =========================

if st.button("🎟️ Vender Boletos"):

    while st.session_state.clientes:

        cliente = st.session_state.clientes.pop(0)

        if st.session_state.sala.hay_espacio():

            if cliente.tipo_boleto == "Adulto":
                precio = 80

            elif cliente.tipo_boleto == "Niño":
                precio = 50

            else:
                precio = 60

            st.session_state.sala.ocupar_asiento()

            st.session_state.ganancias += precio

            st.session_state.boletos.append({
                "cliente": cliente.nombre,
                "precio": precio
            })

        else:
            break

    st.success("Venta completada.")

# =========================
# BOLETOS
# =========================

st.subheader("Boletos Vendidos")

if st.session_state.boletos:

    for boleto in reversed(
        st.session_state.boletos
    ):
        st.write(
            f"{boleto['cliente']} - "
            f"${boleto['precio']}"
        )

else:
    st.info("No hay boletos vendidos.")

# =========================
# GANANCIAS
# =========================

st.divider()

st.metric(
    "Ganancias Totales",
    f"${st.session_state.ganancias}"
)

st.metric(
    "Asientos Ocupados",
    f"{st.session_state.sala.asientos_ocupados}/{st.session_state.sala.capacidad}"
)

if st.button("🎬 Iniciar Función"):

    st.balloons()

    st.success(
        f"Comienza '{st.session_state.pelicula.nombre}'"
    )