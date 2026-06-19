texto = ""

while not texto.strip():
    texto = input("Ingrese el texto: ")


if len(texto) > 10:
    print("Texto demasiado largo")
else:
    for i in range(1, len(texto) + 1):
      print(texto[0:i+1])   ,

