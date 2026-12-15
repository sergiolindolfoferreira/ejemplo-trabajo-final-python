# Trabajo de ejemplo: préstamos y gastos personales con Python

Proyecto de **ejemplo** preparado para una sesión de estudio del máster. Muestra cómo queda un
trabajo de Python entregado en GitHub: un módulo con funciones, un notebook ejecutado y un CSV
generado. Se hizo con [Claude Code](https://claude.com/claude-code) a partir del enunciado de
ejemplo; **no es el trabajo real de la asignatura**.

## Qué hay en este repositorio

| Archivo | Qué es |
| --- | --- |
| [ENUNCIADO.md](ENUNCIADO.md) | El enunciado de ejemplo (3 ejercicios). |
| [prestamos_utils.py](prestamos_utils.py) | Módulo con las funciones del Ejercicio 1. |
| [trabajo_ejemplo.ipynb](trabajo_ejemplo.ipynb) | Notebook con los ejercicios resueltos y ejecutados. |
| [cuadro_amortizacion.csv](cuadro_amortizacion.csv) | CSV generado en el Ejercicio 3. |
| [datos/movimientos_2025.csv](datos/movimientos_2025.csv) | Movimientos bancarios ficticios de 2025. |
| [datos/generar_datos.py](datos/generar_datos.py) | Script que genera esos datos (semilla fija). |
| [tests/](tests/test_prestamos_utils.py) | Pruebas automáticas de las funciones. |
| [PROMPTS.md](PROMPTS.md) | Los mensajes que se le escribieron a Claude para hacerlo. |
| [GUIA.md](GUIA.md) | Guía paso a paso: cuentas, instalación, cómo pedir el trabajo y cómo publicarlo. |

## Cómo ejecutarlo

Hace falta Python 3.10 o superior.

```bash
pip install -r requirements.txt
jupyter notebook trabajo_ejemplo.ipynb
```

Para pasar las pruebas:

```bash
pytest
```

## Resultados principales

| Pregunta | Resultado |
| --- | --- |
| Cuota mensual del préstamo (180.000 €, 3,25 %, 25 años) | 877,1692 € |
| Intereses totales del préstamo | 83.150,7617 € |
| Primer mes en que la amortización supera a los intereses | Mes 45 |
| Ingresos, gastos y ahorro de 2025 | 34.300,00 € · 26.861,00 € · 7.439,00 € |
| Categoría con más gasto | Vivienda (37,9733 % del gasto) |
| Mes con mayor y menor gasto | Agosto (3.414,02 €) · Mayo (1.687,34 €) |
| Esfuerzo de la cuota sobre el ingreso mensual medio | 30,6881 % → «Medio» |

## Aviso

Los datos son inventados y el proyecto tiene fines exclusivamente didácticos.
