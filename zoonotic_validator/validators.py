# REGLAS DE VALIDACIÓN DE DATOS ZOONÓTICOS 
# Este módulo contiene las funciones que implementan las reglas de validación de datos para el pipeline de validación de datos zoonóticos.
# Cada función de validación se encarga de una regla específica y utiliza la configuración centralizada para aplicar las reglas de negocio de manera consistente.
# Los errores detectados se registran utilizando la clase ValidationError, lo que permite una gestión estandarizada de los errores y facilita la generación de informes posteriores.

from typing import Dict, List, Tuple # Importamos Dict, List y Tuple para definir los tipos de las variables utilizadas en las funciones de validación, lo que mejora la legibilidad y el mantenimiento del código.

import pandas as pd

from .config import ValidationConfig
from .models import ValidationError
from .utils import (
    classify_numeric_format_error,
    extract_agent_from_recid,
    is_empty,
    is_valid_numeric_text,
    normalize_columns,
    normalize_text,
) # Importamos las funciones de utilidad que se utilizan en las validaciones, como la normalización de texto, la validación de formatos numéricos, y la clasificación de errores de formato numérico. Estas funciones ayudan a mantener el código de las validaciones limpio y reutilizable, centralizando la lógica común en un solo lugar.
from .agent_rules import AGENT_SPECIFIC_RULES


AGENT_CODE_ALIASES = {
    "Cam": "Camp",
    "STEC": "Ecoli",
    "ToxSt": "ToxSa",
    "Trich": "Tri",
}

# Esta función es una utilidad interna que se utiliza para agregar un error de validación a la lista de errores de manera estandarizada. 
# Toma los detalles del error como argumentos y crea una instancia de ValidationError, que luego se agrega a la lista de errores. 
# Esto asegura que todos los errores se registren de manera consistente, lo que facilita su manejo y exportación a los archivos de salida.
def _append_error(
    errors: List[ValidationError],
    *,
    excel_row,
    field: str,
    value,
    error_code: str,
    message: str,
    sheet_name: str,
    is_cell_level: bool,
    error_type: str = "GENERAL",  # "GENERAL" o "AGENT"; el código identifica el tipo de problema.
    expected_value=None,
    excel_column=None,
) -> None:
    """Append a standardised validation error object to the error list."""
    errors.append(
        ValidationError(
            excel_row=excel_row,
            field=field,
            value=value,
            error_code=error_code,
            message=message,
            sheet_name=sheet_name,
            is_cell_level=is_cell_level,
            error_type=error_type,
            expected_value=_infer_expected_value(
                error_code=error_code,
                message=message,
                field=field,
                explicit_expected_value=expected_value,
            ),
            excel_column=excel_column,
        )
    )


def _format_expected_values(values: List[str], matched_type: str = "exact") -> str:
    """Return a compact human-readable expected-value summary."""
    normalized_values = [normalize_text(value) for value in values if normalize_text(value)]
    if not normalized_values:
        return ""

    if matched_type == "starts_with":
        return "Debe empezar por uno de: " + " | ".join(normalized_values)
    if matched_type == "contains":
        return "Debe contener uno de: " + " | ".join(normalized_values)
    if len(normalized_values) == 1:
        return normalized_values[0]
    return "Uno de: " + " | ".join(normalized_values)


def _infer_expected_value(
    *,
    error_code: str,
    message: str,
    field: str,
    explicit_expected_value=None,
):
    """Infer expected_value when it is not passed explicitly."""
    if explicit_expected_value is not None:
        return explicit_expected_value

    message_text = normalize_text(message)
    message_lower = message_text.lower()

    if error_code == "E001":
        if "falta la columna" in message_lower:
            return "Columna presente en el Excel"
        return "Campo relleno"

    if error_code == "E009":
        return "Vacio"

    if error_code == "E005":
        return "Numero con formato valido"

    if error_code in {"E006", "E007"}:
        return message_text

    if error_code == "W001":
        return "K034A | Surveillance - based on Regulation 2073"

    if error_code == "W002":
        return "Revisar conjuntamente matrix y sampContext"

    markers = [
        "debe ser exactamente uno de estos valores: ",
        "debe ser exactamente uno de: ",
        "debe empezar por uno de estos codigos: ",
        "debe empezar por uno de: ",
        "debe ser exactamente: ",
        "debe ser ",
    ]
    for marker in markers:
        marker_index = message_lower.find(marker)
        if marker_index == -1:
            continue
        expected_start = marker_index + len(marker)
        inferred_value = message_text[expected_start:].strip()
        if inferred_value.endswith("."):
            inferred_value = inferred_value[:-1].strip()
        return inferred_value

    if "debe estar vacio" in message_lower:
        return "Vacio"

    if error_code in {"E002", "E003", "E004", "E010"}:
        return message_text

    return None


# Las siguientes funciones implementan las reglas de validación específicas para el pipeline de validación de datos zoonóticos.
# Cada función se encarga de una regla de validación diferente: 
    # como la validación de columnas requeridas, 
    # la validación de valores obligatorios, 
    # la validación de texto exacto, 
    # la validación del año esperado, 
    # la validación de valores de texto prohibidos, 
    # y la validación de formatos numéricos. 
#Estas funciones utilizan la configuración centralizada para aplicar las reglas de negocio y registran los errores utilizando la función _append_error para mantener un formato consistente en el registro de errores.

def build_header_map(df: pd.DataFrame) -> Dict[str, int]: # Esta función construye un mapeo desde el nombre de la columna al número de columna en formato Excel (1-based). Esto es útil para las validaciones que necesitan referenciar la posición de la columna en el Excel, especialmente para resaltar las celdas con errores en los archivos de salida. El mapeo se construye utilizando enumerate para asignar un número a cada columna, comenzando desde 1 para coincidir con el formato de columnas en Excel.
    """Build a mapping from column name to 1-based Excel column position."""
    return {column: index + 1 for index, column in enumerate(df.columns)}


def validate_required_columns(
    df: pd.DataFrame,
    errors: List[ValidationError],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate that all expected columns are present in the input workbook."""
    for column in config.required_columns:
        if column not in df.columns:
            _append_error(
                errors,
                excel_row="N/A",
                field=column,
                value="",
                error_code="E001",
                message=f"Falta la columna obligatoria '{column}' en el Excel.",
                sheet_name=sheet_name,
                is_cell_level=False,
                expected_value="Columna presente en el Excel",
                excel_column=None,
            )


def validate_required_values(
    df: pd.DataFrame,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate that required fields are not empty row by row."""
    present_columns = [column for column in config.required_columns if column in df.columns]

    for row_index, row in df.iterrows():
        excel_row = row_index + 2
        for column in present_columns:
            value = row[column]
            if is_empty(value):
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field=column,
                    value=value,
                    error_code="E001",
                    message=f"El campo obligatorio '{column}' está vacío.",
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    expected_value="Campo relleno",
                    excel_column=header_map.get(column),
                )


