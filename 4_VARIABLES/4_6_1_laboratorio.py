'''
1. Ejercicios para el tipo de dato int (entero)

Empresa: "LogiExpress" — Empresa de envíos nacionales
Situación:
    El departamento de operaciones necesita calcular la cantidad total de paquetes procesados en una jornada.
Ejercicio:
    Pide al usuario ingresar:
        Cantidad de paquetes enviados en la mañana
        Cantidad de paquetes enviados en la tarde
        Cantidad de paquetes enviados en la noche
Objetivo:
Suma los valores y muestra el total de paquetes procesados.
'''

# Programa para calcular el total de paquetes procesados
# Se hara con el metodo de casting

# Pedir al usuario la cantidad de paquetes enviados en la mañana
paquetes_manana = input("Ingrese la cantidad de paquetes enviados en la mañana: ")
# Convertir la entrada a entero
paquetes_manana = int(paquetes_manana)

# Pedir al usuario la cantidad de paquetes enviados en la tarde
paquetes_tarde = input("Ingrese la cantidad de paquetes enviados en la tarde: ")
# Convertir la entrada a entero
paquetes_tarde = int(paquetes_tarde)

# Pedir al usuario la cantidad de paquetes enviados en la noche
paquetes_noche = input("Ingrese la cantidad de paquetes enviados en la noche: ")
# Convertir la entrada a entero
paquetes_noche = int(paquetes_noche)

# Calcular el total de paquetes procesados
total_paquetes = paquetes_manana + paquetes_tarde + paquetes_noche
# Mostrar el total de paquetes procesados
print("El total de paquetes procesados es:", total_paquetes)