import random

# Opciones disponibles
opciones = ["piedra", "papel", "tijera"]


# Funcion para determinar el ganador
def determinar_ganador(jugador, computadora):

    if jugador == computadora:
        return "empate"

    elif (
        (jugador == "piedra" and computadora == "tijera")
        or (jugador == "papel" and computadora == "piedra")
        or (jugador == "tijera" and computadora == "papel")
    ):
        return "victoria"

    else:
        return "derrota"


# Funcion para mostrar el marcador
def mostrar_marcador(victorias, derrotas, empates):

    print("\n=== MARCADOR ===")
    print("Victorias:", victorias)
    print("Derrotas:", derrotas)
    print("Empates:", empates)


# Funcion para mostrar las estadisticas finales
def mostrar_estadisticas(victorias, derrotas, empates):

    total_partidas = victorias + derrotas + empates

    print("\n=== ESTADISTICAS FINALES ===")
    print("Partidas jugadas:", total_partidas)
    print("Victorias:", victorias)
    print("Derrotas:", derrotas)
    print("Empates:", empates)

    # Evitar una division entre cero
    if total_partidas > 0:
        porcentaje = (victorias / total_partidas) * 100
        print(f"Porcentaje de victorias: {porcentaje:.2f}%")
    else:
        print("No se jugaron partidas.")


# Funcion principal del juego
def jugar():

    print("=== PIEDRA, PAPEL O TIJERA ===")

    victorias = 0
    derrotas = 0
    empates = 0

    # Bucle principal
    while True:

        jugador = input(
            "\nElige piedra, papel, tijera o salir: "
        ).lower().strip()

        if jugador == "salir":
            print("Gracias por jugar!")
            break

        # Validar la jugada
        if jugador not in opciones:
            print("Opcion incorrecta. Intenta nuevamente.")
            continue

        computadora = random.choice(opciones)

        print("Tu eleccion:", jugador)
        print("Eleccion de la computadora:", computadora)

        resultado = determinar_ganador(jugador, computadora)

        # Actualizar los contadores
        if resultado == "empate":
            print("Empate.")
            empates += 1

        elif resultado == "victoria":
            print("Ganaste!")
            victorias += 1

        else:
            print("La computadora gana.")
            derrotas += 1

        mostrar_marcador(victorias, derrotas, empates)

    mostrar_estadisticas(victorias, derrotas, empates)


# Iniciar el programa
jugar()