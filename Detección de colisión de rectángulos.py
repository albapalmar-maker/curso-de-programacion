## Detección de colisión de rectángulos

def rectangulos_interseccion(r1, r2):
    """
    r1 y r2 son tuplas (x1, y1, x2, y2)
    donde (x1, y1) es la esquina superior izquierda
    y (x2, y2) es la esquina inferior derecha.
    """
    x1_min, y1_min, x1_max, y1_max = r1
    x2_min, y2_min, x2_max, y2_max = r2

    # No hay colisión si uno está completamente fuera en X o en Y
    if x1_max < x2_min or x2_max < x1_min:
        return None
    if y1_max < y2_min or y2_max < y1_min:
        return None

    # Dimensiones de la intersección
    ancho_interseccion = min(x1_max, x2_max) - max(x1_min, x2_min)
    alto_interseccion = min(y1_max, y2_max) - max(y1_min, y2_min)

    if ancho_interseccion > 0 and alto_interseccion > 0:
        return "sobreponen"
    return "colisionan"


def leer_rectangulo(nombre):
    print(f"Ingrese las coordenadas del rectángulo {nombre}:")
    x1 = float(input("  x1 (izquierda): "))
    y1 = float(input("  y1 (superior): "))
    x2 = float(input("  x2 (derecha): "))
    y2 = float(input("  y2 (inferior): "))
    if x1 > x2:
        x1, x2 = x2, x1
    if y1 > y2:
        y1, y2 = y2, y1
    return (x1, y1, x2, y2)

def main():
    rect1 = leer_rectangulo("A")
    rect2 = leer_rectangulo("B")

    resultado = rectangulos_interseccion(rect1, rect2)
    if resultado == "sobreponen":
        print("Los rectángulos se sobreponen.")
    elif resultado == "colisionan":
        print("Los rectángulos colisionan.")
    else:
        print("Los rectángulos NO colisionan ni se sobreponen.")

if __name__ == "__main__":
    main()