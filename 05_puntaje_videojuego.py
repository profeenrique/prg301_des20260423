# P1: pedir el puntaje del jugador
puntaje = input("Ingresa tu puntaje: ")

# P2: convertir el dato a número entero
puntaje = int(puntaje)

# P3: clasificar el puntaje
if puntaje < 100:
    print("Nivel principiante")
elif puntaje <= 499:
    print("Buen jugador")
else:
    print("Nivel experto")