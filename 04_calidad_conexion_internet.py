# P1: pedir la velocidad de internet
velocidad = input("Ingresa la velocidad de internet: ")

# P2: convertir el dato a número entero
velocidad = int(velocidad)

# P3: clasificar la conexión
if velocidad < 10:
    print("Conexión lenta")
elif velocidad <= 49:
    print("Conexión normal")
else:
    print("Conexión rápida")