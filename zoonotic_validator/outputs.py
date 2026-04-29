# outputs.py --> GENERACIÓN DE FICHEROS DE SALIDA PARA EL PIPELINE DE VALIDACIÓN DE DATOS ZOONÓTICOS
# Este módulo contiene funciones para generar los archivos de salida del pipeline de validación de datos zoonóticos, incluyendo:
    # - Un Excel con los errores detectados.
    # - Una copia del Excel original con las celdas que contienen errores resaltadas.
    # - Un informe en Word que resume los errores encontrados y proporciona detalles para su revisión.

from collections import Counter # Importamos Counter para contar el número de incidencias por tipo de error, lo que nos permite generar un resumen claro en el informe de Word.
from pathlib import Path # Importamos Path para manejar las rutas de los archivos de manera más robusta y compatible con diferentes sistemas operativos.

import pandas as pd
from docx import Document
from docx.shared import Inches
from openpyxl import load_workbook, Workbook
from openpyxl.styles import PatternFill


ERROR_FILL = PatternFill(fill_type="solid", fgColor="FF6B6B") # Un color de relleno rojo claro para resaltar las celdas con errores en el Excel marcado. Se puede personalizar según las preferencias de visualización.
WARNING_FILL = PatternFill(fill_type="solid", fgColor="FFD966")

# Esta función toma un DataFrame con los errores detectados y lo guarda en un archivo Excel con todos los errores ordenados (GENERAL primero, AGENT después). El parámetro index=False evita que se guarde una columna adicional con los índices del DataFrame.
def save_errors_to_excel(errors_df: pd.DataFrame, output_file: str) -> None:
    """Save the error table as an Excel file, ordered by error type (GENERAL first, then AGENT)."""
    if errors_df.empty:
        # Si no hay errores, salvar un Excel vacío
        errors_df.to_excel(output_file, index=False)
        return
    
    # El DataFrame ya viene ordenado desde validators.py: GENERAL primero, AGENT después
    # Solo guardamos con el orden que ya tiene. La columna "error_type" también se incluye.
    errors_df.to_excel(output_file, index=False)

# ============================================================

# Esta función crea una copia del archivo Excel original y resalta las celdas que contienen errores a nivel de celda. Carga el libro de Excel, accede a la hoja especificada, y luego itera sobre los errores que son a nivel de celda para aplicar un relleno de color a las celdas correspondientes. Finalmente, guarda el libro modificado con un nuevo nombre especificado por output_file. Es importante destacar que solo se pueden resaltar los errores que están asociados a celdas específicas, ya que los errores estructurales como la falta de columnas no tienen una celda concreta que resaltar.
def create_marked_excel(
    input_file: str,
    sheet_name,
    errors_df: pd.DataFrame,
    output_file: str,
) -> None:
    """Create a copy of the original workbook and highlight invalid cells.

    Supports both .xls and .xlsx file formats.
    Only cell-level errors can be highlighted because structural errors
    such as missing columns do not point to a specific existing cell.
    """
    # Detectar si es archivo .xls o .xlsx
    is_xls = input_file.lower().endswith('.xls')
    
    if is_xls:
        # Para archivos .xls: leer con pandas (usa xlrd automáticamente) y recrear con openpyxl
        df_data = pd.read_excel(input_file, sheet_name=sheet_name)
        
        # Crear nuevo workbook
        workbook = Workbook()
        worksheet = workbook.active
        worksheet.title = df_data.index.name or "Sheet1"
        
        # Escribir encabezados
        for col_idx, col_name in enumerate(df_data.columns, start=1):
            worksheet.cell(row=1, column=col_idx, value=col_name)
        
        # Escribir datos
        for row_idx, row in enumerate(df_data.itertuples(index=False), start=2):
            for col_idx, value in enumerate(row, start=1):
                worksheet.cell(row=row_idx, column=col_idx, value=value)
    else:
        # Para archivos .xlsx: usar openpyxl directamente
        workbook = load_workbook(input_file)
        worksheet = workbook[workbook.sheetnames[sheet_name] if isinstance(sheet_name, int) else sheet_name]

    # Aplicar resaltado a los errores a nivel de celda.
    # Los errores rojos tienen prioridad sobre las advertencias amarillas.
    if not errors_df.empty:
        cell_level_errors = errors_df[errors_df["is_cell_level"] == True]
        error_cells = set()
        for _, error in cell_level_errors.iterrows():
            if pd.notna(error.get("excel_column")) and pd.notna(error.get("excel_row")):
                cell_key = (int(error["excel_row"]), int(error["excel_column"]))
                is_warning = error.get("error_type") == "WARNING"
                if is_warning and cell_key in error_cells:
                    continue
                worksheet.cell(row=cell_key[0], column=cell_key[1]).fill = (
                    WARNING_FILL if is_warning else ERROR_FILL
                )
                if not is_warning:
                    error_cells.add(cell_key)

    workbook.save(output_file)
