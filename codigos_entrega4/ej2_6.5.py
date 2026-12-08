import tkinter as tk
from tkinter import messagebox
class Vendedor():
    def __init__(self, nomvend, apevend):
        self.nomvend = nomvend
        self.apevend = apevend
        self.edadvend = 0
    def verificaredad(self, edadvend):
        if edadvend < 0 or edadvend > 120:
            raise ValueError("La edad no es valida")
        if edadvend < 18:
            raise ValueError("El vendedor debe ser mayor de edad")
        self.edadvend = edadvend

    def mostrar(self):
        datos = "Nombre del vendedor: " + self.nomvend + "\n"
        datos = datos + "Apellidos del vendedor: " + self.apevend + "\n"
        datos = datos + "Edad del vendedor: " + str(self.edadvend)
        return datos


class Ventana(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Vendedor")
        self.resizable(False, False)
        self.campos()
        self.botones()
        self.resultados()
    def campos(self):
        nombre = tk.Label(self, text="Nombre: ")
        nombre.grid(row = 0, column = 0, padx = "5", pady = "5")
        self.campo1 = tk.Entry(self, width="25")
        self.campo1.grid(row = 0, column = 1)
        apellidos = tk.Label(self, text="Apellidos: ")
        apellidos.grid(row = 1, column = 0, pady = "3")
        self.campo2 = tk.Entry(self, width = "25")
        self.campo2.grid(row = 1, column = 1)
        edad = tk.Label(self, text="Edad: ")
        edad.grid(row = 2, column = 0, pady = "3")
        self.campo3 = tk.Entry(self, width = "25")
        self.campo3.grid(row = 2, column = 1)
    def botones(self):
        btnverificar = tk.Button(self, text="Verificar", command=self.verificar)
        btnverificar.grid(row = 3, column = 1, pady = "3")
        btnborrar = tk.Button(self, text = "Borrar", command = self.borrar)
    def resultados(self):
        self.resvendedor = tk.Label(self, text="Datos del vendedor: ")
        self.resvendedor.grid(row = 4, column = 0, pady = "3")
    def verificar(self):
        nombre = self.campo1.get()
        apellidos = self.campo2.get()
        edad = self.campo3.get()
        self.resvendedor.config(text = "Datos del vendedor: ")
        if nombre == "" or apellidos == "" or edad == "":
            messagebox.showwarning("Error", "Por favor ingresar todos los datos")
            return

        try: 
            edad = int(edad)
        except:
            messagebox.showwarning("Error", "Por favor ingrese los datos bien")
            return
        v = Vendedor(nombre, apellidos)
        try:
            v.verificaredad(edad)
        except:
            messagebox.showwarning("Error", "La edad no es valida")
        self.resvendedor.config(text=v.mostrar())

    def borrar(self):
        self.campo1.delete(0, tk.END)
        self.campo2.delete(0, tk.END)
        self.campo3.delete(0, tk.END)
        self.resvendedor.config(text="Datos del vendedor: ")

ventana = Ventana()
ventana.mainloop()