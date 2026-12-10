import os
import tkinter as tk
import customtkinter as ctk
from PIL import Image

try:
    from screeninfo import get_monitors
except ImportError:
    get_monitors = None

try:
    from matplotlib.figure import Figure
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
except ImportError:
    Figure = None
    FigureCanvasTkAgg = None

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

ventana = ctk.CTk()
ventana.title("EcoQuiz | Aprende jugando")
ventana.configure(fg_color="#FFF4CF")

try:
    monitor = get_monitors()[0] if get_monitors else None
    ancho_pantalla = monitor.width if monitor else ventana.winfo_screenwidth()
    alto_pantalla = monitor.height if monitor else ventana.winfo_screenheight()
except Exception:
    ancho_pantalla = ventana.winfo_screenwidth()
    alto_pantalla = ventana.winfo_screenheight()

# Ventana normal: el contenido se adapta al área disponible sin activar pantalla completa.
ancho = min(1180, max(900, ancho_pantalla - 140))
alto = min(820, max(680, alto_pantalla - 160))
ventana.geometry(f"{ancho}x{alto}")
ventana.minsize(850, 650)

FONDO = "#FFF2B8"
PANEL = "#FFFDF4"
AZUL = "#459FEA"
AZUL_OSCURO = "#347FC4"
VERDE = "#48B979"
VERDE_CLARO = "#D5F2C9"
ROSA = "#ED91E9"
ROSA_OSCURO = "#D978D5"
ROSA_CLARO = "#F9D4E8"
TURQUESA = "#8AF5E9"
TEXTO = "#493B54"
BORDE = "#F5B4D5"

CARPETA_IMAGENES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imagenes")
print(f"Carpeta de imágenes: {CARPETA_IMAGENES}")
imagenes_tk = {}
numero_pregunta = 0
puntos = 0
respuesta_bloqueada = False


def limpiar_pantalla():
    for elemento in ventana.winfo_children():
        elemento.destroy()
    imagenes_tk.clear()


def cargar_imagen(nombre, ancho_max, alto_max):
    ruta = os.path.join(CARPETA_IMAGENES, nombre)
    if not os.path.isfile(ruta):
        return None
    try:
        imagen = Image.open(ruta).convert("RGBA")
        imagen.thumbnail((ancho_max, alto_max), Image.Resampling.LANCZOS)
        return ctk.CTkImage(light_image=imagen, dark_image=imagen, size=imagen.size)
    except Exception:
        return None


def crear_fondo():
    fondo = ctk.CTkFrame(ventana, fg_color=FONDO, corner_radius=0)
    fondo.place(relwidth=1, relheight=1)
    adornos = [
        ("#F5B4D5", 0.015, 0.025, 0.12, 0.025),
        ("#49B8F0", 0.025, 0.055, 0.07, 0.015),
        ("#F5B4D5", 0.865, 0.025, 0.12, 0.025),
        ("#49B8F0", 0.91, 0.055, 0.07, 0.015),
        ("#F5B4D5", 0.015, 0.95, 0.12, 0.025),
        ("#49B8F0", 0.025, 0.92, 0.07, 0.015),
        ("#F5B4D5", 0.865, 0.95, 0.12, 0.025),
        ("#49B8F0", 0.91, 0.92, 0.07, 0.015),
    ]
    for color, x, y, w, h in adornos:
        ctk.CTkFrame(
            fondo, fg_color=color, corner_radius=30,
            width=max(45, int(ancho * w)), height=max(12, int(alto * h))
        ).place(relx=x, rely=y)
    return fondo


def crear_contenedor():
    # Frame normal: elimina el scroll y ocupa casi toda la ventana.
    contenedor = ctk.CTkFrame(
        ventana, fg_color="transparent", corner_radius=0
    )
    contenedor.place(
        relx=0.5, rely=0.5, anchor="center",
        relwidth=0.985, relheight=0.975
    )
    return contenedor


def crear_encabezado(contenedor, etiqueta="CUIDEMOS EL PLANETA"):
    fila = ctk.CTkFrame(contenedor, fg_color="transparent")
    fila.pack(fill="x", pady=(2, 10))
    ctk.CTkLabel(fila, text="✦  ECOQUIZ", text_color=AZUL,
                 font=("Arial", 17, "bold")).pack(side="left")
    ctk.CTkLabel(fila, text=etiqueta, text_color=VERDE,
                 font=("Arial", 11, "bold")).pack(side="right")


