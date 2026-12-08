import math
import tkinter as tk
from tkinter import messagebox

class Calculos():
    def logaritmo(valor):
        if valor <= 0:
            raise ArithmeticError("El numero debe ser positivo y mayor que cero")
        return math.log(valor)
    def raizcuadrada(valor):
        if valor <= 0:
            raise ArithmeticError("El numero debe ser positivo y mayor que cero")
        return math.sqrt(valor)
    def pendiente(x1, y1, x2, y2):
        if x1 == x2:
            raise ArithmeticError("La recta es vertical, no tiene pendiente")
        return (y2 - y1) / (x2 - x1)
    def puntomedio(x1, y1, x2, y2):
        xm = (x1 + x2) / 2
        ym = (y1 + y2) / 2
        return xm, ym
    def raices(a, b, c):
        if a == 0:
            raise ArithmeticError("El valor de a no puede ser cero")
        disc = b**2 - 4*a*c
        if disc < 0:
            raise ArithmeticError("La ecuacion no tiene raices reales")
        r1 = (-b + math.sqrt(disc)) / (2*a)
        r2 = (-b - math.sqrt(disc)) / (2*a)
        return r1, r2
    def cambiarbase(numero, base):
        if numero < 0:
            raise ArithmeticError("El numero no puede ser negativo")
        if base < 2 or base > 16:
            raise ArithmeticError("La base debe estar entre 2 y 16")
        if numero == 0:
            return "0"
        digitos = "0123456789ABCDEF"
        resultado = ""
        while numero > 0:
            resultado = digitos[numero % base] + resultado
            numero = numero // base
        return resultado


class VentanaLogaritmo(tk.Toplevel):
    def __init__(self, principal):
        super().__init__(principal)
        self.title("Logaritmo y raiz")
        self.resizable(False, False)
        self.valores()

    def valores(self):
        valor = tk.Label(self, text="Valor: ")
        valor.grid(row=0, column=0, pady='5', padx=10)
        self.campo1 = tk.Entry(self, width='15')
        self.campo1.grid(row=0, column=1, padx=10)

        btncalcular = tk.Button(self, text="Calcular", command=self.calcular)
        btncalcular.grid(row=1, column=1, pady=5)

        self.reslog = tk.Label(self, text="Logaritmo neperiano: ")
        self.reslog.grid(row=2, column=0, columnspan=2)
        self.resraiz = tk.Label(self, text="Raiz cuadrada: ")
        self.resraiz.grid(row=3, column=0, columnspan=2)

    def calcular(self):
        self.reslog.config(text="Logaritmo neperiano: ")
        self.resraiz.config(text="Raiz cuadrada: ")
        try:
            valor = float(self.campo1.get())
        except ValueError:
            messagebox.showwarning("Error", "Por favor ingresar el valor en numeros")
            return
        try:
            log = Calculos.logaritmo(valor)
            raiz = Calculos.raizcuadrada(valor)
        except ArithmeticError:
            messagebox.showwarning("Error", "El numero debe ser positivo y mayor que cero")
            return
        self.reslog.config(text="Logaritmo neperiano: " + str(round(log, 2)))
        self.resraiz.config(text="Raiz cuadrada: " + str(round(raiz, 2)))


class VentanaRecta(tk.Toplevel):
    def __init__(self, principal):
        super().__init__(principal)
        self.title("Pendiente y punto medio")
        self.resizable(False, False)
        self.valores()

    def valores(self):
        lx1 = tk.Label(self, text="x1: ")
        lx1.grid(row=0, column=0, pady='5', padx=10)
        self.campo1 = tk.Entry(self, width='15')
        self.campo1.grid(row=0, column=1, padx=10)
        ly1 = tk.Label(self, text="y1: ")
        ly1.grid(row=1, column=0)
        self.campo2 = tk.Entry(self, width='15')
        self.campo2.grid(row=1, column=1)
        lx2 = tk.Label(self, text="x2: ")
        lx2.grid(row=2, column=0)
        self.campo3 = tk.Entry(self, width='15')
        self.campo3.grid(row=2, column=1)
        ly2 = tk.Label(self, text="y2: ")
        ly2.grid(row=3, column=0)
        self.campo4 = tk.Entry(self, width='15')
        self.campo4.grid(row=3, column=1)

        btncalcular = tk.Button(self, text="Calcular", command=self.calcular)
        btncalcular.grid(row=4, column=1, pady=5)

        self.respend = tk.Label(self, text="Pendiente: ")
        self.respend.grid(row=5, column=0, columnspan=2)
        self.respunto = tk.Label(self, text="Punto medio: ")
        self.respunto.grid(row=6, column=0, columnspan=2)

    def calcular(self):
        self.respend.config(text="Pendiente: ")
        self.respunto.config(text="Punto medio: ")
        try:
            x1 = float(self.campo1.get())
            y1 = float(self.campo2.get())
            x2 = float(self.campo3.get())
            y2 = float(self.campo4.get())
        except ValueError:
            messagebox.showwarning("Error", "Por favor ingresar los valores en numeros")
            return

        xm, ym = Calculos.puntomedio(x1, y1, x2, y2)
        self.respunto.config(text="Punto medio: (" + str(round(xm, 2)) + ", " + str(round(ym, 2)) + ")")

        try:
            m = Calculos.pendiente(x1, y1, x2, y2)
        except ArithmeticError:
            messagebox.showwarning("Error", "La recta es vertical, no tiene pendiente")
            return
        self.respend.config(text="Pendiente: " + str(round(m, 2)))


