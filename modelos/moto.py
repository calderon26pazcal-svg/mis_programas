from .vehiculo import Vehiculo

class Moto(Vehiculo):
    def __init__(self, marca, modelo, velocidad_maxima, tipo_motor):
        # Llamada al constructor de la clase base (Vehiculo)
        super().__init__(marca, modelo, velocidad_maxima)
        self.__tipo_motor = tipo_motor

    # Método específico de la moto
    def hacer_wheelie(self):
        return f"La moto {self.get_marca()} está haciendo un wheelie."

    # Sobrescritura del método acelerar (Polimorfismo)
    def acelerar(self):
        return f"{self.get_marca()} {self.get_modelo()} acelera de manera silenciosa a {self.get_velocidad_maxima()} km/h."
