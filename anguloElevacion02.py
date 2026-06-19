import math

distancia = anguloElevacion = altura = -1
while altura < 0:
    altura = float(input("digite el valor de la altura:"))

while anguloElevacion < 0
    anguloElevacion = float(input("digite el valor del angulo de elevacion:"))

distancia = round(altura / math.tan(math.radians(anguloElevacion)),2)

print(f"la distancia del triangulo es: {distancia}")