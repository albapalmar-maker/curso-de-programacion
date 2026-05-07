
def fecha_valida(dia, mes):
    if mes < 1 or mes > 12:
        return False

    dias_por_mes = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return 1 <= dia <= dias_por_mes[mes - 1]

def signo_zodiacal(dia, mes):
    if (mes == 3 and dia >= 21) or (mes == 4 and dia <= 19):
        return "Aries"
    if (mes == 4 and dia >= 20) or (mes == 5 and dia <= 20):
        return "Tauro"
    if (mes == 5 and dia >= 21) or (mes == 6 and dia <= 20):
        return "Géminis"
    if (mes == 6 and dia >= 21) or (mes == 7 and dia <= 22):
        return "Cáncer"
    if (mes == 7 and dia >= 23) or (mes == 8 and dia <= 22):
        return "Leo"
    if (mes == 8 and dia >= 23) or (mes == 9 and dia <= 22):
        return "Virgo"
    if (mes == 9 and dia >= 23) or (mes == 10 and dia <= 22):
        return "Libra"
    if (mes == 10 and dia >= 23) or (mes == 11 and dia <= 21):
        return "Escorpio"
    if (mes == 11 and dia >= 22) or (mes == 12 and dia <= 21):
        return "Sagitario"
    if (mes == 12 and dia >= 22) or (mes == 1 and dia <= 19):
        return "Capricornio"
    if (mes == 1 and dia >= 20) or (mes == 2 and dia <= 18):
        return "Acuario"
    if (mes == 2 and dia >= 19) or (mes == 3 and dia <= 20):
        return "Piscis"
    return None

def main():
    try:
        dia = int(input("Ingrese el día: "))
        mes = int(input("Ingrese el mes: "))
    except ValueError:
        print("Error: debe ingresar números enteros.")
        return

    if not fecha_valida(dia, mes):
        print("Fecha inválida.")
        return

    signo = signo_zodiacal(dia, mes)
    if signo:
        print(f"Fecha válida: {dia:02d}/{mes:02d}. Signo zodiacal: {signo}.")
    else:
        print("No se pudo determinar el signo zodiacal.")

if __name__ == "__main__":
    main()