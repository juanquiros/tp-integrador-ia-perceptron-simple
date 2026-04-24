"""Funciones auxiliares para acceder a los datasets del proyecto."""

from datos.compuertas import COMPUERTAS


def obtener_nombres_compuertas():
    """Devuelve la lista de nombres de compuertas disponibles."""
    return list(COMPUERTAS.keys())


def validar_compuerta(nombre_compuerta):
    """Indica si el nombre recibido corresponde a una compuerta válida."""
    return nombre_compuerta.upper() in COMPUERTAS


def obtener_dataset(nombre_compuerta):
    """Devuelve el dataset de la compuerta solicitada o None si no existe."""
    nombre_normalizado = nombre_compuerta.upper()
    if not validar_compuerta(nombre_normalizado):
        return None
    return COMPUERTAS[nombre_normalizado]
