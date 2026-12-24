import getpass
import math as m

producto = input("Dime el nombre del producto: ")
precio = input("El precio por unidad es: ")
cantidad = input("Cuantas unidades compraras?: ")

print("Ejercicios sencillo")
numero = int(input("Ingresa un número entero: "))

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)

print("2do ejercicio")
suma = 0
contador = 0

while True:
    numero = int(input("Ingresa un número entero (0 para salir): "))
    if numero == 0:
        break
    suma += numero
    contador += 1

print("Suma total:", suma)
print("Cantidad de números distintos de cero:", contador)