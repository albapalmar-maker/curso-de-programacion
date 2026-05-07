import sys
import unicodedata

# ─────────────────────────────────────────────
#  Utilidad: normalizar texto (quitar tildes)
# ─────────────────────────────────────────────
def normalizar(texto):
    """Convierte a minúsculas y elimina tildes/diacríticos."""
    texto = texto.strip().lower()
    nfkd = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in nfkd if not unicodedata.combining(c))

# ─────────────────────────────────────────────
#  Utilidad: pedir respuesta válida al jugador
# ─────────────────────────────────────────────
def preguntar(opciones_validas):
    """Solicita una respuesta hasta que sea válida."""
    # Normalizar también las opciones para comparar sin tildes
    opciones_norm = {normalizar(op): op for op in opciones_validas}
    while True:
        try:
            raw = input("\n>>> ")
        except EOFError:
            sys.exit(0)
        respuesta = normalizar(raw)
        if respuesta in opciones_norm:
            return opciones_norm[respuesta]
        else:
            print("⚠️  Opción no válida. Intenta de nuevo.")


# ═══════════════════════════════════════════════════════════════
#  NIVEL 1 – El bosque oscuro
# ═══════════════════════════════════════════════════════════════
def nivel_1():
    print("\n" + "═"*60)
    print("🌲🌌  EL BOSQUE OSCURO  🌲🌌")
    print("═"*60)
    print("""
Estás caminando por un bosque oscuro y encuentras dos objetos
tirados en el suelo: un FÓSFORO y una LINTERNA.
Solo puedes llevarte uno. ¿Con cuál te quedas?

  [FÓSFORO]   [LINTERNA]
""")
    r = preguntar(["fosforo", "linterna"])

    if r == "fosforo":
        nivel_2A()
    else:
        nivel_2B()


# ═══════════════════════════════════════════════════════════════
#  NIVEL 2A – Ruta del fósforo → el oso grizzly
# ═══════════════════════════════════════════════════════════════
def nivel_2A():
    print("""
Coges el fósforo y lo enciendes 🔥. Por un instante el bosque
se ilumina… ¡y ves un enorme oso grizzly a 10 metros! 🐻
El fósforo se apaga. El oso te ha visto.

  ¿Qué haces?
  [CORRER]   [ESCONDERTE]   [QUEDARTE QUIETO]
""")
    r = preguntar(["correr", "esconderte", "quedarte quieto"])

    if r == "correr":
        nivel_3A1()
    elif r == "esconderte":
        nivel_3A2()
    else:
        nivel_3A3()


# ═══════════════════════════════════════════════════════════════
#  NIVEL 2B – Ruta de la linterna → el ruido misterioso
# ═══════════════════════════════════════════════════════════════
def nivel_2B():
    print("""
Enciendes la linterna 💡 y ves un camino iluminado hacia el norte.
De pronto oyes un crujido entre los árboles a tu izquierda 🌿.

  ¿Qué haces?
  [SEGUIR]   [BUSCAR]
""")
    r = preguntar(["seguir", "buscar"])

    if r == "seguir":
        nivel_3B1()
    else:
        nivel_3B2()


# ═══════════════════════════════════════════════════════════════
#  NIVEL 3A1 – Corriste del oso → río turbulento
# ═══════════════════════════════════════════════════════════════
def nivel_3A1():
    print("""
Sales corriendo a toda velocidad 🏃💨. El oso te persigue rugiendo.
De repente llegas al borde de un río turbulento 🌊.
El oso está a pocos metros.

  ¿Qué haces?
  [CRUZAR]   [TREPAR un árbol]   [GRITAR pidiendo ayuda]
""")
    r = preguntar(["cruzar", "trepar", "gritar"])

    if r == "cruzar":
        final_ahogado()
    elif r == "trepar":
        nivel_4A1()
    else:
        nivel_4A2()


# ═══════════════════════════════════════════════════════════════
#  NIVEL 3A2 – Te escondiste → cueva
# ═══════════════════════════════════════════════════════════════
def nivel_3A2():
    print("""
Te metes detrás de un arbusto enorme 🌿. El oso olfatea el aire
pero no te encuentra. Luego descubres una cueva cercana 🕳️.

  ¿Entras a la cueva o esperas que amanezca afuera?
  [ENTRAR]   [ESPERAR]
""")
    r = preguntar(["entrar", "esperar"])

    if r == "entrar":
        nivel_4B()
    else:
        nivel_4C()


