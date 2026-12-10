import tkinter as tk


class PruebaExcepciones:
    """Clase sin atributos. Cada método ejecuta un bloque try y devuelve
    las líneas que ese bloque imprime, para mostrarlas en la ventana."""

    # Bloque 1: división por cero
    @staticmethod
    def bloque_division() -> list:
        salida = []
        try:
            salida.append("Ingresando al primer try")
            cociente = 10000 / 0                         # Se lanza ZeroDivisionError
            salida.append("Después de la división")      # Nunca se ejecuta
        except ArithmeticError:                          # ZeroDivisionError es un tipo de ArithmeticError
            salida.append("División por cero")
        finally:
            salida.append("Ingresando al primer finally")   # El finally siempre se ejecuta
        return salida

    # Bloque 2: llamar a un método de un objeto nulo
    @staticmethod
    def bloque_objeto_nulo() -> list:
        salida = []
        try:
            salida.append("Ingresando al segundo try")
            objeto = None
            objeto.to_string()                           # Se lanza AttributeError (en Java: NullPointerException)
            salida.append("Imprimiendo objeto")          # Nunca se ejecuta
        except ArithmeticError:                          # La excepción lanzada no es de este tipo
            salida.append("División por cero")
        except Exception:                                # Aquí sí se captura
            salida.append("Ocurrió una excepción")
        finally:
            salida.append("Ingresando al segundo finally")
        return salida

    # Programa completo del libro: el bloque 1 y luego el bloque 2, en ese orden
    @staticmethod
    def programa_completo() -> list:
        return PruebaExcepciones.bloque_division() + PruebaExcepciones.bloque_objeto_nulo()

    # Bloque 3 (propuesto): convertir a número un texto que no lo es
    @staticmethod
    def bloque_formato_numero() -> list:
        salida = []
        try:
            salida.append("Ingresando al try del bloque 3")
            numero = int("Número")                       # Se lanza ValueError
            salida.append(str(numero))                   # Nunca se ejecuta
        except ValueError:
            salida.append("Excepción de formato de número")
        finally:
            salida.append("Ingresando al finally")
        return salida

    # Bloque 4 (propuesto): acceder a una posición que no existe en un texto
    @staticmethod
    def bloque_indice_texto() -> list:
        salida = []
        try:
            salida.append("Ingresando al try del bloque 4")
            texto = "Programación"                       # Tiene 12 caracteres (posiciones 0 a 11)
            caracter = texto[12]                         # Se lanza IndexError
            salida.append(caracter)                      # Nunca se ejecuta
        except IndexError:
            salida.append("Índice de string por fuera del límite")
        return salida


class VentanaPrincipal(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Ejercicio 6.4 - Manejo de excepciones")
        self.geometry("480x470")
        self.resizable(False, False)
        self.crear_componentes()

    def crear_componentes(self):
        tk.Label(self, text="Selecciona un bloque de código para ejecutar:",
                 font=("Arial", 11, "bold")).pack(pady=12)

        # Cada botón guarda el método que debe ejecutar.
        # "f=funcion" hace que cada botón recuerde SU método (si no, todos usarían el último)
        botones = [
            ("Programa completo (bloques 1 y 2)", PruebaExcepciones.programa_completo),
            ("Bloque 1: División por cero", PruebaExcepciones.bloque_division),
            ("Bloque 2: Objeto nulo (NullPointer)", PruebaExcepciones.bloque_objeto_nulo),
            ("Bloque 3: Formato de número", PruebaExcepciones.bloque_formato_numero),
            ("Bloque 4: Índice de String", PruebaExcepciones.bloque_indice_texto),
        ]
        for texto, funcion in botones:
            tk.Button(self, text=texto, width=40,
                      command=lambda f=funcion: self.clic_ejecutar(f)).pack(pady=3)

        tk.Button(self, text="Limpiar", width=40, command=self.clic_limpiar).pack(pady=3)

        tk.Label(self, text="Salida del programa:").pack(anchor="w", padx=20, pady=(10, 0))
        self.salida = tk.Text(self, height=9, state="disabled")
        self.salida.pack(padx=20, pady=5, fill="both", expand=True)

    # Ejecuta el método del botón y muestra las líneas que generó
    def clic_ejecutar(self, funcion):
        self.mostrar(funcion())

    def clic_limpiar(self):
        self.mostrar([])

    def mostrar(self, lineas: list):
        self.salida.config(state="normal")
        self.salida.delete("1.0", tk.END)
        self.salida.insert("1.0", "\n".join(lineas))
        self.salida.config(state="disabled")


if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop()