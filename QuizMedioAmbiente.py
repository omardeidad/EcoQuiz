import tkinter as tk
import os
from PIL import Image, ImageTk

ventana = tk.Tk()
ventana.title("EcoQuiz")

ancho = ventana.winfo_screenwidth()
alto = ventana.winfo_screenheight()

ventana.geometry(f"{ancho}x{alto}+0+0")
ventana.configure(bg="#FFF2B8")

FONDO = "#FFF2B8"
AZUL = "#459FEA"
VERDE = "#48B979"
ROSA = "#ED91E9"
TURQUESA = "#8AF5E9"
TEXTO = "#493B54"
BLANCO = "#FFFDF4"
ROSA_CLARO = "#F9D4E8"

CARPETA_IMAGENES = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "imagenes"
)

imagenes_tk = {}

numero_pregunta = 0
puntos = 0

def cargar_imagen(nombre, ancho, alto):
    ruta = os.path.join(CARPETA_IMAGENES, nombre)
    imagen = Image.open(ruta).convert("RGBA")
    imagen.thumbnail((ancho, alto), Image.Resampling.LANCZOS)
    return ImageTk.PhotoImage(imagen)

def limpiar_pantalla():
    for elemento in ventana.winfo_children():
        elemento.destroy()
    imagenes_tk.clear()

def crear_fondo():
    canvas = tk.Canvas(
        ventana,
        bg=FONDO,
        highlightthickness=0
    )
    canvas.place(relwidth=1, relheight=1)

    def decorar(event=None):
        canvas.delete("decoracion")

        w = canvas.winfo_width()
        h = canvas.winfo_height()

        canvas.create_line(
            0, 0, w * 0.08, 0, w * 0.04, h * 0.12,
            fill="#F5B4D5",
            width=16,
            smooth=True,
            tags="decoracion"
        )

        canvas.create_line(
            0, h * 0.02, w * 0.06, h * 0.04,
            w * 0.02, h * 0.20,
            fill="#49B8F0",
            width=5,
            smooth=True,
            tags="decoracion"
        )

        canvas.create_line(
            w, 0, w * 0.92, 0, w * 0.96, h * 0.12,
            fill="#F5B4D5",
            width=16,
            smooth=True,
            tags="decoracion"
        )

        canvas.create_line(
            w, h * 0.02, w * 0.94, h * 0.04,
            w * 0.98, h * 0.20,
            fill="#49B8F0",
            width=5,
            smooth=True,
            tags="decoracion"
        )

        canvas.create_line(
            0, h, w * 0.10, h, w * 0.05, h * 0.88,
            fill="#F5B4D5",
            width=16,
            smooth=True,
            tags="decoracion"
        )

        canvas.create_line(
            0, h * 0.95, w * 0.06, h * 0.92,
            w * 0.02, h * 0.80,
            fill="#49B8F0",
            width=5,
            smooth=True,
            tags="decoracion"
        )

        canvas.create_line(
            w, h, w * 0.90, h, w * 0.95, h * 0.88,
            fill="#F5B4D5",
            width=16,
            smooth=True,
            tags="decoracion"
        )

        canvas.create_line(
            w, h * 0.95, w * 0.94, h * 0.92,
            w * 0.98, h * 0.80,
            fill="#49B8F0",
            width=5,
            smooth=True,
            tags="decoracion"
        )

    canvas.bind("<Configure>", decorar)
    return canvas

def crear_contenedor():
    contenedor = tk.Frame(
        ventana,
        bg=FONDO
    )

    contenedor.place(
        relx=0.5,
        rely=0.5,
        anchor="center",
        relwidth=0.82,
        relheight=0.88
    )

    return contenedor

def crear_titulo(contenedor, texto, tamano=30, color=AZUL):
    tk.Label(
        contenedor,
        text=texto,
        font=("Arial Rounded MT Bold", tamano, "bold"),
        fg=color,
        bg=FONDO,
        wraplength=950,
        justify="center"
    ).pack(pady=12)

