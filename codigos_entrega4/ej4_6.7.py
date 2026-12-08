import tkinter as tk
from tkinter import messagebox

class EquipoLleno(Exception):
    pass

class Programador():
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos

class EquipoMaraton():
    def __init__(self, nombre, universidad, lenguaje, tamano):
        if tamano < 2 or tamano > 3:
            raise ValueError("El equipo debe tener minimo 2 y maximo 3 programadores")
        self.nombre = nombre
        self.universidad = universidad
        self.lenguaje = lenguaje
        self.tamano = tamano
        self.programadores = []

    def completo(self):
        return len(self.programadores) == self.tamano

    def validar(self, texto):
        if texto == "":
            raise ValueError("El nombre y los apellidos no pueden estar vacios")
        for letra in texto:
            if letra.isdigit():
                raise ValueError("El nombre y los apellidos deben ser solo texto")
        if len(texto) >= 20:
            raise ValueError("El nombre y los apellidos deben tener menos de 20 caracteres")

    def anadir(self, nombre, apellidos):
        if self.completo():
            raise EquipoLleno("El equipo ya esta completo")
        self.validar(nombre)
        self.validar(apellidos)
        self.programadores.append(Programador(nombre, apellidos))

    def mostrar(self):
        datos = "Equipo: " + self.nombre + "\n"
        datos = datos + "Universidad: " + self.universidad + "\n"
        datos = datos + "Lenguaje: " + self.lenguaje + "\n"
        datos = datos + "Programadores (" + str(len(self.programadores)) + " de " + str(self.tamano) + "):"
        for p in self.programadores:
            datos = datos + "\n- " + p.nombre + " " + p.apellidos
        if self.completo():
            datos = datos + "\nEl equipo esta completo"
        else:
            datos = datos + "\nAun faltan programadores"
        return datos

class Contraseña():
    def validar(clave, confirmacion):
        if len(clave) < 8:
            raise ValueError("La contraseña debe tener minimo 8 caracteres")
        if " " in clave:
            raise ValueError("La contraseña no debe tener espacios en blanco")
        letra = False
        mayus = False
        numero = False
        especial = False
        for c in clave:
            if c.isalpha():
                letra = True
            if c.isupper():
                mayus = True
            if c.isdigit():
                numero = True
            if not c.isalnum():
                especial = True
        if not letra:
            raise ValueError("La contraseña debe tener por lo menos una letra")
        if not mayus:
            raise ValueError("La contraseña debe tener por lo menos una mayuscula")
        if not numero:
            raise ValueError("La contraseña debe tener por lo menos un numero")
        if not especial:
            raise ValueError("La contraseña debe tener por lo menos un caracter especial")
        if clave != confirmacion:
            raise ValueError("Las contraseñas no son iguales")

