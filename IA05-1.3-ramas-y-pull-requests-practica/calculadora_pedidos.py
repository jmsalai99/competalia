"""Calculadora de pedidos del curso IA05. Punto de partida de la práctica.

Regla P-01: se admiten descuentos enteros del 0 % al 100 %, ambos
incluidos. Un valor fuera de ese intervalo debe rechazarse.
Regla P-02: el importe final se redondea al céntimo (ROUND_HALF_UP).
"""
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import tkinter as tk
from tkinter import ttk


def descuento(base_eur: str, porcentaje: int) -> Decimal:
    base = Decimal(base_eur)
    if base < 0:
        raise ValueError("La base debe ser no negativa")
    if not 0 <= porcentaje <= 100:
        raise ValueError("El descuento debe estar entre 0 y 100 %")
    neto = base * (Decimal(100) - Decimal(porcentaje)) / Decimal(100)
    return neto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


class Calculadora(ttk.Frame):
    def __init__(self, ventana: tk.Tk) -> None:
        super().__init__(ventana, padding=(42, 30))
        self.pack(fill="both", expand=True)
        self.columnconfigure((0, 1), weight=1)
        self.importe = tk.StringVar()
        self.porcentaje = tk.StringVar()
        self.resultado = tk.StringVar(value="—")
        self.detalle = tk.StringVar(value="Introduce los datos y pulsa Calcular.")

        ttk.Label(self, text="Calculadora de pedidos", style="Titulo.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w"
        )
        ttk.Label(self, text="Regla del ejercicio · descuentos del 0 % al 100 %",
                  style="Detalle.TLabel").grid(
            row=1, column=0, columnspan=2, sticky="w", pady=(6, 25)
        )
        ttk.Label(self, text="Importe del pedido (€)", style="Campo.TLabel").grid(
            row=2, column=0, sticky="w"
        )
        ttk.Label(self, text="Descuento (%)", style="Campo.TLabel").grid(
            row=2, column=1, sticky="w"
        )
        self.entrada_importe = ttk.Entry(self, textvariable=self.importe,
                                         font=("Segoe UI", 19), width=15)
        self.entrada_importe.grid(row=3, column=0, sticky="ew", padx=(0, 18), pady=(6, 15))
        self.entrada_porcentaje = ttk.Entry(self, textvariable=self.porcentaje,
                                            font=("Segoe UI", 19), width=15)
        self.entrada_porcentaje.grid(row=3, column=1, sticky="ew", pady=(6, 15))
        self.boton = ttk.Button(self, text="Calcular", style="Accion.TButton",
                                command=self.calcular)
        self.boton.grid(row=4, column=0, sticky="w", pady=(0, 20))

        salida = ttk.Frame(self, padding=(19, 14), style="Tarjeta.TFrame")
        salida.grid(row=5, column=0, columnspan=2, sticky="ew")
        ttk.Label(salida, text="TOTAL DEL PEDIDO", style="Etiqueta.TLabel").pack(anchor="w")
        self.etiqueta_resultado = ttk.Label(salida, textvariable=self.resultado,
                                            style="Resultado.TLabel")
        self.etiqueta_resultado.pack(anchor="w")
        ttk.Label(salida, textvariable=self.detalle, style="Mensaje.TLabel",
                  wraplength=640).pack(anchor="w", pady=(2, 0))

        ventana.bind("<Return>", lambda _evento: self.calcular())
        self.entrada_importe.focus_set()

    def calcular(self) -> None:
        try:
            importe = Decimal(self.importe.get().strip().replace(",", "."))
            if not importe.is_finite():
                raise InvalidOperation
            porcentaje = int(self.porcentaje.get().strip())
        except (InvalidOperation, ValueError):
            self.mostrar_error("Indica un importe y un porcentaje entero.")
            return

        try:
            total = descuento(str(importe), porcentaje)
        except (InvalidOperation, ValueError) as error:
            self.mostrar_error(str(error) if isinstance(error, ValueError)
                               else "El importe está fuera del rango de cálculo.")
            return

        self.etiqueta_resultado.configure(style="Resultado.TLabel")
        self.resultado.set(f"{total:.2f}".replace(".", ",") + " €")
        self.detalle.set(f"Importe inicial: {importe:.2f}".replace(".", ",") +
                         f" €   ·   Descuento: {porcentaje} %")

    def mostrar_error(self, mensaje: str) -> None:
        self.etiqueta_resultado.configure(style="Error.TLabel")
        self.resultado.set("Entrada rechazada")
        self.detalle.set(mensaje)


def crear_ventana(titulo: str = "Calculadora de pedidos") -> tuple[tk.Tk, Calculadora]:
    ventana = tk.Tk()
    ventana.title(titulo)
    ventana.geometry("810x520")
    ventana.minsize(630, 490)
    estilo = ttk.Style(ventana)
    estilo.theme_use("clam")
    fondo, tinta, tarjeta = "#f4f7f8", "#18303a", "#e4eeef"
    estilo.configure("TFrame", background=fondo)
    estilo.configure("TLabel", background=fondo, foreground=tinta)
    estilo.configure("Titulo.TLabel", font=("Segoe UI", 28, "bold"))
    estilo.configure("Detalle.TLabel", font=("Segoe UI", 13), foreground="#45626e")
    estilo.configure("Campo.TLabel", font=("Segoe UI", 13, "bold"))
    estilo.configure("TEntry", padding=5, fieldbackground="#ffffff", foreground=tinta)
    estilo.configure("Accion.TButton", font=("Segoe UI", 14, "bold"),
                     background="#0e4a4f", foreground="#ffffff", padding=(18, 8))
    estilo.map("Accion.TButton", background=[("active", "#17636a")])
    estilo.configure("Tarjeta.TFrame", background=tarjeta)
    estilo.configure("Etiqueta.TLabel", background=tarjeta, font=("Segoe UI", 11, "bold"))
    estilo.configure("Resultado.TLabel", background=tarjeta, foreground="#0e4a4f",
                     font=("Segoe UI", 28, "bold"))
    estilo.configure("Error.TLabel", background=tarjeta, foreground="#9d282a",
                     font=("Segoe UI", 24, "bold"))
    estilo.configure("Mensaje.TLabel", background=tarjeta, font=("Segoe UI", 13))
    return ventana, Calculadora(ventana)


if __name__ == "__main__":
    ventana, _ = crear_ventana()
    ventana.mainloop()
