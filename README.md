# 🎄 Advent of Code 2026 en Python — CoderBloom

Repositorio base para que resuelvas los puzzles de [Advent of Code](https://adventofcode.com/2026) y guardes tus soluciones con Git y GitHub.

> 📌 Mira la carpeta [`day01/`](day01/) como ejemplo de cómo organizar cada día.

---

## 📁 Estructura

```
AoC-2026-Py/
├── .gitignore        ← evita que subas tus inputs
├── README.md
└── day01/
    ├── main.py       ← tu solución (esto SÍ se sube)
    └── input.txt     ← tu input personal (esto NO se sube)
```

Para cada día nuevo crea una carpeta `dayXX/` (`day02`, `day03`…) con su `main.py` y su `input.txt`.

---

## 🚫 Importante: NO subas tu input

Advent of Code pide expresamente que **no publiques tus inputs ni el texto de los puzzles** en repositorios públicos. Según su [página About](https://adventofcode.com/about): *"If you're posting a code repository somewhere, please don't include parts of Advent of Code like the puzzle text or your inputs."*

Además, cada persona recibe un input distinto, así que el tuyo no le sirve a nadie más.

Este repo ya incluye un `.gitignore` que ignora los inputs. Verifica que funciona antes de cada commit:

```bash
git status
```

Si `input.txt` aparece en la lista, **no hagas commit** y revisa tu `.gitignore`.

> ⚠️ Si subes un input por error, borrarlo en un commit nuevo **no basta**: queda en el historial. Avísanos y lo limpiamos juntas.

---

## 🚀 Paso a paso (primera vez)

### 1. Instala y configura Git

```bash
git --version                                   # verifica que está instalado
git config --global user.name  "Tu Nombre"
git config --global user.email "tu-correo@ejemplo.com"   # el mismo de tu cuenta de GitHub
```

### 2. Haz fork del repositorio

1. Crea tu cuenta en [github.com](https://github.com) si aún no la tienes.
2. Entra a <https://github.com/scbloomer03/AoC-2026-Py>.
3. Haz clic en **Fork** (arriba a la derecha) → **Create fork**.

Ahora tienes tu propia copia en `https://github.com/TU-USUARIO/AoC-2026-Py`.

### 3. Clona TU fork en tu computadora

```bash
git clone https://github.com/TU-USUARIO/AoC-2026-Py.git
cd AoC-2026-Py
```

*(Reemplaza `TU-USUARIO` por tu nombre de usuario de GitHub.)*

### 4. (Opcional) Conecta el repo original para recibir novedades

```bash
git remote add upstream https://github.com/scbloomer03/AoC-2026-Py.git
git remote -v        # deberías ver origin (tu fork) y upstream (el original)
```

Para traer los cambios nuevos del repo original:

```bash
git pull upstream main
```

---

## 🔁 Rutina diaria

Cada vez que resuelvas un día:

```bash
# 1. Crea la carpeta del día
mkdir day02
cd day02

# 2. Guarda tu input como input.txt (cópialo desde adventofcode.com → "get your puzzle input")
#    y escribe tu solución en main.py

# 3. Ejecuta tu solución DESDE la carpeta del día (main.py busca "input.txt" ahí)
python3 main.py

# 4. Vuelve a la raíz y revisa qué se va a subir
cd ..
git status

# 5. Agrega, guarda y sube
git add day02/main.py
git commit -m "Día 2: solución partes 1 y 2"
git push
```

Tips:

- Usa `git add day02/main.py` (archivos concretos) en vez de `git add .` para no subir cosas por accidente.
- Escribe mensajes de commit que cuenten qué hiciste: `"Día 2: parte 1"`, `"Día 2: parte 2 con set"`.
- Haz commit al terminar cada parte del puzzle, no solo al final.

---

## 🧰 Comandos útiles

| Comando | Para qué sirve |
|---|---|
| `git status` | Ver qué archivos cambiaron o están listos para commit |
| `git add archivo` | Preparar un archivo para el commit |
| `git commit -m "mensaje"` | Guardar los cambios con un mensaje |
| `git push` | Subir tus commits a GitHub |
| `git pull` | Traer cambios desde GitHub |
| `git log --oneline` | Ver el historial de commits |
| `git diff` | Ver qué cambiaste antes de hacer commit |
| `git restore archivo` | Descartar cambios no guardados de un archivo |

---

## 🆘 Problemas frecuentes

**`git push` me pide usuario y contraseña**
GitHub ya no acepta contraseñas. Usa un [Personal Access Token](https://github.com/settings/tokens) como contraseña, o instala [GitHub CLI](https://cli.github.com/) y ejecuta `gh auth login`.

**`FileNotFoundError: input.txt`**
Ejecuta el script desde dentro de la carpeta del día (`cd day02`), o revisa que tu `input.txt` esté en esa carpeta.

**`input.txt` aparece en `git status`**
Tu `.gitignore` no lo está cubriendo. No hagas commit y consúltanos.

**Ya subí mi input**
Avísanos. Hay que reescribir el historial, no basta con borrar el archivo.

---

## 🔗 Enlaces

- [Advent of Code 2026](https://adventofcode.com/2026)
- [Acerca de Advent of Code (reglas)](https://adventofcode.com/about)
- [Guía de Git (en español)](https://git-scm.com/book/es/v2)