def crear_boton(contenedor, texto, comando, ancho=35):
    boton = tk.Button(
        contenedor,
        text=texto,
        font=("Arial Rounded MT Bold", 15, "bold"),
        bg=ROSA,
        fg=TURQUESA,
        activebackground="#D978D5",
        activeforeground=BLANCO,
        relief="flat",
        bd=0,
        cursor="hand2",
        width=ancho,
        command=comando
    )

    boton.pack(pady=8, ipady=6)
    return boton

def crear_tarjeta(contenedor, texto, tamano=17, color=TEXTO):
    tarjeta = tk.Frame(
        contenedor,
        bg=BLANCO,
        highlightbackground=ROSA_CLARO,
        highlightthickness=2
    )

    tarjeta.pack(fill="x", padx=15, pady=10)

    tk.Label(
        tarjeta,
        text=texto,
        font=("Arial", tamano, "bold"),
        fg=color,
        bg=BLANCO,
        wraplength=950,
        justify="center",
        padx=15,
        pady=15
    ).pack(fill="x")

    return tarjeta

def mostrar_inicio():
    limpiar_pantalla()
    crear_fondo()

    contenedor = crear_contenedor()

    crear_titulo(contenedor, "ECOQUIZ", 54)

    tk.Label(
        contenedor,
        text="Juego interactivo",
        font=("Comic Sans MS", 25, "bold"),
        fg=VERDE,
        bg="#D5F2C9",
        padx=20,
        pady=8
    ).pack(pady=15)

    tk.Label(
        contenedor,
        text="¿Quieres jugar?",
        font=("Comic Sans MS", 23, "bold"),
        fg="#E83A9E",
        bg=FONDO
    ).pack(pady=18)

    crear_boton(contenedor, "SÍÍÍ", iniciar, 25)
    crear_boton(contenedor, "NOOO", ventana.destroy, 25)

