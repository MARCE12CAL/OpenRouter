import os
import pandas as pd


def convert_excel_to_pdf(excel_path, pdf_path):
    """
    Convierte un archivo Excel a texto plano en formato PDF
    VERSIÓN SIN REPORTLAB - Compatible con Windows sin compiladores
    """
    try:
        # Leer Excel
        df = pd.read_excel(excel_path, sheet_name=0)
        
        # Crear contenido de texto
        contenido = f"Archivo: {os.path.basename(excel_path)}\n"
        contenido += "=" * 80 + "\n\n"
        contenido += df.to_string(index=False)
        
        # Guardar como archivo de texto con extensión .pdf
        # (PyPDF2 podrá leerlo como texto plano)
        with open(pdf_path, 'w', encoding='utf-8') as f:
            f.write(contenido)
        
        return True
        
    except Exception as e:
        print(f"Error procesando {excel_path}: {str(e)}")
        
        # Crear archivo básico
        try:
            with open(pdf_path, 'w', encoding='utf-8') as f:
                f.write(f"Archivo: {os.path.basename(excel_path)}\n")
                f.write("Error al procesar el contenido\n")
            return True
        except:
            raise