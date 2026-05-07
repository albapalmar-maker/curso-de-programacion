
def xor(a, b):
    return (a and not b) or (not a and b)

def nand(a, b):
    return not (a and b)

def nor(a, b):
    return not (a or b)

def xnor(a, b):
    return (a and b) or (not a and not b)

def leer_bool(nombre):
    valor = input(f"Ingrese {nombre} (0 o 1): ").strip()
    if valor not in ("0", "1"):
        raise ValueError("Solo se permiten 0 o 1.")
    return valor == "1"

def main():
    try:
        a = leer_bool("A")
        b = leer_bool("B")
    except ValueError as e:
        print("Error:", e)
        return

    print(f"A XOR B  = {int(xor(a, b))}")
    print(f"A NAND B = {int(nand(a, b))}")
    print(f"A NOR B  = {int(nor(a, b))}")
    print(f"A XNOR B = {int(xnor(a, b))}")

if __name__ == "__main__":
    main()