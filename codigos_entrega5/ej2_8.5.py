import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date

def pesos(valor):
    return "$" + format(valor, ",").replace(",", ".")

class Habitacion():
    def __init__(self, numero, precio):
        self.numero = numero
        self.precio = precio
        self.ocupada = False
        self.nombre = ""
        self.apellidos = ""
        self.doc = ""
        self.fechaing = None
    def ocupar(self, nombre, apellidos, doc, fechaing):
        self.ocupada = True
        self.nombre = nombre
        self.apellidos = apellidos
        self.doc = doc
        self.fechaing = fechaing
    def liberar(self):
        self.ocupada = False
        self.nombre = ""
        self.apellidos = ""
        self.doc = ""
        self.fechaing = None
    def estado(self):
        if self.ocupada == True:
            return "No disponible"
        else:
            return "Disponible"
    def dias(self, fechasal):
        if fechasal <= self.fechaing:
            raise ValueError("Las fechas de ingreso y salida no son claras")
        else:
            return (fechasal - self.fechaing).days
    def total(self, fechasal):
        return self.dias(fechasal) * self.precio

class Hotel:
    def __init__(self):
        self.habitaciones = []
        for i in range(1, 11):
            if i <= 5:
                precio = 120000
            else:
                precio = 160000
            self.habitaciones.append(Habitacion(i, precio))
    def buscar(self, texto):
        try:
            numero = int(texto)
        except ValueError:
            raise ValueError("Por favor introduzca adecuadamente el número de habitacion")
        if numero < 1 or numero > 10:
            raise ValueError("El número de habitacion no existe")
        else:
            return self.habitaciones[numero - 1]
    
    def convertirfecha(self, texto):
        try:
            return datetime.strptime(texto, "%d/%m/%Y").date()
        except ValueError:
            raise ValueError("Por favor introduzca la fecha en formato dia/mes/año")

    def registrar(self, habitacion, nombre, apellidos, doc, tfecha):
        if nombre == "" or apellidos == "" or doc == "" or tfecha == "":
            raise ValueError("Por favor aseguere de llenar bien la información")
        if not doc.isdigit():
            raise ValueError("El documento no es válido")
        if habitacion.ocupada == True:
            raise ValueError("La habitación se encuentra ocupada")
        fecha = self.convertirfecha(tfecha)
        habitacion.ocupar(nombre, apellidos, doc, fecha)

class VentanaHabit(tk.Toplevel):
    def __init__(self, principal, hotel):
        super().__init__(principal)
        self.hotel = hotel
        self.title("Consultar habitaciones")
        self.resizable(False, False)
        self.tabla()
        self.campos()
        self.botones()
        self.actualizar()
    
    def tabla(self):
        self.tablita = ttk.Treeview(self, columns=("numero", "precio", "estado"), show = "headings", height=10)
        self.tablita.heading("numero", text="habitacion")
        self.tablita.heading("precio", text="precio por día")
        self.tablita.heading("estado", text="estado")
        self.tablita.column("numero", width=90, anchor="center")
        self.tablita.column("precio", width=90, anchor="center")
        self.tablita.column("estado", width=90, anchor="center")
        self.tablita.grid(row = 0, column = 0, padx= '10', pady = '10')
    
    def campos(self):
        numero = tk.Label(self, text="Numero de la habitación a ocupar: ")
        numero.grid(row = 1, column = 0, pady = '3')
        self.campo1 = tk.Entry(self, width= '10')
        self.campo1.grid(row = 1, column = 1)

    def botones(self):
        btnocupar = tk.Button(self, text="ocupar habitación", command = self.ocupar)
        btnocupar.grid(row = 2, column = 0)
    
    def actualizar(self):
        for fila in self.tablita.get_children():
            self.tablita.delete(fila)
        for p in self.hotel.habitaciones:
            self.tablita.insert("", tk.END, values = (p.numero, pesos(p.precio), p.estado()))
    
    def ocupar(self):
        try:
            habitacion = self.hotel.buscar(self.campo1.get())
        except ValueError:
            messagebox.showwarning("Error", "Hubo un error al ocupar la habitación")
            return
        if habitacion.ocupada:
            messagebox.showwarning("Error", f"La habitación {habitacion.numero} no está disponible")
            return
        self.campo1.delete(0, tk.END)
        VentanaIngreso(self, self.hotel, habitacion)
class VentanaIngreso(tk.Toplevel):
    def __init__(self, principal, hotel, habitacion):
        super().__init__(principal)
        self.padre = principal
        self.hotel = hotel
        self.habitacion = habitacion
        self.title("Registrar huesped")
        self.resizable(False, False)
        self.campos()
        self.botones()
    
    def campos(self):
        info = tk.Label(self, text = f"habitacion {self.habitacion.numero}, {self.habitacion.precio} por día")
        info.grid(row = 0, column = 0, padx = '10', pady = '10')
        fecha = tk.Label(self, text="fecha de ingreso (dia/mes/año): ")
        fecha.grid(row = 1, column = 0)
        self.campo1 = tk.Entry(self, width= '20')
        self.campo1.grid(row = 1, column = 1)
        self.campo1.insert(0, date.today().strftime('%d/%m/%Y'))

        nombre = tk.Label(self, text="Nombre: ")
        nombre.grid(row = 2, column = 0)
        self.campo2 = tk.Entry(self, width='25')
        self.campo2.grid(row = 2, column = 1)

        apellidos = tk.Label(self, text="Apellidos: ")
        apellidos.grid(row=3, column=0, pady='3')
        self.campo3 = tk.Entry(self, width='25')
        self.campo3.grid(row=3, column=1)

        documento = tk.Label(self, text="Número de documento: ")
        documento.grid(row=4, column=0, pady='3')
        self.campo4 = tk.Entry(self, width='25')
        self.campo4.grid(row=4, column=1)

    def botones(self):
        btnregistrar = tk.Button(self, text="Registrar", command=self.registrar)
        btnregistrar.grid(row=5, column=0, columnspan=2, pady='10')

    def registrar(self):
        try:
            self.hotel.registrar(self.habitacion, self.campo2.get(), self.campo3.get(), self.campo4.get(), self.campo1.get())
        except ValueError:
            messagebox.showwarning("Error", "Hubo un error en el registro")
            return
        messagebox.showinfo("Registro exitoso", f"La habitación {self.habitacion.numero} quedó registrada correctamente")
        self.padre.actualizar()
        self.destroy()

