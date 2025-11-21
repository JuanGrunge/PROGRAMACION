'''
nombre = input("¿Cual es tu nombre?: ")
fruta = input("¿Cual es tu fruta favorita?: ")

print("Hola " + nombre + ", tu fruta favorita es " + fruta)
'''


'''
# Ejercicio: Entrada de datos por teclado

El usuario *******, tiene un problema con ********** y la fecha es *******.
Lo que muestra el programa al ejecutarse es:
El usuario Carlos Andres, tiene un problema con su computadora y la fecha es 15 de junio de 2024.

3 Cajitas:
1. Nombre del usuario
2. Problema del usuario
3. Fecha
El usuario ___________, tiene un problema con ____________ y la fecha es ____________.
'''

# Solución del ejercicio
print("\nTICKET: El usuario Carlos Andres, tiene un problema con su computadora y la fecha es 15 de junio de 2024.\n")

Nombre = input("Nombre del usuario: ")
Problema = input("Problema del usuario: ")
Fecha = input("Fecha: ")

print("\nEl usuario " + Nombre + ", tiene un problema con " + Problema + " y la fecha es " + Fecha + ".\n")

'''# Instrucciones para el alumno

1. ¿Como comprobar que se puede ejecutar el código?
    1.1 ¿Está instalado python?
        - SI
        - NO -> Instalar python
2. ¿Dónde ejecutar el código?
    - En la terminal
    - En un editor de código
3. Mostrar el código y ejecutarlo
'''
'''# Guía para ejecutar el código
print("1.¿Como comprobar que se puede ejecutar el código?")
print("1.1 ¿Está instalado python?")
if input("   - Respuesta (SI/NO): ").upper() == "SI":
    print("   - SI")
else:
    print("   - NO -> Instalar python")
print("2. ¿Dónde ejecutar el código?")
if input("   - Respuesta (Terminal/Editor): ").upper() == "TERMINAL":
    print("   - En la terminal")
else:
    print("   - En un editor de código")
print("3. Mostrar el código y ejecutarlo") '''