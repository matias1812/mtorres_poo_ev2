from dataclasses import dataclass
from typing import Optional

@dataclass
class Proyecto:
    id: Optional[int]
    nombre: str
    descripcion: Optional[str]
    fecha_inicio: Optional[str]  # 'YYYY-MM-DD'
