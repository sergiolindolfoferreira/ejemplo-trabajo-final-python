# Cómo se le pide el trabajo a Claude Code

Estos son los mensajes de ejemplo para la demostración. Se escriben en la pestaña **Code** de la
app de Claude, después de abrir la carpeta que contiene `ENUNCIADO.md` y la carpeta `datos/`.

## 1. Entender antes de hacer

```text
Lee ENUNCIADO.md y los datos de la carpeta datos/. Todavía no escribas código.
Explícame con tus palabras qué pide cada ejercicio y dime si ves algo ambiguo.
```

## 2. Pedir el trabajo

```text
Resuelve el trabajo de ENUNCIADO.md:

1. Crea prestamos_utils.py con las funciones del Ejercicio 1.
2. Crea el notebook trabajo_ejemplo.ipynb con los tres ejercicios. Debe importar y usar
   las funciones de prestamos_utils.py.
3. Respeta exactamente las definiciones del enunciado y muestra los resultados con 4 decimales.
4. Ejecuta el notebook para que las salidas y los gráficos queden visibles.
5. Añade arriba del notebook el comando para instalar las librerías necesarias.
```

## 3. Comprobar y entender

```text
Comprueba los resultados: escribe pruebas para las funciones del Ejercicio 1 y ejecútalas.
Después explícame el notebook celda a celda, como si yo no supiera programar.
```

## 4. Publicar en GitHub

```text
Crea un repositorio público en mi cuenta de GitHub que se llame ejemplo-trabajo-final-python,
sube este proyecto con un README que explique qué es y cómo ejecutarlo, y dame el enlace.
```

## 5. Cambios posteriores

```text
En el gráfico del Ejercicio 2, ordena las barras de mayor a menor gasto.
Vuelve a ejecutar el notebook y sube el cambio a GitHub.
```

## Tres reglas

- **Pide que te lo explique.** Tienes que poder defender cada línea que entregas.
- **Comprueba los números.** Haz al menos una cuenta a mano o con Excel y compárala.
- **No copies el trabajo de otra persona.** Cada uno hace el suyo, con sus propios mensajes.
