import tkinter as tk
from tkinter import messagebox, filedialog, ttk

class Contacto:
    def __init__(self, nombre, apellidos, numero):
        self.nombre = nombre
        self.apellidos = apellidos
        self.numero = numero
class Agenda:
    def __init__(self):
        self.contactos = []
    def agregar(self, nombre, apellidos, numero):
        if nombre == "" or apellidos == "" or numero == "":
            raise ValueError("Por favor rellene los datos necesarios para agregar al contacto")
        if "," in nombre or "," in apellidos or "," in numero:
            raise ValueError("Por favor no use comas al agregar al contacto")
        if not numero.isdigit():
            raise ValueError("Por favor ingrese un número válido")
        nuevo = Contacto(nombre, apellidos, numero)
        for i in self.contactos:
            if i.nombre == nuevo.nombre and i.apellidos == nuevo.apellidos or i.numero == nuevo.numero:
                raise ValueError("El contacto ya existe, si desea puede actualizarlo")
        
        self.contactos.append(nuevo)
    def guardar(self, carpeta="."):
        ruta = carpeta + "/contactos.txt"
        archivo = open(ruta, "w", encoding="utf-8")
        for n in self.contactos:
            linea = n.nombre + "," + n.apellidos + "," + n.numero + "\n"
            archivo.write(linea)
        archivo.close()
        return ruta
    def leer(self):
        return self.contactos
    def buscar(self, numero):
        for p in self.contactos:
            if p.numero == numero:
                return p
        return None
    def actualizar(self, nombre, apellidos, numero):
        if nombre == "" or apellidos == "" or numero == "":
            raise ValueError("Por favor rellene los datos necesarios para agregar al contacto")
        if "," in nombre or "," in apellidos or "," in numero:
            raise ValueError("Por favor no use comas al agregar al contacto")
        if not numero.isdigit():
            raise ValueError("Por favor ingrese un número válido")
        busqueda = self.buscar(numero)
        if busqueda == None:
            raise ValueError("No se encontró al contacto")
        else:
            busqueda.nombre = nombre
            busqueda.apellidos = apellidos
            busqueda.numero = numero
    def eliminar(self, numero):
        busqueda = self.buscar(numero)
        if busqueda == None:
            raise ValueError("No se encontró al contacto")
        else:
            self.contactos.remove(busqueda)
    def cargar(self, carpeta="."):
        ruta = carpeta + "/contactos.txt"
        self.contactos = []
        archivo = open(ruta, "r", encoding="utf-8")
        for x in archivo:
            x = x.strip()
            if x != "":
                datos = x.split(",")
                self.agregar(datos[0], datos[1], datos[2])
        archivo.close()
        return ruta

