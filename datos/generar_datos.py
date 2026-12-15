"""Genera datos/movimientos_2025.csv con movimientos bancarios ficticios.

Los datos son inventados y siempre iguales (semilla fija), para que los
resultados del trabajo de ejemplo sean únicos.

Uso: python datos/generar_datos.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

SEMILLA = 2025
rng = np.random.default_rng(SEMILLA)
filas = []


def anotar(fecha, concepto, categoria, importe):
    filas.append((pd.Timestamp(fecha), concepto, categoria, round(float(importe), 2)))


def dia_al_azar(anio, mes):
    ultimo = pd.Period(f"{anio}-{mes:02d}").days_in_month
    return f"{anio}-{mes:02d}-{int(rng.integers(1, ultimo + 1)):02d}"


for mes in range(1, 13):
    # Ingresos
    anotar(f"2025-{mes:02d}-28", "Nómina", "Ingresos", 2450.00)
    if mes in (6, 12):
        anotar(f"2025-{mes:02d}-20", "Paga extra", "Ingresos", 2450.00)

    # Gastos fijos
    anotar(f"2025-{mes:02d}-01", "Alquiler", "Vivienda", -850.00)
    anotar(f"2025-{mes:02d}-03", "Abono transporte", "Transporte", -54.60)
    anotar(f"2025-{mes:02d}-05", "Internet y móvil", "Suministros", -49.90)
    anotar(f"2025-{mes:02d}-12", "Plataforma de series", "Suscripciones", -12.99)
    anotar(f"2025-{mes:02d}-15", "Música en streaming", "Suscripciones", -9.99)

    # Suministros: más luz en invierno y en verano
    extra = 35 if mes in (1, 2, 7, 8, 12) else 0
    anotar(f"2025-{mes:02d}-10", "Electricidad", "Suministros", -(55 + extra + rng.uniform(0, 25)))
    if mes % 2 == 0:
        anotar(f"2025-{mes:02d}-18", "Agua", "Suministros", -(28 + rng.uniform(0, 12)))

    # Gastos variables
    for _ in range(int(rng.integers(6, 10))):
        anotar(dia_al_azar(2025, mes), "Supermercado", "Alimentación", -rng.uniform(35, 120))
    for _ in range(int(rng.integers(2, 6))):
        anotar(dia_al_azar(2025, mes), "Restaurante", "Ocio", -rng.uniform(18, 75))
    for _ in range(int(rng.integers(1, 4))):
        anotar(dia_al_azar(2025, mes), "Cine y eventos", "Ocio", -rng.uniform(9, 45))
    if rng.random() < 0.5:
        anotar(dia_al_azar(2025, mes), "Gasolina", "Transporte", -rng.uniform(40, 70))
    if rng.random() < 0.35:
        anotar(dia_al_azar(2025, mes), "Farmacia", "Salud", -rng.uniform(8, 40))

# Gastos puntuales
anotar("2025-03-14", "Dentista", "Salud", -180.00)
anotar("2025-04-17", "Escapada de Semana Santa", "Viajes", -420.00)
anotar("2025-08-04", "Vacaciones de verano", "Viajes", -1350.00)
anotar("2025-09-09", "Matrícula del máster", "Formación", -1200.00)
anotar("2025-11-28", "Compras de Black Friday", "Compras", -310.00)
anotar("2025-12-22", "Regalos de Navidad", "Compras", -280.00)

df = pd.DataFrame(filas, columns=["fecha", "concepto", "categoria", "importe"])
df = df.sort_values(["fecha", "concepto"], kind="stable").reset_index(drop=True)

destino = Path(__file__).parent / "movimientos_2025.csv"
df.to_csv(destino, index=False, date_format="%Y-%m-%d")
print(f"{len(df)} movimientos guardados en {destino}")