# ═══════════════════════════════════════════════════════════════
#  NIVEL 3A3 – Quedaste quieto → el oso se acerca
# ═══════════════════════════════════════════════════════════════
def nivel_3A3():
    print("""
Te congelas en el sitio 🧊. El oso se acerca lentamente…
te olfatea y, por suerte, decide ignorarte y se aleja 🐻💨.
A lo lejos ves luz: ¿una cabaña o el amanecer?

  [CABAÑA]   [AMANECER]
""")
    r = preguntar(["cabaña", "amanecer"])

    if r == "cabaña":
        nivel_4D()
    else:
        final_salvado("El sol sale y encuentras el camino a casa. ¡Sobreviviste! ☀️🏡")


# ═══════════════════════════════════════════════════════════════
#  NIVEL 3B1 – Seguiste el camino → la encrucijada
# ═══════════════════════════════════════════════════════════════
def nivel_3B1():
    print("""
Avanzas por el camino iluminado 🔦. Tras varios minutos llegas
a una encrucijada con tres señales borrosas:
  ← MONTAÑA   ↑ PUEBLO   → LAGO

  ¿Hacia dónde vas?
  [MONTAÑA]   [PUEBLO]   [LAGO]
""")
    r = preguntar(["montaña", "pueblo", "lago"])

    if r == "montaña":
        nivel_4E()
    elif r == "pueblo":
        final_salvado("Llegas al pueblo al amanecer. ¡La aventura terminó bien! 🏘️🎉")
    else:
        nivel_4F()


# ═══════════════════════════════════════════════════════════════
#  NIVEL 3B2 – Buscaste el ruido → encontraste algo
# ═══════════════════════════════════════════════════════════════
def nivel_3B2():
    print("""
Iluminas entre los árboles y descubres… ¡un zorro herido! 🦊
Parece asustado. Podrías ayudarlo o continuar tu camino.

  [AYUDAR al zorro]   [CONTINUAR]
""")
    r = preguntar(["ayudar", "continuar"])

    if r == "ayudar":
        nivel_4G()
    else:
        nivel_3B1()


# ═══════════════════════════════════════════════════════════════
#  NIVEL 4A1 – Trepaste el árbol → esperas al oso
# ═══════════════════════════════════════════════════════════════
def nivel_4A1():
    print("""
Trepas el árbol justo a tiempo 🌳. El oso ruge al pie del tronco
durante horas. Amanece y se va. Ahora estás atrapado arriba.

  ¿Bajas DESPACIO o esperas que llegue alguien?
  [BAJAR]   [ESPERAR]
""")
    r = preguntar(["bajar", "esperar"])

    if r == "bajar":
        final_salvado("Bajas sin problemas y encuentras la salida del bosque. ✅🌄")
    else:
        final_salvado("Unos leñadores te encuentran y te ayudan a bajar. ¡Estás salvo! 👷🎉")


# ═══════════════════════════════════════════════════════════════
#  NIVEL 4A2 – Gritaste → ¿alguien responde?
# ═══════════════════════════════════════════════════════════════
def nivel_4A2():
    print("""
Gritas con todas tus fuerzas. El oso se detiene, confundido 🐻❓.
A lo lejos una voz responde: "¡Aquí!" Ves luz de antorchas 🔦.

  ¿CORRES hacia la luz o esperas que lleguen a ti?
  [CORRER]   [ESPERAR]
""")
    r = preguntar(["correr", "esperar"])

    if r == "correr":
        final_salvado("Llegas al grupo de rescatistas. ¡Te salvan! 🚒🎊")
    else:
        final_salvado("El equipo de rescate llega a tiempo. ¡Estás a salvo! 🛡️✨")


# ═══════════════════════════════════════════════════════════════
#  NIVEL 4B – Entraste a la cueva → trampa o tesoro
# ═══════════════════════════════════════════════════════════════
def nivel_4B():
    print("""
Dentro de la cueva brilla algo en el suelo 💎. Parece un cofre.
Pero también hay marcas de garras en las paredes…

  ¿ABRES el cofre o SALES corriendo?
  [ABRIR]   [SALIR]
""")
    r = preguntar(["abrir", "salir"])

    if r == "abrir":
        print("""
Abres el cofre y dentro hay una brújula y una nota:
"Sigue el norte → camino al pueblo."
Usas la brújula y llegas sano y salvo 🧭🏘️.
""")
        final_salvado("¡Encontraste el tesoro de la supervivencia! 🎉")
    else:
        final_salvado("Sales de la cueva con cuidado y encuentras el amanecer. ☀️✅")


# ═══════════════════════════════════════════════════════════════
#  NIVEL 4C – Esperaste afuera → amaneció
# ═══════════════════════════════════════════════════════════════
def nivel_4C():
    print("""
Esperas pacientemente 🌙. El frío es intenso pero el oso nunca vuelve.
Con las primeras luces del día ves dos caminos: uno hacia arriba 
(una colina) y otro plano siguiendo el río.

  [COLINA]   [RÍO]
""")
    r = preguntar(["colina", "río"])

    if r == "colina":
        final_salvado("Desde la colina divisas el pueblo y llegas antes del mediodía. 🏔️🏘️")
    else:
        final_salvado("Siguiendo el río llegas a un puente y luego a la carretera. 🛣️✅")


