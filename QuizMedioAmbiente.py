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
    opcion_A = tk.Button(ventana, text="Respuesta A", font=("Arial", 16))
    opcion_A.pack(pady=10)

    opcion_B = tk.Button(ventana, text="Respuesta B", font=("Arial", 16))
    opcion_B.pack(pady=10)

    opcion_C = tk.Button(ventana, text="Respuesta C", font=("Arial", 16))
    opcion_C.pack(pady=10)

    opcion_D = tk.Button(ventana, text="Respuesta D", font=("Arial", 16))
    opcion_D.pack(pady=10)

    def verificar(respuesta):
        if respuesta == "A":
            resultado.config(text="¡Correcto!", fg="green")
        else:
            resultado.config(text="Incorrecto. Intenta de nuevo.", fg="red")

            resultado = tk.label(ventana, text="", font=("Arial", 18))
            resultado.pack(pady=20)
            
boton_si = tk.Button(ventana, text="Iniciar",font=("Arial", 16), command=iniciar)
boton_si.pack(pady=10)

boton_no = tk.Button(ventana, text="Cerrar", font=("Arial", 16), command=ventana.destroy)
boton_no.pack(pady=10)

ventana.mainloop()