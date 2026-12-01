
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


def iniciar():
    label.destroy()
    label2.destroy()
    boton_si.destroy()
    boton_no.destroy()

    pregunta = tk.Label(
        ventana,
        text="Pregunta 1: ¿?",
        font=("Arial", 22)
    )
    pregunta.pack(pady=20)

    opcion_a = tk.Button(
        ventana,
        text="A) ",
        font=("Arial", 16),
        command=lambda: verificar("A")
    )
    opcion_a.pack(pady=10)

    opcion_b = tk.Button(
        ventana,
        text="B) ",
        font=("Arial", 16),
        command=lambda: verificar("B")
    )
    opcion_b.pack(pady=10)

    opcion_c = tk.Button(
        ventana,
        text="C) ",
        font=("Arial", 16),
        command=lambda: verificar("C")
    )
    opcion_c.pack(pady=10)

    opcion_d = tk.Button(
        ventana,
        text="D) ",
        font=("Arial", 16),
        command=lambda: verificar("D")
    )
    opcion_d.pack(pady=10)


def verificar(respuesta):

    for elemento in ventana.winfo_children():
        elemento.destroy()

    if respuesta == "A":
        titulo = tk.Label(
            ventana,
            text="¡Correcto!",
            font=("Arial", 30),
            fg="green"
        )
        titulo.pack(pady=30)

        mensaje = tk.Label(
            ventana,
            text="¡Felicidades!",
            font=("Arial", 20)
        )
        mensaje.pack(pady=20)

    else:
        titulo = tk.Label(
            ventana,
            text="¡Incorrecto!",
            font=("Arial", 30),
            fg="red"
        )
        titulo.pack(pady=30)

        mensaje = tk.Label(
            ventana,
            text="Lo siento.",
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

    for elemento in ventana.winfo_children():
        elemento.destroy()

    pregunta = tk.Label(
        ventana,
        text="Pregunta 2: ¿?",
        font=("Arial", 24)
    )
    pregunta.pack(pady=40)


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