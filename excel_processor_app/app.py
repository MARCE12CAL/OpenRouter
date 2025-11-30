import os
import json
import traceback
import shutil
import time
from datetime import datetime
from pathlib import Path

from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import pandas as pd

from excel_to_pdf_converter import convert_excel_to_pdf
from openrouter_client import OpenRouterModel, list_available_models
from config import (
    OPENROUTER_API_KEY,
    UPLOAD_FOLDER,
    OUTPUT_FOLDER,
    TEMP_FOLDER,
    MAX_CONTENT_LENGTH,
    PROMPT_FILE,
    CONFIG_FILE,
    DEFAULT_MODEL,
    OPENROUTER_MODELS,
    MAX_CHARS_PER_BATCH,
    FILES_PER_BATCH_DIVISOR,
    DEBUG,
    HOST,
    PORT
)
from prompt_config import get_default_prompt

# ============================================================================
# CONFIGURACIÓN DE LA APLICACIÓN
# ============================================================================

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['OUTPUT_FOLDER'] = OUTPUT_FOLDER
app.config['TEMP_FOLDER'] = TEMP_FOLDER

# Crear carpetas necesarias
for folder in [app.config['UPLOAD_FOLDER'], app.config['OUTPUT_FOLDER'], app.config['TEMP_FOLDER']]:
    os.makedirs(folder, exist_ok=True)


# ============================================================================
# FUNCIONES AUXILIARES
# ============================================================================

def eliminar_carpeta_segura(ruta, reintentos=3, espera=0.5):
    """Elimina una carpeta de forma segura con reintentos (compatible con Windows)"""
    for intento in range(reintentos):
        try:
            if os.path.exists(ruta):
                time.sleep(espera)
                shutil.rmtree(ruta)
            return True
        except PermissionError:
            if intento < reintentos - 1:
                try:
                    for filename in os.listdir(ruta):
                        file_path = os.path.join(ruta, filename)
                        try:
                            if os.path.isfile(file_path):
                                os.unlink(file_path)
                        except Exception as e:
                            print(f"Error al eliminar {file_path}: {e}")
                except Exception as e:
                    print(f"Error limpiando carpeta {ruta}: {e}")
                time.sleep(espera)
            else:
                print(f"No se pudo eliminar completamente {ruta} después de {reintentos} intentos")
                return False
        except Exception as e:
            print(f"Error eliminando {ruta}: {e}")
            return False
    return True


def obtener_modelo_disponible():
    """
    Retorna el modelo configurado de OpenRouter
    """
    try:
        print("\n" + "="*80)
        print("CONFIGURANDO MODELO OPENROUTER (GRATUITO)")
        print("="*80)
        
        modelo_usado = DEFAULT_MODEL
        print(f"Modelo seleccionado: {modelo_usado}")
        print(f"Modelos disponibles: {', '.join(OPENROUTER_MODELS)}")
        print(f"Ventana de contexto: 1M+ tokens")
        print(f"Costo: GRATIS")
        print("="*80 + "\n")
        
        return modelo_usado, OPENROUTER_MODELS
        
    except Exception as e:
        print(f"Error configurando OpenRouter: {str(e)}")
        print("="*80 + "\n")
        return None, []


# FUNCIONES DE MANEJO DE PROMPT

def save_prompt(prompt_text):
    """Guardar prompt en archivo de texto"""
    with open(PROMPT_FILE, 'w', encoding='utf-8') as f:
        f.write(prompt_text)


def load_prompt():
    """Cargar prompt desde archivo o retornar el predeterminado"""
    if os.path.exists(PROMPT_FILE):
        with open(PROMPT_FILE, 'r', encoding='utf-8') as f:
            return f.read()
    return get_default_prompt()


# Inicializar prompt predeterminado
save_prompt(get_default_prompt())


# ============================================================================
# RUTAS DE LA APLICACIÓN
# ============================================================================

@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')


@app.route('/api/prompt', methods=['GET', 'POST'])
def manage_prompt():
    """Gestionar prompt (GET: obtener, POST: actualizar)"""
    if request.method == 'GET':
        return jsonify({'prompt': load_prompt()})
    else:
        data = request.json
        save_prompt(data.get('prompt', get_default_prompt()))
        return jsonify({'success': True, 'message': 'Prompt actualizado correctamente'})


