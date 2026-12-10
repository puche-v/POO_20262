import tkinter as tk
from tkinter import ttk, messagebox, filedialog

class Empleado:
    def __init__(self, nombre, apellidos, cargo, genero, salario, dias, otros, salud, pension):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario = salario
        self.dias = dias
        self.otros = otros
        self.salud = salud
        self.pension = pension
    def salariom(self):
        return (self.salario * self.dias) + (self.otros - self.salud - self.pension)

class Nomina():
    def __init__(self):
        self.empleados = []
    def añadir(self, empleado):
        self.empleados.append(empleado)
    def total(self):
        pagototal = 0
        for i in self.empleados:
            pagototal += i.salariom()
        return pagototal
    def guardar(self, carpeta):
        ruta = carpeta + "/nomina.txt"
        archivo = open(ruta, "w", encoding="utf-8")
        for n in self.empleados:
            linea = n.nombre + " " + n.apellidos + " " + n.cargo + " " + n.genero + " sueldo: " + str(n.salariom()) + "\n"
            archivo.write(linea)
        archivo.write("Total nomina: " + str(self.total()) + "\n")
        archivo.close()
        return ruta

class VentanaAgregar(tk.Toplevel):
    def __init__(self, principal, nomina):
        super().__init__(principal)
        self.nomina = nomina
        self.resizable(False, False)
        self.geometry("400x600")
        self.title("Agregar empleado")
        self.campos()
        self.botones()
        self.resultados()

    def campos(self):
        nombre = tk.Label(self, text="Nombre: ")
        nombre.grid(row = 0, column = 0, padx = '10', pady = '5')
        self.campo1 = tk.Entry(self, width='25')
        self.campo1.grid(row= 0, column = 1, padx = '10')
        
        apellidos = tk.Label(self, text="Apellidos: ")
        apellidos.grid(row = 1, column = 0, pady = '3')
        self.campo2 = tk.Entry(self, width="25")
        self.campo2.grid(row = 1, column = 1)

        cargo = tk.Label(self, text="Cargo: ")
        cargo.grid(row = 2, column = 0, pady = '3')
        self.lista = tk.Listbox(self, height = 3, width = '25', exportselection= False)
        self.lista.insert(tk.END, "Directivo")
        self.lista.insert(tk.END, "Estrategico")
        self.lista.insert(tk.END, "Operativo")
        self.lista.grid(row = 2, column = 1)

        genero = tk.Label(self, text = "Genero: ")
        genero.grid(row = 3, column = 0, pady = '3')
        self.genero = tk.StringVar(value = "Masculino")
        marco = tk.Frame(self)
        marco.grid(row = 3, column = 1)
        g = tk.Radiobutton(marco, text="Masculino", variable = self.genero, value = "Masculino")
        g.pack(side = 'left')
        g2 = tk.Radiobutton(marco, text="Femenino", variable= self.genero, value = "Femenino")
        g2.pack(side = 'left')

        salario = tk.Label(self, text="Salario por dia: ")
        salario.grid(row = 4, column = 0, pady = '3')
        self.campo3 = tk.Entry(self, width='25')
        self.campo3.grid(row = 4, column = 1)

        dias = tk.Label(self, text = "Días trabajados: ")
        dias.grid(row = 5, column = 0, pady = '3')
        self.campo4 = tk.Spinbox(self, from_ = 1, to = 31, width = 23)
        self.campo4.grid(row = 5, column = 1)

        otros = tk.Label(self, text = 'Otros ingresos: ')
        otros.grid(row = 6, column = 0, pady = '3')
        self.campo5 = tk.Entry(self, width = '25')
        self.campo5.grid(row = 6, column = 1)

        salud = tk.Label(self, text = "Pagos por salud: ")
        salud.grid(row = 7, column = 0, pady = '3')
        self.campo6 = tk.Entry(self, width = '25')
        self.campo6.grid(row = 7, column = 1)

        pension = tk.Label(self, text = "Aporte pensional: ")
        pension.grid(row = 8, column = 0, pady= '3')
        self.campo7 = tk.Entry(self, width = '25')
        self.campo7.grid(row = 8, column = 1)

    def botones (self):
        btnañadir = tk.Button(self, text= "Añadir", command = self.agregar)
        btnañadir.grid(row = 9, column = 0)
        
        btnborrar = tk.Button(self, text="Borrar", command = self.borrar)
        btnborrar.grid(row = 9, column = 1)

    def resultados(self):
        self.resempleado = tk.Label(self, text = 'Empleado: ')
        self.resempleado.grid(row = 10, column = 0, columnspan = 2, pady = '5')

    def agregar(self):
        nombre = self.campo1.get()
        apellidos = self.campo2.get()
        if nombre == '' or apellidos == '':
            messagebox.showwarning('Error', 'Por favor ingrese nombre y apellidos')
            return
        
        cargoemp = self.lista.curselection()
        if len(cargoemp) == 0:
            messagebox.showwarning("Error", 'Por favor seleccione un cargo')
            return
        
        cargo = self.lista.get(cargoemp[0])
        genero = self.genero.get()
        try:
            salario = float(self.campo3.get())
            dias = int(self.campo4.get())
            otros = float(self.campo5.get())
            salud = float(self.campo6.get())
            pension = float(self.campo7.get())
        except ValueError:
            messagebox.showwarning("Error", "Por favor ingrese los valores bien")
            return

        empleado = Empleado(nombre, apellidos, cargo, genero, salario, dias, otros, salud, pension)
        self.nomina.añadir(empleado)
        self.borrar()
        self.resempleado.config(text="Empleado agregado: " + nombre + " " + apellidos)

    def borrar(self):
        self.campo1.delete(0, tk.END)
        self.campo2.delete(0, tk.END)
        self.campo3.delete(0, tk.END)
        self.campo4.delete(0, tk.END)
        self.campo4.delete(0, '1')
        self.campo5.delete(0, tk.END)
        self.campo6.delete(0, tk.END)
        self.campo7.delete(0, tk.END)
        self.lista.selection_clear(0, tk.END)
        self.genero.set("Masculino")
        self.resempleado.config(text="Empleado: ")

