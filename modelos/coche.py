from .vehiculo import Vehiculo

class Coche(Vehiculo):
    def __init__(self, marca, modelo, velocidad_maxima, num_puertas):
        # Llamada al constructor de la clase base (Vehiculo)
        super().__init__(marca, modelo, velocidad_maxima)
        self.__num_puertas = num_puertas

    # Método específico del coche
    def abrir_puertas(self):
        return f"El coche tiene {self.__num_puertas} puertas."

    # Sobrescritura del método acelerar (Polimorfismo)
    def acelerar(self):
        return f"{self.get_marca()} {self.get_modelo()} está acelerando rápidamente a {self.get_velocidad_maxima()} km/h."
