import tkinter as tk
ventana = tk.Tk()
ventana.title("EcoQuiz")
ancho = ventana.winfo_screenwidth()
alto = ventana.winfo_screenheight()

ventana.geometry(f"{ancho}x{alto}+0+0")

label = tk.Label(ventana, text="Bienvenido al EcoQuiz", font=("Arial", 24))
label.pack(pady=20)

label2 = tk.Label(ventana, text="¿Quieres iniciarlo?", font=("Arial", 16))
label2.pack(pady=10)

def iniciar():
    label.destroy()
    label2.destroy()
    boton_si.destroy()
    boton_no.destroy()

    pregunta = tk.Label(ventana, text="Pregunta 1: ¿?", font=("Arial", 22))
    pregunta.pack(pady=20)

    boton_si = tk.Button(ventana, text="Iniciar",font=("Arial", 16), command=iniciar)
    boton_si.pack(pady=10)

    boton_no = tk.Button(ventana, text="Cerrar", font=("Arial", 16), command=ventana.destroy)
    boton_no.pack(pady=10)

ventana.mainloop()