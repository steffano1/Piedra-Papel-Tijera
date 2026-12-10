
import random

OPCIONES = ("piedra", "papel", "tijera")


# Funcion pura: determina el resultado de una ronda.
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


# Funcion pura: devuelve un nuevo marcador.
def actualizar_marcador(marcador, resultado):
    victorias, derrotas, empates = marcador

    if resultado == "victoria":
        return (victorias + 1, derrotas, empates)
    elif resultado == "derrota":
        return (victorias, derrotas + 1, empates)
    else:
        return (victorias, derrotas, empates + 1)


# Funcion pura: calcula las estadisticas.
def calcular_estadisticas(marcador):
    total = sum(marcador)
    porcentaje = (marcador[0] / total) * 100 if total > 0 else 0
    return total, porcentaje


# Mostrar el marcador de la partida.
def mostrar_marcador(marcador):
    victorias, derrotas, empates = marcador

    print("\n=== MARCADOR ===")
    print("Victorias:", victorias)
    print("Derrotas:", derrotas)
    print("Empates:", empates)


# Mostrar las estadisticas finales.
def mostrar_estadisticas(marcador):
    total, porcentaje = calcular_estadisticas(marcador)

    print("\n=== ESTADISTICAS FINALES ===")
    print("Partidas jugadas:", total)
    mostrar_marcador(marcador)

    if total > 0:
        print(f"Porcentaje de victorias: {porcentaje:.2f}%")
    else:
        print("No se jugaron partidas.")


# Funcion principal del juego.
def jugar():
    print("=== PIEDRA, PAPEL O TIJERA ===")

    marcador = (0, 0, 0)

    # Bucle principal.
    while True:
        jugador = input(
            "\nElige piedra, papel, tijera o salir: "
        ).lower().strip()

        if jugador == "salir":
            print("Gracias por jugar!")
            break

        # Validacion de la entrada.
        if jugador not in OPCIONES:
            print("Opcion incorrecta. Intenta nuevamente.")
            continue

        computadora = random.choice(OPCIONES)

        print("Tu eleccion:", jugador)
        print("Eleccion de la computadora:", computadora)

        resultado = determinar_ganador(jugador, computadora)

        if resultado == "empate":
            print("Empate.")
        elif resultado == "victoria":
            print("Ganaste!")
        else:
            print("La computadora gana.")

        marcador = actualizar_marcador(marcador, resultado)
        mostrar_marcador(marcador)

    mostrar_estadisticas(marcador)


# Ejecutar el programa.
if __name__ == "__main__":
    jugar()
