
def validar_grupo_abg(grupo):
    return grupo in {"O", "A", "B", "AB"}

def validar_rh(rh):
    return rh in {"+", "-"}

def puede_donar_abg(donante, receptor):
    if donante == "O":
        return True
    if donante == "A":
        return receptor in {"A", "AB"}
    if donante == "B":
        return receptor in {"B", "AB"}
    if donante == "AB":
        return receptor == "AB"
    return False

def puede_donar_rh(donante_rh, receptor_rh):
    if donante_rh == "-":
        return True
    return receptor_rh == "+"

def es_compatible(donante, donante_rh, receptor, receptor_rh):
    return (
        validar_grupo_abg(donante)
        and validar_grupo_abg(receptor)
        and validar_rh(donante_rh)
        and validar_rh(receptor_rh)
        and puede_donar_abg(donante, receptor)
        and puede_donar_rh(donante_rh, receptor_rh)
    )

def leer_tipo(nombre):
    grupo = input(f"Ingrese grupo ABO del {nombre} (O, A, B, AB): ").strip().upper()
    rh = input(f"Ingrese factor Rh del {nombre} (+ o -): ").strip()
    return grupo, rh

def main():
    donante_grupo, donante_rh = leer_tipo("donante")
    receptor_grupo, receptor_rh = leer_tipo("receptor")

    if not validar_grupo_abg(donante_grupo) or not validar_rh(donante_rh):
        print("Donante inválido.")
        return

    if not validar_grupo_abg(receptor_grupo) or not validar_rh(receptor_rh):
        print("Receptor inválido.")
        return

    if es_compatible(donante_grupo, donante_rh, receptor_grupo, receptor_rh):
        print("Compatible: el donante puede dar sangre al receptor.")
    else:
        print("No compatible: el donante NO puede dar sangre al receptor.")

if __name__ == "__main__":
    main()