import random as r
import math as m

a = float(input("Ingrese el primer numero (a): "))
b=  float(input("Ingrese el 2do numero (b): "))

print("El resultado de la potencia es: ", m.pow(a,b))
print("El resultado de raiz cuadrada es: ", m.sqrt(a))

print("2do programa")

radio = float(input("Dime el radio del circulo: "))
area = m.pi * m.pow(radio, 2)

print("El resultado redondeado hacia arriba es:", m.ceil(area)) #redondea ni bien tenga un decimal

print("3er programa")

primer_numero = r.randint(1,20)
segundo_numero = r.randint(1,20)

print("El primer numero que salio es: ", primer_numero)
print("El segundo numero que salio es: ", segundo_numero)

hipotenusa = m.sqrt((m.pow(primer_numero, 2) + m.pow(segundo_numero, 2)))

print("La hipotenusa exacta es:", hipotenusa)
print("La hipotenusa salió: ", m.ceil(hipotenusa))

print("4to programa")
numeros = [12, 41, 23.4, 9.03, 67]
eleccion = r.choice(numeros)
print("El numero al azar es: ", eleccion)

numero_aleatorio = r.randint(2,4)
print("El numero elegido fue: ", numero_aleatorio)

rpta = m.pow(eleccion, numero_aleatorio)
print("La respuesta final es: ", rpta)

print("5to programa")

nombre = input("Dime tu nombre: ")
palabra = input("Dime una palabra cualquiera: ")

completo = nombre + "-" + palabra
print("La formacion de palabras fue: ", completo)

x = r.randint(10,99) #x equivale a numero al azar
print("El numero es: ", x)

raiz = m.sqrt(x)
print("La raiz del numero fue: ", raiz)

print("6to programa")
alumnos = ["Jose", "Pedro", "Sebas"]
aleatorio = r.choice(alumnos)

probabilidad = r.random()
print("Porcentaje/Probabilidad: ", probabilidad)

exponente = int(input("Dime un numero para usarlo como exponente: "))
elevacion = m.pow(2, exponente)

print("2 elevado a: ", exponente, "sale como resultado: ", elevacion)