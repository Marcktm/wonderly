# Guion de Ly — “La Obra de la Tortuga” 🐢

## Parte 1 — El juego por consola (vidas, aciertos e interacción)

### Escena 1 – Presentación

Ly: ¡Hola, equipo! Hoy vamos a programar un juego para practicar multiplicaciones y, de paso, transformar respuestas correctas en arte pixelado con turtle. Pensá en el juego como un rompecabezas: 20 piezas forman la tortuga. Por cada acierto, aparece una pieza; si te quedás sin vidas, dibujamos hasta donde llegaste. Vamos sección por sección, igual que en los proyectos anteriores.


`En pantalla: Título “Parte 1: Juego por consola”.`

### Escena 2 – Configuración del juego

Ly: Empecemos definiendo las reglas del juego. Tendremos vidas máximas, un objetivo de aciertos y un rango de factores para las multiplicaciones todo eso dentro de un 
`diccionario`...¿recuerdan?, no se olviden de importar las librerias chicos `random`y `turtle`.

`En pantalla (código): Diccionario config con:`

```python
import random
import turtle

config = {
    "vidas_max": 2,
    "max_aciertos": 20,
    "min_factor": 2,
    "max_factor": 12,
}
```

### Escena 3 – Estado del jugador

Ly: Para saber cuantos aciertos llevamos y cuantas vidas le quedan al jugador guartamos los calores en un diccionario llamado `estado`: aciertos y vidas.

`En pantalla (código): estado = {"aciertos": 0, "vidas": config["vidas_max"]}`

```python
estado = {
    "aciertos": 0,
    "vidas": config["vidas_max"],
}
```
### Escena 4 – Mensajes finales motivacionales

Ly: Al final, daremos un mensaje motivacional según el desempeño:

* Menos de 5 aciertos: “Vas por buen camino…”
* 5 a 9 aciertos: “¡Muy bien! Vas aprendiendo paso a paso…”
* 10 a 19 aciertos: “¡Excelente! Ya estás muy cerca…”
* 20 aciertos: “¡Felicidades! Alcanzaste la meta…”
* Tambien agregaremos el mensaje de salida del juego del menu principal por que si bien no empezariamos a jugar sigue siendo un mensaje de salida.

`En pantalla: Lista mensajesFinDelJuego con los cinco (5) textos.`

```python
mensajesFinDelJuego = [
    "Saliste del juego.",
    "Vas por buen camino, sigue repasando y jugando, ¡cada intento te hace más fuerte!",
    "¡Muy bien! Vas aprendiendo paso a paso, sigue jugando y verás cómo cada vez te sale mejor.",
    "¡Excelente! Ya estás muy cerca, tienes madera de experto, no te detengas.",
    "¡Felicidades! Alcanzaste la meta y completaste la tortuga, eres un verdadero maestro de las matemáticas."
]
```

### Escena 5 – Haciendo preguntas con random

Ly: Ahora sí, la función que hace UNA pregunta de multiplicación. Elegimos dos números al azar con `random.randint`, pedimos la respuesta y:

* Si el jugador escribe `"q"`, sale del juego.

* Si responde bien, suma aciertos; si se equivoca, pierde una vida.

En pantalla (código): preguntar() con:

* a = random.randint(min_factor, max_factor)

* b = random.randint(min_factor, max_factor)

* entrada = input("¿Cuánto es a x b? (q para salir): ")

* Actualización de estado["aciertos"] o estado["vidas"].

`En pantalla: Funcion Preguntar`

```python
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
```

### Escena 6 – El bucle principal del juego

Ly: Para encadenar preguntas, usamos un bucle. Aquí hay un detalle elegante: usamos while True con una condición de corte interna. El juego se detiene cuando:

* vidas == 0 (se quedó sin oportunidades),

* aciertos == max_aciertos (¡meta alcanzada!), o

* el jugador escribió q en preguntar().

En pantalla (código): jugar():

