Repositorio de prácticas siguiendo el vídeo **[Curso de PYTHON desde CERO (Completo)](https://www.youtube.com/watch?v=nKPbfIU442g)** del canal [Soy Dalto](https://www.youtube.com/@soydalto).

El objetivo es ir escribiendo y guardando el código de cada tema del curso, con ejemplos propios y ejercicios, para tener una referencia de consulta rápida al terminar.

---

## 📋 Requisitos

- [Python 3.12+](https://www.python.org/downloads/) (en Windows, marcar **"Add Python to PATH"** al instalar)
- Un editor de código: [VS Code](https://code.visualstudio.com/) con la extensión **Python** de Microsoft (o PyCharm)
- Git (opcional, para versionar el progreso)

Comprobar la instalación:

```powershell
python --version
```

## 🚀 Puesta en marcha

```powershell
cd PythonDesdeCero
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Ejecutar cualquier ejemplo:

```powershell
python 01-fundamentos/variables.py
```

## 📁 Estructura del proyecto

```text
PythonDesdeCero/
├── 01-fundamentos/          # print, comentarios, variables, tipos de datos
├── 02-operadores/           # aritméticos, comparación, lógicos, asignación
├── 03-strings/              # métodos de cadenas, f-strings, slicing
├── 04-colecciones/          # listas, tuplas, conjuntos y diccionarios
├── 05-condicionales/        # if / elif / else, operador ternario
├── 06-bucles/               # for, while, range, break, continue
├── 07-funciones/            # def, parámetros, return, *args, **kwargs, lambda
├── 08-poo/                  # clases, objetos, herencia, encapsulamiento
├── 09-errores/              # try / except / finally, excepciones propias
├── 10-modulos-y-archivos/   # import, módulos propios, lectura/escritura de archivos
├── ejercicios/              # retos y ejercicios propuestos durante el curso
├── .venv/                   # entorno virtual (no se versiona)
└── README.md
```

> La numeración sigue aproximadamente el orden del curso; ajústala a los capítulos reales del vídeo según avances.

## ✅ Progreso

| # | Tema | Estado |
|---|------|:------:|
| 01 | Fundamentos: `print`, variables y tipos de datos | ⬜ |
| 02 | Operadores | ⬜ |
| 03 | Strings y sus métodos | ⬜ |
| 04 | Listas, tuplas, sets y diccionarios | ⬜ |
| 05 | Condicionales | ⬜ |
| 06 | Bucles | ⬜ |
| 07 | Funciones y lambdas | ⬜ |
| 08 | Programación orientada a objetos | ⬜ |
| 09 | Manejo de errores | ⬜ |
| 10 | Módulos y archivos | ⬜ |
| —  | Ejercicios finales | ⬜ |

Leyenda: ⬜ pendiente · 🟨 en curso · ✅ completado

## 📝 Convenciones

- Un archivo `.py` por concepto, con nombre descriptivo en `snake_case` (p. ej. `metodos_de_listas.py`).
- Cada archivo empieza con un comentario que indica el tema y el minuto aproximado del vídeo:

  ```python
  # Tema: f-strings
  # Vídeo: ~1:05:00
  nombre = "Dalto"
  print(f"Hola, {nombre}")
  ```

- Los ejercicios van en `ejercicios/` con el formato `NN_nombre_del_ejercicio.py`.
- Seguir la guía de estilo [PEP 8](https://peps.python.org/pep-0008/).

## 🙈 .gitignore recomendado

```gitignore
.venv/
__pycache__/
*.pyc
.vscode/
.idea/
```

## 📚 Recursos

- 🎥 Vídeo del curso: <https://www.youtube.com/watch?v=nKPbfIU442g>
- 📖 Documentación oficial de Python (español): <https://docs.python.org/es/3/>
- 📘 Tutorial oficial: <https://docs.python.org/es/3/tutorial/>

## 🙌 Créditos

Contenido basado en el curso gratuito de **Soy Dalto**. Este repositorio contiene únicamente mis apuntes y código de práctica.