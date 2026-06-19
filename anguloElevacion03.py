import math

 continuar = ""

while continuar != "si" and continuar != "no":
    continuar = input("¿Desea continuar?: ")

    print("Respuesta válida")
    
    while altura < 0:
        altura = float(input("Digite el valor de la altura: "))

    while anguloElevacion < 0:
        anguloElevacion = float(input("Digite el valor del angulo de elevacion: "))

    distancia = round(altura / math.tan(math.radians(anguloElevacion)), 2)

    visual = round(altura / math.sin(math.radians(anguloElevacion)), 2)

    print(f"La distancia del triangulo es: {distancia} ")
    print(f"La visual  del triangulo es: {visual} ")