# ============================================================

# Esta función genera un informe en formato Word que incluye un resumen de los errores detectados, un desglose por tipo de error, y una tabla detallada con cada incidencia. 
# Utiliza la biblioteca python-docx para crear el documento, agregar encabezados, párrafos y tablas. 
# El informe se guarda con el nombre especificado en output_file. 
# Este informe es útil para que los usuarios puedan revisar fácilmente los errores encontrados y entender qué aspectos necesitan ser corregidos en el Excel original.
def create_word_report(errors_df: pd.DataFrame, output_file: str, input_file: str = None, excel_version_year: int = None) -> None:
    """Generate a clear Word report with summary and detailed tables."""
    # Diccionario con descripciones de códigos de error
    error_descriptions = {
        # "E001": "Columna obligatoria faltante",
        "E001": "Campo obligatorio vacio",
        "E002": "Valor no permitido o no coincide con el valor esperado",
        "E003": "Anio en repYear no coincide con el anio de Mapping_Options",
        "E004": "Valor prohibido detectado",
        "E005": "Formato numerico invalido",
        "E006": "Formato recId invalido",
        "E007": "Numeracion de recId no secuencial",
        "E008": "Fila completa duplicada",
        "E009": "Campo debe estar vacio pero contiene valor",
        "E010": "Desacuerdo en la version del Excel",
        "W001": "Advertencia: sampContext no referencia Regulation 2073",
        "W002": "Advertencia: matrix fuera de lista sin Regulation 2073",
        # "E010": "Contenido en idioma no-inglés detectado",
    }
    
    # Diccionario con mensajes específicos de revisión para cada tipo de error
    error_review_messages = {
        "E001": "Agregue la columna faltante al fichero Excel.",
        "E002": "Rellene el campo obligatorio que está vacío.",
        "E003": "Corrija el valor para que coincida exactamente con el especificado.",
        "E004": "Corrija el año en repYear para que coincida con el año de la hoja Mapping_Options (celda A1).",
        "E005": "No puede ser \"unspecified\", \"desconocido\" ni \"unknown\".",
        "E006": "Corrija el formato del número (verifique decimales, separadores y tipo de dato).",
        "E007": "Corrija el recId siguiendo el patron CCAAAGENTE# / ## / ###. Verifique: (1) CCAA en mayusculas, (2) agente zoonotico valido, (3) numero consecutivo segun la fila.",
        "E008": "Elimine la fila duplicada o verifique que los datos sean correctamente únicos.",
        "E009": "Este campo debe permanecer vacío. Elimine el contenido de la celda.",
        "E010": "Corrija el contenido para que esté completamente en inglés.",
    }
    
    # Unified semantic error-code catalog. Agent-specific detail remains in each
    # row message and in the field name, not in a separate code per column.
    error_descriptions = {
        "E001": "Campo obligatorio vacio",
        "E002": "Valor no permitido o no coincide con el valor esperado",
        "E003": "Anio en repYear no coincide con el anio de Mapping_Options",
        "E004": "Valor prohibido detectado",
        "E005": "Formato numerico invalido",
        "E006": "Formato recId invalido",
        "E007": "Numeracion de recId no secuencial",
        "E008": "Fila completa duplicada",
        "E009": "Campo debe estar vacio pero contiene valor",
        "E010": "Desacuerdo en la version del Excel",
        "W001": "Advertencia: revisar sampContext sin Regulation 2073",
        "W002": "Advertencia: revisar matrix y sampContext",
    }
    error_review_messages = {
        "E001": "Rellene el campo obligatorio que esta vacio.",
        "E002": "Corrija el valor para que coincida con uno de los valores permitidos para ese campo.",
        "E003": "Corrija el valor de repYear para que coincida con el anio de la hoja Mapping_Options.",
        "E004": "Sustituya el valor prohibido por un valor valido.",
        "E005": "Corrija el formato numerico: use solo digitos y, si aplica, punto decimal sin separadores de miles.",
        "E006": "Corrija el formato del recId: debe incluir CCAA, codigo de agente valido y un numero final de 1, 2 o 3 digitos.",
        "E007": "Corrija el numero final del recId para que sea consecutivo dentro del grupo CCAA+agente. Se admiten formatos de 1, 2 o 3 digitos.",
        "E008": "Elimine la fila duplicada o verifique que los datos sean unicos.",
        "E009": "Este campo debe permanecer vacio. Elimine el contenido de la celda.",
        "E010": "Verifique que la version del Excel corresponde al anio de envio de datos correcto.",
        "W001": "Revise si este valor de sampContext es correcto aunque no indique based on Regulation 2073.",
        "W002": "Revise conjuntamente matrix y sampContext.",
    }

    document = Document()
    document.add_heading("Informe de validación del Excel", level=1)
    
    # Agregar nombre del archivo si está disponible
    if input_file:
        file_name = Path(input_file).name
        p = document.add_paragraph(f"Archivo validado: {file_name}")
        # Aplicar formato en negrita al párrafo
        for run in p.runs:
            run.bold = True
    
    # Agregar versión del Excel si está disponible
    if excel_version_year:
        p = document.add_paragraph(f"Versión del Excel: {excel_version_year}")
        for run in p.runs:
            run.bold = True

    if errors_df.empty:
        document.add_paragraph("No se han detectado errores en las validaciones generales.")
        document.save(output_file)
        return

    # Separar errores por tipo
    general_errors = errors_df[errors_df.get("error_type", "GENERAL") == "GENERAL"] if "error_type" in errors_df.columns else errors_df
    agent_errors = errors_df[errors_df.get("error_type", "GENERAL") == "AGENT"] if "error_type" in errors_df.columns else pd.DataFrame()
    warning_errors = errors_df[errors_df.get("error_type", "GENERAL") == "WARNING"] if "error_type" in errors_df.columns else pd.DataFrame()

    document.add_paragraph(
        "Se han detectado incidencias en la revisión del fichero. "
        "A continuación se muestra un resumen y el detalle de lo que conviene revisar."
    )

    document.add_heading("Resumen", level=2)
    summary_table = document.add_table(rows=1, cols=2)
    summary_table.style = "Table Grid"
    header_cells = summary_table.rows[0].cells
    header_cells[0].text = "Concepto"
    header_cells[1].text = "Valor"

    row = summary_table.add_row().cells
    row[0].text = "Número total de incidencias"
    row[1].text = str(len(errors_df))

    row = summary_table.add_row().cells
    row[0].text = "Incidencias generales"
    row[1].text = str(len(general_errors))

    row = summary_table.add_row().cells
    row[0].text = "Incidencias específicas del agente"
    row[1].text = str(len(agent_errors))

    row = summary_table.add_row().cells
    row[0].text = "Advertencias"
    row[1].text = str(len(warning_errors))

    structural_count = int((errors_df["is_cell_level"] == False).sum())
    cell_count = int((errors_df["is_cell_level"] == True).sum())

    row = summary_table.add_row().cells
    row[0].text = "Incidencias estructurales"
    row[1].text = str(structural_count)

    row = summary_table.add_row().cells
    row[0].text = "Incidencias en celdas concretas"
    row[1].text = str(cell_count)

    document.add_heading("Resumen por tipo de error", level=2)
    grouped = Counter(errors_df["error_code"])
    grouped_table = document.add_table(rows=1, cols=3)
    grouped_table.style = "Table Grid"
    grouped_header = grouped_table.rows[0].cells
    grouped_header[0].text = "Código"
    grouped_header[1].text = "Descripción"
    grouped_header[2].text = "Número de casos"

    for code, count in sorted(grouped.items()):
        row = grouped_table.add_row().cells
        row[0].text = str(code)
        row[1].text = error_descriptions.get(str(code), "Error desconocido")
        row[2].text = str(count)

    # === ERRORES GENERALES ===
    if not general_errors.empty:
        document.add_heading("Detalle de incidencias generales", level=2)
        detail_table = document.add_table(rows=1, cols=6)
        detail_table.style = "Table Grid"
        detail_header = detail_table.rows[0].cells
        detail_header[0].text = "Fila Excel"
        detail_header[1].text = "Campo"
        detail_header[2].text = "Valor detectado"
        detail_header[3].text = "Código"
        detail_header[4].text = "Incidencia"
        detail_header[5].text = "Qué revisar"

        for _, error in general_errors.iterrows():
            row = detail_table.add_row().cells
            row[0].text = str(error["excel_row"])
            row[1].text = str(error["field"])
            row[2].text = "null" if pd.isna(error["value"]) else str(error["value"])
            row[3].text = str(error["error_code"])
            error_code = str(error["error_code"])
            row[4].text = error_descriptions.get(error_code, str(error["message"]))
            row[5].text = error_review_messages.get(error_code, "Revise y corrija el error segun lo indicado.")

    # === ERRORES ESPECÍFICOS DEL AGENTE ===
    if not agent_errors.empty:
        document.add_heading("Detalle de incidencias específicas del agente", level=2)
        detail_table = document.add_table(rows=1, cols=6)
        detail_table.style = "Table Grid"
        detail_header = detail_table.rows[0].cells
        detail_header[0].text = "Fila Excel"
        detail_header[1].text = "Campo"
        detail_header[2].text = "Valor detectado"
        detail_header[3].text = "Código"
        detail_header[4].text = "Incidencia"
        detail_header[5].text = "Valor esperado / detalle"

        for _, error in agent_errors.iterrows():
            row = detail_table.add_row().cells
            row[0].text = str(error["excel_row"])
            row[1].text = str(error["field"])
            row[2].text = "null" if pd.isna(error["value"]) else str(error["value"])
            row[3].text = str(error["error_code"])
            error_code = str(error["error_code"])
            row[4].text = error_descriptions.get(error_code, "Incidencia especifica del agente")
            row[5].text = str(error["message"])

    # === ADVERTENCIAS ===
    if not warning_errors.empty:
        document.add_heading("Detalle de advertencias", level=2)
        detail_table = document.add_table(rows=1, cols=6)
        detail_table.style = "Table Grid"
        detail_header = detail_table.rows[0].cells
        detail_header[0].text = "Fila Excel"
        detail_header[1].text = "Campo"
        detail_header[2].text = "Valor detectado"
        detail_header[3].text = "Codigo"
        detail_header[4].text = "Advertencia"
        detail_header[5].text = "Valor esperado / detalle"

        for _, error in warning_errors.iterrows():
            row = detail_table.add_row().cells
            row[0].text = str(error["excel_row"])
            row[1].text = str(error["field"])
            row[2].text = "null" if pd.isna(error["value"]) else str(error["value"])
            row[3].text = str(error["error_code"])
            error_code = str(error["error_code"])
            row[4].text = error_descriptions.get(error_code, "Advertencia")
            row[5].text = str(error["message"])

    document.save(output_file)
