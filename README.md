# Guion de Ly — “La Obra de la Tortuga” 🐢

**Ly**: ¡Hola, equipo! Hoy vamos a programar un juego para practicar multiplicaciones y, de paso, transformar respuestas correctas en arte pixelado con turtle.
Pensá en el juego como un rompecabezas: 20 piezas forman la tortuga. Por cada acierto, aparece una pieza; si te quedás sin vidas, dibujamos hasta donde llegaste.
Vamos sección por sección, igual que en los proyectos anteriores. 

### 1) Importaciones

**Ly**: Empezamos importando dos módulos:

* random para generar factores al azar,

* turtle para dibujar la obra cuando termine el juego.

Es como traer las “cajas de herramientas” antes de construir.

```python
import random
import turtle
```

### 2) Configuración del juego (diccionario)

**Ly**: Armamos un diccionario config con las reglas. Acá definimos cuántas vidas tenemos, cuántos aciertos completan la tortuga y el rango de las tablas a practicar.
Es como el reglamento del juego: todo en un solo lugar, fácil de ajustar.

```python
config = {
    "vidas_max": 2,        # errores permitidos
    "max_aciertos": 20,    # 20 aciertos = tortuga completa
    "min_factor": 2,
    "max_factor": 12
}
```

### 3) Estado del jugador (diccionario)
**Ly**: Otro diccionario estado registra cómo va la partida: aciertos, vidas y un historial con cada intento.
Pensalo como tu tablero de puntajes.

```python
estado = {
    "aciertos": 0,                     # cuántas respuestas correctas llevamos
    "vidas": config["vidas_max"],      # vidas disponibles
    "historial": []                    # lista de (a, b, respuesta, correcto_bool)
}
```

### 4) La ronda de preguntas — función preguntar()

**Ly**: Esta función hace una pregunta. Si escribís q, salís. Si ingresás un número, lo comparamos con el resultado.
Notá que convertimos directamente la entrada a int: acá asumimos que los jugadores escribirán números (¡es un acuerdo de clase!).
Analógicamente: el juego es como un semáforo:

* Verde (acierto) → sumás una pieza de la tortuga.

* Rojo (error) → perdés 1 vida.

```python
def preguntar():
    """
    Hace UNA pregunta de multiplicación:
      - Si el jugador ingresa 'q', devuelve True (salió).
      - Si ingresa un número, actualiza 'aciertos' o 'vidas' y guarda en 'historial'.
    NOTA: Conversión directa a int (se asume que el alumno ingresa números).
    """
    a = random.randint(config["min_factor"], config["max_factor"])
    b = random.randint(config["min_factor"], config["max_factor"])

    # Pregunta por consola (sin mensajes extra; el editor web a veces los “esconde” hasta el final).
    entrada = input(f"¿Cuánto es {a} x {b}? (q para salir): ")

    # Salida voluntaria
    if entrada == "q":
        estado["vidas"] = 0
        estado["historial"].append((a, b, "q", False))
        return True

    # Conversión directa a entero (acá suponemos entrada numérica)
    respuesta = int(entrada)

    # Chequeo y actualización del estado
    correcto = (respuesta == a * b)
    if correcto:
        estado["aciertos"] += 1
    else:
        estado["vidas"] -= 1

    estado["historial"].append((a, b, respuesta, correcto))
    return False
```

### 5) Bucle principal — función `jugar()`

**Ly**: El juego arranca con un input de bienvenida (así evitamos problemas de impresión en editores web).
Después corre un bucle: seguimos preguntando mientras tengamos vidas y hasta llegar a 20 aciertos.
Si ponés `"q"`, cortamos inmediatamente.

```python
def jugar():
    """
    Bucle principal:
      - Termina al llegar a 20 aciertos, quedarse sin vidas o salir con 'q'.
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

    while estado["vidas"] > 0 and estado["aciertos"] < config["max_aciertos"]:
        salio = preguntar()
        if salio:
            break
```

### 6) Preparar el `“mosaico”` — constantes y posiciones

**Ly**: La tortuga está hecha de 20 celdas (cuadritos). Cada acierto desbloquea una celda.
Acá definimos el tamaño de cada celda y una lista de coordenadas para dibujarlas en orden.
Es como tener un mapa del tesoro: cada punto es un pedacito del dibujo.

```python
CELDA = 20  # tamaño del cuadrito (px)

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
```
### 7) Una celda a la vez — función `dibujar_celda(...)`

**Ly**: Esta función dibuja un cuadrado centrado en `(x, y)`.
La usamos en un `for` para pintar tantas celdas como aciertos tengas.

```python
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
```
### 8) Mostrar el resultado — función `dibujar_tortuga_por_progreso(...)`

**Ly**: Al final de la partida, dibujamos un marco, un título y `n` celdas (según tus aciertos).
Tip de diseño: usamos `turtle.tracer(False)` para dibujar rapidísimo y mostrar todo junto.

```python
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
```

### 9) Punto de entrada — `main()`

Ly: Por último, llamamos a `jugar()` y dibujamos el progreso.
¡Listo! El juego corre en consola y el dibujo aparece al final.

```python
def main():
    jugar()  # solo preguntas en consola
    dibujar_tortuga_por_progreso(estado["aciertos"])  # dibujo final
    turtle.done()

main()
```
---
## Cierre y consigna libre

**Ly** (sonrisa): ¡Gran trabajo! En este proyecto combinamos `bucles, funciones, listas, diccionarios, condicionales y azar` para crear un juego con objetivo y recompensa visual. Ese es el poder de programar: `pensamiento lógico + creatividad`.

**Ly** (consigna libre): esta es una versión sólida y funcional… ¡pero podés personalizarla! Cambiá colores, posiciones, el tamaño de las celdas, o inventá otra “obra de arte” que se desbloquee. La idea general es: `responder multiplicaciones y completar un dibujo con tu progreso.`
¿Qué otra figura te gustaría revelar con 20 piezas? 🎨