preguntas = [
    {
        "pregunta": "Pregunta 1: ¿Qué puedes hacer para ahorrar agua al cepillarte los dientes?",
        "opciones": [
            "A) Dejar la llave abierta",
            "B) Cerrar la llave mientras te cepillas",
            "C) Usar más agua de la necesaria",
            "D) Llenar el lavabo de agua"
        ],
        "correcta": "B",
        "dato": "Cerrar la llave mientras nos cepillamos los dientes es una acción sencilla que ayuda a cuidar el agua. Si dejamos correr el agua durante todo el cepillado, desperdiciamos una gran cantidad de agua limpia que podría utilizarse para otras necesidades."
    },
    {
        "pregunta": "Pregunta 2: ¿Qué ayuda a reducir la basura cuando vas de compras?",
        "opciones": [
            "A) Pedir muchas bolsas nuevas",
            "B) Tirar las bolsas",
            "C) Llevar una bolsa reutilizable",
            "D) Usar bolsas de plástico diariamente"
        ],
        "correcta": "C",
        "dato": "Las bolsas reutilizables ayudan a disminuir la cantidad de residuos plásticos que generamos al hacer compras. A diferencia de las bolsas desechables, pueden utilizarse muchas veces, lo que reduce la contaminación y el consumo de recursos."
    },
    {
        "pregunta": "Pregunta 3: ¿Dónde debemos poner las pilas usadas?",
        "opciones": [
            "A) En un río",
            "B) En cualquier jardín",
            "C) En la basura común",
            "D) En un punto de recolección de pilas"
        ],
        "correcta": "D",
        "dato": "Las pilas contienen sustancias que pueden contaminar el suelo y el agua si se desechan incorrectamente. Por eso, es importante llevarlas a centros de recolección especiales donde puedan recibir un tratamiento adecuado y seguro."
    },
    {
        "pregunta": "Pregunta 4: ¿Qué hacemos con una botella reciclable?",
        "opciones": [
            "A) Tirarla al suelo",
            "B) Dejarla en el bosque",
            "C) Quemarla",
            "D) Separarla según las reglas de reciclaje"
        ],
        "correcta": "D",
        "dato": "Separar las botellas reciclables permite aprovechar materiales como el plástico y el vidrio. Estos materiales pueden procesarse para fabricar nuevos productos, reduciendo la cantidad de basura y el uso de materias primas."
    },
    {
        "pregunta": "Pregunta 5: ¿Qué debemos hacer al salir de una habitación?",
        "opciones": [
            "A) Encender todas las luces",
            "B) Apagar la luz si ya no se necesita",
            "C) Dejarla prendida todo el día",
            "D) Encender más aparatos"
        ],
        "correcta": "B",
        "dato": "Apagar las luces cuando no las necesitamos ayuda a reducir el consumo de electricidad. Además de ahorrar energía, esta acción contribuye a disminuir la contaminación relacionada con la producción de electricidad."
    },
    {
        "pregunta": "Pregunta 6: ¿Qué podemos hacer con las cáscaras de frutas?",
        "opciones": [
            "A) Arrojarlas a la calle",
            "B) Dejarlas en el salón",
            "C) Ponerlas en una composta",
            "D) Quemarlas"
        ],
        "correcta": "C",
        "dato": "Las cáscaras de frutas y otros residuos orgánicos pueden aprovecharse mediante la composta. Este proceso transforma los restos naturales en un abono que aporta nutrientes al suelo y ayuda al crecimiento saludable de las plantas."
    },
    {
        "pregunta": "Pregunta 7: ¿Cómo cuidamos mejor un parque?",
        "opciones": [
            "A) Dejando basura en el pasto",
            "B) Arrancando las plantas",
            "C) Dañando los árboles",
            "D) Usando los botes de basura y cuidando las plantas"
        ],
        "correcta": "D",
        "dato": "Cuidar los parques es importante porque son espacios que benefician tanto a las personas como a los animales y las plantas. Depositar la basura en los botes y evitar dañar la vegetación permite conservar estos lugares limpios y saludables."
    },
    {
        "pregunta": "Pregunta 8: Si vemos un animal silvestre, ¿qué debemos hacer?",
        "opciones": [
            "A) Perseguirlo",
            "B) Llevarlo a casa",
            "C) Intentar tocarlo",
            "D) Observarlo con calma y no molestarlo"
        ],
        "correcta": "D",
        "dato": "Los animales silvestres deben permanecer en su hábitat natural, donde encuentran alimento, agua y refugio. Observarlos sin perseguirlos ni intentar tocarlos ayuda a evitar situaciones peligrosas y permite que continúen con su comportamiento natural."
    },
    {
        "pregunta": "Pregunta 9: ¿Qué opción puede contaminar menos en un trayecto corto y seguro?",
        "opciones": [
            "A) Ir en auto siempre",
            "B) Caminar o ir en bicicleta con una persona adulta",
            "C) Dejar el auto encendido",
            "D) Usar varios automóviles"
        ],
        "correcta": "B",
        "dato": "Caminar o utilizar una bicicleta en trayectos cortos puede reducir el uso de automóviles y el consumo de combustible. Esto ayuda a disminuir las emisiones contaminantes y favorece un ambiente más limpio, siempre tomando las medidas necesarias de seguridad."
    },
    {
        "pregunta": "Pregunta 10: ¿Por qué son importantes los árboles?",
        "opciones": [
            "A) Porque ensucian los lugares",
            "B) Porque no ayudan a la naturaleza",
            "C) Porque dan sombra y sirven de hogar a muchos seres vivos",
            "D) Porque ocupan espacio"
        ],
        "correcta": "C",
        "dato": "Los árboles son fundamentales para el equilibrio de los ecosistemas porque producen oxígeno, proporcionan sombra y absorben dióxido de carbono. También sirven de refugio y alimento para numerosas especies de animales, insectos y aves."
    }
]

def iniciar():
    global numero_pregunta, puntos

    numero_pregunta = 0
    puntos = 0

    mostrar_pregunta()