class VentanaEquipo(tk.Toplevel):
    def __init__(self, principal):
        super().__init__(principal)
        self.title("Equipo de maraton")
        self.resizable(False, False)
        self.equipo = None
        self.campos()
        self.botones()
        self.resultados()
    def campos(self):
        nombre = tk.Label(self, text="Nombre del equipo: ")
        nombre.grid(row = 0, column = 0, padx = "10", pady = "5")
        self.campo1 = tk.Entry(self, width = "25")
        self.campo1.grid(row = 0, column = 1, padx = "10")
        universidad = tk.Label(self, text="Universidad: ")
        universidad.grid(row = 1, column = 0, pady = "3")
        self.campo2 = tk.Entry(self, width = "25")
        self.campo2.grid(row = 1, column = 1)
        lenguaje = tk.Label(self, text="Lenguaje: ")
        lenguaje.grid(row = 2, column = 0, pady = "3")
        self.campo3 = tk.Entry(self, width = "25")
        self.campo3.grid(row = 2, column = 1)
        tamano = tk.Label(self, text="Tamano del equipo (2 o 3): ")
        tamano.grid(row = 3, column = 0, pady = "3")
        self.campo4 = tk.Entry(self, width = "25")
        self.campo4.grid(row = 3, column = 1)

        progs = tk.Label(self, text="Datos del programador")
        progs.grid(row = 5, column = 0, columnspan = 2, pady = "10")
        nomprog = tk.Label(self, text="Nombre: ")
        nomprog.grid(row = 6, column = 0, pady = "3")
        self.campo5 = tk.Entry(self, width = "25")
        self.campo5.grid(row = 6, column = 1)
        apeprog = tk.Label(self, text="Apellidos: ")
        apeprog.grid(row = 7, column = 0, pady = "3")
        self.campo6 = tk.Entry(self, width = "25")
        self.campo6.grid(row = 7, column = 1)
    def botones(self):
        btncrear = tk.Button(self, text="Crear equipo", command = self.crear)
        btncrear.grid(row = 4, column = 1, pady = "5")
        btnanadir = tk.Button(self, text="Anadir programador", command = self.anadir)
        btnanadir.grid(row = 8, column = 1, pady = "5")
        btnborrar = tk.Button(self, text="Borrar todo", command = self.borrar)
        btnborrar.grid(row = 9, column = 1, pady = "3")
    def resultados(self):
        self.resequipo = tk.Label(self, text="Datos del equipo: ")
        self.resequipo.grid(row = 10, column = 0, columnspan = 2, pady = "10")
    def crear(self):
        nombre = self.campo1.get()
        universidad = self.campo2.get()
        lenguaje = self.campo3.get()
        tamano = self.campo4.get()
        if nombre == "" or universidad == "" or lenguaje == "" or tamano == "":
            messagebox.showwarning("Error", "Por favor ingrese todos los datos del equipo")
            return
        try:
            tamano = int(tamano)
            self.equipo = EquipoMaraton(nombre, universidad, lenguaje, tamano)
        except ValueError as e:
            if "programadores" in str(e):
                messagebox.showwarning("Error", str(e))
            else:
                messagebox.showwarning("Error", "El tamano debe ser un numero entero")
            return
        self.resequipo.config(text=self.equipo.mostrar())
    def anadir(self):
        if self.equipo == None:
            messagebox.showwarning("Error", "Primero debe crear el equipo")
            return
        nombre = self.campo5.get()
        apellidos = self.campo6.get()
        try:
            self.equipo.anadir(nombre, apellidos)
        except EquipoLleno as e:
            messagebox.showwarning("Error", str(e))
            return
        except ValueError as e:
            messagebox.showwarning("Error", str(e))
            return
        self.campo5.delete(0, tk.END)
        self.campo6.delete(0, tk.END)
        self.resequipo.config(text=self.equipo.mostrar())
    def borrar(self):
        self.equipo = None
        self.campo1.delete(0, tk.END)
        self.campo2.delete(0, tk.END)
        self.campo3.delete(0, tk.END)
        self.campo4.delete(0, tk.END)
        self.campo5.delete(0, tk.END)
        self.campo6.delete(0, tk.END)
        self.resequipo.config(text="Datos del equipo: ")

class Ventanacontraseña(tk.Toplevel):
    def __init__(self, principal):
        super().__init__(principal)
        self.title("Contraseña valida")
        self.resizable(False, False)
        self.campos()
        self.botones()
        self.resultados()
    def campos(self):
        clave = tk.Label(self, text="Contraseña: ")
        clave.grid(row = 0, column = 0, padx = "10", pady = "5")
        self.campo1 = tk.Entry(self, width = "25", show = "#")
        self.campo1.grid(row = 0, column = 1, padx = "10")
        confirmar = tk.Label(self, text="Confirmar contraseña: ")
        confirmar.grid(row = 1, column = 0, pady = "5")
        self.campo2 = tk.Entry(self, width = "25", show = "#")
        self.campo2.grid(row = 1, column = 1)
    def botones(self):
        btnvalidar = tk.Button(self, text="Validar", command = self.validar)
        btnvalidar.grid(row = 2, column = 0, pady = "5")
        btnborrar = tk.Button(self, text="Borrar", command = self.borrar)
        btnborrar.grid(row = 2, column = 1)
    def resultados(self):
        self.resclave = tk.Label(self, text="Resultado: ")
        self.resclave.grid(row = 3, column = 0, columnspan = 2, pady = "5")
    def validar(self):
        self.resclave.config(text="Resultado: ")
        clave = self.campo1.get()
        confirmacion = self.campo2.get()
        try:
            Contraseña.validar(clave, confirmacion)
        except ValueError as e:
            messagebox.showwarning("Error", str(e))
            return
        self.resclave.config(text="Resultado: la contraseña es valida")
    def borrar(self):
        self.campo1.delete(0, tk.END)
        self.campo2.delete(0, tk.END)
        self.resclave.config(text="Resultado: ")

class Ventanaprincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Validacion de campos")
        self.resizable(False, False)
        self.botones()
    def botones(self):
        btnequipo = tk.Button(self, text="Equipo de maraton", command = self.vequipo)
        btnequipo.grid(row = 0, column = 0, padx = "15", pady = "15")
        btnclave = tk.Button(self, text="contraseña valida", command = self.vcontraseña)
        btnclave.grid(row = 0, column = 1, padx = "15", pady = "15")
    def vequipo(self):
        VentanaEquipo(self)
    def vcontraseña(self):
        Ventanacontraseña(self)

ventana = Ventanaprincipal()
ventana.mainloop()