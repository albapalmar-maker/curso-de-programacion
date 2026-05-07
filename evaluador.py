
def evaluar_credito(ingresos, deudas, edad, morosidad):
    if edad < 21 or edad > 70:
        return False, "Edad fuera del rango aceptable"
    if morosidad:
        return False, "Tiene historial de morosidad"
    if ingresos <= 0:
        return False, "Ingresos inválidos"
    proporcion_deuda = deudas / ingresos
    if proporcion_deuda > 0.4:
        return False, "La deuda es demasiado alta respecto a los ingresos"
    if ingresos < 1000:
        return False, "Ingresos insuficientes"
    return True, "Crédito aprobado"

def leer_booleano(texto):
    valor = input(texto + " (s/n): ").strip().lower()
    return valor in ("s", "si", "sí")

def main():
    try:
        ingresos = float(input("Ingrese sus ingresos mensuales: "))
        deudas = float(input("Ingrese el total de sus deudas mensuales: "))
        edad = int(input("Ingrese su edad: "))
        morosidad = leer_booleano("¿Tiene morosidad en su historial crediticio?")
    except ValueError:
        print("Datos inválidos. Ingrese números correctos.")
        return

    aprobado, motivo = evaluar_credito(ingresos, deudas, edad, morosidad)
    if aprobado:
        print("Crédito aprobado:", motivo)
    else:
        print("Crédito rechazado:", motivo)

if __name__ == "__main__":
    main()