# Práctica: Entornos Virtuales y `.gitignore` en Python

Este proyecto demuestra cómo configurar un entorno virtual aislado en Python, gestionar sus dependencias mediante `requirements.txt` y configurar un archivo `.gitignore` para evitar subir archivos innecesarios o sensibles al repositorio de Git.

## Estructura del Proyecto

```text
practica_gitignore_entornos/
├── .venv/               # Entorno virtual local (ignorado por Git)
├── .gitignore           # Reglas de exclusión de Git
├── main.py              # Script principal de ejemplo con pandas
└── requirements.txt     # Lista de dependencias del proyecto
```

## Requisitos Previos

* **Python 3.13** (o superior)
* **Git**

## Instalación y Uso

1. **Clonar el repositorio:**
   ```bash
   git clone <url-del-repositorio>
   cd practica_gitignore_entornos
   ```

2. **Crear el entorno virtual:**
   ```bash
   python -m venv .venv
   ```

3. **Activar el entorno virtual:**
   * En **Linux / macOS**:
     ```bash
     source .venv/bin/activate
     ```
   * En **Windows**:
     ```bash
     .venv\Scripts\activate
     ```

4. **Instalar las dependencias:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. **Ejecutar el script principal:**
   ```bash
   python main.py
   ```
   *Salida esperada:*
   ```text
     nombre  edad
   0    Ana    25
   1   Luis    30
   2  Marta    28
   ```

## Control de Versiones (`.gitignore`)

El archivo `.gitignore` está configurado para excluir del control de versiones:
* `.venv/`: El entorno virtual completo.
* `__pycache__/` y `*.py[cod]`: Archivos compilados y temporales de Python.
* `.env`: Variables de entorno y credenciales locales.
* `data/raw/`: Archivos de datos sin procesar.
* `.ipynb_checkpoints/`: Archivos temporales de cuadernos Jupyter.

Puedes verificar qué archivos están siendo rastreados e ignorados ejecutando:
```bash
git status --short --ignored
```

## Dependencias Principales

* `pandas==3.1.2`
* `numpy==2.5.5`
* `python-dateutil==4.0.0`
* `tzdata==2026.6`