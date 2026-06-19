#importamos la libreria que se utilizara para
#generar los numeros de los dados de forma aleatoria
import random

puntaje1 = puntaje2 = 0


jugador1 = input("digite el nombre del primer jugador:")
jugador2 = input("digite el nombre del segundo jugador:")
rondas = int(input("digite el numero de rondas:"))

#utlizamos la estructura ciclica for para controlar las rondas del juego
for r in range(0,rondas):
    print("Ronda #" ,r+1)


    #utilizamos la estructura ciclica for para los 2 lanzamientos de los dados
    #uno por cada jugador
    for i in range(0,2):
        puntaje = 0
        print("turno del jugador",i+1)
        input("presione la tecla enter para lanzar los dados")

        #guardamos  en las variables dado1, dado2 y dado3 el valor de la
        #cara del lado generado al azar
        dado1 = random.randint(1,6)
        dado2 = random.randint(1,6)
        dado3 = random.randint(1,6)

        #sumamos las caras de los dados
        suma = dado1 + dado2 + dado3


        #verificamos las reglas del juego para asignar los puntos ganados
        #1. Trio perfecto ( los tres dados iguales): 15 puntos
        if dado1 == dado2 and dado1 == dado3:
            puntaje += 15

        #2.si dos dados son iguales: 8 puntos
        elif dado1 == dado2 or dado1 == dado3 or dado2 == dado3:
            puntaje += 8

        #3.suma mayor o igual a 15 : 10 puntos
        elif suma >= 15:
            puntaje += 10

        #4.suma menor a 10 = 5 puntos
        elif suma < 10:
            puntaje += 5

        #cualquier otro resultado: 6 puntos
        else:
            puntaje += 6

        if i == 0:
            puntaje1 += puntaje
        else: 
            puntaje2 += puntaje
            

#mostramos los resultados
print("jugador1:", jugador1)
print("puntaje:", puntaje1)
print("-------------------")
print("jugador2:", jugador2)
print("puntaje:",puntaje2)
print("------------------")

#establecemos el ganador
if puntaje1 > puntaje2 :
    print("Ganador:", jugador1)
elif puntaje2 > puntaje1:
    print("Ganador:" , jugador2)
else:
    print("Empate")