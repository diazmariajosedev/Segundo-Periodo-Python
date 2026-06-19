nombre = ""

while not nombre.strip():
    nombre = input("Ingrese el nombre: ")

for i in range(1, len(nombre) + 1):
    print(nombre[:i])    ,