def validate_exact_text_columns(
    df: pd.DataFrame,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate business literals that must match exact fixed text."""
    exact_rules = {
        "repCountry": config.exact_rep_country,
        "lang": config.exact_lang,
    }

    for column, expected_text in exact_rules.items():
        if column not in df.columns:
            continue

        for row_index, row in df.iterrows():
            excel_row = row_index + 2
            value = row[column]
            if is_empty(value):
                continue

            if normalize_text(value) != expected_text:
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field=column,
                    value=value,
                    error_code="E002",
                    message=f"El campo '{column}' debe ser exactamente '{expected_text}'.",
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    expected_value=expected_text,
                    excel_column=header_map.get(column),
                )


def validate_expected_year(
    df: pd.DataFrame,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate repYear when the year is configured.

    The rule can be disabled by setting expected_year=None in the config.
    """
    if config.expected_year is None or "repYear" not in df.columns:
        return

    for row_index, row in df.iterrows():
        excel_row = row_index + 2
        value = row["repYear"]

        if is_empty(value):
            continue

        try:
            if int(float(value)) != int(config.expected_year):
                raise ValueError
        except Exception:
            _append_error(
                errors,
                excel_row=excel_row,
                field="repYear",
                value=value,
                error_code="E003",
                message=f"El campo 'repYear' debe ser {config.expected_year} (año de la hoja Mapping_Options).",
                sheet_name=sheet_name,
                is_cell_level=True,
                expected_value=str(config.expected_year),
                excel_column=header_map.get("repYear"),
            )


def validate_prohibited_text_values(
    df: pd.DataFrame,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate generic text values that are forbidden across the workbook."""
    prohibited_values = {value.lower() for value in config.prohibited_text_values} #no puede ser "unspecified" ni "desconocido" ni "unknown"

    for column in df.columns:
        for row_index, row in df.iterrows():
            excel_row = row_index + 2
            value = row[column]
            if is_empty(value):
                continue

            if normalize_text(value).lower() in prohibited_values:
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field=column,
                    value=value,
                    error_code="E004",
                    message=(
                        f"El valor '{value}' no está permitido en el campo '{column}'."
                    ),
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    expected_value="Cualquier valor excepto los prohibidos",
                    excel_column=header_map.get(column),
                )


def validate_numeric_columns(
    df: pd.DataFrame,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate numeric business rules with clear and centralised logic."""
    numeric_rules = {
        **{column: True for column in config.numeric_columns_allow_decimals},
        **{column: False for column in config.numeric_columns_integers_only},
    }

    for column, allow_decimal in numeric_rules.items():
        if column not in df.columns:
            continue

        for row_index, row in df.iterrows():
            excel_row = row_index + 2
            value = row[column]

            if is_empty(value):
                continue

            if not is_valid_numeric_text(value, allow_decimal): #que no tenga unidades y que el formato sea correcto (si se permiten decimales, que tenga un punto decimal, pero no una coma, etc.)
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field=column,
                    value=value,
                    error_code="E005",
                    message=classify_numeric_format_error(value, allow_decimal),
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    expected_value=(
                        "Numero valido; se admiten decimales con punto"
                        if allow_decimal
                        else "Numero entero valido sin decimales"
                    ),
                    excel_column=header_map.get(column),
                )


def validate_recid_format(
    df: pd.DataFrame,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate that recId follows the format: CCAA+AGENTE+#.
    
    The format should be:
    - Part 1 (CCAA): Community identifier in UPPERCASE (2-4 chars)
    - Part 2 (AGENTE): Valid zoonotic agent code from the approved list
    - Part 3 (#, ## or ###): Sequential numeric identifier
      (e.g., 1, 2; 01, 02; or 001, 002)
    No separators (_) are used. Example: MUREch01
    
    Additionally, validates that numbers are consecutive within each CCAA+AGENTE group.
    Each new CCAA+AGENTE group starts again at 1, 01 or 001.
    """
    valid_agent_codes = set(config.valid_agent_codes) | set(AGENT_CODE_ALIASES)
    
    if "recId" not in df.columns:
        return

    expected_nums: Dict[Tuple[str, str], int] = {}

    for row_index, row in df.iterrows():
        excel_row = row_index + 2
        value = row["recId"]

        if is_empty(value):
            continue

        value_str = str(value).strip()

        # Extraer números del final
        numero = ""
        ccaa_agente = value_str
        
        while ccaa_agente and ccaa_agente[-1].isdigit():
            numero = ccaa_agente[-1] + numero
            ccaa_agente = ccaa_agente[:-1]

        # Validar que hay números
        if not numero:
            _append_error(
                errors,
                excel_row=excel_row,
                field="recId",
                value=value,
                error_code="E006",
                message=(
                    f"El recId '{value}' debe terminar en un numero secuencial "
                    "(ej: 1, 2; 01, 02; o 001, 002). Formato esperado sin "
                    "separadores: CCAAAGENTE#, CCAAAGENTE## o CCAAAGENTE### "
                    "(ej: MUCamp1, MUCamp01 o MUCamp001)."
                ),
                sheet_name=sheet_name,
                is_cell_level=True,
                excel_column=header_map.get("recId"),
            )
            continue

        # Buscar el código de agente válido en la parte restante
        agente = None
        ccaa = None

        for valid_code in sorted(valid_agent_codes, key=len, reverse=True):
            if ccaa_agente.endswith(valid_code):
                agente = valid_code
                ccaa = ccaa_agente[:-len(valid_code)]
                break

        # Si no encontró agente válido
        if agente is None:
            _append_error(
                errors,
                excel_row=excel_row,
                field="recId",
                value=value,
                error_code="E006",
                message=(
                    f"El recId '{value}' contiene un codigo de agente zoonotico "
                    "no valido. Formato esperado sin separadores: "
                    "CCAAAGENTE#, CCAAAGENTE## o CCAAAGENTE### "
                    "(ej: MUCamp1, MUCamp01 o MUCamp001)."
                ),
                sheet_name=sheet_name,
                is_cell_level=True,
                excel_column=header_map.get("recId"),
            )
            continue

        # Validar que CCAA no está vacío
        if not ccaa or not ccaa.strip():
            _append_error(
                errors,
                excel_row=excel_row,
                field="recId",
                value=value,
                error_code="E006",
                message=(
                    f"El recId '{value}' debe especificar el codigo de CCAA "
                    "(2-4 caracteres en mayusculas) antes del agente. "
                    "Formato sin separadores: CCAAAGENTE#, CCAAAGENTE## o "
                    "CCAAAGENTE### (ej: MUCamp1, MUCamp01 o MUCamp001)."
                ),
                sheet_name=sheet_name,
                is_cell_level=True,
                excel_column=header_map.get("recId"),
            )
            continue

        canonical_agent = AGENT_CODE_ALIASES.get(agente, agente)
        group_key = (ccaa, canonical_agent)
        expected_num = expected_nums.get(group_key, 1)
        expected_num_str_1 = str(expected_num)
        expected_num_str_2 = str(expected_num).zfill(2)  # Formato con 2 dígitos: 01, 02, ..., 10, 11, etc.
        expected_num_str_3 = str(expected_num).zfill(3)  # Formato con 3 dígitos: 001, 002, ..., 010, 011, etc.
        valid_expected_formats = {expected_num_str_1, expected_num_str_2, expected_num_str_3}
        
        try:
            num_value = int(numero)
            if len(numero) not in {1, 2, 3}:
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field="recId",
                    value=value,
                    error_code="E006",
                    message=(
                        f"El recId '{value}' debe terminar en un numero valido de "
                        "uno, dos o tres digitos (ej: 1, 2; 01, 02; o 001, 002)."
                    ),
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    excel_column=header_map.get("recId"),
                )
            elif num_value != expected_num or numero not in valid_expected_formats:
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field="recId",
                    value=value,
                    error_code="E007",
                    message=(
                        f"El recId '{value}' debe usar el siguiente numero "
                        f"consecutivo para el grupo {ccaa}+{canonical_agent}: "
                        f"{expected_num_str_1}, {expected_num_str_2} o "
                        f"{expected_num_str_3}."
                    ),
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    excel_column=header_map.get("recId"),
                )
        except ValueError:
            _append_error(
                errors,
                excel_row=excel_row,
                field="recId",
                value=value,
                error_code="E006",
                message=(
                    f"El recId '{value}' debe terminar en un numero valido de "
                    "uno, dos o tres digitos (ej: 1, 2; 01, 02; o 001, 002)."
                ),
                sheet_name=sheet_name,
                is_cell_level=True,
                excel_column=header_map.get("recId"),
            )
        expected_nums[group_key] = expected_num + 1


def validate_duplicate_rows(
    df: pd.DataFrame,
    errors: List[ValidationError],
    sheet_name: str,
) -> None:
    """Validate that complete rows are not duplicated."""
    duplicate_rows = df.duplicated(keep=False)

    if duplicate_rows.any():
        for row_index in df.index[duplicate_rows]:
            excel_row = row_index + 2
            _append_error(
                errors,
                excel_row=excel_row,
                field="(Fila completa)",
                value="",
                error_code="E008",
                message=f"La fila completa está duplicada en el Excel.",
                sheet_name=sheet_name,
                is_cell_level=False,
                excel_column=None,
            )


def validate_empty_only_fields(
    df: pd.DataFrame,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate that fields that must be empty are indeed empty."""
    for column in config.empty_only_fields:
        if column not in df.columns:
            continue

        for row_index, row in df.iterrows():
            excel_row = row_index + 2
            value = row[column]
            if not is_empty(value):
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field=column,
                    value=value,
                    error_code="E009",
                    message=f"El campo '{column}' debe estar vacío pero contiene: '{value}'.",
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    excel_column=header_map.get(column),
                )


def validate_year_mismatch(
    errors: List[ValidationError],
    detected_year: int,
    excel_version_year: int,
    sheet_name: str,
) -> None:
    """Validate that the year entered by the user matches the year detected in the Excel.
    
    This generates an E010 error when there's a mismatch.
    """
    _append_error(
        errors,
        excel_row=1,  # Error a nivel de documento, no de fila específica
        field="Excel Version",
        value=f"Detectado: {detected_year}, Ingresado: {excel_version_year}",
        error_code="E010",
        message=f"Desacuerdo en la versión del Excel: El archivo contiene datos de {detected_year}, pero indicaste que es de {excel_version_year}.",
        sheet_name=sheet_name,
        is_cell_level=False,
    )


def _has_existing_issue(
    errors: List[ValidationError],
    *,
    excel_row,
    field: str,
) -> bool:
    """Return True when the row/field already has a recorded issue."""
    return any(
        error.excel_row == excel_row and error.field == field
        for error in errors
    )


def _resolve_agent_rules(agent_code: str):
    """Resolve agent rules, including known code aliases."""
    if not agent_code:
        return None
    return AGENT_SPECIFIC_RULES.get(agent_code) or AGENT_SPECIFIC_RULES.get(
        AGENT_CODE_ALIASES.get(agent_code, "")
    )


def _extract_agent_code_for_row(recid_value, config: ValidationConfig):
    """Extract the agent code from recId, including known aliases."""
    agent_code = extract_agent_from_recid(recid_value, config.valid_agent_codes)
    if agent_code is not None:
        return agent_code

    recid_text = normalize_text(recid_value)
    for alias_code in AGENT_CODE_ALIASES:
        if alias_code in recid_text:
            return alias_code
    return None


def _find_method_group(anmeth_code, method_groups):
    """Return the method dependency group matching an anMethCode value."""
    anmeth_code_normalized = normalize_text(anmeth_code).lower()
    for method_key, method_rules in method_groups.items():
        allowed_values = method_rules.get("anMethCode_values", [])
        allowed_values_normalized = [
            normalize_text(value).lower() for value in allowed_values
        ]
        if anmeth_code_normalized in allowed_values_normalized:
            return method_key, method_rules
    return None, None


def _find_matrix_group(row: pd.Series, matrix_groups: Dict):
    """Return the matrix-based subgroup that applies to the current row."""
    if not matrix_groups or "matrix" not in row.index:
        return None, None

    matrix_value = row.get("matrix")
    if is_empty(matrix_value):
        return None, None

    matrix_value_normalized = normalize_text(matrix_value).lower()
    for group_key, group_rules in matrix_groups.items():
        allowed_values = group_rules.get("matrix_values", [])
        allowed_values_normalized = [
            normalize_text(value).lower() for value in allowed_values
        ]
        matched_type = group_rules.get("matched_type", "exact")
        if matched_type == "contains":
            if any(
                allowed_value in matrix_value_normalized
                for allowed_value in allowed_values_normalized
            ):
                return group_key, group_rules
        elif matrix_value_normalized in allowed_values_normalized:
            return group_key, group_rules

    return None, None


def _validate_matrix_group_membership(
    row: pd.Series,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    agent_rules: Dict,
    sheet_name: str,
    excel_row: int,
):
    """Validate that a row matrix belongs to one configured matrix group."""
    matrix_groups = agent_rules.get("matrix_groups", {})
    if not matrix_groups or "matrix" not in row.index:
        return None, None

    matrix_value = row.get("matrix")
    if is_empty(matrix_value):
        return None, None

    group_key, group_rules = _find_matrix_group(row, matrix_groups)
    if group_rules is not None:
        return group_key, group_rules

    if agent_rules.get("validate_matrix_via_groups", False):
        _append_error(
            errors,
            excel_row=excel_row,
            field="matrix",
            value=matrix_value,
            error_code="E002",
            message=agent_rules.get(
                "matrix_groups_error_message",
                f"El campo 'matrix' para {agent_rules.get('agent_name', 'este agente')} no pertenece a ningun grupo valido.",
            ),
            sheet_name=sheet_name,
            is_cell_level=True,
            error_type="AGENT",
            excel_column=header_map.get("matrix"),
        )

    return None, None


def _get_row_value(row: pd.Series, column_name: str):
    """Safely get a row value and preserve the requested column name."""
    if column_name not in row.index:
        return None
    return row.get(column_name)


def _parse_numeric(value):
    """Parse a numeric cell for dependency checks without duplicating E005 errors."""
    try:
        return float(normalize_text(value))
    except (TypeError, ValueError):
        return None


def _normalize_multiline_value(value) -> List[str]:
    """Normalize an Excel multiline cell into non-empty stripped lines."""
    text = normalize_text(value).replace("\r\n", "\n").replace("\r", "\n")
    return [line.strip() for line in text.split("\n") if line.strip()]


def _has_regulation_2073(value) -> bool:
    """Return True when a sampContext value references Regulation 2073."""
    return "based on regulation 2073" in normalize_text(value).lower()


def _sampunit_requires_sampweight(value) -> bool:
    """Return True when sampUnit implies sampWeight is mandatory."""
    normalized_value = normalize_text(value).lower()
    return "single" in normalized_value or "batch" in normalized_value


def _row_reports_positive_results(row: pd.Series) -> bool:
    """Return True when the row reports positive results."""
    if "totUnitsPositive" not in row.index:
        return False
    value = _parse_numeric(_get_row_value(row, "totUnitsPositive"))
    return value is not None and value > 0


def _row_requires_quantity(
    row: pd.Series,
    agent_rules: Dict,
) -> bool:
    """Return True when quantity is mandatory due to enumeration reporting."""
    method_groups = agent_rules.get("method_groups", {})
    if not method_groups:
        return False

    anmeth_value = _get_row_value(row, "anMethCode")
    if is_empty(anmeth_value):
        return False

    _, method_rules = _find_method_group(anmeth_value, method_groups)
    if method_rules is None:
        return False

    quantity_lines = method_rules.get("quantity_lines")
    return bool(quantity_lines)


def _build_quantity_group_key(
    row: pd.Series,
    columns: List[str],
):
    """Build a stable grouping key for quantity-sequence validation."""
    return tuple(
        normalize_text(_get_row_value(row, column_name)).lower()
        if column_name in row.index and not is_empty(_get_row_value(row, column_name))
        else ""
        for column_name in columns
    )


def _validate_quantity_group_rules(
    df: pd.DataFrame,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate agent rules where quantity must appear in fixed row sequences."""
    if "quantity" not in df.columns or "recId" not in df.columns:
        return

    rows_by_agent: Dict[str, List[tuple]] = {}
    for row_index, row in df.iterrows():
        quantity_value = _get_row_value(row, "quantity")
        if is_empty(quantity_value):
            continue

        agent_code = _extract_agent_code_for_row(row.get("recId"), config)
        agent_rules = _resolve_agent_rules(agent_code) or {}
        quantity_group_rules = agent_rules.get("quantity_group_rules")
        if not quantity_group_rules:
            continue

        rows_by_agent.setdefault(agent_code, []).append((row_index, row, quantity_group_rules, agent_rules))

    for agent_code, grouped_rows in rows_by_agent.items():
        _, _, quantity_group_rules, agent_rules = grouped_rows[0]
        excluded_fields = set(quantity_group_rules.get("group_excluded_fields", []))
        key_columns = [column for column in df.columns if column not in excluded_fields]

        grouped_by_key: Dict[tuple, List[tuple]] = {}
        for row_index, row, _, _ in grouped_rows:
            group_key = _build_quantity_group_key(row, key_columns)
            grouped_by_key.setdefault(group_key, []).append((row_index, row))

        allowed_sequences = quantity_group_rules.get("allowed_sequences", [])
        allowed_sequences_normalized = [
            [normalize_text(value).lower() for value in sequence]
            for sequence in allowed_sequences
        ]
        allowed_sequence_summary = " / ".join(
            " + ".join(sequence) for sequence in allowed_sequences
        )
        base_error_message = quantity_group_rules.get(
            "error_message",
            f"El campo 'quantity' para {agent_rules.get('agent_name', agent_code)} debe seguir una secuencia valida.",
        )

        for grouped_values in grouped_by_key.values():
            sorted_group = sorted(grouped_values, key=lambda item: item[0])
            row_indexes = [row_index for row_index, _ in sorted_group]
            quantity_sequence = [
                normalize_text(_get_row_value(row, "quantity")).lower()
                for _, row in sorted_group
            ]

            is_allowed_sequence = quantity_sequence in allowed_sequences_normalized
            rows_are_consecutive = all(
                next_index - current_index == 1
                for current_index, next_index in zip(row_indexes, row_indexes[1:])
            )

            if is_allowed_sequence and (
                not quantity_group_rules.get("require_consecutive_rows", False)
                or rows_are_consecutive
            ):
                continue

            for row_index, row in sorted_group:
                excel_row = row_index + 2
                if _has_existing_issue(errors, excel_row=excel_row, field="quantity"):
                    continue
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field="quantity",
                    value=_get_row_value(row, "quantity"),
                    error_code="E002",
                    message=base_error_message,
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    error_type="AGENT",
                    expected_value=allowed_sequence_summary,
                    excel_column=header_map.get("quantity"),
                )


def _is_listeria_matrix_allowed(row: pd.Series, agent_rules: Dict) -> bool:
    """Return True if the row matrix is allowed for Listeria."""
    if agent_rules.get("agent_name") != "Listeria":
        return True
    if "matrix" not in row.index:
        return True

    matrix_value = row.get("matrix")
    if is_empty(matrix_value):
        return True

    matrix_rules = agent_rules.get("columns", {}).get("matrix", {})
    allowed_values = matrix_rules.get("allowed_values", [])
    matrix_value_lower = normalize_text(matrix_value).lower()
    return any(
        normalize_text(allowed_value).lower() in matrix_value_lower
        for allowed_value in allowed_values
    )


def _validate_method_dependent_rules(
    row: pd.Series,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    agent_rules: Dict,
    sheet_name: str,
    excel_row: int,
) -> None:
    """Validate Listeria-style dependencies driven by anMethCode."""
    method_groups = agent_rules.get("method_groups", {})
    if not method_groups:
        return

    anmeth_value = _get_row_value(row, "anMethCode")
    if is_empty(anmeth_value):
        return

    _, method_rules = _find_method_group(anmeth_value, method_groups)
    if method_rules is None:
        # The standard allowed-values validation already reports invalid anMethCode.
        return

    agent_name = agent_rules.get("agent_name", "agente")
    method_label = method_rules.get("label", "metodo")

    expected_weight = method_rules.get("sampWeight")
    if expected_weight is not None:
        samp_weight_value = _get_row_value(row, "sampWeight")
        if is_empty(samp_weight_value):
            _append_error(
                errors,
                excel_row=excel_row,
                field="sampWeight",
                value=samp_weight_value,
                error_code="E001",
                message=(
                    f"Para {agent_name}, si 'anMethCode' es metodo de {method_label}, "
                    f"el campo 'sampWeight' es obligatorio y debe ser {expected_weight}."
                ),
                sheet_name=sheet_name,
                is_cell_level=True,
                error_type="AGENT",
                expected_value=str(expected_weight),
                excel_column=header_map.get("sampWeight"),
            )
        else:
            parsed_weight = _parse_numeric(samp_weight_value)
            if parsed_weight is not None and parsed_weight != float(expected_weight):
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field="sampWeight",
                    value=samp_weight_value,
                    error_code="E002",
                    message=(
                        f"Para {agent_name}, si 'anMethCode' es metodo de {method_label}, "
                        f"el campo 'sampWeight' debe ser {expected_weight}."
                    ),
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    error_type="AGENT",
                    expected_value=str(expected_weight),
                    excel_column=header_map.get("sampWeight"),
                )

    expected_quantity_values = method_rules.get("quantity_lines")
    if expected_quantity_values is None:
        return

    quantity_value = _get_row_value(row, "quantity")
    if expected_quantity_values:
        expected_values = [normalize_text(value) for value in expected_quantity_values]
        if is_empty(quantity_value):
            _append_error(
                errors,
                excel_row=excel_row,
                field="quantity",
                value=quantity_value,
                error_code="E001",
                message=(
                    f"Para {agent_name}, si 'anMethCode' es metodo de {method_label}, "
                    "el campo 'quantity' es obligatorio."
                ),
                sheet_name=sheet_name,
                is_cell_level=True,
                error_type="AGENT",
                expected_value="Uno de: " + " | ".join(expected_values),
                excel_column=header_map.get("quantity"),
            )
            return

        quantity_text = normalize_text(quantity_value)
        if quantity_text not in expected_values:
            _append_error(
                errors,
                excel_row=excel_row,
                field="quantity",
                value=quantity_value,
                error_code="E002",
                message=(
                    f"Para {agent_name}, si 'anMethCode' es metodo de {method_label}, "
                    "el campo 'quantity' debe ser exactamente uno de estos valores: "
                    f"'{expected_values[0]}' o '{expected_values[1]}'."
                ),
                sheet_name=sheet_name,
                is_cell_level=True,
                error_type="AGENT",
                expected_value="Uno de: " + " | ".join(expected_values),
                excel_column=header_map.get("quantity"),
            )
    elif not is_empty(quantity_value):
        _append_error(
            errors,
            excel_row=excel_row,
            field="quantity",
            value=quantity_value,
            error_code="E009",
            message=(
                f"Para {agent_name}, si 'anMethCode' es metodo de {method_label}, "
                "el campo 'quantity' debe estar vacio."
            ),
            sheet_name=sheet_name,
            is_cell_level=True,
            error_type="AGENT",
            expected_value="Vacio",
            excel_column=header_map.get("quantity"),
        )


def _validate_matrix_dependent_rules(
    row: pd.Series,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    agent_rules: Dict,
    matrix_group_rules: Dict,
    sheet_name: str,
    excel_row: int,
) -> None:
    """Validate dependencies driven by the matched matrix subgroup."""
    dependent_rules = matrix_group_rules.get("matrix_dependent_rules", {})
    if not dependent_rules:
        return

    matrix_value = _get_row_value(row, "matrix")
    if is_empty(matrix_value):
        return

    matrix_value_normalized = normalize_text(matrix_value).lower()
    agent_name = agent_rules.get("agent_name", "agente")
    group_label = matrix_group_rules.get("label", "grupo")

    for field_name, field_rules in dependent_rules.items():
        if field_name not in row.index:
            continue

        matched_rule = False
        for rule in field_rules:
            allowed_values = rule.get("matrix_values", [])
            allowed_values_normalized = [
                normalize_text(value).lower() for value in allowed_values
            ]
            matched_type = rule.get(
                "matched_type",
                matrix_group_rules.get("matched_type", "exact"),
            )
            if matched_type == "contains":
                if not any(
                    allowed_value in matrix_value_normalized
                    for allowed_value in allowed_values_normalized
                ):
                    continue
            elif matrix_value_normalized not in allowed_values_normalized:
                continue
            matched_rule = True

            expected_value = rule.get("expected_value")
            field_value = _get_row_value(row, field_name)
            label = rule.get("label", "la matrix indicada")
            matrix_text = normalize_text(matrix_value)
            is_required = rule.get("required", True)
            expected_is_numeric = isinstance(expected_value, (int, float))
            expected_display = (
                str(expected_value)
                if expected_is_numeric
                else f"'{expected_value}'"
            )

            if is_empty(field_value):
                if is_required:
                    _append_error(
                        errors,
                        excel_row=excel_row,
                        field=field_name,
                        value=field_value,
                        error_code="E001",
                        message=(
                            f"Para {agent_name} en {group_label}, si 'matrix' es "
                            f"'{matrix_text}' ({label}), el campo '{field_name}' es "
                            f"obligatorio y debe ser {expected_display}."
                        ),
                        sheet_name=sheet_name,
                        is_cell_level=True,
                        error_type="AGENT",
                        expected_value=str(expected_value),
                        excel_column=header_map.get(field_name),
                    )
                break

            if expected_is_numeric:
                parsed_value = _parse_numeric(field_value)
                if parsed_value is not None and parsed_value != float(expected_value):
                    _append_error(
                        errors,
                        excel_row=excel_row,
                        field=field_name,
                        value=field_value,
                        error_code="E002",
                        message=(
                            f"Para {agent_name} en {group_label}, si 'matrix' es "
                            f"'{matrix_text}' ({label}), el campo '{field_name}' debe ser "
                            f"{expected_value}."
                        ),
                        sheet_name=sheet_name,
                        is_cell_level=True,
                        error_type="AGENT",
                        expected_value=str(expected_value),
                        excel_column=header_map.get(field_name),
                    )
            else:
                field_text = normalize_text(field_value).lower()
                expected_text = normalize_text(expected_value).lower()
                if field_text != expected_text:
                    _append_error(
                        errors,
                        excel_row=excel_row,
                        field=field_name,
                        value=field_value,
                        error_code="E002",
                        message=(
                            f"Para {agent_name} en {group_label}, si 'matrix' es "
                            f"'{matrix_text}' ({label}), el campo '{field_name}' debe ser "
                            f"exactamente '{expected_value}'."
                        ),
                        sheet_name=sheet_name,
                        is_cell_level=True,
                        error_type="AGENT",
                        expected_value=str(expected_value),
                        excel_column=header_map.get(field_name),
                        )
            break

        if matched_rule:
            continue


def _validate_zoonosis_param_dependent_rules(
    row: pd.Series,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    agent_rules: Dict,
    sheet_name: str,
    excel_row: int,
) -> None:
    """Validate dependencies driven by zoonosis_param for an agent."""
    dependent_rules = agent_rules.get("zoonosis_param_dependent_rules", {})
    if not dependent_rules or "zoonosis_param" not in row.index:
        return

    zoonosis_param_value = _get_row_value(row, "zoonosis_param")
    if is_empty(zoonosis_param_value):
        return

    zoonosis_param_normalized = normalize_text(zoonosis_param_value).lower()
    agent_name = agent_rules.get("agent_name", "agente")

    for field_name, rule in dependent_rules.items():
        if field_name not in row.index:
            continue

        field_value = _get_row_value(row, field_name)
        if is_empty(field_value):
            continue

        parsed_value = _parse_numeric(field_value)
        if parsed_value is None:
            continue

        zero_values = [
            normalize_text(value).lower() for value in rule.get("zero_values", [])
        ]
        if zoonosis_param_normalized in zero_values:
            if parsed_value != 0:
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field=field_name,
                    value=field_value,
                    error_code="E002",
                    message=(
                        f"Para {agent_name}, si 'zoonosis_param' es "
                        f"'{normalize_text(zoonosis_param_value)}', el campo "
                        f"'{field_name}' debe ser 0 (no hay unidades positivas)."
                    ),
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    error_type="AGENT",
                    expected_value="0",
                    excel_column=header_map.get(field_name),
                )
            continue

        if rule.get("positive_for_other_values", False) and parsed_value <= 0:
            _append_error(
                errors,
                excel_row=excel_row,
                field=field_name,
                value=field_value,
                error_code="E002",
                message=(
                    f"Para {agent_name}, si 'zoonosis_param' es distinto de "
                    f"'{rule.get('zero_values', [''])[0]}', el campo '{field_name}' "
                    "debe ser mayor que 0 (hay unidades positivas)."
                ),
                sheet_name=sheet_name,
                is_cell_level=True,
                error_type="AGENT",
                expected_value="Mayor que 0",
                excel_column=header_map.get(field_name),
            )


def _validate_listeria_matrix_sampcontext_rule(
    row: pd.Series,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    agent_rules: Dict,
    sheet_name: str,
    excel_row: int,
) -> None:
    """Validate Listeria matrix in combination with sampContext."""
    if agent_rules.get("agent_name") != "Listeria":
        return
    if "matrix" not in row.index or "sampContext" not in row.index:
        return

    matrix_value = row.get("matrix")
    if is_empty(matrix_value) or _is_listeria_matrix_allowed(row, agent_rules):
        return

    samp_context_value = row.get("sampContext")
    has_regulation = _has_regulation_2073(samp_context_value)
    issue_type = "AGENT" if has_regulation else "WARNING"
    error_code = "E002" if has_regulation else "W002"
    color_hint = "error" if has_regulation else "advertencia"
    message = (
        f"{color_hint.capitalize()}: el campo 'matrix' contiene un valor no permitido "
        "para Listeria. Revise tambien 'sampContext'."
    )

    for field_name, field_value in (
        ("matrix", matrix_value),
        ("sampContext", samp_context_value),
    ):
        _append_error(
            errors,
            excel_row=excel_row,
            field=field_name,
            value=field_value,
            error_code=error_code,
            message=message,
            sheet_name=sheet_name,
            is_cell_level=True,
            error_type=issue_type,
            excel_column=header_map.get(field_name),
        )


def _validate_sampcontext_regulation_warning(
    row: pd.Series,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    agent_rules: Dict,
    sheet_name: str,
    excel_row: int,
) -> None:
    """Warn when Listeria sampContext does not reference Regulation 2073."""
    if agent_rules.get("agent_name") != "Listeria":
        return
    if "sampContext" not in row.index:
        return

    value = row.get("sampContext")
    if is_empty(value):
        return

    if _is_listeria_matrix_allowed(row, agent_rules) and not _has_regulation_2073(value):
        _append_error(
            errors,
            excel_row=excel_row,
            field="sampContext",
            value=value,
            error_code="W001",
            message=(
                "Advertencia: el campo 'sampContext' no contiene "
                "'based on Regulation 2073'. Conviene revisarlo."
            ),
            sheet_name=sheet_name,
            is_cell_level=True,
            error_type="WARNING",
            excel_column=header_map.get("sampContext"),
        )


def validate_conditional_required_fields(
    df: pd.DataFrame,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate cross-cutting mandatory rules that depend on row context."""
    reported_missing_columns = set()
    anmeth_required_agents = {"Lis", "His", "Ecoli", "STEC"}
    units_tested_required_agents = {"Lis"}
    units_positive_always_required_agents = {"Lis", "His"}

    def report_missing_column(field_name: str, message: str, error_type: str) -> None:
        if field_name in reported_missing_columns:
            return
        _append_error(
            errors,
            excel_row="N/A",
            field=field_name,
            value="",
            error_code="E001",
            message=message,
            sheet_name=sheet_name,
            is_cell_level=False,
            error_type=error_type,
            excel_column=None,
        )
        reported_missing_columns.add(field_name)

    for row_index, row in df.iterrows():
        excel_row = row_index + 2
        recid_value = row.get("recId") if "recId" in row.index else None
        agent_code = _extract_agent_code_for_row(recid_value, config)
        agent_rules = _resolve_agent_rules(agent_code) or {}

        samp_unit_value = _get_row_value(row, "sampUnit")
        if not is_empty(samp_unit_value) and _sampunit_requires_sampweight(samp_unit_value):
            if "sampWeight" not in df.columns:
                report_missing_column(
                    "sampWeight",
                    "Falta la columna condicional obligatoria 'sampWeight' en el Excel. Debe existir cuando 'sampUnit' corresponde a 'single' o 'batch'.",
                    "GENERAL",
                )
            elif is_empty(_get_row_value(row, "sampWeight")) and not _has_existing_issue(
                errors,
                excel_row=excel_row,
                field="sampWeight",
            ):
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field="sampWeight",
                    value=_get_row_value(row, "sampWeight"),
                    error_code="E001",
                    message="El campo 'sampWeight' es obligatorio cuando 'sampUnit' corresponde a 'single' o 'batch'.",
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    error_type="GENERAL",
                    excel_column=header_map.get("sampWeight"),
                )

        samp_weight_value = _get_row_value(row, "sampWeight")
        if not is_empty(samp_weight_value):
            if "sampWeightUnit" not in df.columns:
                report_missing_column(
                    "sampWeightUnit",
                    "Falta la columna condicional obligatoria 'sampWeightUnit' en el Excel. Debe existir cuando 'sampWeight' contiene un valor.",
                    "GENERAL",
                )
            elif is_empty(_get_row_value(row, "sampWeightUnit")) and not _has_existing_issue(
                errors,
                excel_row=excel_row,
                field="sampWeightUnit",
            ):
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field="sampWeightUnit",
                    value=_get_row_value(row, "sampWeightUnit"),
                    error_code="E001",
                    message="El campo 'sampWeightUnit' es obligatorio cuando 'sampWeight' contiene un valor.",
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    error_type="GENERAL",
                    excel_column=header_map.get("sampWeightUnit"),
                )

        if agent_code in anmeth_required_agents:
            if "anMethCode" not in df.columns:
                report_missing_column(
                    "anMethCode",
                    "Falta la columna condicional obligatoria 'anMethCode' en el Excel. Debe existir cuando se reporta Listeria, VTEC/STEC o Histamina.",
                    "AGENT",
                )
            elif is_empty(_get_row_value(row, "anMethCode")) and not _has_existing_issue(
                errors,
                excel_row=excel_row,
                field="anMethCode",
            ):
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field="anMethCode",
                    value=_get_row_value(row, "anMethCode"),
                    error_code="E001",
                    message="El campo 'anMethCode' es obligatorio cuando se reporta Listeria, VTEC/STEC o Histamina.",
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    error_type="AGENT",
                    excel_column=header_map.get("anMethCode"),
                )

        if _row_requires_quantity(row, agent_rules):
            if "quantity" not in df.columns:
                report_missing_column(
                    "quantity",
                    "Falta la columna condicional obligatoria 'quantity' en el Excel. Debe existir cuando se reportan resultados de recuento.",
                    "AGENT",
                )
            elif is_empty(_get_row_value(row, "quantity")) and not _has_existing_issue(
                errors,
                excel_row=excel_row,
                field="quantity",
            ):
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field="quantity",
                    value=_get_row_value(row, "quantity"),
                    error_code="E001",
                    message="El campo 'quantity' es obligatorio cuando se reportan resultados de recuento.",
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    error_type="AGENT",
                    excel_column=header_map.get("quantity"),
                )

        if agent_code in units_tested_required_agents:
            if "unitsTested" not in df.columns:
                report_missing_column(
                    "unitsTested",
                    "Falta la columna condicional obligatoria 'unitsTested' en el Excel. Debe existir cuando se reporta Listeria.",
                    "AGENT",
                )
            elif is_empty(_get_row_value(row, "unitsTested")) and not _has_existing_issue(
                errors,
                excel_row=excel_row,
                field="unitsTested",
            ):
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field="unitsTested",
                    value=_get_row_value(row, "unitsTested"),
                    error_code="E001",
                    message="El campo 'unitsTested' es obligatorio cuando se reporta Listeria.",
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    error_type="AGENT",
                    excel_column=header_map.get("unitsTested"),
                )

        units_positive_required = (
            agent_code in units_positive_always_required_agents
            or _row_reports_positive_results(row)
        )
        units_positive_error_type = (
            "AGENT"
            if agent_code in units_positive_always_required_agents
            else "GENERAL"
        )
        units_positive_message = (
            "El campo 'unitsPositive' es obligatorio cuando se reporta Listeria o Histamina."
            if agent_code in units_positive_always_required_agents
            else "El campo 'unitsPositive' es obligatorio cuando se reportan resultados positivos."
        )
        missing_units_positive_message = (
            "Falta la columna condicional obligatoria 'unitsPositive' en el Excel. Debe existir cuando se reporta Listeria o Histamina."
            if agent_code in units_positive_always_required_agents
            else "Falta la columna condicional obligatoria 'unitsPositive' en el Excel. Debe existir cuando se reportan resultados positivos."
        )
        if units_positive_required:
            if "unitsPositive" not in df.columns:
                report_missing_column(
                    "unitsPositive",
                    missing_units_positive_message,
                    units_positive_error_type,
                )
            elif is_empty(_get_row_value(row, "unitsPositive")) and not _has_existing_issue(
                errors,
                excel_row=excel_row,
                field="unitsPositive",
            ):
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field="unitsPositive",
                    value=_get_row_value(row, "unitsPositive"),
                    error_code="E001",
                    message=units_positive_message,
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    error_type=units_positive_error_type,
                    excel_column=header_map.get("unitsPositive"),
                )


