# Caracteres de dibujo en la terminal con Python

Los caracteres de esquina y de línea (como `╔`, `└` o `═`) son caracteres Unicode de "box-drawing". Python los imprime sin problema en la terminal.

## 1. Pegarlos directamente en el código

```python
print("╔" + "═" * 20 + "╗")
print("║   Hola mundo       ║")
print("╚" + "═" * 20 + "╝")
```

## 2. Usar su código Unicode (`\u....`)

Así no necesitas teclearlos:

```python
print("╔" + "═" * 20)   # ╔════════════════════
print("└" + "─" * 20)   # └────────────────────
```

## Tabla de los más usados

| Carácter | Unicode | Alt (teclado numérico, Windows) |
|---|---|---|
| `┌` | `┌` | Alt+218 |
| `┐` | `┐` | Alt+191 |
| `└` | `└` | Alt+192 |
| `┘` | `┘` | Alt+217 |
| `─` | `─` | Alt+196 |
| `│` | `│` | Alt+179 |
| `╔` | `╔` | Alt+201 |
| `╗` | `╗` | Alt+187 |
| `╚` | `╚` | Alt+200 |
| `╝` | `╝` | Alt+188 |
| `═` | `═` | Alt+205 |
| `║` | `║` | Alt+186 |

Para escribirlos con Alt, mantén pulsado **Alt** y teclea el número en el **teclado numérico**.

## Si en la terminal de Windows salen símbolos raros

Pon esto al principio del script:

```python
import sys
sys.stdout.reconfigure(encoding="utf-8")
```

O ejecuta `chcp 65001` en la consola antes de lanzar el script.

## Formas de escribir un código Unicode en un `.py`

### `\u` con 4 dígitos hexadecimales

Sirve para la mayoría de caracteres, incluidos los de dibujo:

```python
print("\u2554")          # ╔
print("\u2550" * 10)     # ══════════
```

### `\U` con 8 dígitos hexadecimales

Sirve para caracteres con código por encima de `FFFF`, como los emojis:

```python
print("\U0001F600")      # 😀
```

### `\N{...}` con el nombre oficial del carácter

Es más legible:

```python
print("\N{BOX DRAWINGS DOUBLE DOWN AND RIGHT}")   # ╔
print("\N{BOX DRAWINGS LIGHT HORIZONTAL}" * 10)   # ──────────
```

### `chr()` con el número

Es útil si el código está guardado en una variable:

```python
codigo = 0x2554
print(chr(codigo))       # ╔
print(chr(9556))         # ╔ (el mismo código, en decimal)
```

### Lo contrario: obtener el código de un carácter

```python
print(ord("╔"))          # 9556
print(hex(ord("╔")))     # 0x2554

import unicodedata
print(unicodedata.name("╔"))   # BOX DRAWINGS DOUBLE DOWN AND RIGHT
```

**Ojo:** `\u`, `\U` y `\N` no funcionan en strings "raw" como `r"\u2554"`, porque ahí la barra se toma literal.
