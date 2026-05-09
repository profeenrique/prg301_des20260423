# P1: pedir una contraseña al usuario
contrasena = input("Ingresa una contraseña: ")

# P2: calcular la cantidad de caracteres de la contraseña
cantidad_caracteres = len(contrasena)

# P3: evaluar la seguridad de la contraseña
if cantidad_caracteres < 6:
    print("Contraseña insegura")
elif cantidad_caracteres <= 9:
    print("Contraseña aceptable")
else:
    print("Contraseña segura")