"""Funciones de apoyo para préstamos (trabajo de ejemplo).

Todas las funciones trabajan con cuotas mensuales y el sistema francés
(cuota constante).
"""


def calcular_cuota(capital, tipo_anual, plazo_anios):
    """Devuelve la cuota mensual de un préstamo por el sistema francés.

    capital: importe prestado (> 0).
    tipo_anual: tipo de interés nominal anual en % (>= 0).
    plazo_anios: duración del préstamo en años (> 0).
    """
    if capital <= 0:
        raise ValueError("El capital debe ser mayor que 0.")
    if plazo_anios <= 0:
        raise ValueError("El plazo debe ser mayor que 0.")
    if tipo_anual < 0:
        raise ValueError("El tipo de interés no puede ser negativo.")

    n = plazo_anios * 12
    if tipo_anual == 0:
        return capital / n

    i = tipo_anual / 100 / 12
    return capital * i / (1 - (1 + i) ** (-n))


def calcular_intereses_totales(capital, tipo_anual, plazo_anios):
    """Devuelve el total de intereses pagados durante toda la vida del préstamo."""
    cuota = calcular_cuota(capital, tipo_anual, plazo_anios)
    return cuota * plazo_anios * 12 - capital


def clasificar_esfuerzo(cuota, ingresos_mensuales):
    """Clasifica el esfuerzo de pagar una cuota respecto a los ingresos.

    Esfuerzo (%) = cuota · 100 / ingresos_mensuales.
    "Bajo" si es menor que 30, "Medio" entre 30 y 40 (ambos incluidos)
    y "Alto" si es mayor que 40.
    """
    if ingresos_mensuales <= 0:
        raise ValueError("Los ingresos mensuales deben ser mayores que 0.")

    # Se multiplica antes de dividir para que los límites (30 y 40) sean exactos.
    esfuerzo = cuota * 100 / ingresos_mensuales
    if esfuerzo < 30:
        return "Bajo"
    if esfuerzo <= 40:
        return "Medio"
    return "Alto"