class VentanaNomina(tk.Toplevel):
    def __init__(self, principal, nomina):
        super().__init__(principal)
        self.nomina = nomina
        self.title("Nómina")
        self.resizable(False, False)
        self.tabla()
        self.resultados()

    def tabla(self):
        self.tablita = ttk.Treeview(self, columns=("nombre", "apellidos", "cargo", "sueldo"), show="headings", height=8)
        self.tablita.heading("nombre", text="Nombre")
        self.tablita.heading("apellidos", text="Apellidos")
        self.tablita.heading("cargo", text="Cargo")
        self.tablita.heading("sueldo", text="Sueldo")
        self.tablita.grid(row=0, column=0, padx='10', pady='10')
        for p in self.nomina.empleados:
            self.tablita.insert("", tk.END, values=(p.nombre, p.apellidos, p.cargo, p.salariom()))

    def resultados(self):
        self.restotal = tk.Label(self, text="Total nómina: " + str(self.nomina.total()))
        self.restotal.grid(row=1, column=0, pady='5')

class Ventanaprincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Nómina")
        self.resizable(False, False)
        self.geometry("375x120")
        self.nomina = Nomina()
        self.menu()
        texto = tk.Label(self, text="Use el menú para comenzar")
        texto.pack(pady="40")

    def menu(self):
        barra = tk.Menu(self)
        barra.add_command(label="Agregar empleado", command=self.vagregar)
        barra.add_command(label="Calcular nómina", command=self.vnomina)
        barra.add_command(label="Guardar archivo", command=self.guardar)
        self.config(menu=barra)

    def vagregar(self):
        VentanaAgregar(self, self.nomina)

    def vnomina(self):
        if len(self.nomina.empleados) == 0:
            messagebox.showwarning("Error", "No hay empleados")
            return
        VentanaNomina(self, self.nomina)

    def guardar(self):
        if len(self.nomina.empleados) == 0:
            messagebox.showwarning("Error", "No hay empleados")
            return

        carpeta = filedialog.askdirectory(title="Seleccione una carpeta")
        if carpeta == "":
            return

        try:
            ruta = self.nomina.guardar(carpeta)
        except OSError:
            messagebox.showwarning("Error", "No se pudo guardar el archivo")
            return
        messagebox.showinfo("Listo", "Archivo guardado en:\n" + ruta)

ventana = Ventanaprincipal()
ventana.mainloop()