* Muestra el mensaje de bienvenida y el primer input (“ENTER para empezar o ‘q’ para salir”).

* Si sale en el primer prompt, imprime “Saliste del juego.” y no empieza.

* Si empieza, entra al while True, consulta la condición (vidas > 0 y aciertos < max_aciertos) y llama a preguntar().

* Si preguntar() devuelve salida, se hace break.

`En pantalla: Funcion Preguntar`

```python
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
```
#### Escena 7 – `main()`: el director de la orquesta

Ly (clara y enérgica): Ahora te presento a main(), el director del juego. Su trabajo es coordinar todo lo que ya construimos:

* Llama a jugar() para manejar las preguntas y el conteo de vidas y aciertos.

* Mantiene la ventana abierta con turtle.done().

* Imprime el mensaje motivacional con mensaje_final(aciertos).

`En pantalla: Consola simulada con 2–3 preguntas y una salida con q.`

```python
# ---------------------------------------------------------------------
# 7) MAIN
# ---------------------------------------------------------------------
def main():
    # Orquesta el flujo:
    # 1) Ejecuta el juego (preguntas).
    # 2) Muestra el mensaje motivacional según los aciertos finales.
    # Nota:
    # - Si el alumno sale en el primer prompt, 'jugar()' ya imprime el mensaje
    #   de salida temprana y aquí no se dibuja nada.
    empezo = jugar()
    if empezo:
        # Dibujo final acorde a los aciertos logrados
        #dibujar_tortuga_por_progreso(estado["aciertos"])

        # Mantener la ventana de Turtle abierta hasta que el usuario la cierre
        #turtle.done()

        # Mensaje motivacional acorde al desempeño final
        print(mensaje_final(estado["aciertos"]))

# Punto de entrada del programa
main()
```
## Parte 2 — La interfaz gráfica con turtle (dibujo por progreso)

### Escena 8 – Transición

Ly (entusiasta): ¡Ahora haremos que nuestro juego cobre vida! Cuando el jugador termina, dibujaremos un mosaico para la obra de la tortuga que se completa con los aciertos.

`En pantalla: Título “Parte 2: Dibujo con turtle”.`

Ly: Cada “píxel grande” de la tortuga será una celda cuadrada de tamaño fijo. Definimos:

* `CELDA = 20` (cada cuadrito mide 20×20).

* `pos_celdas`: una lista de coordenadas (x, y) que representan el centro de cada cuadrado del mosaico. El orden de esta lista es el orden en que se irán pintando las celdas (primero las 3 de arriba, luego la fila siguiente, etc.).

`En pantalla (código): CELDA = 20 y la lista pos_celdas (20 posiciones).`

```python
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

```

### Escena 9 – Dibujar una celda (versión con intro breve)

