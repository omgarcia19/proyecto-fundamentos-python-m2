# ============================================================
# Proyecto 1: Longitud de una palabra
# Este programa solicita una palabra al usuario, calcula su
# longitud y determina si el número de letras es correcto,
# insuficiente o excesivo según las reglas establecidas.
# ============================================================

# Lista de ejemplos que se usarán para mostrar varias ejecuciones
# de forma automática (sirve como colección de datos de prueba)
ejemplos = ["sol", "casa", "computadora", "python", "hi", "programacion"]

# --------------------------------------------------------
# Sección 1: Ejecución con palabras de ejemplo (automática)
# --------------------------------------------------------
print("=== EJEMPLOS DE EJECUCIÓN AUTOMÁTICA ===")

# Recorremos la lista de ejemplos con un bucle for
for palabra_ejemplo in ejemplos:

    # Calculamos la longitud de la palabra actual
    longitud = len(palabra_ejemplo)

    # Validamos la longitud usando estructuras de control if / elif / else
    if longitud < 4:
        mensaje = "Hacen falta letras. Solo tiene " + str(longitud) + " letras."
    elif longitud > 8:
        mensaje = "Sobran letras. Tiene " + str(longitud) + " letras."
    else:
        mensaje = "La palabra es correcta"

    # Mostramos el resultado de cada ejemplo
    print("Palabra: '" + palabra_ejemplo + "' -> " + mensaje)

print()

# --------------------------------------------------------
# Sección 2: Ejecución interactiva con el usuario
# --------------------------------------------------------
print("=== INGRESO DE PALABRA POR EL USUARIO ===")

# Pedimos al usuario que escriba una palabra
palabra_usuario = input("Escribe una palabra: ")

# Calculamos la longitud de la palabra ingresada
longitud_usuario = len(palabra_usuario)

# Validamos la longitud con las mismas reglas del ejemplo anterior
if longitud_usuario < 4:
    print("Hacen falta letras. Solo tiene " + str(longitud_usuario) + " letras.")
elif longitud_usuario > 8:
    print("Sobran letras. Tiene " + str(longitud_usuario) + " letras.")
else:
    print("La palabra es correcta")