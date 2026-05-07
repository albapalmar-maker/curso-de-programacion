
def decodificar_permiso(octeto):
    if octeto < 0 or octeto > 7:
        return None

    permisos = ""
    permisos += "r" if octeto & 4 else "-"
    permisos += "w" if octeto & 2 else "-"
    permisos += "x" if octeto & 1 else "-"
    return permisos

def main():
    try:
        valor = int(input("Ingrese un número de 0 a 7: "))
    except ValueError:
        print("Debe ingresar un número entero.")
        return

    resultado = decodificar_permiso(valor)
    if resultado is None:
        print("Valor inválido. Debe ser entre 0 y 7.")
    else:
        print(f"{valor} => {resultado}")

if __name__ == "__main__":
    main()