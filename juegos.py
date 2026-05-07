
def ganador(p1, p2):
    reglas = {
        "piedra": {"tijeras", "lagarto"},
        "papel": {"piedra", "spock"},
        "tijeras": {"papel", "lagarto"},
        "lagarto": {"spock", "papel"},
        "spock": {"tijeras", "piedra"},
    }

    if p1 == p2:
        return None
    if p2 in reglas[p1]:
        return 1
    return 2

def leer_eleccion(jugador):
    opcion = input(f"Jugador {jugador}, elige piedra/papel/tijeras/lagarto/spock: ").strip().lower()
    if opcion not in {"piedra", "papel", "tijeras", "lagarto", "spock"}:
        raise ValueError("Opción inválida.")
    return opcion

def main():
    try:
        p1 = leer_eleccion(1)
        p2 = leer_eleccion(2)
    except ValueError as e:
        print("Error:", e)
        return

    resultado = ganador(p1, p2)
    if resultado is None:
        print("Empate.")
    elif resultado == 1:
        print(f"Gana el Jugador 1: {p1} vence a {p2}.")
    else:
        print(f"Gana el Jugador 2: {p2} vence a {p1}.")

if __name__ == "__main__":
    main()