class Ventana(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Contactos")
        self.resizable(False, False)
        self.agenda = Agenda()
        self.menu()
        self.campos()
        self.botones()
        self.tabla()
        self.resultados()
        try:
            self.agenda.cargar()
        except (OSError, ValueError, IndexError):
            pass
        self.leer()

    def menu(self):
        barra = tk.Menu(self)
        barra.add_command(label="Guardar archivo", command = self.guardar)
        barra.add_command(label="Cargar archivo", command = self.cargar)
        self.config(menu=barra)
    def campos(self):
        nombre = tk.Label(self, text = "Nombre: ")
        nombre.grid(row = 0, column = 0, padx = '10', pady = '5')
        self.campo1 = tk.Entry(self, width = "25")
        self.campo1.grid(row = 0, column = 1, padx = "10")
        apellidos = tk.Label(self, text="Apellidos: ")
        apellidos.grid(row = 1, column = 0, pady = "3")
        self.campo2 = tk.Entry(self, width = "25")
        self.campo2.grid(row = 1, column = 1)
        numero = tk.Label(self, text="Numero: ")
        numero.grid(row = 2, column = 0, pady = "3")
        self.campo3 = tk.Entry(self, width = "25")
        self.campo3.grid(row = 2, column = 1)
    def botones(self):
        marco = tk.Frame(self)
        marco.grid(row = 3, column = 0)
        btncrear = tk.Button(marco, text="Crear", command = self.crear)
        btncrear.pack(side = "left", padx = "5")
        btnleer = tk.Button(marco, text="Leer", command = self.leer)
        btnleer.pack(side = "left", padx = "5")
        btnactualizar = tk.Button(marco, text="Actualizar", command = self.actualizar)
        btnactualizar.pack(side = "left", padx = "5")
        btneliminar = tk.Button(marco, text="Borrar", command = self.eliminar)
        btneliminar.pack(side = "left", padx = "5")
        btnlimpiar = tk.Button(marco, text="Limpiar", command = self.limpiar)
        btnlimpiar.pack(side = "left", padx = "5")
    def tabla(self):
        self.tablita = ttk.Treeview(self, columns = ("nombre", "apellidos", "numero"), show="headings", height = 8)
        self.tablita.heading("nombre", text="Nombre")
        self.tablita.heading("apellidos", text="Apellidos")
        self.tablita.heading("numero", text="Numero")
        self.tablita.column("nombre", width = 120)
        self.tablita.column("apellidos", width = 140)
        self.tablita.column("numero", width = 110)
        self.tablita.grid(row = 4, column = 0, columnspan = 2, padx = "10", pady = "5")
    def resultados(self):
        self.resmensaje = tk.Label(self, text="Mensaje: ")
        self.resmensaje.grid(row = 5, column = 0)

    def crear(self):
        try:
            self.agenda.agregar(self.campo1.get(), self.campo2.get(), self.campo3.get())
        except ValueError:
            messagebox.showwarning("Error", "Hubo un error al crear el contacto")
            return
        self.agenda.guardar()
        self.limpiar()
        self.leer()
        self.resmensaje.config(text="Mensaje: contacto creado")

    def leer(self):
        for fila in self.tablita.get_children():
            self.tablita.delete(fila)
        for c in self.agenda.contactos:
            self.tablita.insert("", tk.END, values = (c.nombre, c.apellidos, c.numero))
        self.resmensaje.config(text="Mensaje: contactos mostrados")

    def actualizar(self):
        try:
            self.agenda.actualizar(self.campo1.get(), self.campo2.get(), self.campo3.get())
        except ValueError as p:
            messagebox.showwarning("Error", str(p))
            return
        self.agenda.guardar()
        self.limpiar()
        self.leer()
        self.resmensaje.config(text="Mensaje: contacto actualizado")

    def eliminar(self):
        numero = self.campo3.get()
        if numero == "":
            messagebox.showwarning("Error", "Ingrese el numero del contacto que quiere eliminar")
            return
        if not messagebox.askyesno("Confirmar", f"Desea eliminar el contacto {numero}?"):
            return
        try:
            self.agenda.eliminar(numero)
        except ValueError as p:
            messagebox.showwarning("Error", str(p))
            return
        self.agenda.guardar()
        self.limpiar()
        self.leer()
        self.resmensaje.config(text="Mensaje: contacto eliminado")
    def limpiar(self):
        self.campo1.delete(0, tk.END)
        self.campo2.delete(0, tk.END)
        self.campo3.delete(0, tk.END)

    def guardar(self):
        if len(self.agenda.contactos) == 0:
            messagebox.showwarning("Error", "No hay contactos para guardar")
            return
        carpeta = filedialog.askdirectory(title="Seleccione una carpeta")
        if carpeta == "":
            return
        try:
            ruta = self.agenda.guardar(carpeta)
        except OSError:
            messagebox.showwarning("Error", "No se pudo guardar el archivo")
            return
        messagebox.showinfo("Listo", f"Archivo guardado en:\n {ruta}")

    def cargar(self):
        carpeta = filedialog.askdirectory(title="Seleccione la carpeta con contactos.txt")
        if carpeta == "":
            return
        try:
            self.agenda.cargar(carpeta)
        except (OSError, ValueError, IndexError):
            messagebox.showwarning("Error", "No se pudo leer el archivo contactos.txt")
            return
        self.limpiar()
        self.leer()
        self.resmensaje.config(text="Mensaje: archivo cargado")

ventana = Ventana()
ventana.mainloop()