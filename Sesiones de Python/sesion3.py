# SESIÓN 4: ESTRUCTURAS DE REPETICIÓN

# 1. ESTRUCTURA DE REPETICIÓN: for
# Recorre elemento por elemento dentro de una secuencia (texto, rango, etc.)

# Ejemplo 1: Recorrer caracteres de una cadena
cadena_numeros = "0123456789"
for c in cadena_numeros:
    print(c)

# Ejemplo 2: Acumulador (sumatoria de 1 hasta n)
n = int(input("Ingresa el valor de n: "))
suma = 0
for i in range(1, n + 1):
    suma = suma + i
print("Suma total:", suma)

# 2. EL OBJETO range
# Genera secuencias de enteros. El límite superior (stop) es EXCLUSIVO.

# range(stop): empieza en 0 hasta stop - 1 (del 0 al 9)
for i in range(10):
    print(i)

# range(start, stop): desde start hasta stop - 1 (del 1 al 20)
for j in range(1, 21):
    print(j)

# range(start, stop, step): avanza o retrocede según el paso (step)
for k in range(13, 99, 7):    # Sube de 7 en 7
    print(k)

for l in range(99, 13, -7):   # Baja de 7 en 7
    print(l)

# 3. EL MÓDULO string
# Provee constantes de caracteres ya listas para filtrar o validar textos.
import string

print(string.ascii_letters)    # 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
print(string.ascii_lowercase)  # Solo minúsculas
print(string.ascii_uppercase)  # Solo mayúsculas
print(string.digits)           # '0123456789'
print(string.punctuation)      # Signos de puntuación en inglés

# Ejemplo: Agregar signos de puntuación en español
signos_espanol = string.punctuation + "¿¡"
print(signos_espanol)

# 4. ESTRUCTURA DE REPETICIÓN: while
# Repite un bloque MIENTRAS la condición sea True (útil cuando no sabes cuántas vueltas dará).
# Nota: Se debe actualizar la variable de control adentro para que el bucle termine.

suma_total = 0
contador_positivos = 0

print("Ingresa un número menor a cero para terminar...")
numero = float(input("Ingrese un número: "))

while numero >= 0:
    contador_positivos = contador_positivos + 1
    suma_total = suma_total + numero
    numero = float(input("Ingrese un número: "))

print("Suma Total:", suma_total)
print("Cantidad de >= 0 ingresados:", contador_positivos)

# 5. SENTENCIAS break y continue
# break: Sale INMEDIATAMENTE del bucle por completo (útil para cortar bucles infinitos).
contador = 0
while True:
    contador = contador + 1
    if contador >= 10000:
        print("Se alcanzó el límite de iteraciones")
        break

# continue: Salta el resto de la vuelta actual y pasa directamente a la siguiente iteración.
# Ejemplo: Imprimir números del 1 al 30 que NO sean divisibles por 3 ni por 5
num = 1
while num <= 30:
    if (num % 3 == 0) or (num % 5 == 0):
        num = num + 1  # Importante actualizar antes del continue para evitar bucle infinito
        continue
    print(num)
    num = num + 1