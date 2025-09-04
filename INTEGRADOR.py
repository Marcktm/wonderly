import random
import turtle

# ---------------------------------------------------------------------
# 1) CONFIGURACIÓN
# ---------------------------------------------------------------------
# Parámetros generales del juego:
# - vidas_max: cuántos errores puede cometer el jugador antes de terminar.
# - max_aciertos: a cuántos aciertos se completa la figura (20 = tortuga completa).
# - min_factor y max_factor: rango de números para generar las multiplicaciones.
config = {
    "vidas_max": 2,
    "max_aciertos": 20,
    "min_factor": 2,
    "max_factor": 12,
}

# ---------------------------------------------------------------------
# 2) ESTADO DEL JUGADOR
# ---------------------------------------------------------------------
# Estructura mínima para llevar el progreso durante la partida:
# - aciertos: cantidad de respuestas correctas acumuladas.
# - vidas: vidas restantes (empieza con el máximo definido en config).
estado = {
    "aciertos": 0,
    "vidas": config["vidas_max"],
}

# ---------------------------------------------------------------------
# 3) MENSAJES AL TERMINAR DE JUGAR
# ---------------------------------------------------------------------
# Lista de mensajes para distintos finales:
# [0] Salida temprana (el alumno eligió "q" en el primer prompt).
# [1] < 5 aciertos
# [2] 5..9 aciertos
# [3] 10..19 aciertos
# [4] 20 aciertos (máximo)
mensajesFinDelJuego = [
    "Saliste del juego.",
    "Vas por buen camino, sigue repasando y jugando, ¡cada intento te hace más fuerte!",
    "¡Muy bien! Vas aprendiendo paso a paso, sigue jugando y verás cómo cada vez te sale mejor.",
    "¡Excelente! Ya estás muy cerca, tienes madera de experto, no te detengas.",
    "¡Felicidades! Alcanzaste la meta y completaste la tortuga, eres un verdadero maestro de las matemáticas."
]

# ---------------------------------------------------------------------
# 4) LÓGICA DEL JUEGO
# ---------------------------------------------------------------------
def preguntar():
    # Realiza UNA pregunta de multiplicación.
    # Retorna True si el jugador escribe 'q' (para salir) y False si continúa.
    # Notas:
    # - Se asume que el alumno ingresa números válidos cuando no usa 'q'.
    # - Si ingresa un número, se verifica y se actualiza el estado (aciertos/vidas).

    # Elegimos dos números al azar dentro del rango configurado
    a = random.randint(config["min_factor"], config["max_factor"])
    b = random.randint(config["min_factor"], config["max_factor"])

    # Mostramos la pregunta y pedimos respuesta por consola
    entrada = input(f"¿Cuánto es {a} x {b}? (q para salir): ")

    # Si el alumno decide salir, marcamos vidas en 0 para cortar el juego afuera
    if entrada == "q":
        estado["vidas"] = 0
        return True  # Señal de salida

    # Convertimos la entrada a entero (asumimos dato válido)
    respuesta = int(entrada)

    # Verificamos si la respuesta es correcta
    correcto = (respuesta == a * b)
    if correcto:
        estado["aciertos"] += 1   # suma un acierto
    else:
        estado["vidas"] -= 1      # pierde una vida

    return False  # sigue el juego (no se pidió salir)

def jugar():
    # Maneja el flujo principal del juego (preguntas sucesivas).
    # Retorna:
    # - False si el alumno sale en el PRIMER prompt (no empieza a jugar).
    # - True si llega a iniciar el juego (aunque luego salga o pierda).

    # Mensaje inicial: explica las reglas y ofrece salir con 'q'
    inicio = input(
        "¡Hola! Bienvenido/a al juego de multiplicaciones.\n"
        "- Tenés 2 vidas (dos errores posibles).\n"
        "- Con 20 aciertos, se dibuja la tortuga completa.\n"
        "- Podés salir en cualquier momento con 'q'.\n\n"
        "ENTER para empezar (o 'q' para salir): "
    )

    # Si el alumno elige salir en el arranque, no empieza el juego ni se dibuja nada
    if inicio == "q":
        print(mensajesFinDelJuego[0])
        estado["vidas"] = 0
        return False  # NO empezó

    # Núcleo infinito con condición de corte interna:
    # - Se corta si se quedan sin vidas.
    # - Se corta si alcanzan los aciertos máximos.
    # - También se corta si el alumno escribe 'q' en una pregunta (señal "salio").
    while True:
        # Condición de salida por estado del juego (vidas/aciertos)
        if not (estado["vidas"] > 0 and estado["aciertos"] < config["max_aciertos"]):
            break

        # Hacemos una pregunta; si devuelve True, el alumno pidió salir con 'q'
        salio = preguntar()
        if salio:
            break

    return True  # SÍ empezó (aunque haya salido o perdido después)

