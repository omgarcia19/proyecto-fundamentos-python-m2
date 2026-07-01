# ============================================================
# Proyecto 2: Encontrar el cuadrante
# Este programa solicita las coordenadas X y Y de un punto,
# valida los datos y determina a qué cuadrante del plano
# cartesiano pertenece.
# ============================================================

# Diccionario que guarda la descripción de cada cuadrante.
# Se usa como colección de datos sencilla y útil para mostrar
# información adicional al usuario.
descripcion_cuadrantes = {
    "I": "X positiva, Y positiva",
    "II": "X negativa, Y positiva",
    "III": "X negativa, Y negativa",
    "IV": "X positiva, Y negativa"
}

# --------------------------------------------------------
# Sección 1: Ejemplos de ejecución automática
# --------------------------------------------------------
print("=== EJEMPLOS DE EJECUCIÓN AUTOMÁTICA ===")

# Lista de puntos de prueba, cada punto es una lista [x, y]
puntos_ejemplo = [[3, 5], [-4, 2], [-6, -1], [7, -3], [0, 4], [5, 0]]

# Recorremos la lista de puntos con un bucle for
for punto in puntos_ejemplo:

    # Extraemos las coordenadas del punto actual
    x = punto[0]
    y = punto[1]

    # Validamos que ninguna coordenada sea 0
    if x == 0 or y == 0:
        print("Punto (" + str(x) + ", " + str(y) + ") -> No pertenece a ningún cuadrante.")
    else:
        # Determinamos el cuadrante usando if / elif / else
        if x > 0 and y > 0:
            cuadrante = "I"
        elif x < 0 and y > 0:
            cuadrante = "II"
        elif x < 0 and y < 0:
            cuadrante = "III"
        else:
            cuadrante = "IV"

        # Mostramos el resultado usando el diccionario de descripciones
        print("Punto (" + str(x) + ", " + str(y) + ") -> Cuadrante " + cuadrante +
              " (" + descripcion_cuadrantes[cuadrante] + ")")

print()

# --------------------------------------------------------
# Sección 2: Ingreso de coordenadas por el usuario
# --------------------------------------------------------
print("=== INGRESO DE COORDENADAS POR EL USUARIO ===")

# Solicitamos las coordenadas como texto
coordenada_x_texto = input("Ingresa la coordenada X: ")
coordenada_y_texto = input("Ingresa la coordenada Y: ")

# Realizamos el casting de los datos ingresados a números enteros
coordenada_x = int(coordenada_x_texto)
coordenada_y = int(coordenada_y_texto)

# Validamos que ninguna coordenada sea 0
if coordenada_x == 0 or coordenada_y == 0:
    print("El punto (" + str(coordenada_x) + ", " + str(coordenada_y) + ") no pertenece a ningún cuadrante.")
else:
    # Determinamos el cuadrante correspondiente
    if coordenada_x > 0 and coordenada_y > 0:
        cuadrante_usuario = "I"
    elif coordenada_x < 0 and coordenada_y > 0:
        cuadrante_usuario = "II"
    elif coordenada_x < 0 and coordenada_y < 0:
        cuadrante_usuario = "III"
    else:
        cuadrante_usuario = "IV"

    # Mostramos el resultado final al usuario
    print("El punto (" + str(coordenada_x) + ", " + str(coordenada_y) + ") pertenece al Cuadrante " +
          cuadrante_usuario + " (" + descripcion_cuadrantes[cuadrante_usuario] + ")")10