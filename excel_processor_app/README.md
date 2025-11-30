# Procesador Excel Ultra - Gemini AI (OpenRouter)

Sistema avanzado de extracción automatizada de datos de archivos Excel usando Gemini 2.0 Flash a través de OpenRouter (GRATUITO).

## 🚀 Características

- ✅ Procesamiento automático de archivos Excel
- ✅ Conversión Excel → PDF → Extracción de texto
- ✅ Análisis con Gemini 2.0 Flash (ventana de 1M+ tokens)
- ✅ 100% GRATUITO usando OpenRouter
- ✅ Generación automática de tablas Excel
- ✅ Unificación de múltiples archivos
- ✅ Editor de prompts personalizable
- ✅ Interfaz web moderna y responsive

## 📋 Requisitos

- Python 3.8 o superior
- Clave API de OpenRouter (gratuita)

## 🔧 Instalación

### 1. Descomprimir el archivo ZIP

```bash
unzip excel_processor_app.zip
cd excel_processor_app
```

### 2. Crear entorno virtual (recomendado)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 🔑 Configuración de API Key

La clave de OpenRouter ya está configurada en `config.py`:

```python
OPENROUTER_API_KEY = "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"
```

Si necesitas cambiarla, edita el archivo `config.py`.

### Obtener tu propia API Key (Opcional)

1. Ve a https://openrouter.ai/
2. Regístrate gratis
3. Ve a Settings → API Keys
4. Crea una nueva clave
5. Reemplázala en `config.py`

## 🎯 Uso

### 1. Iniciar el servidor

```bash
python app.py
```

El servidor se iniciará en: **http://localhost:5001**

### 2. Abrir en el navegador

Abre tu navegador y ve a: **http://localhost:5001**

### 3. Flujo de trabajo

#### Paso 1: Configurar Carpetas
- Ingresa las rutas de las carpetas que contienen archivos Excel
- Una ruta por línea
- Ejemplo:
  ```
  C:\Users\Usuario\Documentos\Creditos
  D:\Excel\Solicitudes
  ```
- Haz clic en "Crear Configuración"

#### Paso 2: Procesar Archivos
- Haz clic en "Iniciar Procesamiento"
- El sistema automáticamente:
  1. Convierte Excel → PDF
  2. Extrae el texto
  3. Envía a Gemini AI (OpenRouter)
  4. Genera tabla estructurada
  5. Crea archivos TXT y Excel

#### Paso 3: Descargar Resultados
- Haz clic en "Ver Archivos"
- Descarga los archivos procesados
- Usa "Unificar Todos" para combinar múltiples Excel en uno

### 4. Personalizar Prompt (Opcional)

- Haz clic en "Editar Prompt"
- Modifica el prompt según tus necesidades
- Guarda los cambios

## 📁 Estructura de Archivos

```
excel_processor_app/
│
├── app.py                      # Aplicación Flask principal
├── config.py                   # Configuración (API key, modelos)
├── openrouter_client.py        # Cliente OpenRouter
├── excel_to_pdf_converter.py  # Conversor Excel→PDF
├── prompt_config.py            # Configuración de prompts
├── requirements.txt            # Dependencias Python
│
├── templates/
│   └── index.html             # Interfaz web
│
├── static/
│   ├── style.css              # Estilos CSS
│   └── script.js              # Lógica JavaScript
│
├── uploads/                   # Archivos subidos (auto-creado)
├── outputs/                   # Resultados generados (auto-creado)
├── temp_pdfs/                 # PDFs temporales (auto-creado)
├── config.json                # Configuración de carpetas (auto-creado)
└── current_prompt.txt         # Prompt actual (auto-creado)
```

## 🔍 Modelos Disponibles (GRATUITOS)

El sistema usa por defecto `google/gemini-2.0-flash-exp:free`, que ofrece:

- ✅ Ventana de contexto: **1M+ tokens**
- ✅ Velocidad: **0.70s latencia**
- ✅ Rendimiento: **163+ tokens/segundo**
- ✅ Costo: **$0.00** (GRATIS)

Otros modelos disponibles (también gratis):
- `google/gemini-flash-1.5:free`
- `meta-llama/llama-3.1-8b-instruct:free`

Para cambiar el modelo, edita `DEFAULT_MODEL` en `config.py`.

## ⚙️ Configuración Avanzada

### Ajustar límites de procesamiento

En `config.py`:

```python
MAX_CHARS_PER_BATCH = 80000      # Caracteres por lote
FILES_PER_BATCH_DIVISOR = 2      # Divisor de archivos por lote
```

### Cambiar puerto del servidor

En `config.py`:

```python
PORT = 5001  # Cambia a otro puerto si es necesario
```

## 🐛 Solución de Problemas

### Error: "No module named 'flask'"
```bash
pip install -r requirements.txt
```

### Error: "Address already in use"
- Cambia el puerto en `config.py`
- O cierra la aplicación que está usando el puerto 5001

### Error al procesar archivos
- Verifica que las rutas de carpetas sean correctas
- Asegúrate de que los archivos Excel no estén corruptos
- Revisa que la API key de OpenRouter sea válida

### Archivos no encontrados
- En Windows, usa rutas con `\` o `\\`
- En Linux/Mac, usa rutas con `/`
- Ejemplo Windows: `C:\\Users\\Usuario\\Documentos`
- Ejemplo Linux: `/home/usuario/documentos`

## 📊 Formato de Salida

El sistema genera dos tipos de archivos:

### 1. Archivo TXT
Contiene la respuesta completa de Gemini AI con la tabla en formato markdown.

### 2. Archivo Excel (XLSX)
Tabla estructurada con columnas como:
- ID
- Nombres
- Apellidos
- Cédula
- Teléfono
- Email
- Dirección
- Monto Solicitado
- Plazo Meses
- Tipo Garantía
- Y muchos más...

## 🔒 Seguridad

- ⚠️ **IMPORTANTE**: No compartas tu API key públicamente
- ⚠️ Los archivos procesados se guardan localmente
- ⚠️ Los PDFs temporales se eliminan automáticamente

## 📝 Licencia

Este proyecto es de uso libre para EMPROSERVIS Cía. Ltda.

## 💡 Soporte

Para problemas o preguntas:
1. Revisa la sección "Solución de Problemas"
2. Verifica los logs en la terminal donde ejecutaste `app.py`
3. Contacta al desarrollador

## 🎉 ¡Listo!

Tu sistema de procesamiento Excel está configurado y listo para usar con Gemini AI a través de OpenRouter.

**¡Totalmente GRATIS! 🎁**
