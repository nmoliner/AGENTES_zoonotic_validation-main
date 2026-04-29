# models.py --> MODELOS DE ERROR PARA EL PIPELINE DE VALIDACION DE DATOS ZOONOTICOS
# Este modulo define la clase ValidationError, que representa un error detectado durante la validacion de los datos en el Excel.
# Esta clase se utiliza para estandarizar la forma en que se registran los errores, facilitando su manejo, exportacion y generacion de informes posteriores.

from dataclasses import dataclass, asdict
from typing import Optional, Any, Dict


@dataclass
class ValidationError:
    """Represents a validation issue detected in the Excel file."""

    excel_row: Any
    field: str
    value: Any
    error_code: str
    message: str
    sheet_name: str
    is_cell_level: bool
    error_type: str = "GENERAL"
    expected_value: Optional[str] = None
    excel_column: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert the validation error to a plain dictionary for DataFrame export."""
        return asdict(self)
