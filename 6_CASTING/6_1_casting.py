'''
Castear (Convertir) tipos de datos en Python se refiere al proceso de convertir un valor de un tipo de dato a otro.
Esto es útil cuando se necesita realizar operaciones que requieren tipos de datos específicos.
Python proporciona funciones integradas para realizar estas conversiones, como int(), float(), str(), list(), tuple(), y dict().
'''

'''
# Ejemplos de casteo en Python
precio = input("Ingrese el precio del producto: ")
print(type(precio)) # Salida: <class 'str'>
precio = int(precio)  # Convertir de cadena a entero
print(type(precio)) # Salida: <class 'int'>

impuesto = "10"
impuesto = int(impuesto) # Convertir de cadena a entero
print(type(impuesto)) # Salida: <class 'int'>

descuento = "2,5" # Cadena que representa un número decimal con coma
descuento = float(descuento) # Convertir de cadena a flotante
print(type(descuento)) # Salida: <class 'float'>
'''

"""
Este programa pide:
1. El precio de un producto (como cadena) y lo convierte a entero.
2. El impuesto (como cadena) y lo convierte a entero.
3. El descuento (como cadena) y lo convierte a flotante.
4. Luego imprime los tipos de datos antes y después de la conversión.
5. Imprimimos el total a pagar después de aplicar el impuesto y el descuento.
"""

# Programa de casteo de tipos de datos

# Casteo del precio
precio = input("Ingrese el precio del producto: ")
print(type(precio))
precio = int(precio)
print(type(precio))

# Casteo del impuesto
impuesto = input("Ingrese el impuesto: ")
print(type(impuesto))
impuesto = int(impuesto)
print(type(impuesto))

# Casteo del descuento
descuento = input("Ingrese el descuento: ")
print(type(descuento))
descuento = float(descuento)
print(type(descuento))

# Calcular el total a pagar
total = precio + (precio * impuesto / 100) - (precio * descuento / 100)
# Imprimir el total a pagar
print("El total a pagar es: ", total)