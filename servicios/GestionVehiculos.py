from modelos.coche import Coche
from modelos.moto import Moto

class GestionVehiculos:
    def __init__(self):
        # Lista para almacenar vehículos
        self.vehiculos = []

    def agregar_vehiculo(self, vehiculo):
        # Añadir vehículo a la lista
        self.vehiculos.append(vehiculo)

    def mostrar_vehiculos(self):
        # Mostrar los vehículos y sus acciones
        for vehiculo in self.vehiculos:
            print(vehiculo.arrancar())
            print(vehiculo.acelerar())

    def mostrar_acciones_moto(self):
        # Mostrar las acciones de las motos
        for vehiculo in self.vehiculos:
            if isinstance(vehiculo, Moto):
                print(vehiculo.hacer_wheelie())
