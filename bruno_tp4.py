for i in range(101):
    print(i)
#--------------------------------------------

num = int(input("Ingresa un numero entero: "))

n = str(num)  
i = 0
contador = 0

while i < len(n):
    contador += 1
    i += 1

print(f"el numero tiene {contador} digitos")

#-------------------------------------------

a = int(input("ingresa el primer número: "))
b = int(input("ingresa el segundo número: "))

menor = min(a, b)
mayor = max(a, b)

suma = 0
for i in range(menor + 1, mayor):
    suma += i

print(f"la suma de los numeros entre {a} y {b} es : {suma}")

#---------------------------------------------

suma = 0
while True:
    num = int(input("ingresa un número entero (0 para terminar): "))

    if num == 0:
        break
    suma += num

print(f"la suma total es: {suma}")

#----------------------------------------------

import random

numero_sec = random.randint(0, 9)
intentos = 0

while True:
    intento = int(input("adivina el numero (0 a 9): "))
    intentos += 1
    if intento == numero_sec:
        print("correcto")
        print(f"lo lograste en {intentos} intentos.")
        break

#-----------------------------------------------

for i in range(100, -1, -2):
    print(i)

#--------------------------------------------------

n = int(input("ingresa un numero entero positivo: "))
suma = 0

for i in range(n + 1):
    suma += i

print(f"la suma de los numeros desde 0 hasta {n} es: {suma}") 

#--------------------------------------------------

cantidad = 100 
pares = impares = negativos = positivos = 0

for i in range(cantidad):
    num = int(input(f"ingrese el numero :"))
    i = i + 1

    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

    if num < 0:
        negativos += 1
    elif num > 0:
        positivos += 1

print(f"pares: {pares}")
print(f"impares: {impares}")
print(f"negativos: {negativos}")
print(f"positivos: {positivos}")

#--------------------------------------------

cantidad = 100
suma = 0

for i in range(cantidad):
    num = int(input(f"ingrese el numero: "))
    i = i + 1
    suma += num

media = suma / cantidad
print(f"la media de los {cantidad} números es: {media}")

#------------------------------------------

num = input("Ingresa un número entero: ")

if num[0] == "-":
    invertido = "-" + num[:0:-1]
else:
    invertido = num[::-1]

print(f"numero invertido: {invertido}")