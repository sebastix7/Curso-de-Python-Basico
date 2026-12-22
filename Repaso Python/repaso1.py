texto = input("Escribe una oración (con espacios al inicio y final, e incluye 'dificil'): ")
texto_limpio = texto.strip()
texto_nuevo = texto_limpio.replace("dificil", "facil")

print("El texto limpio es:", texto_limpio)
print("Se repite 'Python':", texto_limpio.count("Python"), "veces")
print("Cambiando 'dificil' por 'facil':", texto_nuevo)
print("La palabra 'facil' se encuentra en la posición:", texto_nuevo.find("facil"))


print("2do programa")
codigo_usuario = input("Dime un código de usuario: ")
curso = input("Nombre del curso: ")

print("En mayúsculas es:", codigo_usuario.upper())
print("En minúsculas es:", curso.lower())
print("¿El código de usuario es alfanumérico?:", codigo_usuario.isalnum())
print("¿El código de usuario son solo números?:", codigo_usuario.isdigit())

print("3er programa")

edad = int(input("Ingresa tu edad: "))
clave = int(input("Ingresa tu clave numérica: "))

es_mayor = edad >= 18
clave_correcta = clave == 1234

print("Tipo de dato:", type(es_mayor))
print("¿Es mayor o igual a 18?:", es_mayor)
print("¿La clave es correcta?:", clave_correcta)
print("¿Se cumplen ambas?:", es_mayor and clave_correcta)
print("¿Se cumple al menos una?:", es_mayor or clave_correcta)
print("Valor invertido de la edad:", not es_mayor)

print("Ejercicio 4")

puntaje1 = int(input("Ingresa el puntaje del jugador 1: "))
puntaje2 = int(input("Ingresa el puntaje del jugador 2: "))

print("¿Puntaje 1 > Puntaje 2?:", puntaje1 > puntaje2)
print("¿Son diferentes?:", puntaje1 != puntaje2)
print("¿Puntaje 1 está entre 0 y 100?:", puntaje1 >= 0 and puntaje1 <= 100)
print("Inverso de si son iguales:", not (puntaje1 == puntaje2))