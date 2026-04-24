"""Punto de entrada inicial del proyecto."""

from pathlib import Path
import sys

# Agrega la carpeta base del proyecto al path para evitar fallos de importación
# cuando se ejecuta con intérpretes embebidos o configuraciones no estándar.
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from src.utilidades import (
    obtener_dataset,
    obtener_nombres_compuertas,
    validar_compuerta,
)


def mostrar_titulo():
    """Muestra el encabezado principal del proyecto."""
    print("=" * 60)
    print("TP Integrador IA I - Perceptrón Simple")
    print("=" * 60)


def mostrar_compuertas_disponibles():
    """Muestra por consola las compuertas disponibles."""
    print("\nCompuertas disponibles:")
    for nombre in obtener_nombres_compuertas():
        print(f"- {nombre}")


def solicitar_compuerta():
    """Solicita al usuario el nombre de una compuerta válida."""
    while True:
        nombre = input("\nIngrese el nombre de una compuerta: ").strip().upper()
        if validar_compuerta(nombre):
            return nombre
        print("La compuerta ingresada no es válida. Intente nuevamente.")


def mostrar_dataset(nombre_compuerta):
    """Muestra las entradas y salidas del dataset seleccionado."""
    dataset = obtener_dataset(nombre_compuerta)
    print(f"\nCompuerta seleccionada: {nombre_compuerta}")
    print(f"Descripción: {dataset['descripcion']}")
    print("Entradas:")
    for entrada in dataset["entradas"]:
        print(f"- {entrada}")
    print("Salidas esperadas:")
    print(dataset["salidas"])


def main():
    """Ejecuta el flujo inicial del proyecto por consola."""
    mostrar_titulo()
    mostrar_compuertas_disponibles()
    nombre_compuerta = solicitar_compuerta()
    mostrar_dataset(nombre_compuerta)
    print("\nEl entrenamiento del perceptrón se implementará en el siguiente sprint.")


if __name__ == "__main__":
    main()