def validate_agent_specific_rules(
    df: pd.DataFrame,
    errors: List[ValidationError],
    header_map: Dict[str, int],
    config: ValidationConfig,
    sheet_name: str,
) -> None:
    """Validate specific rules for each zoonotic agent.
    
    This function:
    1. Extracts the agent code from the recId field
    2. Looks up the agent in AGENT_SPECIFIC_RULES
    3. Applies the specific validation rules for that agent
    
    Each agent can have specific requirements for columns like:
    - zoonosis_param
    - Matrix
    - SampStage
    - SampType
    - SampContext
    - Sampler
    - ProgSampStrategy
    - SampUnit
    - SampWeight
    - SampWeightUnit
    - AnMethCode
    - Quantity
    """
    if "recId" not in df.columns:
        return
    
    for row_index, row in df.iterrows():
        excel_row = row_index + 2
        recid_value = row.get("recId")
        
        if is_empty(recid_value):
            continue
        
        # Extract the agent code from recId
        agent_code = _extract_agent_code_for_row(recid_value, config)
        
        if agent_code is None:
            # Si no se puede extraer el agente, la validación de recId ya capturó el error
            continue
            #debería frenarlo. No tiene forma de comparar el resto
        
        # Look up the agent in the specific rules
        agent_rules = _resolve_agent_rules(agent_code)
        
        if agent_rules is None:
            # Si el agente no tiene reglas específicas definidas, saltamos
            continue
        
        # Apply the specific column rules for this agent and, if applicable,
        # the matrix-based subgroup rules (e.g. Salmonella canales/alimentos).
        columns_rules = dict(agent_rules.get("columns", {}))
        _, matrix_group_rules = _validate_matrix_group_membership(
            row=row,
            errors=errors,
            header_map=header_map,
            agent_rules=agent_rules,
            sheet_name=sheet_name,
            excel_row=excel_row,
        )
        if matrix_group_rules is not None:
            columns_rules.update(matrix_group_rules.get("columns", {}))
        
        for column_name, column_rules in columns_rules.items():
            if column_name not in df.columns:
                continue
            
            cell_value = row.get(column_name)
            
            # Check if field is required and empty
            is_required = column_rules.get("required", False)
            if is_required and is_empty(cell_value):
                if column_name in config.required_columns:
                    continue
                _append_error(
                    errors,
                    excel_row=excel_row,
                    field=column_name,
                    value=cell_value,
                    error_code="E001",
                    message=f"Para el agente {agent_rules.get('agent_name', agent_code)}, el campo '{column_name}' es obligatorio.",
                    sheet_name=sheet_name,
                    is_cell_level=True,
                    error_type="AGENT",
                    expected_value="Campo relleno",
                    excel_column=header_map.get(column_name),
                )
                continue
            
            # Skip validation if cell is empty and field is not required
            if is_empty(cell_value):
                continue

            # Listeria matrix depends on sampContext, so it is validated as a pair.
            if agent_rules.get("agent_name") == "Listeria" and column_name == "matrix":
                continue
            
            # Check if value is in the allowed list
            allowed_values = column_rules.get("allowed_values", [])
            if allowed_values:  # Si hay valores permitidos definidos
                cell_value_normalized = normalize_text(cell_value)

                # Check if the value matches exactly one of the allowed values (case-insensitive)
                # Convert both the cell value and allowed values to lowercase for comparison
                # Also normalize the allowed values to strip whitespace
                cell_value_lower = cell_value_normalized.lower()
                allowed_values_lower = [normalize_text(v).lower() for v in allowed_values]
                
                matched_type = column_rules.get("matched_type", "exact")
                if matched_type == "exact":
                    matches_exact_text = cell_value_lower in allowed_values_lower
                    matches_exact_numeric = False
                    if not matches_exact_text:
                        parsed_cell_value = _parse_numeric(cell_value)
                        parsed_allowed_values = [
                            parsed_allowed_value
                            for parsed_allowed_value in (
                                _parse_numeric(allowed_value) for allowed_value in allowed_values
                            )
                            if parsed_allowed_value is not None
                        ]
                        if parsed_cell_value is not None and parsed_allowed_values:
                            matches_exact_numeric = any(
                                parsed_cell_value == parsed_allowed_value
                                for parsed_allowed_value in parsed_allowed_values
                            )

                    if not matches_exact_text and not matches_exact_numeric:
                        _append_error(
                            errors,
                            excel_row=excel_row,
                            field=column_name,
                            value=cell_value,
                            error_code="E002",
                            message=column_rules.get(
                                "error_message",
                                f"Para el agente {agent_rules.get('agent_name', agent_code)}, "
                                f"el campo '{column_name}' debe ser exactamente uno de: {', '.join(allowed_values)}"
                            ),
                            sheet_name=sheet_name,
                            is_cell_level=True,
                            error_type="AGENT",
                            expected_value=_format_expected_values(allowed_values, "exact"),
                            excel_column=header_map.get(column_name),
                        )
                elif matched_type == "starts_with":
                    if not any(
                        cell_value_lower.startswith(allowed_value_lower)
                        for allowed_value_lower in allowed_values_lower
                    ):
                        _append_error(
                            errors,
                            excel_row=excel_row,
                            field=column_name,
                            value=cell_value,
                            error_code="E002",
                            message=column_rules.get(
                                "error_message",
                                f"Para el agente {agent_rules.get('agent_name', agent_code)}, "
                                f"el campo '{column_name}' debe empezar por uno de: {', '.join(allowed_values)}"
                            ),
                            sheet_name=sheet_name,
                            is_cell_level=True,
                            error_type="AGENT",
                            expected_value=_format_expected_values(allowed_values, "starts_with"),
                            excel_column=header_map.get(column_name),
                        )
                elif matched_type == "contains":
                    if not any(allowed_value_lower in cell_value_lower for allowed_value_lower in allowed_values_lower):
                        _append_error(
                            errors,
                            excel_row=excel_row,
                            field=column_name,
                            value=cell_value,
                            error_code="E002",
                            message=column_rules.get(
                                "error_message",
                                f"Para el agente {agent_rules.get('agent_name', agent_code)}, "
                                f"el campo '{column_name}' debe estar contenido en al menos uno de: {', '.join(allowed_values)}"
                            ),
                            sheet_name=sheet_name,
                            is_cell_level=True,
                            error_type="AGENT",
                            expected_value=_format_expected_values(allowed_values, "contains"),
                            excel_column=header_map.get(column_name),
                        )

        _validate_method_dependent_rules(
            row=row,
            errors=errors,
            header_map=header_map,
            agent_rules=agent_rules,
            sheet_name=sheet_name,
            excel_row=excel_row,
        )
        _validate_zoonosis_param_dependent_rules(
            row=row,
            errors=errors,
            header_map=header_map,
            agent_rules=agent_rules,
            sheet_name=sheet_name,
            excel_row=excel_row,
        )
        if matrix_group_rules is not None:
            _validate_matrix_dependent_rules(
                row=row,
                errors=errors,
                header_map=header_map,
                agent_rules=agent_rules,
                matrix_group_rules=matrix_group_rules,
                sheet_name=sheet_name,
                excel_row=excel_row,
            )
        _validate_listeria_matrix_sampcontext_rule(
            row=row,
            errors=errors,
            header_map=header_map,
            agent_rules=agent_rules,
            sheet_name=sheet_name,
            excel_row=excel_row,
        )
        _validate_sampcontext_regulation_warning(
            row=row,
            errors=errors,
            header_map=header_map,
            agent_rules=agent_rules,
            sheet_name=sheet_name,
            excel_row=excel_row,
        )



