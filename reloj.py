
def ajustar_hora(hora, minuto, segundo, segundos_extra):
    total_segundos = hora * 3600 + minuto * 60 + segundo + segundos_extra
    total_segundos %= 24 * 3600

    nueva_hora = total_segundos // 3600
    resto = total_segundos % 3600
    nuevo_minuto = resto // 60
    nuevo_segundo = resto % 60

    return nueva_hora, nuevo_minuto, nuevo_segundo

def main():
    try:
        hora = int(input("Ingrese hora (0-23): "))
        minuto = int(input("Ingrese minuto (0-59): "))
        segundo = int(input("Ingrese segundo (0-59): "))
        segundos_extra = int(input("Ingrese segundos extra: "))
    except ValueError:
        print("Debe ingresar valores numéricos enteros.")
        return

    if not (0 <= hora <= 23 and 0 <= minuto <= 59 and 0 <= segundo <= 59):
        print("Hora inválida.")
        return

    h, m, s = ajustar_hora(hora, minuto, segundo, segundos_extra)
    print(f"Nueva hora: {h:02d}:{m:02d}:{s:02d}")

if __name__ == "__main__":
    main()