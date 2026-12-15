# Guía paso a paso: GitHub y Claude Code para el trabajo final de Python

Esta guía acompaña la sesión de estudio. Síguela en orden: al terminar tendrás tu cuenta de GitHub,
Claude instalado y sabrás publicar un proyecto de Python en un repositorio.

## Antes de empezar

Necesitas:

- Un ordenador con Windows o Mac y conexión a internet.
- Una dirección de correo electrónico.
- Una tarjeta para la suscripción de Claude (plan Pro: 20 $ al mes, impuestos aparte; se puede cancelar cuando quieras).

## 1. Crea tu cuenta de GitHub

1. Entra en [github.com](https://github.com) y pulsa **Sign up**.
2. Escribe tu correo, una contraseña y un nombre de usuario.
   El nombre de usuario es público y aparece en el enlace de tu trabajo: elige uno profesional (por ejemplo, nombre y apellido).
3. Resuelve la verificación e introduce el código que llega a tu correo.
4. Quédate con el plan gratuito (**Free**): es suficiente.
5. Apunta tu nombre de usuario.

## 2. Crea tu cuenta de Claude y suscríbete al plan Pro

1. Entra en [claude.ai](https://claude.ai) y crea tu cuenta con tu correo.
2. Suscríbete al plan **Pro** en [claude.ai/upgrade](https://claude.ai/upgrade).
   El plan gratuito no incluye Claude Code, que es lo que vamos a usar.
3. Precio consultado el 15/12/2026 en [claude.com/pricing](https://claude.com/pricing): 20 $ al mes con pago mensual, o 17 $ al mes con pago anual. El importe en euros y los impuestos se ven antes de pagar.

## 3. Instala la app de Claude

1. Descarga la app de escritorio desde [claude.com/download](https://claude.com/download) (Windows o Mac).
2. Instálala, ábrela e inicia sesión con tu cuenta.
3. Arriba verás varias pestañas. La que usaremos es **Code**.

## 4. Instala Python y Git

Claude escribe el código, pero lo ejecuta en tu ordenador: por eso hacen falta estas dos herramientas.

| | Windows | Mac |
| --- | --- | --- |
| **Python** | Descárgalo de [python.org/downloads](https://www.python.org/downloads/). Si el instalador muestra la casilla «Add python.exe to PATH», márcala. | Descárgalo de [python.org/downloads](https://www.python.org/downloads/). |
| **Git** | Instala [Git for Windows](https://git-scm.com/download/win) con las opciones por defecto y reinicia la app de Claude. | Suele venir instalado. Para comprobarlo, abre la app Terminal y escribe `git --version`; si falta, el propio Mac te ofrece instalarlo. |

Si algo falla en este paso, también puedes pedírselo a Claude: «Comprueba si tengo Python y Git instalados y, si falta alguno, dime cómo instalarlo».

## 5. Prepara la carpeta del proyecto

1. Crea una carpeta nueva, por ejemplo `trabajo-ejemplo`, en Documentos.
2. Copia dentro el enunciado y la carpeta `datos/`.
   Para practicar, puedes descargar los del ejemplo:
   [github.com/sergiolindolfoferreira/ejemplo-trabajo-final-python](https://github.com/sergiolindolfoferreira/ejemplo-trabajo-final-python) (botón **Code › Download ZIP**) y quedarte solo con `ENUNCIADO.md` y la carpeta `datos/`.

## 6. Abre la carpeta en Claude

1. En la app de Claude, entra en la pestaña **Code**.
2. Debajo del cuadro de texto, pulsa en el selector de carpeta y elige **Open folder…**; selecciona tu carpeta.
3. Deja el modo de permisos en **Manual** (el que viene por defecto): Claude te pedirá permiso antes de cambiar archivos o ejecutar comandos. Lee cada petición antes de aceptarla.

## 7. Pide el trabajo

Escribe los mensajes de uno en uno y espera a que Claude termine cada paso.

```text
Lee ENUNCIADO.md y los datos de la carpeta datos/. Todavía no escribas código.
Explícame con tus palabras qué pide cada ejercicio y dime si ves algo ambiguo.
```

```text
Resuelve el trabajo de ENUNCIADO.md: crea prestamos_utils.py con las funciones del
Ejercicio 1 y el notebook trabajo_ejemplo.ipynb con los tres ejercicios, importando las
funciones del módulo. Respeta exactamente las definiciones del enunciado, muestra los
resultados con 4 decimales y ejecuta el notebook para que las salidas queden visibles.
```

```text
Comprueba los resultados: escribe pruebas para las funciones del Ejercicio 1 y ejecútalas.
Después explícame el notebook celda a celda, como si yo no supiera programar.
```

## 8. Publica el proyecto en GitHub

Para que Claude pueda publicar, tu ordenador tiene que iniciar sesión en GitHub una vez.

1. Pídeselo a Claude:

   ```text
   Instala GitHub CLI si no lo tengo y ayúdame a iniciar sesión en mi cuenta de GitHub.
   ```

2. Claude te guiará con el comando `gh auth login`. Elige **GitHub.com**, **HTTPS** e iniciar sesión con el navegador; se abrirá una página donde pegas un código de un solo uso y autorizas.
3. Después, pide la publicación:

   ```text
   Crea un repositorio público en mi cuenta de GitHub llamado trabajo-ejemplo-python,
   sube este proyecto con un README que explique qué es y cómo ejecutarlo, y dame el enlace.
   ```

4. Abre el enlace y comprueba que se ven el README, el notebook con los gráficos y los CSV.

**Plan B, sin instalar nada más:** en [github.com/new](https://github.com/new) crea un repositorio, pulsa **uploading an existing file** (o **Add file › Upload files**), arrastra los archivos de tu carpeta y pulsa **Commit changes**.

## 9. Entrega el trabajo

- Copia el enlace del repositorio (`github.com/tu-usuario/nombre-del-repositorio`) y envíaselo al profesor.
- Si prefieres un repositorio **privado**, invita al profesor en **Settings › Collaborators › Add people**.
- Si cambias algo después, pídele a Claude: «Sube los cambios a GitHub».

## Problemas frecuentes

| Problema | Solución |
| --- | --- |
| No aparece la pestaña Code o pide suscripción | Comprueba que el plan Pro está activo en la cuenta con la que has iniciado sesión. |
| «python no se reconoce como un comando» (Windows) | Reinstala Python marcando «Add python.exe to PATH» y reinicia la app. |
| Claude dice que falta Git | Instala Git (paso 4) y reinicia la app. |
| No se ven los gráficos del notebook en GitHub | Pídele a Claude que vuelva a ejecutar el notebook y suba los cambios. |
| `gh auth login` no abre el navegador | Copia la dirección que muestra y ábrela a mano; pega el código de un solo uso. |
| Me he quedado sin uso del plan | El límite se renueva cada pocas horas. Mientras tanto, revisa y entiende lo que ya está hecho. |

## Tres reglas

1. **Pide que te lo explique.** Tienes que poder defender cada línea que entregas.
2. **Comprueba los números.** Claude se puede equivocar: haz alguna cuenta a mano o en Excel y compárala.
3. **Haz tu propio trabajo.** El ejemplo enseña el camino, no la solución: usa tus propios mensajes.
