
def es_triangulo(a, b, c):
    return a + b > c and a + c > b and b + c > a

def clasificar_pitagoras(a, b, c):
    lados = sorted([a, b, c])
    x, y, z = lados
    suma_cuadrados = x * x + y * y
    z2 = z * z
    if suma_cuadrados == z2:
        return "rectángulo"
    elif suma_cuadrados > z2:
        return "acutángulo"
    else:
        return "obtusángulo"

def main():
    try:
        a = float(input("Ingrese lado A: "))
        b = float(input("Ingrese lado B: "))
        c = float(input("Ingrese lado C: "))
    except ValueError:
        print("Error: debe ingresar números.")
        return

    if a <= 0 or b <= 0 or c <= 0:
        print("Los lados deben ser mayores que cero.")
        return

    if es_triangulo(a, b, c):
        tipo = clasificar_pitagoras(a, b, c)
        print(f"Los lados {a}, {b}, {c} pueden formar un triángulo {tipo}.")
    else:
        print(f"Los lados {a}, {b}, {c} NO pueden formar un triángulo.")

if __name__ == "__main__":
    main()