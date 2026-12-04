"""
===============================================================================
CALCULADORA GEOMÉTRICA: Ejercicio guiado
Módulo: aŕeas_geometreicas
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
        0.0.0   03/12/2026   Crear archivo

            086d02f:    Commit inicial en la rama (solo rama, sin archivo)

        1.0.0   03/12/2026  Incorporar funciones de cálculo de áreas

            495aabb:    Commit que incorpora esta versión a la rama
            gh PR#1:    PR (Pull request): main ← feature/areas-geometricas
            f2fd800:    Commit de merge tras aceptar PR en GitHub

        (   Ahora mismo estoy poniendo los HASHES aquí porque no se me pase
            y a modo de aprendidaje, pero esto no se pone aquí.
            Git ya mantiene el historial de commits, por eso es importante 
            poner las desciptciones suficientemente claras. 
            GitHub hace lo propio con las pull request
            Los HASHES son los identificadores (únicos) de los commit         )

        (   Aquí solo se ponen los cambios fundamentales sobre el módulo      )

        (   Tampoco tiene sentido hacerlo en el archivo, dado que al 
            actualizarlo en GIT, se creará un commit nuevo que nunca aparecerá
            como el último commit. 
            Si quieres ésto, habría que hacerlo en un archivo nuevo en el que
            no sea importante conocer su último commit, por ejemplo Hashes.md )    
            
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