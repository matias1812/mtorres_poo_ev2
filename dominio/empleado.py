from dataclasses import dataclass
from typing import Optional

@dataclass
class Empleado:
    id: Optional[int]
    nombre: str
    direccion: Optional[str]
    telefono: Optional[str]
    correo: Optional[str]
    fecha_inicio: Optional[str]  # 'YYYY-MM-DD'
    salario: Optional[float]
    contrasena_hash: Optional[str]
    departamento_id: Optional[int] = None
