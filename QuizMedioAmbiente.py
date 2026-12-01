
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
        "pregunta": "Pregunta 1: ¿?",
        "opciones": ["A) ", "B) ", "C) ", "D) "],
        "correcta": "A"
    },
    {
        "pregunta": "Pregunta 2: ¿?",
        "opciones": ["A) ", "B) ", "C) ", "D) "],
        "correcta": "A"
    },
    {
        "pregunta": "Pregunta 3: ¿?",
        "opciones": ["A) ", "B) ", "C) ", "D) "],
        "correcta": "A"
    },
    {
        "pregunta": "Pregunta 4: ¿?",
        "opciones": ["A) ", "B) ", "C) ", "D) "],
        "correcta": "A"
    },
    {
        "pregunta": "Pregunta 5: ¿?",
        "opciones": ["A) ", "B) ", "C) ", "D) "],
        "correcta": "A"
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
        text="¡Muy bien!" if respuesta == preguntas[numero_pregunta]["correcta"] else "Sigue intentando.",
        font=("Arial", 20)
    )
    mensaje.pack(pady=20)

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