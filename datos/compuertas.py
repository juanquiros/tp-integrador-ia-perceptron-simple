"""Datasets iniciales de compuertas lógicas."""

# Cada compuerta se representa con una descripción, una lista de entradas
# y una lista de salidas esperadas con valores binarios.
COMPUERTAS = {
    # La compuerta AND devuelve 1 solo cuando ambas entradas son 1.
    "AND": {
        "descripcion": "Devuelve 1 solo si ambas entradas son 1.",
        "entradas": [[0, 0], [0, 1], [1, 0], [1, 1]],
        "salidas": [0, 0, 0, 1],
    },
    # La compuerta OR devuelve 1 cuando al menos una entrada es 1.
    "OR": {
        "descripcion": "Devuelve 1 si al menos una entrada es 1.",
        "entradas": [[0, 0], [0, 1], [1, 0], [1, 1]],
        "salidas": [0, 1, 1, 1],
    },
    # La compuerta NAND es la negación lógica de la compuerta AND.
    "NAND": {
        "descripcion": "Devuelve 0 solo si ambas entradas son 1.",
        "entradas": [[0, 0], [0, 1], [1, 0], [1, 1]],
        "salidas": [1, 1, 1, 0],
    },
    # La compuerta NOR es la negación lógica de la compuerta OR.
    "NOR": {
        "descripcion": "Devuelve 1 solo si ambas entradas son 0.",
        "entradas": [[0, 0], [0, 1], [1, 0], [1, 1]],
        "salidas": [1, 0, 0, 0],
    },
    # La compuerta XOR devuelve 1 cuando las entradas son diferentes.
    "XOR": {
        "descripcion": "Devuelve 1 cuando las entradas son diferentes.",
        "entradas": [[0, 0], [0, 1], [1, 0], [1, 1]],
        "salidas": [0, 1, 1, 0],
    },
    # La compuerta NOT invierte el valor lógico de la única entrada.
    "NOT": {
        "descripcion": "Invierte el valor lógico de la entrada.",
        "entradas": [[0], [1]],
        "salidas": [1, 0],
    },
}
