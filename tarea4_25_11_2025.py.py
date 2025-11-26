import random

def tirada_de_dados():
    return random.randint(1, 10) + random.randint(1, 10)

print("\nBienvenido a la batalla de dados")

while True:
    opcion = input("¿Quiere realizar una tirada si/no: ").lower()

    if opcion == "no":
        print("¡Gracias por jugar!")
        break

    if opcion == "si":
        jugador1 = tirada_de_dados()
        jugador2 = tirada_de_dados()

        print(f"Jugador uno obtuvo una tirada de {jugador1}")
        print(f"Jugador dos obtuvo una tirada de {jugador2}")

        if jugador1 > jugador2:
            print(f"El ganador es el jugador uno con una tirada de {jugador1}")
        elif jugador2 > jugador1:
            print(f"El ganador es el jugador dos con una tirada de {jugador2}")
        else:
            print("¡EMPATE!")

        print("¡Gracias por jugar!")
        break

    else:
        print("Respuesta inválida, escriba si/no")