@app.route('/api/crear-config', methods=['POST'])
def crear_config():
    """Crear configuración escaneando carpetas en busca de archivos Excel"""
    try:
        data = request.json
        carpetas = data.get('carpetas', [])
        
        config = {
            'carpetas': carpetas,
            'fecha_creacion': datetime.now().isoformat(),
            'archivos_encontrados': []
        }
        
        # Buscar archivos Excel en las carpetas
        for carpeta in carpetas:
            if os.path.exists(carpeta):
                for root, dirs, files in os.walk(carpeta):
                    for file in files:
                        if file.endswith(('.xlsx', '.xls')):
                            config['archivos_encontrados'].append(os.path.join(root, file))
        
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        
        return jsonify({
            'success': True, 
            'message': f'Configuración creada. {len(config["archivos_encontrados"])} archivos Excel encontrados.',
            'archivos': len(config['archivos_encontrados'])
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/procesar', methods=['POST'])
def procesar_archivos():
    """Procesar archivos Excel y extraer datos con OpenRouter (Gemini AI)"""
    try:
        # Leer configuración
        if not os.path.exists(CONFIG_FILE):
            return jsonify({'success': False, 'error': 'No hay configuración. Crea una primero.'}), 400
        
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        archivos_excel = config.get('archivos_encontrados', [])
        
        if not archivos_excel:
            return jsonify({'success': False, 'error': 'No se encontraron archivos Excel'}), 400
        
        # Limpiar carpeta temporal de forma segura
        eliminar_carpeta_segura(app.config['TEMP_FOLDER'])
        os.makedirs(app.config['TEMP_FOLDER'], exist_ok=True)
        
        # Convertir Excel a texto plano (formato .pdf pero es texto)
        print("\nConvirtiendo archivos Excel a texto...")
        archivos_pdf = []
        for i, excel_file in enumerate(archivos_excel):
            try:
                pdf_path = os.path.join(app.config['TEMP_FOLDER'], f'documento_{i+1}.pdf')
                convert_excel_to_pdf(excel_file, pdf_path)
                archivos_pdf.append({
                    'pdf': pdf_path,
                    'excel': excel_file
                })
                print(f"  [{i+1}/{len(archivos_excel)}] Convertido: {os.path.basename(excel_file)}")
            except Exception as e:
                print(f"  Error convirtiendo {excel_file}: {str(e)}")
                continue
        
        if not archivos_pdf:
            return jsonify({'success': False, 'error': 'No se pudieron convertir archivos a texto'}), 400
        
        # Extraer texto de los archivos (son archivos de texto plano)
        print("\nExtrayendo texto de archivos...")
        textos_archivos = []
        for i, archivo in enumerate(archivos_pdf):
            try:
                # Leer el archivo de texto directamente
                with open(archivo['pdf'], 'r', encoding='utf-8') as f:
                    texto = f.read()
                textos_archivos.append(texto)
                print(f"  [{i+1}/{len(archivos_pdf)}] Texto extraído: {os.path.basename(archivo['excel'])}")
            except Exception as e:
                print(f"  Error extrayendo texto de {archivo['pdf']}: {str(e)}")
                textos_archivos.append(f"\n\n[Error al leer archivo: {os.path.basename(archivo['excel'])}]\n\n")
        
        # Obtener prompt actual
        prompt = load_prompt()
        
        # Obtener modelo de OpenRouter
        modelo_usado, modelos_disponibles = obtener_modelo_disponible()
        
        if not modelo_usado:
            return jsonify({
                'success': False,
                'error': 'No se pudo configurar el modelo de OpenRouter. Verifica la configuración.'
            }), 500
        
        # Crear instancia del modelo OpenRouter
        model = OpenRouterModel(modelo_usado, OPENROUTER_API_KEY)
        print(f"Procesando con OpenRouter - Modelo: {modelo_usado}")
        
        # Combinar todo el texto
        texto_completo = "\n\n".join(textos_archivos)
        
        # Dividir en lotes si es muy largo
        if len(texto_completo) > MAX_CHARS_PER_BATCH:
            print(f"\nTexto muy largo ({len(texto_completo)} chars), procesando por lotes...")
            response_text = ""
            num_archivos_por_lote = max(1, len(archivos_pdf) // FILES_PER_BATCH_DIVISOR)
            
            for i in range(0, len(textos_archivos), num_archivos_por_lote):
                lote = textos_archivos[i:i+num_archivos_por_lote]
                texto_lote = "\n\n".join(lote)
                
                contenido = f"{prompt}\n\n{texto_lote}"
                
                try:
                    print(f"  Procesando lote {i // num_archivos_por_lote + 1}...")
                    response = model.generate_content(contenido)
                    response_text += response.text + "\n\n"
                except Exception as e:
                    print(f"  Error procesando lote {i}: {str(e)}")
                    response_text += f"\n\n[Error procesando lote {i}: {str(e)}]\n\n"
        else:
            # Procesar todo junto
            contenido = f"{prompt}\n\n{texto_completo}"
            
            try:
                print(f"\nProcesando {len(archivos_pdf)} archivos con {modelo_usado}...")
                response = model.generate_content(contenido)
                response_text = response.text
                print("Procesamiento completado")
            except Exception as e:
                return jsonify({
                    'success': False, 
                    'error': f'Error al procesar con OpenRouter ({modelo_usado}): {str(e)}',
                    'trace': traceback.format_exc()
                }), 500
        
        # Guardar respuesta en archivo de texto
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = os.path.join(app.config['OUTPUT_FOLDER'], f'resultado_{timestamp}.txt')
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(response_text)
        
        print(f"\nResultado guardado: {os.path.basename(output_file)}")
        
        # Intentar extraer tabla markdown y convertir a Excel
        excel_file = None
        try:
            lines = response_text.split('\n')
            table_lines = [line for line in lines if '|' in line]
            
            if table_lines:
                rows = []
                headers = None
                for line in table_lines:
                    if '---' in line:
                        continue
                    cells = [cell.strip() for cell in line.split('|')[1:-1]]
                    if headers is None:
                        headers = cells
                    else:
                        rows.append(cells)
                
                if headers and rows:
                    df = pd.DataFrame(rows, columns=headers)
                    excel_file = os.path.join(app.config['OUTPUT_FOLDER'], f'resultado_{timestamp}.xlsx')
                    df.to_excel(excel_file, index=False, engine='openpyxl')
                    print(f"Excel creado: {os.path.basename(excel_file)}")
        except Exception as e:
            print(f"Error creando Excel: {str(e)}")
        
        # Limpiar archivos temporales
        eliminar_carpeta_segura(app.config['TEMP_FOLDER'])
        os.makedirs(app.config['TEMP_FOLDER'], exist_ok=True)
        
        return jsonify({
            'success': True,
            'message': f'{len(archivos_pdf)} archivos procesados correctamente con {modelo_usado}',
            'archivos_procesados': len(archivos_pdf),
            'modelo_usado': modelo_usado,
            'modelos_disponibles': modelos_disponibles,
            'resultado': response_text[:500] + '...' if len(response_text) > 500 else response_text,
            'archivo_salida': os.path.basename(output_file),
            'archivo_excel': os.path.basename(excel_file) if excel_file else None
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e), 'trace': traceback.format_exc()}), 500


@app.route('/api/listar-archivos', methods=['GET'])
def listar_archivos():
    """Listar archivos de salida generados"""
    try:
        archivos = []
        for file in os.listdir(app.config['OUTPUT_FOLDER']):
            file_path = os.path.join(app.config['OUTPUT_FOLDER'], file)
            archivos.append({
                'nombre': file,
                'tamano': os.path.getsize(file_path),
                'fecha': datetime.fromtimestamp(os.path.getmtime(file_path)).isoformat()
            })
        
        return jsonify({'success': True, 'archivos': archivos})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/descargar/<filename>')
def descargar_archivo(filename):
    """Descargar archivo de salida"""
    try:
        file_path = os.path.join(app.config['OUTPUT_FOLDER'], filename)
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 404


@app.route('/api/unificar-todos', methods=['POST'])
def unificar_todos():
    """Unificar todos los archivos Excel en uno solo"""
    try:
        archivos_excel = [f for f in os.listdir(app.config['OUTPUT_FOLDER']) if f.endswith('.xlsx')]
        
        if not archivos_excel:
            return jsonify({'success': False, 'error': 'No hay archivos Excel para unificar'}), 400
        
        dfs = []
        for file in archivos_excel:
            file_path = os.path.join(app.config['OUTPUT_FOLDER'], file)
            df = pd.read_excel(file_path)
            dfs.append(df)
        
        df_unificado = pd.concat(dfs, ignore_index=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = os.path.join(app.config['OUTPUT_FOLDER'], f'UNIFICADO_{timestamp}.xlsx')
        df_unificado.to_excel(output_file, index=False, engine='openpyxl')
        
        return jsonify({
            'success': True,
            'message': f'{len(archivos_excel)} archivos unificados',
            'archivo': os.path.basename(output_file),
            'total_registros': len(df_unificado)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == '__main__':
    print("="*80)
    print("Sistema de Extracción Automatizada de Datos con OpenRouter")
    print("EMPROSERVIS - v2.0 (GRATUITO)")
    print("="*80)
    print(f"Modelo AI: {DEFAULT_MODEL}")
    print(f"Ventana contexto: 1M+ tokens")
    print(f"Costo: GRATIS")
    print(f"Servidor: http://{HOST}:{PORT}")
    print("="*80)
    app.run(debug=DEBUG, host=HOST, port=PORT)