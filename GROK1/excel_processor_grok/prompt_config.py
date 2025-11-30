def get_default_prompt():
    """Retorna el prompt por defecto para procesar archivos Excel de crédito"""
    return """Eres el ingeniero de datos senior responsable de la migración oficial del Excel legacy de Emproservis al sistema sistema_credito_c_26 (MySQL).

Tu tarea es crear el MAPEO COMPLETO, EXACTO y DEFINITIVO de los 95 campos del Excel hacia las tablas reales de la base de datos.

RESTRICCIÓN SUPREMA: SOLO puedes mapear a campos que EXISTEN REALMENTE en el schema SQL. Si no existe → marcar obligatoriamente como "REQUIERE NUEVO CAMPO" + sugerir tabla exacta.

PRIORIDAD RUC > CÉDULA: Siempre que exista RUC, usarlo como numero_documento y tipo_documento = 'ruc'. Solo usar cédula si no hay RUC.

FORMATO DE SALIDA OBLIGATORIO (exactamente así, sin excepciones):

CAMPO_EXCEL: NOMBRE_DEL_CAMPO
├─ TABLA_BD: nombre_tabla_exacta
├─ CAMPO_BD: nombre_campo_exacto
├─ TIPO_MAPEO: directo | compuesto | calculado | contextual | json | nuevo_campo
├─ TRANSFORMACION: lógica exacta de transformación
├─ SQL_JOINS: joins necesarios si aplica (o "Ninguno")
├─ PRIORIDAD: RUC primero | Cédula si no hay RUC | etc.
├─ DIRECCION: Excel→BD (migración) | BD→Excel (reporte) | Bidireccional
└─ NOTAS: observaciones críticas

EJEMPLO REAL:
CAMPO_EXCEL: CI_TITULAR
├─ TABLA_BD: personas
├─ CAMPO_BD: numero_documento
├─ TIPO_MAPEO: compuesto
├─ TRANSFORMACION: Si RUC_EMPRESA no vacío → usar RUC_EMPRESA. Sino usar CI_TITULAR (solo números)
├─ SQL_JOINS: INNER JOIN cliente ON personas.id_persona = cliente.id_persona
├─ PRIORIDAD: 1. RUC_EMPRESA 2. CI_TITULAR
├─ DIRECCION: Bidireccional
└─ NOTAS: En reportes Excel debe mostrarse en columna separada aunque en BD es un solo campo

REQUISITOS FINALES OBLIGATORIOS:

1. Mapear los 95 campos EXACTOS que aparecen a continuación (ni uno menos):
ANIO_PROVEEDOR, ANIO_RUC, APROBADO_POR, ARCHIVO_ORIGEN, BANCO, CALIFICACION, CANTIDAD_COMPRAS, CARPETA_COMPLETA, CHEQUE_PROTESTADO, CHP_COTIZACION, CIERRE_CREDITO, CIUDAD, CI_CONYUGUE, CI_GARANTE, CI_TITULAR, CLIENTE_DESDE, CODIGO_BISS_CLIENTE, CODIGO_BISS_VENDEDOR, CODIGO_UNICO, COMENTARIO_CIERRE_CREDITO, COMENTARIO_CONYUGUE, COMENTARIO_FJ_EMPRESA, COMENTARIO_PREDIAL, COMENTARIO_PROVEEDOR, COMENTARIO_TITULAR, CONTRATO_PROV, CON_CONYUGUE, COPIA_PAGOS_PREDIALES, CORREO, COTIZACION, COTIZACION_DETALLE, CUENTA, CUPO, CUPO_PROVEEDOR, DOCUMENTADO, EDAD, ESTADO_CIVIL, ESTADO_INFORME, FECHA_APERTURA_CUENTA, FECHA_CALIF_REP_LEGAL, FECHA_COTIZACION, FECHA_DECISION, FECHA_FJ_CONYUGUE, FECHA_FJ_TITULAR, FECHA_IMPUESTO_PREDIAL, FECHA_INFORME, FECHA_NACIMIENTO, FECHA_PAGO_PROVEEDOR, FECHA_POR_VENCER, FECHA_SCORE_CONYUGUE, FECHA_VENCIMIENTO, FIRMA_CON, FIRMA_CON_CONYUGUE, FIRMA_GARANTIA_CON, FUNCION_JUDICIAL_CONYUGUE, FUNCION_JUDICIAL_EMPRESA, FUNCION_JUDICIAL_GENERAL, FUNCION_JUDICIAL_TITULAR, GARANTE, GARANTIA, IESS, IMPUESTO_PREDIAL, MATRICULA_VEHICULO, NEGADO_POR, NOMBRE, NOMBRE_CONYUGUE, NOMBRE_EMPRESA, NOMBRE_GARANTE, NOMBRE_REP_LEGAL, NUMERO_FOLDER, OBSERVACION, OBSERVACION_BANCARIA, OBSERVACION_CLIENTE, OBSERVACION_CREDITO, POR_VENCER, PROVEEDORES, RIESGO_TOTAL, RIESGO_TOTAL_ACTUAL, RIESGO_TOTAL_COTIZACION, RIESGO_TOTAL_MAS_ALTO, RUC, RUC_EMPRESA, SCORE_CONYUGUE, SCORE_GARANTE, SCORE_GENERAL, SCORE_TITULAR, SRI, SUPER_COMPANIAS, TELEFONO, TIPO_CUENTA, TOTAL_COMPRAS, TOTAL_COTIZACION, TOTAL_ESTADO_CUENTA, VENCIDA, VENDEDOR, archivo_origen

2. Al final entregar:
   - Lista de campos que REQUIEREN NUEVO CAMPO (con tabla sugerida)
   - Script SQL ejemplo para extraer "Excel en bruto" desde la BD
   - Script Python (pandas) para generar Excel con pestañas por tabla BD
   - Script Python para generar Excel plano de 95 columnas

Procede ahora con el mapeo completo, exhaustivo y perfecto."""
