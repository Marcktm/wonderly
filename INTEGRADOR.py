# Juego de Multiplicaciones + Dibujo final con turtle
# Consola: solo se muestran las preguntas; al finalizar se dibuja la tortuga mosaico.

import random
import turtle

# ---------------------------------------------------------------------
# 1) CONFIGURACIÓN
# ---------------------------------------------------------------------
config = {
    "vidas_max": 2,        # errores permitidos
    "max_aciertos": 20,    # 20 aciertos = tortuga completa
    "min_factor": 2,
    "max_factor": 12
}

# ---------------------------------------------------------------------
# 2) ESTADO DEL JUGADOR
# ---------------------------------------------------------------------
estado = {
    "aciertos": 0,                     # cuántas respuestas correctas llevamos
    "vidas": config["vidas_max"],      # vidas disponibles
    "historial": []                    # lista de (a, b, respuesta, correcto_bool)
}

# ---------------------------------------------------------------------
# 3) LÓGICA DEL JUEGO
# ---------------------------------------------------------------------
def preguntar():
    """
    Hace UNA pregunta de multiplicación:
      - Si el jugador ingresa 'q', devuelve True (salió).
      - Si ingresa un número, actualiza 'aciertos' o 'vidas' y guarda en 'historial'.
    NOTA: Conversión directa a int (se asume que el alumno ingresa números).
    """
    a = random.randint(config["min_factor"], config["max_factor"])
    b = random.randint(config["min_factor"], config["max_factor"])

    # Pregunta por consola. Solo mostramos la pregunta (sin prints de feedback).
    entrada = input(f"¿Cuánto es {a} x {b}? (q para salir): ")

    # Opción de salida inmediata
    if entrada == "q":
        estado["vidas"] = 0
        estado["historial"].append((a, b, "q", False))
        return True  # salió del juego

    # Conversión directa a entero (sin validaciones adicionales)
    respuesta = int(entrada)

    # Chequeo correcto/incorrecto y actualización del estado
    correcto = (respuesta == a * b)
    if correcto:
        estado["aciertos"] += 1
    else:
        estado["vidas"] -= 1

    # Guardamos esta ronda en el historial
    estado["historial"].append((a, b, respuesta, correcto))
    return False  # sigue el juego

def jugar():
    """
    Bucle principal del juego:
      - Finaliza al llegar a 20 aciertos, quedarse sin vidas o salir con 'q'.
      - El primer mensaje se muestra dentro del PRIMER input.
    """
    inicio = input(
        "¡Hola! Bienvenido/a al juego de multiplicaciones.\n"
        "- Tenés 2 vidas (dos errores posibles).\n"
        "- Con 20 aciertos, se dibuja la tortuga completa.\n"
        "- Podés salir en cualquier momento con 'q'.\n\n"
        "ENTER para empezar (o 'q' para salir): "
    )

    if inicio == "q":
        estado["vidas"] = 0
        return

    # Repetimos preguntas hasta cumplir una condición de corte
    while estado["vidas"] > 0 and estado["aciertos"] < config["max_aciertos"]:
        salio = preguntar()
        if salio:
            break

# ---------------------------------------------------------------------
# 4) DIBUJO FINAL (turtle) SEGÚN PROGRESO
# ---------------------------------------------------------------------
CELDA = 20  # tamaño de cada cuadrito (px)

# 20 posiciones (centros de celdas) que forman la tortuga
pos_celdas = [
    # y = 40
    (-20,  40), (0,  40), (20,  40),
    # y = 20
    (-40,  20), (-20, 20), (0, 20), (20, 20), (40, 20),
    # y = 0
    (-40,   0), (-20,  0), (0,  0), (20,  0), (40,  0),
    # y = -20
    (-40, -20), (-20,-20), (0, -20), (20, -20),
    # cabeza
    (60,   20),
    # patas traseras
    (-40, -40), (40, -40)
]

# Paleta simple (se alterna por posición)
colores = ["#2e7d32", "#43a047", "#66bb6a", "#81c784"]

def dibujar_celda(t, x, y):
    """Dibuja un cuadrado centrado en (x, y) del color correspondiente."""
    color = colores[(x + y) % len(colores)]
    t.color(color)
    t.fillcolor(color)

    t.penup()
    t.goto(x - CELDA/2, y + CELDA/2)  # esquina superior izquierda
    t.pendown()
    t.begin_fill()
    for _ in range(4):
        t.forward(CELDA)
        t.right(90)
    t.end_fill()
    t.penup()

def dibujar_tortuga_por_progreso(aciertos):
    """
    Dibuja tantas celdas como aciertos (0..20) y muestra un marco y un título.
    Este dibujo ocurre AL FINAL, después del loop de preguntas por consola.
    """
    pinta = turtle.Turtle(visible=False); pinta.speed(0)
    marco = turtle.Turtle(visible=False); marco.speed(0)
    titulo = turtle.Turtle(visible=False); titulo.speed(0)

    turtle.tracer(False)  # dibujar rápido (se muestra todo junto al final)

    # Marco del área
    marco.color("#4caf50")
    marco.penup(); marco.goto(-160, -160); marco.pendown()
    for _ in range(4):
        marco.forward(320); marco.left(90)
    marco.penup()

    # Título y progreso
    titulo.penup()
    titulo.goto(0, 170)
    titulo.write("Obra de arte de la tortuga (progreso final)",
                 align="center", font=("Arial", 14, "bold"))
    titulo.goto(0, 145)
    titulo.write(f"Aciertos: {aciertos} / {config['max_aciertos']}",
                 align="center", font=("Arial", 11, "normal"))

    # Dibujar tantas celdas como aciertos obtuvo el jugador
    to_draw = min(aciertos, len(pos_celdas))
    for i in range(to_draw):
        x, y = pos_celdas[i]
        dibujar_celda(pinta, x, y)

    turtle.tracer(True)

# ---------------------------------------------------------------------
# 5) MAIN
# ---------------------------------------------------------------------
def main():
    jugar()  # solo preguntas en consola
    dibujar_tortuga_por_progreso(estado["aciertos"])  # dibujo final
    turtle.done()

main()
