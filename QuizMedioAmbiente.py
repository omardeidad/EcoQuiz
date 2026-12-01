import tkinter as tk

ventana = tk.Tk()
ventana.title("EcoQuiz")

ancho = ventana.winfo_screenwidth()
alto = ventana.winfo_screenheight()

ventana.geometry(f"{ancho}x{alto}+0+0")


label = tk.Label(
    ventana,
    text="Bienvenido al EcoQuiz",
    font=("Arial", 24)
)
label.pack(pady=20)

label2 = tk.Label(
    ventana,
    text="¿Quieres iniciarlo?",
    font=("Arial", 16)
)
label2.pack(pady=10)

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

numero_pregunta = 0
puntos = 0

def iniciar():
    label.destroy()
    label2.destroy()
    boton_si.destroy()
    boton_no.destroy()

    mostrar_pregunta()

def mostrar_pregunta():

    for elemento in ventana.winfo_children():
        elemento.destroy()

    datos = preguntas[numero_pregunta]

    pregunta = tk.Label(
        ventana,
        text=datos["pregunta"],
        font=("Arial", 22)
    )
    pregunta.pack(pady=30)

    letras = ["A", "B", "C", "D"]

    for i in range(4):
        opcion = tk.Button(
            ventana,
            text=datos["opciones"][i],
            font=("Arial", 16),
            width=45,
            command=lambda letra=letras[i]: verificar(letra)
        )
        opcion.pack(pady=10)

def verificar(respuesta):
    global puntos

    for elemento in ventana.winfo_children():
        elemento.destroy()

    if respuesta == preguntas[numero_pregunta]["correcta"]:
        puntos += 1

        titulo = tk.Label(
            ventana,
            text="¡CORRECTO!",
            font=("Arial", 30),
            fg="green"
        )
    else:
        titulo = tk.Label(
            ventana,
            text="¡INCORRECTO!",
            font=("Arial", 30),
            fg="red"
        )

    titulo.pack(pady=30)

    mensaje = tk.Label(
        ventana,
        text="¡Muy bien!" if respuesta == preguntas[numero_pregunta]["correcta"] else "Sigue aprendiendo.",
        font=("Arial", 20)
    )
    mensaje.pack(pady=20)

    dato = tk.Label(
        ventana,
        text="¿Sabías que?\n\n" + preguntas[numero_pregunta]["dato"],
        font=("Arial", 17),
        wraplength=1000,
        justify="center"
    )
    dato.pack(pady=30)

    boton_continuar = tk.Button(
        ventana,
        text="Continuar",
        font=("Arial", 18),
        command=siguiente_pregunta
    )
    boton_continuar.pack(pady=30)

def siguiente_pregunta():
    global numero_pregunta

    numero_pregunta += 1

    if numero_pregunta < len(preguntas):
        mostrar_pregunta()
    else:
        mostrar_resultado_final()

def mostrar_resultado_final():

    for elemento in ventana.winfo_children():
        elemento.destroy()

    titulo = tk.Label(
        ventana,
        text="¡Cuestionario terminado!",
        font=("Arial", 30)
    )
    titulo.pack(pady=40)

    resultado = tk.Label(
        ventana,
        text=f"Obtuviste {puntos} de {len(preguntas)} puntos",
        font=("Arial", 24)
    )
    resultado.pack(pady=20)

    tk.Button(
        ventana,
        text="Salir",
        font=("Arial", 18),
        command=ventana.destroy
    ).pack(pady=20)

boton_si = tk.Button(
    ventana,
    text="Iniciar",
    font=("Arial", 16),
    command=iniciar
)
boton_si.pack(pady=10)

boton_no = tk.Button(
    ventana,
    text="Cerrar",
    font=("Arial", 16),
    command=ventana.destroy
)
boton_no.pack(pady=10)

ventana.mainloop()