def run_general_validations(
    df: pd.DataFrame,
    sheet_name: str,
    config: ValidationConfig,
    year_mismatch: bool = False,
    detected_year: int = None,
    excel_version_year: int = None,
) -> pd.DataFrame:
    """Execute the full set of general validations and return a DataFrame.

    The function acts as the validation engine and stays focused on
    identifying issues only. Output generation is handled elsewhere.
    """
    working_df = normalize_columns(df)
    header_map = build_header_map(working_df)
    errors: List[ValidationError] = []

    # Version validation intentionally omitted until the business rule is defined.

    validate_required_columns(working_df, errors, config, sheet_name)
    validate_required_values(working_df, errors, header_map, config, sheet_name)
    validate_exact_text_columns(working_df, errors, header_map, config, sheet_name)
    validate_expected_year(working_df, errors, header_map, config, sheet_name)
    validate_prohibited_text_values(working_df, errors, header_map, config, sheet_name)
    validate_numeric_columns(working_df, errors, header_map, config, sheet_name)
    validate_recid_format(working_df, errors, header_map, config, sheet_name)
    validate_duplicate_rows(working_df, errors, sheet_name)
    validate_empty_only_fields(working_df, errors, header_map, config, sheet_name)
    validate_agent_specific_rules(working_df, errors, header_map, config, sheet_name)  # Validaciones específicas por agente
    validate_conditional_required_fields(working_df, errors, header_map, config, sheet_name)
    _validate_quantity_group_rules(working_df, errors, header_map, config, sheet_name)
    
    # Validar desacuerdo de año
    if year_mismatch and detected_year and excel_version_year:
        validate_year_mismatch(errors, detected_year, excel_version_year, sheet_name)

    # Crear DataFrame y ordenar: primero errores GENERAL, luego AGENT, y dentro de cada tipo ordenar por fila y campo
    errors_df = pd.DataFrame([error.to_dict() for error in errors])
    
    if not errors_df.empty:
        # Definir el orden de los tipos de error (GENERAL primero, luego AGENT)
        error_type_order = {"GENERAL": 0, "AGENT": 1, "WARNING": 2}
        errors_df["error_type_order"] = errors_df.get("error_type", "GENERAL").map(error_type_order)
        
        # Convertir excel_row a numérico para ordenar correctamente (si es posible)
        try:
            errors_df["excel_row_numeric"] = pd.to_numeric(errors_df["excel_row"], errors="coerce")
        except:
            errors_df["excel_row_numeric"] = 0
        
        # Ordenar primero por tipo de error, luego por fila, luego por campo
        errors_df = errors_df.sort_values(
            by=["error_type_order", "excel_row_numeric", "field"],
            na_position="last"
        ).drop(columns=["error_type_order", "excel_row_numeric"])
        
        errors_df = errors_df.reset_index(drop=True)
    
    return errors_df
