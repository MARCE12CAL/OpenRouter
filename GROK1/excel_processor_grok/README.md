# Procesador Excel Ultra - Grok AI (OpenRouter) v3.0

Sistema de extracción automatizada de datos de archivos Excel usando Grok 4.1 Fast a través de OpenRouter (GRATUITO).


##  Requisitos

- Python 3.8 o superior
- Clave API de OpenRouter (gratuita)

##  Instalación 

```bash


# 1. Crear entorno virtual
python -m venv venv

# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Iniciar
python app.py


### Ajustar límites

```python
MAX_CHARS_PER_BATCH = 50000     
FILES_PER_BATCH_DIVISOR = 3      
```