def mostrar_pregunta():
    limpiar_pantalla()
    crear_fondo()

    contenedor = crear_contenedor()
    datos = preguntas[numero_pregunta]

    crear_titulo(
        contenedor,
        f"ECOQUIZ | PREGUNTA {numero_pregunta + 1} DE {len(preguntas)}",
        25
    )

    crear_tarjeta(
        contenedor,
        datos["pregunta"],
        21,
        AZUL
    )

    tk.Label(
        contenedor,
        text="Selecciona la respuesta correcta",
        font=("Comic Sans MS", 16, "bold"),
        fg=VERDE,
        bg=FONDO
    ).pack(pady=12)

    letras = ["A", "B", "C", "D"]

    for i in range(4):
        crear_boton(
            contenedor,
            datos["opciones"][i],
            lambda letra=letras[i]: verificar(letra),
            42
        )

    tk.Label(
        contenedor,
        text=f"Puntuación actual: {puntos}",
        font=("Arial", 14, "bold"),
        fg=VERDE,
        bg=FONDO
    ).pack(pady=10)

def verificar(respuesta):
    global puntos

    limpiar_pantalla()
    crear_fondo()

    contenedor = crear_contenedor()
    datos = preguntas[numero_pregunta]

    if respuesta == datos["correcta"]:
        puntos += 1
        titulo = "¡CORRECTO!"
        color = VERDE
        nombre_imagen = "correcto.png"
    else:
        titulo = "¡INCORRECTO!"
        color = "#E45B82"
        nombre_imagen = "incorrecto.png"

    crear_titulo(contenedor, titulo, 36, color)

    if respuesta != datos["correcta"]:
        respuesta_correcta = next(
            opcion for opcion in datos["opciones"]
            if opcion.startswith(datos["correcta"] + ")")
        )

        crear_tarjeta(
            contenedor,
            f"Respuesta correcta: {respuesta_correcta}",
            17,
            AZUL
        )

    tk.Label(
        contenedor,
        text="¿Sabías que?",
        font=("Comic Sans MS", 21, "bold"),
        fg=VERDE,
        bg=FONDO
    ).pack(pady=8)

    crear_tarjeta(
        contenedor,
        datos["dato"],
        15
    )

    imagen = cargar_imagen(nombre_imagen, 180, 160)
    imagenes_tk["resultado"] = imagen

    tk.Label(
        contenedor,
        image=imagen,
        bg=FONDO
    ).pack(pady=5)

    crear_boton(
        contenedor,
        "CONTINUAR",
        siguiente_pregunta,
        25
    )

def siguiente_pregunta():
    global numero_pregunta

    numero_pregunta += 1

    if numero_pregunta < len(preguntas):
        mostrar_pregunta()
    else:
        mostrar_resultado_final()

def mostrar_resultado_final():
    limpiar_pantalla()
    crear_fondo()

    contenedor = crear_contenedor()

    if puntos >= 6:
        titulo = "¡FELICIDADES!"
        color = VERDE
        nombre_imagen = "aprobado.png"
        mensaje = "¡Excelente trabajo! Has demostrado tus conocimientos sobre el medio ambiente."
    else:
        titulo = "¡PUEDES HACERLO MEJOR!"
        color = "#E45B82"
        nombre_imagen = "desaprobado.png"
        mensaje = "Sigue aprendiendo y vuelve a intentarlo. Cada respuesta es una oportunidad para mejorar."

    crear_titulo(contenedor, titulo, 34, color)

    tk.Label(
        contenedor,
        text=f"Obtuviste {puntos} de {len(preguntas)} puntos",
        font=("Arial Rounded MT Bold", 25, "bold"),
        fg=AZUL,
        bg=FONDO
    ).pack(pady=12)

    crear_tarjeta(
        contenedor,
        mensaje,
        17,
        VERDE
    )

    imagen = cargar_imagen(nombre_imagen, 260, 200)
    imagenes_tk["final"] = imagen

    tk.Label(
        contenedor,
        image=imagen,
        bg=FONDO
    ).pack(pady=8)

    crear_boton(
        contenedor,
        "VOLVER A INTENTAR",
        reintentar,
        30
    )

    crear_boton(
        contenedor,
        "SALIR",
        ventana.destroy,
        30
    )

def reintentar():
    global numero_pregunta, puntos

    numero_pregunta = 0
    puntos = 0

    mostrar_inicio()

mostrar_inicio()

ventana.mainloop()