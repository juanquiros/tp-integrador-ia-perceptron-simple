"""Funciones auxiliares para acceder a los datasets del proyecto."""

from datos.compuertas import COMPUERTAS


def obtener_nombres_compuertas():
    """Devuelve la lista de nombres de compuertas disponibles."""
    return list(COMPUERTAS.keys())


def validar_compuerta(nombre_compuerta):
    """Indica si el nombre recibido corresponde a una compuerta valida."""
    return nombre_compuerta.upper() in COMPUERTAS


def obtener_dataset(nombre_compuerta):
    """Devuelve el dataset de la compuerta solicitada o None si no existe."""
    nombre_normalizado = nombre_compuerta.upper()
    if not validar_compuerta(nombre_normalizado):
        return None
    return COMPUERTAS[nombre_normalizado]


def imprimir_dataset(nombre_compuerta):
    """Muestra el dataset de una compuerta en un formato claro."""
    dataset = obtener_dataset(nombre_compuerta)
    if dataset is None:
        print("No se encontro un dataset para la compuerta indicada.")
        return

    print(f"\nCompuerta seleccionada: {nombre_compuerta.upper()}")
    print(f"Descripcion: {dataset['descripcion']}")
    print("Dataset de entrenamiento:")

    for entradas, salida in zip(dataset["entradas"], dataset["salidas"]):
        print(f"- Entradas: {entradas} | Salida esperada: {salida}")


def imprimir_resultados_entrenamiento(perceptron, entradas, salidas):
    """Muestra el resultado final del perceptron para cada muestra."""
    print("\nResultados finales:")

    for entrada, salida_esperada in zip(entradas, salidas):
        salida_obtenida = perceptron.predecir(entrada)
        estado = "Correcta" if salida_obtenida == salida_esperada else "Incorrecta"
        print(
            f"- Entradas: {entrada} | "
            f"Esperada: {salida_esperada} | "
            f"Obtenida: {salida_obtenida} | "
            f"Resultado: {estado}"
        )