# ---------------------------------------------------------------------
# 5) Mensajes de progreso (según aciertos finales)
# ---------------------------------------------------------------------
def mensaje_final(aciertos):
    # Devuelve el mensaje motivacional apropiado de acuerdo
    # a la cantidad de aciertos alcanzados por el alumno.
    # Rangos:
    # - < 5      -> mensajesFinDelJuego[1]
    # - 5..9     -> mensajesFinDelJuego[2]
    # - 10..19   -> mensajesFinDelJuego[3]
    # - 20       -> mensajesFinDelJuego[4]
    if aciertos < 5:
        return mensajesFinDelJuego[1]
    elif aciertos < 10:
        return mensajesFinDelJuego[2]
    elif aciertos < 20:
        return mensajesFinDelJuego[3]
    else:
        return mensajesFinDelJuego[4]

# ---------------------------------------------------------------------
# 6) DIBUJO FINAL (turtle) SEGÚN PROGRESO
# ---------------------------------------------------------------------
# Cada "CELDA" es un cuadrado (tipo píxel grande). Aquí mide 20x20.
# Las posiciones en 'pos_celdas' están pensadas para que encajen exacto con CELDA=20.
CELDA = 20

# Lista de centros (x, y) de cada celda que forma la figura.
# El ORDEN de esta lista es el orden en que se revelan los píxeles a medida que suben los aciertos.
pos_celdas = [
    (-20,  40), (0,  40), (20,  40),
    (-40,  20), (-20, 20), (0, 20), (20, 20), (40, 20),
    (-40,   0), (-20,  0), (0,  0), (20,  0), (40,  0),
    (-40, -20), (-20,-20), (0, -20), (20, -20),
    (60,   20),
    (-40, -40), (40, -40)
]

# Paleta de colores para dar un efecto de mosaico.
# Se alterna con una regla simple basada en (x + y).
colores = ["#2e7d32", "#43a047", "#66bb6a", "#81c784"]

def dibujar_celda(t, x, y):
    # Dibuja un cuadrado relleno de tamaño CELDA x CELDA, centrado en (x, y).
    # Pasos:
    # 1) Elegir color según una regla simple.
    # 2) Mover la tortuga a la esquina superior izquierda del cuadrado.
    # 3) Dibujar y rellenar los 4 lados con giros de 90°.

    # Selección de color: usa (x + y) para alternar índices de la paleta
    color = colores[(x + y) % len(colores)]
    t.color(color)
    t.fillcolor(color)

    # Nos posicionamos en la esquina superior izquierda del cuadrado
    t.penup()
    t.goto(x - CELDA/2, y + CELDA/2)
    t.pendown()

    # Trazamos el cuadrado y lo rellenamos
    t.begin_fill()
    for _ in range(4):
        t.forward(CELDA)
        t.right(90)
    t.end_fill()

    t.penup()  # levantamos el lápiz para no trazar líneas al movernos a la próxima celda

def dibujar_tortuga_por_progreso(aciertos):
    # Dibuja:
    # - Un marco cuadrado de 320x320 como "escenario".
    # - Un título con el progreso.
    # - Tantas celdas como aciertos (limitado al total disponible).

    # Trazadores invisibles y rápidos para no ver el puntero moviéndose
    pinta = turtle.Turtle(visible=False); pinta.speed(0)
    marco = turtle.Turtle(visible=False); marco.speed(0)
    titulo = turtle.Turtle(visible=False); titulo.speed(0)

    # 1) Marco: un cuadrado de 320 de lado (encuadra la figura)
    marco.color("#4caf50")
    marco.penup(); marco.goto(-160, -160); marco.pendown()

    # Repetimos 4 lados: avanzar 320 y girar 90° para cerrar el marco
    for _ in range(4):
        marco.forward(320)
        marco.left(90)


    # 2) Títulos (texto en la parte superior)
    titulo.penup()
    titulo.goto(0, 170)
    titulo.write(
        "Obra de arte de la tortuga (progreso final)",
        align="center",
        font=("Arial", 14, "bold")
    )
    titulo.goto(0, 145)
    titulo.write(
        f"Aciertos: {aciertos} / {config['max_aciertos']}",
        align="center",
        font=("Arial", 11, "normal")
    )

    # 3) Pintar celdas según aciertos.
    #    Usamos min(...) para no pasar el límite si aciertos > cantidad de celdas.
    to_draw = min(aciertos, len(pos_celdas))
    for i in range(to_draw):
        x, y = pos_celdas[i]
        dibujar_celda(pinta, x, y)

# ---------------------------------------------------------------------
# 7) MAIN
# ---------------------------------------------------------------------
def main():
    # Orquesta el flujo:
    # 1) Ejecuta el juego (preguntas).
    # 2) Si se jugó, dibuja el progreso con Turtle.
    # 3) Muestra el mensaje motivacional según los aciertos finales.
    # Nota:
    # - Si el alumno sale en el primer prompt, 'jugar()' ya imprime el mensaje
    #   de salida temprana y aquí no se dibuja nada.
    empezo = jugar()
    if empezo:
        # Dibujo final acorde a los aciertos logrados
        dibujar_tortuga_por_progreso(estado["aciertos"])

        # Mantener la ventana de Turtle abierta hasta que el usuario la cierre
        turtle.done()

        # Mensaje motivacional acorde al desempeño final
        print(mensaje_final(estado["aciertos"]))

# Punto de entrada del programa
main()
