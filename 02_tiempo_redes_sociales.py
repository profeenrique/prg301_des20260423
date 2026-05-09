# P1: pedir las horas de uso al día
horas = input("¿Cuántas horas usas redes sociales al día? ")

# P2: convertir el dato a número entero
horas = int(horas)

# P3: clasificar el tiempo de uso
if horas < 2:
    print("Uso bajo")
elif horas <= 5:
    print("Uso moderado")
else:
    print("Uso excesivo")