def crear_titulo(contenedor, texto, tamano=38, color=AZUL):
    ctk.CTkLabel(
        contenedor, text=texto, text_color=color,
        font=("Arial", tamano, "bold"), wraplength=900, justify="center"
    ).pack(pady=(7, 10))


def crear_tarjeta(contenedor, texto, tamano=17, color=TEXTO,
                  color_fondo=PANEL, padding=20):
    tarjeta = ctk.CTkFrame(
        contenedor, fg_color=color_fondo, corner_radius=22,
        border_width=2, border_color=BORDE
    )
    tarjeta.pack(fill="x", padx=20, pady=8)
    ctk.CTkLabel(
        tarjeta, text=texto, text_color=color,
        font=("Arial", tamano, "bold"), wraplength=850, justify="center"
    ).pack(fill="x", padx=padding, pady=padding)
    return tarjeta


def crear_boton(contenedor, texto, comando, ancho_boton=300,
                color=ROSA, texto_color=AZUL_OSCURO):
    boton = ctk.CTkButton(
        contenedor, text=texto, command=comando, width=ancho_boton,
        height=52, corner_radius=17, fg_color=color,
        hover_color="#D978D5", text_color=texto_color,
        font=("Arial", 16, "bold"), border_width=0
    )
    boton.pack(pady=7)
    return boton


def mostrar_imagen(contenedor, nombre, ancho_max, alto_max):
    imagen = cargar_imagen(nombre, ancho_max, alto_max)
    if imagen:
        etiqueta = ctk.CTkLabel(contenedor, text="", image=imagen)
        etiqueta.pack(pady=6)
        imagenes_tk[nombre] = imagen
        return etiqueta
    return None



def mostrar_imagen_pregunta(contenedor, numero):
    # Acepta pregunta1.jpg, pregunta 1.jpg y pregunta_1.jpg.
    nombres = [f"pregunta{numero}", f"pregunta {numero}", f"pregunta_{numero}"]
    extensiones = (".jpg", ".jpeg", ".JPG", ".JPEG", ".png", ".webp")
    ruta_imagen = None

    for nombre in nombres:
        for extension in extensiones:
            posible = os.path.join(CARPETA_IMAGENES, nombre + extension)
            if os.path.isfile(posible):
                ruta_imagen = posible
                break
        if ruta_imagen:
            break

    if not ruta_imagen:
        print(f"No se encontró la imagen de la pregunta {numero}: {CARPETA_IMAGENES}")
        return

    try:
        imagen = Image.open(ruta_imagen).convert("RGB")

        # Usa gran parte del ancho de la ventana y deja espacio para encabezado,
        # pregunta, opciones y puntuación. Mantiene la proporción original.
        ancho_max = max(700, int(ventana.winfo_width() * 0.78))
        alto_max = max(150, int(ventana.winfo_height() * 0.27))
        imagen.thumbnail((ancho_max, alto_max), Image.Resampling.LANCZOS)

        imagen_tk = ctk.CTkImage(
            light_image=imagen, dark_image=imagen, size=imagen.size
        )
        etiqueta = ctk.CTkLabel(contenedor, text="", image=imagen_tk)
        etiqueta.pack(pady=(5, 2))
        imagenes_tk[f"pregunta_{numero}"] = imagen_tk
    except Exception as error:
        print(f"No se pudo cargar la imagen de la pregunta {numero}: {error}")


