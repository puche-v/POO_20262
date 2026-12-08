import tkinter as tk
from tkinter import messagebox

class LeerArchivo():
    def leer(self, nombrearchivo):
        contenido = ""
        with open(nombrearchivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                contenido = contenido + linea
        return contenido
    def mayusculas(self, nombrearchivo):
        contenido = self.leer(nombrearchivo)
        return contenido.upper()

class Ventana(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Leer archivo")
        self.resizable(False, False)
        self.campos()
        self.botones()
        self.resultados()
    def campos(self):
        nombre = tk.Label(self, text="Nombre del archivo: ")
        nombre.grid(row = 0, column = 0, padx = "10", pady = "10")
        self.campo1 = tk.Entry(self, width = "30")
        self.campo1.grid(row = 0, column = 1, columnspan = 2, padx = "10")
        self.campo1.insert(0, "prueba.txt")
    def botones(self):
        btnleer = tk.Button(self, text="Leer", command = self.leer)
        btnleer.grid(row = 1, column = 0, pady = "3")
        btnmayus = tk.Button(self, text="Leer en mayusculas", command = self.mayusculas)
        btnmayus.grid(row = 1, column = 1, pady = "3")
        btnborrar = tk.Button(self, text="Borrar", command = self.borrar)
        btnborrar.grid(row = 1, column = 2)
    def resultados(self):
        self.restexto = tk.Text(self, width = 50, height = 12, state = "disabled")
        self.restexto.grid(row = 2, column = 0, columnspan = 3, padx = "10", pady = "10")
    def mostrar(self, contenido):
        self.restexto.config(state = "normal")
        self.restexto.delete("1.0", tk.END)
        self.restexto.insert(tk.END, contenido)
        self.restexto.config(state = "disabled")
    def leer(self):
        nombre = self.campo1.get()
        if nombre == "":
            messagebox.showwarning("Error", "Por favor ingrese el nombre del archivo")
            return
        lector = LeerArchivo()
        try:
            contenido = lector.leer(nombre)
        except (OSError, UnicodeDecodeError):
            messagebox.showwarning("Error", "No se pudo leer el archivo")
            return
        self.mostrar(contenido)
    def mayusculas(self):
        nombre = self.campo1.get()
        if nombre == "":
            messagebox.showwarning("Error", "Por favor ingrese el nombre del archivo")
            return
        lector = LeerArchivo()
        try:
            contenido = lector.mayusculas(nombre)
        except (OSError, UnicodeDecodeError):
            messagebox.showwarning("Error", "No se pudo leer el archivo")
            return
        self.mostrar(contenido)
    def borrar(self):
        self.campo1.delete(0, tk.END)
        self.mostrar("")

ventana = Ventana()
ventana.mainloop()