class VentanaCuadratica(tk.Toplevel):
    def __init__(self, principal):
        super().__init__(principal)
        self.title("Ecuacion cuadratica")
        self.resizable(False, False)
        self.valores()

    def valores(self):
        la = tk.Label(self, text="a: ")
        la.grid(row=0, column=0, pady='5', padx=10)
        self.campo1 = tk.Entry(self, width='15')
        self.campo1.grid(row=0, column=1, padx=10)
        lb = tk.Label(self, text="b: ")
        lb.grid(row=1, column=0)
        self.campo2 = tk.Entry(self, width='15')
        self.campo2.grid(row=1, column=1)
        lc = tk.Label(self, text="c: ")
        lc.grid(row=2, column=0)
        self.campo3 = tk.Entry(self, width='15')
        self.campo3.grid(row=2, column=1)

        btncalcular = tk.Button(self, text="Calcular", command=self.calcular)
        btncalcular.grid(row=3, column=1, pady=5)

        self.resraiz1 = tk.Label(self, text="Raiz 1: ")
        self.resraiz1.grid(row=4, column=0)
        self.resraiz2 = tk.Label(self, text="Raiz 2: ")
        self.resraiz2.grid(row=5, column=0)

    def calcular(self):
        self.resraiz1.config(text="Raiz 1: ")
        self.resraiz2.config(text="Raiz 2: ")
        try:
            a = float(self.campo1.get())
            b = float(self.campo2.get())
            c = float(self.campo3.get())
        except ValueError:
            messagebox.showwarning("Error", "Por favor ingresar los valores en numeros")
            return
        try:
            r1, r2 = Calculos.raices(a, b, c)
        except ArithmeticError as e:
            messagebox.showwarning("Error", str(e))
            return
        self.resraiz1.config(text="Raiz 1: " + str(round(r1, 2)))
        self.resraiz2.config(text="Raiz 2: " + str(round(r2, 2)))


class VentanaBase(tk.Toplevel):
    def __init__(self, principal):
        super().__init__(principal)
        self.title("Cambio de base")
        self.resizable(False, False)
        self.valores()

    def valores(self):
        lnumero = tk.Label(self, text="Numero (base 10): ")
        lnumero.grid(row=0, column=0, pady='5', padx=10)
        self.campo1 = tk.Entry(self, width='15')
        self.campo1.grid(row=0, column=1, padx=10)
        lbase = tk.Label(self, text="Nueva base (2 a 16): ")
        lbase.grid(row=1, column=0)
        self.campo2 = tk.Entry(self, width='15')
        self.campo2.grid(row=1, column=1)

        btncalcular = tk.Button(self, text="Convertir", command=self.calcular)
        btncalcular.grid(row=2, column=1, pady=5)

        self.resbase = tk.Label(self, text="Resultado: ")
        self.resbase.grid(row=3, column=0, columnspan=2)

    def calcular(self):
        self.resbase.config(text="Resultado: ")
        try:
            numero = int(self.campo1.get())
            base = int(self.campo2.get())
        except ValueError:
            messagebox.showwarning("Error", "Por favor ingresar numeros enteros")
            return
        try:
            resultado = Calculos.cambiarbase(numero, base)
        except ArithmeticError as e:
            messagebox.showwarning("Error", str(e))
            return
        self.resbase.config(text="Resultado: " + resultado)


class Ventanaprincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculos numericos")
        self.botones()

    def botones(self):
        btnlog = tk.Button(self, text="Logaritmo y raiz", command=self.vlogaritmo)
        btnlog.grid(row=0, column=0, padx='15', pady='15')
        btnrecta = tk.Button(self, text="Pendiente y punto medio", command=self.vrecta)
        btnrecta.grid(row=0, column=1, padx='15', pady='15')
        btncuad = tk.Button(self, text="Ecuacion cuadratica", command=self.vcuadratica)
        btncuad.grid(row=1, column=0, padx='15', pady='15')
        btnbase = tk.Button(self, text="Cambio de base", command=self.vbase)
        btnbase.grid(row=1, column=1, padx='15', pady='15')

    def vlogaritmo(self):
        VentanaLogaritmo(self)
    def vrecta(self):
        VentanaRecta(self)
    def vcuadratica(self):
        VentanaCuadratica(self)
    def vbase(self):
        VentanaBase(self)

ventana = Ventanaprincipal()
ventana.mainloop()