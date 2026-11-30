import tkinter as tk
ventana = tk.Tk()
ventana.title("EcoQuiz")
ancho = ventana.winfo_screenwidth()
alto = ventana.winfo_screenheight()

ventana.geometry(f"{ancho}x{alto}+0+0")

ventana.mainloop()