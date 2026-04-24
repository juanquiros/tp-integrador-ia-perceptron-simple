"""Implementacion manual de un perceptron simple."""

from src.configuracion import (
    EPOCAS_INICIALES,
    TASA_APRENDIZAJE_INICIAL,
    UMBRAL_ACTIVACION,
)


class PerceptronSimple:
    """Representa un perceptron simple para clasificacion binaria."""

    def __init__(
        self,
        cantidad_entradas,
        tasa_aprendizaje=TASA_APRENDIZAJE_INICIAL,
        epocas=EPOCAS_INICIALES,
        umbral=UMBRAL_ACTIVACION,
    ):
        # Cada peso indica cuanto influye una entrada en la decision final.
        self.pesos = [0.0] * cantidad_entradas

        # El sesgo desplaza la frontera de decision del modelo.
        self.sesgo = 0.0

        self.cantidad_entradas = cantidad_entradas
        self.tasa_aprendizaje = tasa_aprendizaje
        self.epocas = epocas
        self.umbral = umbral
        self.historial_error = []
        self.epocas_ejecutadas = 0

    def activar(self, valor):
        """Aplica una funcion escalon para obtener una salida binaria."""
        # La funcion de activacion transforma la suma ponderada en 0 o 1.
        if valor >= self.umbral:
            return 1
        return 0

    def predecir(self, entradas):
        """Calcula la salida del perceptron para una muestra."""
        if len(entradas) != self.cantidad_entradas:
            raise ValueError("La cantidad de entradas no coincide con el perceptron.")

        suma_ponderada = 0.0

        # La suma ponderada combina manualmente cada entrada con su peso.
        for entrada, peso in zip(entradas, self.pesos):
            suma_ponderada += entrada * peso

        suma_ponderada += self.sesgo
        return self.activar(suma_ponderada)

    def entrenar(self, entradas_entrenamiento, salidas_esperadas):
        """Entrena el perceptron recorriendo los datos por varias epocas."""
        self.historial_error = []
        self.epocas_ejecutadas = 0

        for numero_epoca in range(self.epocas):
            error_total = 0

            for entradas, salida_esperada in zip(entradas_entrenamiento, salidas_esperadas):
                salida_predicha = self.predecir(entradas)
                error = salida_esperada - salida_predicha

                # Cuando hay error, cada peso se corrige segun la entrada asociada.
                for indice, entrada in enumerate(entradas):
                    ajuste = self.tasa_aprendizaje * error * entrada
                    self.pesos[indice] += ajuste

                # El sesgo tambien se actualiza para mover la decision general.
                self.sesgo += self.tasa_aprendizaje * error
                error_total += abs(error)

            # El historial permite observar si el entrenamiento mejora con las epocas.
            self.historial_error.append(error_total)
            self.epocas_ejecutadas = numero_epoca + 1

            if error_total == 0:
                break

    def obtener_pesos(self):
        """Devuelve una copia de los pesos actuales."""
        return self.pesos.copy()

    def obtener_sesgo(self):
        """Devuelve el sesgo actual."""
        return self.sesgo

    def obtener_historial_error(self):
        """Devuelve el historial de error acumulado por epoca."""
        return self.historial_error.copy()