Ly (breve y didáctica):
Antes de pintar, elegimos un `color` de una `paleta`. Los colores están escritos en `hexadecimal` (por ejemplo #66bb6a). Piensa en el hex como un “código secreto” que dice cuánto rojo, verde y azul tiene un color: `#RRGGBB` (dos dígitos para R, dos para G y dos para B). Usamos hex porque:

* Permite colores exactos y consistentes en cualquier computadora.

* Son fáciles de copiar y compartir.

* Podemos crear una paleta que combine bien y se vea alegre.

Ly: Para pintar una celda:

* Elegimos un color de la paleta (colores).

* Movemos la tortuga a la esquina superior izquierda del cuadrado (partiendo del centro).

* Dibujamos 4 lados de longitud CELDA y rellenamos.

Ly: Usamos for _ in range(4): porque el cuadrado tiene cuatro lados y no necesitamos la variable de control. El guion bajo (_) dice: “repite 4 veces, sin usar el índice”.

`En pantalla: Paleta de colores y función dibujar_celda`

```python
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
```
### Escena 11 — Pintar por progreso (versión completa y paso a paso)

Ly (enérgica y clara):
Esta función es la que arma la escena completa cuando termina el juego. Vamos a verla por partes: primero preparamos los “pinceles”, luego dibujamos el marco, escribimos los títulos y, por último, pintamos las celdas según los aciertos.

Ly: Preparar los “pinceles” 

Ly: Creamos tres tortugas: una para pintar celdas (pinta), otra para el marco (marco) y otra para los títulos (titulo). Las ponemos invisibles y en velocidad alta para que el dibujo sea fluido.

`En pantalla (código):`

```python

def dibujar_tortuga_por_progreso(aciertos):
    # Trazadores invisibles y rápidos
    pinta = turtle.Turtle(visible=False); pinta.speed(0)
    marco = turtle.Turtle(visible=False); marco.speed(0)
    titulo = turtle.Turtle(visible=False); titulo.speed(0)

```

Ly: ahora vamos a dibujar el marco de la escena

Ly: El marco es un cuadrado de 320×320 centrado en (0,0). Por eso colocamos la tortuga en la esquina inferior izquierda (-160, -160) (160 es la mitad de 320) y trazamos 4 lados.
Nota rápida: Usamos for _ in range(4): porque el cuadrado tiene cuatro lados y no necesitamos el índice; el guion bajo (_) dice “repite 4 veces, sin usar la variable”.

`En pantalla (código):`
```python
    # --- Marco ---
    marco.color("#4caf50")
    marco.penup(); marco.goto(-160, -160); marco.pendown()
    for _ in range(4):
        marco.forward(320)   # lado de 320 px
        marco.left(90)       # giro para el siguiente lado

```
Ly: ahora vamos a escribir títulos y mostrar el progreso

Ly: Encima del marco escribimos un título y, debajo, el contador de aciertos.
El parámetro font=("Arial", 14, "bold") significa: familia, tamaño, estilo.
Con align="center" centramos el texto respecto a la posición de la tortuga.

`En pantalla (código):`

```python
    # --- Títulos ---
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
```

Ly: Aquí está la lógica clave. Calculamos cuántas celdas sí debemos pintar con:
`to_draw = min(aciertos, len(pos_celdas)).`
Esto evita intentar dibujar más celdas de las que existen y previene errores.

Luego recorremos `range(to_draw)` y, para cada índice, buscamos la posición `(x, y)` en `pos_celdas[i]`. Llamamos a `dibujar_celda(pinta, x, y)` que estuvimos programando hace unos minutos.

`En pantalla (código):`

```python

    # --- Pintar por progreso ---
    # Usamos min(...) para no pasarnos si aciertos > cantidad de celdas
    to_draw = min(aciertos, len(pos_celdas))
    for i in range(to_draw):
        x, y = pos_celdas[i]          # pos_celdas define el ORDEN del “revelado”
        dibujar_celda(pinta, x, y)    # pinta un cuadrado centrado en (x, y)
```

Ly: 

* Si el jugador hizo 7 aciertos, verás 7 celdas dibujadas.

* Con 20 aciertos, ¡la tortuga se completa!

Ly:
¡Listo! Ya programamos a la tortuga dibujado su obra de arte.

* Pinceles listos e invisibles,

* Marco para encuadrar,

* Títulos para informar,

* y pintado por progreso usando el orden de pos_celdas.
Así unimos la lógica del juego con un resultado visual divertido en nuestra funcion `main()`.

```python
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
```

### Cierre — Ly

Ly (cálida y motivadora):
¡Chicos, excelente trabajo! Hoy les dimos el paso a paso y las indicaciones para que tengan la estructura de cómo armar el código: primero el juego por consola, y luego el dibujo por progreso con turtle.

Ly (desafío final):
Ahora les toca a ustedes: esperamos su proyecto propio y creativo, con su estilo y sus ideas. Cambien colores, posiciones, mensajes… ¡sorpréndannos!

Ly (invitación a mostrar lo aprendido):
Recuerden: lo importante es explorar, probar y aprender creando.
¡Nos vemos en el próximo desafío!