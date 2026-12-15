# Trabajo de ejemplo (práctica)

> Este enunciado es un **ejemplo didáctico** para la sesión de estudio. Tiene el mismo
> formato que un trabajo final evaluable (módulo `.py` + notebook ejecutado + CSV), pero
> el tema y los ejercicios son distintos. No es el trabajo real.

## Entregables

- Archivo `prestamos_utils.py` con tus funciones.
- Jupyter notebook `.ipynb` con la resolución de los ejercicios, **ejecutado** (con las salidas visibles).
- El fichero `cuadro_amortizacion.csv` generado en el Ejercicio 3.

## Aclaraciones

- Si necesitas alguna librería, pon el comando para instalarla.
- Ningún ejercicio descarga nada de internet: los datos están en `datos/movimientos_2025.csv`.
- El CSV tiene las columnas `fecha`, `concepto`, `categoria` e `importe`. Los ingresos tienen importe positivo y los gastos, negativo.
- Respeta **exactamente** las definiciones indicadas: los resultados son únicos y se comparan los números obtenidos (se admiten diferencias de redondeo en el 4.º decimal).

## Ejercicio 1: Modularización y funciones

Crea un archivo de Python llamado `prestamos_utils.py` y define dentro las siguientes funciones:

1. `calcular_cuota(capital, tipo_anual, plazo_anios)`
   - Devuelve la cuota mensual de un préstamo por el sistema francés:
     `cuota = capital · i / (1 − (1 + i)^(−n))`, con `i = tipo_anual / 100 / 12` y `n = plazo_anios · 12`.
   - Si `tipo_anual` es 0, la cuota es `capital / n`.
   - Si `capital` o `plazo_anios` son menores o iguales que 0, o `tipo_anual` es negativo, debe lanzar un `ValueError`.
2. `calcular_intereses_totales(capital, tipo_anual, plazo_anios)`
   - Devuelve el total de intereses pagados: `cuota · n − capital`.
3. `clasificar_esfuerzo(cuota, ingresos_mensuales)`
   - Calcula el esfuerzo en %: `cuota · 100 / ingresos_mensuales`.
   - Devuelve `"Bajo"` si es menor que 30 · `"Medio"` si está entre 30 y 40 (ambos incluidos) · `"Alto"` si es mayor que 40.
   - Si `ingresos_mensuales` es menor o igual que 0 debe lanzar un `ValueError`.

Comprueba tus funciones en el notebook con estas llamadas y muestra el resultado (redondeado a 4 decimales):

| Llamada | Resultado |
| --- | --- |
| `calcular_cuota(180000, 3.25, 25)` | |
| `calcular_cuota(12000, 0, 4)` | |
| `calcular_cuota(25000, 7.5, 6)` | |
| `calcular_cuota(0, 3, 10)` | |
| `calcular_intereses_totales(180000, 3.25, 25)` | |
| `clasificar_esfuerzo(c, 2000)` para `c` en 599.99, 600, 800, 800.01 | |

## Ejercicio 2: Análisis de gastos con pandas

Con los datos de `datos/movimientos_2025.csv`:

1. Carga el fichero con la fecha como índice. Muestra cuántas filas tiene y cuántos nulos hay en cada columna.
2. Calcula el total de ingresos, el total de gastos (en positivo) y el ahorro del año.
3. Calcula el gasto total por categoría, ordenado de mayor a menor. Indica cuál es la categoría con más gasto y qué porcentaje representa sobre el gasto total.
4. Calcula el gasto total de cada mes. Indica qué mes tuvo el mayor gasto y cuál el menor.
5. Genera un gráfico de barras con el gasto mensual (con título y nombres de ejes).

## Ejercicio 3: Cuadro de amortización

Para un préstamo de **180.000 €** al **3,25 %** anual a **25 años**, usando obligatoriamente las funciones de `prestamos_utils.py`:

1. Construye un DataFrame con una fila por mes y las columnas `mes`, `cuota`, `intereses`, `amortizacion` y `capital_pendiente`. Los intereses de cada mes son el capital pendiente del mes anterior por `i`; la amortización es la cuota menos los intereses.
2. Muestra las 3 primeras y las 3 últimas filas y comprueba que el capital pendiente final es 0 (con redondeo a 2 decimales).
3. Indica el primer mes en el que la amortización supera a los intereses.
4. Guarda el cuadro en `cuadro_amortizacion.csv` (valores redondeados a 2 decimales).
5. Genera un gráfico de líneas con la evolución mensual de intereses y amortización (con título, leyenda y nombres de ejes).
6. Con el ingreso mensual medio del Ejercicio 2 (ingresos del año entre 12), clasifica el esfuerzo que supone la cuota con `clasificar_esfuerzo`.
