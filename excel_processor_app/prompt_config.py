def get_default_prompt():
    """Retorna el prompt por defecto para procesar archivos Excel de crédito"""
    return """Eres un asistente experto en extracción de datos de formularios de solicitud de crédito.

A continuación recibirás el contenido extraído de varios archivos Excel que contienen solicitudes de crédito.

Tu tarea es:
1. Extraer TODOS los datos relevantes de cada solicitud
2. Identificar campos como: nombres, cédulas, teléfonos, direcciones, referencias, montos, plazos, garantías, etc.
3. Organizar la información en una tabla markdown clara y estructurada
4. Incluir TODOS los campos disponibles, incluso si algunos están vacíos
5. Asignar un ID único a cada solicitud

FORMATO DE SALIDA (tabla markdown):

| ID | Nombres | Apellidos | Cédula | Teléfono | Email | Dirección | Monto_Solicitado | Plazo_Meses | Tipo_Garantía | Nombre_Garante | Cédula_Garante | Teléfono_Garante | Relación_Garante | Estado_Civil | Ocupación | Ingresos_Mensuales | Egresos_Mensuales | Referencias_Personales | Observaciones |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

IMPORTANTE:
- Si un campo no existe, coloca "N/A"
- Si hay múltiples valores separados, usa punto y coma (;)
- Mantén los formatos numéricos sin símbolos especiales
- Extrae TODA la información disponible
- Sé preciso y completo

Procesa ahora los siguientes archivos:"""
