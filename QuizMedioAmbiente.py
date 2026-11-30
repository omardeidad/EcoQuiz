import tkinter as tk
ventana = tk.Tk()
ventana.title("EcoQuiz")
ancho = ventana.winfo_screenwidth()
alto = ventana.winfo_screenheight()

ventana.geometry(f"{ancho}x{alto}+0+0")

label = tk.Label(ventana, text="Bienvenido al EcoQuiz", font=("Arial", 24))
label.pack(pady=20)
label2 = tk.Label(ventana, text="Quieres iniciarlo?", font=("Arial", 16))
label2.pack(pady=10)



ventana.mainloop()