def crear_barra_progreso(contenedor, progreso):
    fila = ctk.CTkFrame(contenedor, fg_color="transparent")
    fila.pack(fill="x", padx=28, pady=(2, 7))
    ctk.CTkLabel(fila, text="TU PROGRESO", text_color=VERDE,
                 font=("Arial", 11, "bold")).pack(side="left")
    ctk.CTkLabel(fila, text=f"{int(progreso * 100)}%", text_color=AZUL,
                 font=("Arial", 11, "bold")).pack(side="right")
    barra = ctk.CTkProgressBar(
        contenedor, height=13, corner_radius=10,
        progress_color=TURQUESA, fg_color="#E5E9E4"
    )
    barra.pack(fill="x", padx=28, pady=(0, 12))
    barra.set(progreso)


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
    global respuesta_bloqueada
    respuesta_bloqueada = False
    limpiar_pantalla()
    crear_fondo()
    contenedor = crear_contenedor()
    datos = preguntas[numero_pregunta]

    crear_encabezado(contenedor, "APRENDE • RECICLA • CUIDA")
    crear_titulo(contenedor, f"PREGUNTA {numero_pregunta + 1:02d}", 29, AZUL)
    crear_barra_progreso(contenedor, numero_pregunta / len(preguntas))
    crear_tarjeta(contenedor, datos["pregunta"], 20, AZUL_OSCURO, PANEL, 12)

    ctk.CTkLabel(
        contenedor, text="ELIGE UNA RESPUESTA", text_color=VERDE,
        font=("Arial", 14, "bold")
    ).pack(pady=(2, 5))

    zona_opciones = ctk.CTkFrame(contenedor, fg_color="transparent")
    zona_opciones.pack(fill="x", padx=8)
    letras = ["A", "B", "C", "D"]

    for indice, opcion in enumerate(datos["opciones"]):
        color = ROSA_CLARO if indice % 2 == 0 else "#E5F4F1"
        texto_color = AZUL_OSCURO if indice % 2 == 0 else VERDE
        ctk.CTkButton(
            zona_opciones, text=opcion,
            command=lambda letra=letras[indice]: verificar(letra),
            height=43, corner_radius=15, fg_color=color,
            hover_color="#F5C9DD", text_color=texto_color,
            font=("Arial", 14, "bold"), anchor="center"
        ).pack(fill="x", pady=3)

    ctk.CTkLabel(
        contenedor, text=f"⭐  Puntos obtenidos: {puntos}",
        text_color=VERDE, font=("Arial", 13, "bold")
    ).pack(pady=4)

    mostrar_imagen_pregunta(contenedor, numero_pregunta + 1)


def verificar(respuesta):
    global puntos, respuesta_bloqueada
    if respuesta_bloqueada:
        return
    respuesta_bloqueada = True
    datos = preguntas[numero_pregunta]
    es_correcta = respuesta == datos["correcta"]
    if es_correcta:
        puntos += 1

    limpiar_pantalla()
    crear_fondo()
    contenedor = crear_contenedor()
    crear_encabezado(contenedor, "UN PASO MÁS PARA CUIDAR EL PLANETA")

    if es_correcta:
        crear_titulo(contenedor, "¡MUY BIEN!", 39, VERDE)
        crear_tarjeta(contenedor, "Tu respuesta es correcta. ¡Sigue así!",
                      18, VERDE, VERDE_CLARO)
        nombre_imagen_resultado = "correcto.png"
    else:
        crear_titulo(contenedor, "¡CASI LO LOGRAS!", 36, ROSA_OSCURO)
        respuesta_correcta = next(
            opcion for opcion in datos["opciones"]
            if opcion.startswith(datos["correcta"] + ")")
        )
        crear_tarjeta(contenedor, f"Respuesta correcta: {respuesta_correcta}",
                      17, AZUL_OSCURO, ROSA_CLARO)
        nombre_imagen_resultado = "incorrecto.png"

    ctk.CTkLabel(
        contenedor, text="¿SABÍAS QUE?", text_color=VERDE,
        font=("Arial", 19, "bold")
    ).pack(pady=(6, 2))
    crear_tarjeta(contenedor, datos["dato"], 15, TEXTO, PANEL, 18)
    mostrar_imagen(contenedor, nombre_imagen_resultado,
                   int(ventana.winfo_screenwidth() * 0.55),
                   int(ventana.winfo_screenheight() * 0.30))
    crear_boton(contenedor, "CONTINUAR  →", siguiente_pregunta, 280)


def siguiente_pregunta():
    global numero_pregunta
    numero_pregunta += 1
    if numero_pregunta < len(preguntas):
        mostrar_pregunta()
    else:
        mostrar_resultado_final()


