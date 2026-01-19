from modelos.coche import Coche
from modelos.moto import Moto
from servicios.GestionVehiculos import GestionVehiculos

def main():
    # Crear gestor
    gestor = GestionVehiculos()

    # Crear vehículos
    coche1 = Coche("Toyota", "Corolla", 180, 4)
    moto1 = Moto("Yamaha", "R3", 200, "Deportivo")

    # Agregar vehículos al gestor
    gestor.agregar_vehiculo(coche1)
    gestor.agregar_vehiculo(moto1)

    # Mostrar acciones generales (polimorfismo)
    gestor.mostrar_vehiculos()

    # Mostrar acciones solo de motos
    gestor.mostrar_acciones_moto()

if __name__ == "__main__":
    main()
