import math

distancia = anguloElevacion = altura = 0

distancia = float(input("digite el valor de la distancia:"))
anguloElevacion = float(input("digite el valor del angulo de elevacion:"))

altura = round(distancia * math.tan(math.radians(anguloElevacion)), 2)

print(f"La altura del triangulo es: {altura}")
