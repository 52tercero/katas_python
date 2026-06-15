# Proyecto 3: Katas de Python — Automatización y Lógica de Scripting

Este repositorio contiene la resolución del **Proyecto 3: Katas Python**. El objetivo de este proyecto es consolidar y demostrar el dominio de la sintaxis fundamental de Python, aplicando la lógica a scripts limpios, robustos y tolerantes a fallos (hardening), cualidades críticas para la administración de sistemas (ASIR).

## 🛠️ Competencias Demostradas

A lo largo de las 40 katas integradas en el script, se han implementado y validado los siguientes bloques de conocimiento:
*   **Gestión de Tipos de Datos y Colecciones:** Uso avanzado de diccionarios, tuplas, listas y conjuntos (`set`) para la optimización de búsquedas y limpieza de duplicados.
*   **Estructuras de Control y Control de Flujo:** Condicionales complejos (`if-elif-else`) para toma de decisiones y lógica de sistemas.
*   **Estructuras de Iteración:** Bucles e iteraciones eficientes mediante comprensiones de listas (*list comprehensions*).
*   **Programación Funcional (Funciones de Orden Superior):** Uso intensivo y correcto de los métodos nativos `map()`, `filter()` y `reduce()` (módulo `functools`) combinados con expresiones `lambda`.
*   **Programación Orientada a Objetos (POO):** Diseño de clases (`Arbol`, `UsuarioBanco`), encapsulamiento de métodos, manipulación de estados internos y gestión de interacciones entre objetos.
*   **Robustez y Manejo de Excepciones:** Control exhaustivo de errores en tiempo de ejecución (`try-except-else-raise`) como `ZeroDivisionError`, `ValueError`, `KeyError` y la creación de excepciones personalizadas (`ListaVaciaError`) para evitar caídas del script.
*   **Buenas Prácticas (PEP 8):** Código modularizado, nomenclatura descriptiva en español (snake_case) y comentarios explicativos en los algoritmos más complejos.

---

## 📂 Estructura del Repositorio

```text
├── katas.py          # Script principal monolítico con las 40 katas numeradas y comentadas.
└── README.md         # Documentación del proyecto e instrucciones de despliegue.

## Ejecutar tests

1. Crear y activar un entorno virtual (recomendado):

PowerShell (Windows):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Bash / macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

3. Ejecutar la suite de tests con pytest:

```bash
python -m pytest -q
```

Notas:
- `requirements.txt` contiene `pytest==9.1.0` para reproducibilidad.
- El módulo principal es `katas.py`. Las demos no se ejecutan al importar el módulo.
- Tests ubicados en `tests/test_katas.py`.