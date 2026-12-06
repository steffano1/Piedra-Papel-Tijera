import random

print("=== PIEDRA, PAPEL O TIJERA ===")

opciones = ["piedra", "papel", "tijera"]

# Bucle principal del juego
while True:

    jugador = input("\nElige piedra, papel, tijera o salir: ").lower().strip()

    # Finalizar el juego
    if jugador == "salir":
        print("Gracias por jugar!")
        break

    # Validar la entrada del jugador
    if jugador not in opciones:
        print("Opcion incorrecta. Intenta nuevamente.")
        continue

    # Eleccion de la computadora
    computadora = random.choice(opciones)

    print("Tu eleccion:", jugador)
    print("Eleccion de la computadora:", computadora)

    # Determinar el ganador
    if jugador == computadora:
        print("Empate.")

    elif (
        (jugador == "piedra" and computadora == "tijera")
        or (jugador == "papel" and computadora == "piedra")
        or (jugador == "tijera" and computadora == "papel")
    ):
        print("Ganaste!")

    else:
        print("La computadora gana.")