# ═══════════════════════════════════════════════════════════════
#  NIVEL 4D – La cabaña → ¿habitada o abandonada?
# ═══════════════════════════════════════════════════════════════
def nivel_4D():
    print("""
Te acercas a la cabaña 🏚️. La puerta está entreabierta.
Adentro hay luz de velas y olor a comida 🕯️🍲.

  ¿LLAMAS a la puerta o ENTRAS directamente?
  [LLAMAR]   [ENTRAR]
""")
    r = preguntar(["llamar", "entrar"])

    if r == "llamar":
        final_salvado("Un anciano guardabosques abre y te da refugio hasta el alba. 👴🏡✅")
    else:
        print("Entras sin avisar y asustas al dueño que lanza una cacerola 🍳💥.")
        final_salvado("Tras el susto, él te ayuda a regresar al pueblo. ¡Estás bien! 😅✅")


# ═══════════════════════════════════════════════════════════════
#  NIVEL 4E – Montaña → tormenta
# ═══════════════════════════════════════════════════════════════
def nivel_4E():
    print("""
Subes la montaña ⛰️. A mitad del camino estalla una tormenta ⛈️.
Ves una cueva pequeña y un árbol robusto.

  ¿Te refugias en la CUEVA o bajo el ÁRBOL?
  [CUEVA]   [ÁRBOL]
""")
    r = preguntar(["cueva", "árbol"])

    if r == "cueva":
        final_salvado("La cueva te protege. Al parar la lluvia bajas y llegas al pueblo. ✅🏘️")
    else:
        print("Un rayo cae cerca del árbol 🌩️. Por suerte solo te asusta.")
        final_salvado("Corres a la cueva y luego desciensdes sano y salvo. 😅✅")


# ═══════════════════════════════════════════════════════════════
#  NIVEL 4F – Lago → balsa o nadar
# ═══════════════════════════════════════════════════════════════
def nivel_4F():
    print("""
Llegas al lago 🏞️. Al otro lado se ven las luces del pueblo.
Hay una balsa vieja amarrada. El agua está fría y oscura.

  ¿Usas la BALSA o intentas NADAR?
  [BALSA]   [NADAR]
""")
    r = preguntar(["balsa", "nadar"])

    if r == "balsa":
        final_salvado("La balsa aguanta el cruce. ¡Llegas al pueblo mojado pero vivo! 🛶🏘️")
    else:
        print("El agua está helada 🥶. A mitad del lago tus fuerzas flaquean…")
        final_salvado("Un pescador madrugador te rescata. ¡Gracias al cielo! 🎣✅")


# ═══════════════════════════════════════════════════════════════
#  NIVEL 4G – Ayudaste al zorro → recompensa inesperada
# ═══════════════════════════════════════════════════════════════
def nivel_4G():
    print("""
Vendes la pata del zorro con cuidado 🦊❤️. Parece agradecido.
De repente el zorro corre y tú, por instinto, lo sigues.

  ¿Le SIGUES o regresas al camino original?
  [SEGUIR]   [REGRESAR]
""")
    r = preguntar(["seguir", "regresar"])

    if r == "seguir":
        final_salvado("El zorro te guía directo a la salida del bosque. 🦊✨ ¡Increíble!")
    else:
        nivel_3B1()


# ═══════════════════════════════════════════════════════════════
#  FINALES
# ═══════════════════════════════════════════════════════════════
def final_salvado(mensaje):
    print("\n" + "🌟"*30)
    print(f"\n  ✅  FIN FELIZ\n  {mensaje}")
    print("\n" + "🌟"*30)
    reiniciar()


def final_ahogado():
    print("""
Intentas cruzar el río 🌊 pero la corriente es demasiado fuerte.
Luchas con todas tus fuerzas… pero el río gana.
""")
    print("💀  GAME OVER — El río te venció.")
    reiniciar()


def reiniciar():
    print("\n¿Quieres jugar de nuevo? [SÍ / NO]\n")
    r = preguntar(["sí", "si", "no"])
    if r in ["sí", "si"]:
        main()
    else:
        print("\n¡Gracias por jugar! Hasta la próxima aventura 👋🎮\n")
        sys.exit(0)


# ═══════════════════════════════════════════════════════════════
#  PUNTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════
def main():
    print("\n" + "█"*60)
    print("   🌲  AVENTURA EN EL BOSQUE OSCURO  🌲")
    print("   Escribe tu elección y presiona ENTER")
    print("█"*60)
    nivel_1()


if __name__ == "__main__":
    main()
