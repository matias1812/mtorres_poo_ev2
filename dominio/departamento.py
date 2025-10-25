from dataclasses import dataclass
from typing import Optional

@dataclass
class Departamento:
    id: Optional[int]
    nombre: str
    gerente: Optional[str]
