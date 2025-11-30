import os

# ============================================================================
# CONFIGURACIÓN DE API - OPENROUTER
# ============================================================================

# Clave API de OpenRouter (GRATUITO)
OPENROUTER_API_KEY = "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"

# ============================================================================
# MODELOS DISPONIBLES EN OPENROUTER (GRATUITOS)
# ============================================================================

OPENROUTER_MODELS = [
    'google/gemini-2.0-flash-exp:free',      # Modelo principal - Rápido y gratuito
    'google/gemini-flash-1.5:free',          # Alternativa
    'meta-llama/llama-3.1-8b-instruct:free', # Llama gratis
]

# Modelo por defecto (el más rápido y con mejor contexto)
DEFAULT_MODEL = 'google/gemini-2.0-flash-exp:free'

# ============================================================================
# CARPETAS Y ARCHIVOS
# ============================================================================

UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
TEMP_FOLDER = 'temp_pdfs'

MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100MB max
PROMPT_FILE = 'current_prompt.txt'
CONFIG_FILE = 'config.json'

# ============================================================================
# OPTIMIZACIÓN DE PROCESAMIENTO
# ============================================================================

# Gemini 2.0 Flash tiene ventana de contexto ENORME (1M+ tokens)
# Podemos procesar mucho más contenido de una vez
# Cambia estos valores:
MAX_CHARS_PER_BATCH = 30000   # Reducido de 80000
FILES_PER_BATCH_DIVISOR = 5   # Aumentado de 2 (lotes más pequeños)

# ============================================================================
# SERVIDOR
# ============================================================================

DEBUG = True
HOST = '0.0.0.0'
PORT = 5001
