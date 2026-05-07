
def validar_octeto(octeto):
    return 0 <= octeto <= 255

def clase_ipv4(octetos):
    primero = octetos[0]
    if 1 <= primero <= 127:
        return "Clase A"
    elif 128 <= primero <= 191:
        return "Clase B"
    elif 192 <= primero <= 223:
        return "Clase C"
    elif 224 <= primero <= 239:
        return "Clase D (multicast)"
    elif 240 <= primero <= 255:
        return "Clase E (experimental)"
    return "Clase desconocida"

def main():
    try:
        octetos = []
        for i in range(4):
            valor = int(input(f"Ingrese octeto {i+1} (0-255): "))
            if not validar_octeto(valor):
                print("Dirección inválida: cada octeto debe estar entre 0 y 255.")
                return
            octetos.append(valor)
    except ValueError:
        print("Debe ingresar números enteros.")
        return

    direccion = ".".join(str(o) for o in octetos)
    clase = clase_ipv4(octetos)
    print(f"IPv4 válida: {direccion}")
    print(f"Clase: {clase}")

if __name__ == "__main__":
    main()