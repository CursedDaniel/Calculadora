"""Modulo para el calculo de MRU."""

import math


def calcular_posicion(
    Posicion_inicial: float,
    velocidad: float,
    tiempo: float,
) -> float:
    """Calcula la posicion de un objeto en movimiento rectilineo uniforme.
    Fórmula: x = x0 + v * t
    """
    posicion_final = Posicion_inicial + velocidad * tiempo
    return posicion_final


def calcular_velocidad(
    Posicion_inicial: float,
    Posicion_final: float,
    tiempo: float,
) -> float:
    """Calcula la velocidad de un objeto en movimiento rectilineo uniforme.
    Fórmula: v = (x - x0) / t
    """
    velocidad = (Posicion_final - Posicion_inicial) / tiempo
    return velocidad


def calcular_tiempo(
    Posicion_inicial: float,
    Posicion_final: float,
    velocidad: float,
) -> float:
    """Calcula el tiempo de un objeto en movimiento rectilineo uniforme.
    Fórmula: t = (x - x0) / v
    """
    tiempo = (Posicion_final - Posicion_inicial) / velocidad
    return tiempo
