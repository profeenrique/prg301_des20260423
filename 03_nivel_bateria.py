# P1: pedir el porcentaje de batería
bateria = input("¿Cuál es el porcentaje de batería? ")

# P2: convertir el dato a número entero
bateria = int(bateria)

# P3: clasificar el nivel de batería
if bateria < 20:
    print("Batería baja")
elif bateria <= 79:
    print("Batería normal")
else:
    print("Batería alta")