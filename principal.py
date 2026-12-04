"""
===============================================================================
CALCULADORA GEOMÉTRICA: Ejercicio guiado
Programa principal
===============================================================================

    Archivo: principal.py
-------------------------------------------------------------------------------
    Autor: Miguel Ángel Martínez Campoy
-------------------------------------------------------------------------------
    Comienzo:   03/12/2026
    Fin:        dd/mm/aaaa
-------------------------------------------------------------------------------
    Programa Principal de calculadoraGeometrica
    Presenta un menú, solicicta las medidas y muestra el área.
    Los cálculos se realizan en el módulo areas_geométricas

    Revisiones:

        0.0.0   03/12/2026  Versión inicial


===============================================================================
"""
import areas_geometricas #Importamos nuestro propio módulo
"""APUNTE
Si principal.py y areas_geometricas están en la misma carpeta, como es este 
caso, Python lo encuentra porque al ejecutar el programa, busca módulos en 
distintas ubucaciones, entre las que siempre se incluye la propia ubicación 
del archivo.

Si se encuentra en otra carpeta, tendremos que importar una herramienta 
(biblioteca) de python, que nos permita consultar y trabajar con rutas y otra 
herramienta que nos permita modificar cómo python busca los módulos. 

Por defecto, Python busca los módulos en este orden:
1. Carpeta en la que se encuentra el programa
2. Rutas adicionales configuradas para Python, incluidas las bibliotecas
instaladas. 

Esas rutas adicionales se encuentran dentro de una lista llamada sys.path, en 
la que Python, al iniciarse, incorpora las rutas indicadas en su configuración,
las carpetas de bibliotecas instaladas y la carpeta del programa. 

Para consultarla o añadir rutas, necesitamos la biblioteca sys:

    import sys

Si la ubicación del módulo al que queremos acceder no se encuentra en esa lista, 
podemos añadirla, de este modo:

    import sys

sys.insert(0,r"C:\ruta")    donde: 
    
    ― 0 es el indice en el que se inserta la ruta.

    ― r" ruta " es la ruta al modulo
        La r permite que Phyton trate las barras 
        inveridas como caracteres normales, en vez de interpretarlaas como 
        secuencias especiales (ejemplo \n); de otro modo no se podría 
        interpretar correctamente, dado que lo vería como salto de línea,...etc

De esta manera, incorporamos la carpeta a la lista sys

Despues, import módulo; para llamarlo. 

Si lo que queremos es llamarlo desde una ruta relativa, mediante jeraquías 
parent-child, necesitamos otra herramenta: Path, que se encuentra dentro de la 
biblioteca pathlib
La importamos de esta manera: 

    from pathlib import Path

Podemos importar directamente la biblioteca pathlib entera, pero como solo
necesitamos path, es mas cómodo de esta manera; asi solo tendremos que poner
Path para usarla; del otro modo tendriamos que poner pathlib.path

Si por ejemplo, la carpeta se encontrase en un nivel superior, accederíamos a
ella y la incorporaríamos al sys.path de esta manera:

    import sys
    from pathlib import Path

    carpeta_principal =  Path(__file__).resolve().parent
    carpeta_modulo =  carpeta_principal / "modulo que sea"

    sys.path.insert (0, str(carpeta_modulo))

    import modulo_que_sea

        donde:

        ― carpeta_principal y carpeta_modulo: son dos variables que usamos para 
        definir la ruta.

        ― __file__ : es una variable especial que Python define al ejecutar un
        archivo .py y que contiene la ruta al archivo, de la siguiente manera: 

            Para ver __file__ desde la terminal: 

                python3 -c "from pathlib import Path; 
                            print(Path('principal.py').resolve())"
            
                Salida: /home/mamc/Escritorio/Proyectos_Python/principal.py
        
        ― resolve(): método que convierte una ruta relativa en absoluta

        ― parent: propiedad de Path que devuelve la carpeta inmediatamente
        superior a una ruta

Python solo busca en la carpeta del proyecto. Si el módulo estuviera en una
carpeta child, tambien tendríamos que añadir la ruta.

En este caso, mediante '/' o mediante el método joinpath() de Path

    carpeta_hija = carpeta.joinpath("carpeta_del_modulo")

que es equivalente a:

    carpeta_hija = carpeta / "carpeta_del_modulo"

===============================================================================
COROLARIO:
===============================================================================
Python encuentra módulos si se encuentran en la misma carpeta que el archivo.py
En otro caso, hay que construir la ruta y meterla en sys.path antes de importar
                       
"""
def mostrar_menu():
    """Muestra por pantalla las opciones disponibles."""
    print("\n====CALCULADORA GEOMÉTRICA====")
    print("1. Calcular el área de un rectángulo")
    print("2. Calcular el área de un cuadrado")
    print("3. Calcular el área de un círculo")
    print("0. Salir")

def main():
    """Controla el flujo principal de la aplicación"""

     # El menú se repite mientras no se elija la opción 0.

    while True:
        mostrar_menu()

        # input() obtiene el texto; int() lo convierte a entero.
        opcion = int(input("Selecciona uan opción: "))

        if opcion == 1: 
            # Solicitamos las dimensiones del rectángulo.
            base = float(input("Introduce la base: "))
            altura = float(input("Introduce la altura: "))

            resultado = areas_geometricas.area_rectangulo(base, altura)
            print (f"El área del rectángulo es: {resultado:.2f}")
        
        elif opcion == 2:
            # Para el cuadrado solo necesitamos conocer el lado
            lado = float(input("Introduce el lado: "))

            resultado =  areas_geometricas.area_cuadrado(lado)
            print (f"El aŕea del cuadrado es: {resultado:.2f}")

        elif opcion == 3:
            # Para el círculo solicitamos el radio
            radio = float(input("Introduce el radio: "))

            resultado = areas_geometricas.area_circulo(radio)
            print (f"Él área del círculo es: {resultado:.2f}")

        elif opcion == 0:
            print ("Gracias por utilizar la calculadora. ¡Hasta pronto! ")
            break # Finaliza el bucle while

        else:
            print("Opción no reconocida. Selecciona 0,1,2 o 3")

# El siguiente condicional comprueba cómo se etá ejecutando el archivo. 
# Si se ejecuta directamente, se llama a main().
# Si se importa desde otro archivo, main() no se ejecuta solo. 

if __name__ == "__main__":
    main()

# Importante: esta versión todavía no utiliza try/except.
# Una entrada no numérica provocará un error de conversión. 
# La validación de entradas y las excepciones se añadirán 
# en una versión posterior.

    