def mostrar_grafica(contenedor):
    if Figure is None or FigureCanvasTkAgg is None:
        return
    figura = Figure(figsize=(4.8, 1.65), dpi=100)
    eje = figura.add_subplot(111)
    correctas = puntos
    incorrectas = len(preguntas) - puntos
    eje.barh(["Resultado"], [correctas], color="#8AF5E9",
             label="Correctas", height=0.42)
    eje.barh(["Resultado"], [incorrectas], left=[correctas],
             color="#ED91E9", label="Por mejorar", height=0.42)
    eje.set_xlim(0, len(preguntas))
    eje.set_xticks(range(0, len(preguntas) + 1, 2))
    eje.set_yticks([])
    eje.set_facecolor("#FFFDF4")
    figura.patch.set_facecolor("#FFFDF4")
    eje.spines["top"].set_visible(False)
    eje.spines["right"].set_visible(False)
    eje.spines["left"].set_visible(False)
    eje.spines["bottom"].set_color("#E9DDE2")
    eje.tick_params(axis="x", colors="#7D8792", labelsize=8)
    eje.legend(loc="upper center", bbox_to_anchor=(0.5, 1.42),
               ncol=2, frameon=False, fontsize=8)
    figura.tight_layout(pad=1.2)
    grafica = FigureCanvasTkAgg(figura, master=contenedor)
    grafica.draw()
    grafica.get_tk_widget().pack(pady=3)


def mostrar_resultado_final():
    limpiar_pantalla()
    crear_fondo()
    contenedor = crear_contenedor()
    porcentaje = puntos / len(preguntas) * 100
    aprobado = puntos >= 6

    crear_encabezado(contenedor, "TU RESUMEN FINAL")
    if aprobado:
        crear_titulo(contenedor, "¡FELICIDADES!", 38, VERDE)
        mensaje = "¡Excelente trabajo! Has demostrado tus conocimientos sobre el medio ambiente."
        nombre_imagen = "aprobado.png"
        color_tarjeta = VERDE_CLARO
    else:
        crear_titulo(contenedor, "¡SIGUE APRENDIENDO!", 34, ROSA_OSCURO)
        mensaje = "Cada intento es una oportunidad para aprender y mejorar. ¡Puedes volver a intentarlo!"
        nombre_imagen = "desaprobado.png"
        color_tarjeta = ROSA_CLARO

    crear_tarjeta(
        contenedor,
        f"{puntos} de {len(preguntas)} respuestas correctas  •  {porcentaje:.0f}%",
        22, AZUL_OSCURO, PANEL
    )
    crear_tarjeta(contenedor, mensaje, 15, VERDE, color_tarjeta, 15)
    mostrar_imagen(contenedor, nombre_imagen,
                   int(ventana.winfo_screenwidth() * 0.55),
                   int(ventana.winfo_screenheight() * 0.30))
    mostrar_grafica(contenedor)

    botones = ctk.CTkFrame(contenedor, fg_color="transparent")
    botones.pack(pady=3)
    crear_boton(botones, "VOLVER A JUGAR", reintentar, 230)
    crear_boton(botones, "SALIR", ventana.destroy, 230,
                color="#8AF5E9", texto_color=AZUL_OSCURO)


def reintentar():
    global numero_pregunta, puntos
    numero_pregunta = 0
    puntos = 0
    mostrar_inicio()


def mostrar_inicio():
    limpiar_pantalla()
    crear_fondo()
    contenedor = crear_contenedor()
    crear_encabezado(contenedor, "APRENDE • RECICLA • CUIDA")

    ctk.CTkLabel(
        contenedor, text="✿", text_color=ROSA_OSCURO,
        font=("Arial", 42, "bold")
    ).pack(pady=(10, 0))
    crear_titulo(contenedor, "ECOQUIZ", 58, AZUL)

    ctk.CTkLabel(
        contenedor, text="APRENDE JUGANDO", text_color=VERDE,
        font=("Arial", 20, "bold"), fg_color=VERDE_CLARO,
        corner_radius=18, padx=25, pady=10
    ).pack(pady=8)

    crear_tarjeta(
        contenedor,
        "Pequeñas acciones pueden generar grandes cambios. "
        "Responde 10 preguntas y demuestra cuánto sabes sobre "
        "el cuidado del medio ambiente.",
        17, TEXTO, PANEL, 24
    )

    ctk.CTkLabel(
        contenedor, text="¿LISTO PARA EL RETO?",
        text_color=ROSA_OSCURO, font=("Arial", 17, "bold")
    ).pack(pady=(16, 7))
    crear_boton(contenedor, "COMENZAR  →", iniciar, 320)
    ctk.CTkLabel(
        contenedor, text="RECICLA  •  REUTILIZA  •  REDUCE",
        text_color=AZUL, font=("Arial", 11, "bold")
    ).pack(pady=14)


mostrar_inicio()
ventana.mainloop()
