from persistencia.repositorio_empleado import RepositorioEmpleado
from persistencia.conexion_db import ConexionBD 
from dominio.empleado import Empleado
from typing import List, Optional
import bcrypt

class ServiciosEmpleado:
    def __init__(self, conexion: ConexionBD):
        self.repo = RepositorioEmpleado(conexion)

    def crear_empleado(self, nombre: str, direccion: str, telefono: str, correo: str, fecha_inicio: str, salario: float, contrasena: str, departamento_id: Optional[int]) -> int:
        hash_pw = bcrypt.hashpw(contrasena.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
        empleado = Empleado(id=None, nombre=nombre, direccion=direccion, telefono=telefono, correo=correo, fecha_inicio=fecha_inicio, salario=salario, contrasena_hash=hash_pw, departamento_id=departamento_id)
        return self.repo.crear(empleado)

    def listar_empleados(self) -> List[Empleado]:
        return self.repo.obtener_todos()

    def obtener_empleado(self, id_empleado: int) -> Optional[Empleado]:
        return self.repo.obtener_por_id(id_empleado)

    def actualizar_empleado(self, empleado: Empleado, nueva_contrasena: Optional[str]=None) -> bool:
        if nueva_contrasena:
            empleado.contrasena_hash = bcrypt.hashpw(nueva_contrasena.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
        return self.repo.actualizar(empleado)

    def eliminar_empleado(self, id_empleado: int) -> bool:
        return self.repo.eliminar(id_empleado)

    def asignar_a_proyecto(self, id_empleado: int, id_proyecto: int) -> bool:
        return self.repo.asignar_a_proyecto(id_empleado, id_proyecto)

    def remover_de_proyecto(self, id_empleado: int, id_proyecto: int) -> bool:
        return self.repo.remover_de_proyecto(id_empleado, id_proyecto)
