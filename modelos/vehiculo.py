class Vehiculo:
    def __init__(self, marca, modelo, velocidad_maxima):
        self.__marca = marca
        self.__modelo = modelo
        self.__velocidad_maxima = velocidad_maxima

    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_velocidad_maxima(self):
        return self.__velocidad_maxima

    def arrancar(self):
        return f"{self.get_marca()} {self.get_modelo()} está arrancando."

    def acelerar(self):
        return f"{self.get_marca()} {self.get_modelo()} está acelerando a {self.get_velocidad_maxima()} km/h"
