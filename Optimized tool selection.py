
def es_bisiesto(anio):
    return (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)

def fecha_valida(dia, mes, anio):
    if anio < 1:
        return False

    if mes < 1 or mes > 12:
        return False

    if dia < 1:
        return False

    if mes in (1, 3, 5, 7, 8, 10, 12):
        return dia <= 31
    elif mes in (4, 6, 9, 11):
        return dia <= 30
    elif mes == 2:
        if es_bisiesto(anio):
            return dia <= 29
        else:
            return dia <= 28

    return False

def main():
    try:
        dia = int(input("Ingrese el día: "))
        mes = int(input("Ingrese el mes: "))
        anio = int(input("Ingrese el año: "))
    except ValueError:
        print("Error: debe ingresar números enteros.")
        return

    if fecha_valida(dia, mes, anio):
        print(f"La fecha {dia:02d}/{mes:02d}/{anio} es válida.")
    else:
        print(f"La fecha {dia:02d}/{mes:02d}/{anio} NO es válida.")

if __name__ == "__main__":
    main()