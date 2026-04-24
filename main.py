"""Punto de entrada del proyecto."""

from pathlib import Path
import sys

# Agrega la carpeta base del proyecto al path para evitar fallos de importacion
# cuando se ejecuta con interpretes embebidos o configuraciones no estandar.
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from src.configuracion import (
    EPOCAS_INICIALES,
    TASA_APRENDIZAJE_INICIAL,
    UMBRAL_ACTIVACION,
)
from src.perceptron import PerceptronSimple
from src.utilidades import (
    imprimir_dataset,
    imprimir_resultados_entrenamiento,
    obtener_dataset,
    obtener_nombres_compuertas,
    validar_compuerta,
)


def mostrar_titulo():
    """Muestra el encabezado principal del proyecto."""
    print("=" * 60)
    print("TP Integrador IA I - Perceptron Simple")
    print("=" * 60)


def mostrar_compuertas_disponibles():
    """Muestra por consola las compuertas disponibles."""
    print("\nCompuertas disponibles:")
    for nombre in obtener_nombres_compuertas():
        print(f"- {nombre}")


def solicitar_compuerta():
    """Solicita al usuario el nombre de una compuerta valida."""
    while True:
        nombre = input("\nIngrese el nombre de una compuerta: ").strip().upper()
        if validar_compuerta(nombre):
            return nombre
        print("La compuerta ingresada no es valida. Intente nuevamente.")


def mostrar_resumen_entrenamiento(perceptron):
    """Muestra los datos principales luego del entrenamiento."""
    print("\nResumen del entrenamiento:")
    print(f"- Pesos finales: {perceptron.obtener_pesos()}")
    print(f"- Sesgo final: {perceptron.obtener_sesgo()}")
    print(f"- Historial de error: {perceptron.obtener_historial_error()}")
    print(f"- Epocas ejecutadas: {perceptron.epocas_ejecutadas}")


def main():
    """Ejecuta el flujo principal del proyecto por consola."""
    mostrar_titulo()
    mostrar_compuertas_disponibles()
    nombre_compuerta = solicitar_compuerta()
    dataset = obtener_dataset(nombre_compuerta)

    imprimir_dataset(nombre_compuerta)

    if nombre_compuerta == "XOR":
        print(
            "\nAviso: XOR se incluye como caso de analisis porque no es linealmente "
            "separable. Un perceptron simple puede no converger correctamente."
        )

    cantidad_entradas = len(dataset["entradas"][0])
    perceptron = PerceptronSimple(
        cantidad_entradas=cantidad_entradas,
        tasa_aprendizaje=TASA_APRENDIZAJE_INICIAL,
        epocas=EPOCAS_INICIALES,
        umbral=UMBRAL_ACTIVACION,
    )

    perceptron.entrenar(dataset["entradas"], dataset["salidas"])
    mostrar_resumen_entrenamiento(perceptron)
    imprimir_resultados_entrenamiento(
        perceptron,
        dataset["entradas"],
        dataset["salidas"],
    )


if __name__ == "__main__":
    main()
