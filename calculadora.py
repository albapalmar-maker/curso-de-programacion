
def calcular_impuesto_base(renta, tramos):
    impuesto = 0.0
    restante = renta

    for limite, tasa in tramos:
        if restante <= 0:
            break

        base = min(restante, limite)
        impuesto += base * tasa
        restante -= base

    return impuesto

def main():
    tramos = [
        (10000, 0.10),  # 10% hasta 10.000
        (15000, 0.15),  # 15% sobre el siguiente tramo de 15.000
        (25000, 0.20),  # 20% sobre el siguiente tramo de 25.000
        (float("inf"), 0.25),  # 25% sobre el resto
    ]

    try:
        renta = float(input("Ingrese la renta imponible: "))
        if renta < 0:
            raise ValueError
    except ValueError:
        print("Debe ingresar un número válido mayor o igual a 0.")
        return

    impuesto = calcular_impuesto_base(renta, tramos)
    print(f"Renta: {renta:.2f}")
    print(f"Impuesto total: {impuesto:.2f}")

if __name__ == "__main__":
    main()