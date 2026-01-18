from operator import truediv
import random

numero_secreto= random.randint(0,100)
intento = 0
cantidad_max_intentos = 5
adivinado = False
print("bienvenido al juego")
while not adivinado and intento<cantidad_max_intentos:
    numero= int(input("introduce un numero del 0 al 99: ")) 

    if numero == numero_secreto:
        print('adivinaste el numero')
        adivinado= True 
    elif numero<numero_secreto:
         print('el numero elegido es menor al secreto')

    else:
        print('el numero elegido es mayor al secreto')
    intento +=1
if intento>=cantidad_max_intentos:
    print('alcanzaste el numero maximo de intentos')