class VentanaSalida(tk.Toplevel):
    def __init__(self, principal, hotel):
        super().__init__(principal)
        self.hotel = hotel
        self.title("Salida de huéspedes")
        self.resizable(False, False)
        self.campos()
        self.botones()

    def campos(self):
        numero = tk.Label(self, text="Número de habitación a entregar: ")
        numero.grid(row=0, column=0, padx='10', pady='10')
        self.campo1 = tk.Entry(self, width='10')
        self.campo1.grid(row=0, column=1, padx='10')

    def botones(self):
        btncontinuar = tk.Button(self, text="Continuar", command=self.continuar)
        btncontinuar.grid(row=1, column=0, columnspan=2, pady='10')

    def continuar(self):
        try:
            habitacion = self.hotel.buscar(self.campo1.get())
        except ValueError:
            messagebox.showwarning("Error", "Hubo un error en la entrega de la habitacion")
            return
        if not habitacion.ocupada:
            messagebox.showwarning("Error", f"La habitación {habitacion.numero} no está ocupada")
            return
        VentanaRegistroSalida(self, self.hotel, habitacion)

class VentanaRegistroSalida(tk.Toplevel):
    def __init__(self, principal, hotel, habitacion):
        super().__init__(principal)
        self.padre = principal
        self.hotel = hotel
        self.habitacion = habitacion
        self.title("Registrar salida")
        self.resizable(False, False)
        self.campos()
        self.botones()
        self.resultados()
    
    def campos(self):
        info = f"habitacion {self.habitacion.numero} \n Huesped: {self.habitacion.nombre} {self.habitacion.apellidos} \n Fecha de ingreso: {self.habitacion.fechaing.strftime("%d/%m/%Y")}"
        info2 = tk.Label(self, text=info)
        info2.grid(row = 0, column = 0, padx = '10', pady = '10')
        fecha = tk.Label(self, text="Fecha de salida (dia/mes/año): ")
        fecha.grid(row = 1, column = 0, padx = '10', pady = '3')
        self.campo1 = tk.Entry(self, width = '20')
        self.campo1.grid(row = 1, column = 1, padx = '10')
    def botones(self):
        btnconfirmar = tk.Button(self, text="confirmar fecha", command=self.confirmar)
        btnconfirmar.grid(row=2, column=0, columnspan=2, pady='5')

        marco = tk.Frame(self)
        marco.grid(row=3, column=0, pady='5')
        self.btncalcular = tk.Button(marco, text="Calcular", state="disabled", command=self.calcular)
        self.btncalcular.pack(side="left", padx='5')
        self.btnsalida = tk.Button(marco, text="Registrar salida", state="disabled", command=self.registrarsalida)
        self.btnsalida.pack(side="left", padx='5')
    def resultados(self):
        self.resdias = tk.Label(self, text="Dias de alojamiento: ")
        self.resdias.grid(row = 4, column = 0)
        self.restotal = tk.Label(self, text="Total a pagar: ")
        self.restotal.grid(row = 5, column = 0)
    def leerfecha(self):
        try:
            fecha = self.hotel.convertirfecha(self.campo1.get())
            self.habitacion.dias(fecha)
        except ValueError:
            messagebox.showwarning("Error", "La fecha no ha podido ser validada")
            return None
        return fecha
    
    def confirmar(self):
        self.resdias.config(text="Dias de alojamiento: ")
        self.restotal.config(text="Total a pagar: ")
        self.btnsalida.config(state="disabled")
        fecha = self.leerfecha()
        if fecha == None:
            self.btncalcular.config(state="disabled")
            return
        else:
            self.btncalcular.config(state="normal")
    def calcular(self):
        fecha = self.leerfecha()
        if fecha == None:
            return
        else:
            dias = self.habitacion.dias(fecha)
            total = self.habitacion.total(fecha)
            self.resdias.config(text=f"Dias de alojamiento: {dias}")
            self.restotal.config(text=f"Total a pagar: {pesos(total)}")
            self.btnsalida.config(state = "normal")
    def registrarsalida(self):
        numero = self.habitacion.numero
        self.habitacion.liberar()
        messagebox.showinfo("Habitación desocupada", f"Salida registrada, la habitacion {self.habitacion.numero} esta disponible a partir de ahora")
        self.padre.destroy()

class Ventanaprincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hotel")
        self.geometry("310x120")
        self.resizable(False, False)
        self.hotel = Hotel()
        self.menu()
        texto = tk.Label(self, text="Use el menú para comenzar")
        texto.pack(pady="40")

    def menu(self):
        barra = tk.Menu(self)
        barra.add_command(label="Consultar habitaciones", command=self.vconsultar)
        barra.add_command(label="Salida de huéspedes", command=self.vsalida)
        self.config(menu=barra)

    def vconsultar(self):
        VentanaHabit(self, self.hotel)

    def vsalida(self):
        VentanaSalida(self, self.hotel)


ventana = Ventanaprincipal()
ventana.mainloop()