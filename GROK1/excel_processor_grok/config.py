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
    'x-ai/grok-4.1-fast:free',               # Grok 4.1 Fast - GRATIS (2M contexto, mejor herramientas)
    'google/gemini-2.0-flash-exp:free',      # Gemini 2.0 Flash - Rápido y gratuito
    'google/gemini-flash-1.5:free',          # Gemini 1.5 - Alternativa
    'meta-llama/llama-3.1-8b-instruct:free', # Llama gratis
]

# Modelo por defecto (Grok 4.1 Fast - El mejor para herramientas y razonamiento)
DEFAULT_MODEL = 'x-ai/grok-4.1-fast:free'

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

# Grok 4.1 Fast tiene ventana de contexto ENORME (2M tokens)
# Y es excelente para procesamiento agentico
MAX_CHARS_PER_BATCH = 50000   # Optimizado para Grok
FILES_PER_BATCH_DIVISOR = 3   # Lotes medianos

# ============================================================================
# SERVIDOR
# ============================================================================

DEBUG = True
HOST = '0.0.0.0'
PORT = 5001
