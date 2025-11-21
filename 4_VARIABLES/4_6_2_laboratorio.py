'''
2. Ejercicios para el tipo de dato float (decimal)
Empresa: "AquaPure" — Purificadora de agua
Situación:
El laboratorio debe registrar la cantidad de litros purificados en distintos tanques.
Ejercicio:
Pide al usuario:
Litros purificados en el tanque A
Litros purificados en el tanque B
Objetivo:
Calcular la producción total con decimales.
'''

# Programa para calcular la producción total de litros purificados
# Se hará con el método de casting

# Pedir al usuario la cantidad de litros purificados en el tanque A
litros_tanque_A = input("Ingrese la cantidad de litros purificados en el tanque A: ")
# Convertir la entrada a float
litros_tanque_A = float(litros_tanque_A)

# Pedir al usuario la cantidad de litros purificados en el tanque B
litros_tanque_B = input("Ingrese la cantidad de litros purificados en el tanque B: ")
# Convertir la entrada a float
litros_tanque_B = float(litros_tanque_B)

# Calcular la producción total
produccion_total = litros_tanque_A + litros_tanque_B
# Mostrar la producción total
print("La producción total de litros purificados es:", produccion_total)