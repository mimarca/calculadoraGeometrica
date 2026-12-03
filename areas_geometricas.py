"""
===============================================================================
CALCULADORA GEOMÉTRICA: Ejercicio guiado
===============================================================================

    Archivo: areas_geometricas.py
-------------------------------------------------------------------------------
    Autor: Miguel Ángel Martínez Campoy
-------------------------------------------------------------------------------
    Comienzo:   03/12/2026
    Fin:        dd/mm/aaaa
-------------------------------------------------------------------------------
    
    Este módulo reúne las funciones para calcular áreas.
    Cada función recibe las medidas necesarias y devuelve el área calculada.
    No muestra mensajes por pantalla

    En esta versión no se gestionan ni se validan valores negativos
    Esa mejora se añadirá posteriormente

    Revisiones:

        0.0.0   03/12/2026  Versión inicial
===============================================================================
"""

import math # Modulo estándar: permite utilkizar math.pi

def area_rectangulo(base, altura):
    """Devuelve el área de un rectángulo"""
    return base*altura

def area_cuadrado(lado):
    """Devuelve el aŕea de un cuadrado"""
    return lado * lado

def area_circulo (radio):
    """Devuelve el aŕea de un cŕiculo"""
    return math.pi * radio ** 2