from dataclasses import dataclass
from typing import Optional

@dataclass
class RegistroTiempo:
    id: Optional[int]
    empleado_id: int
    proyecto_id: int
    fecha_registro: str  # 'YYYY-MM-DD'
    horas_trabajadas: float
    descripcion: Optional[str]
