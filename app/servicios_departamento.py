from persistencia.repositorio_departamento import RepositorioDepartamento
from dominio.departamento import Departamento
from persistencia.conexion_db import ConexionBD
from typing import List, Optional

class ServiciosDepartamento:
    def __init__(self, conexion: ConexionBD):
        self.repo = RepositorioDepartamento(conexion)

    def crear_departamento(self, nombre: str, gerente: str) -> int:
        dept = Departamento(id=None, nombre=nombre, gerente=gerente)
        return self.repo.crear(dept)

    def listar_departamentos(self) -> List[Departamento]:
        return self.repo.obtener_todos()

    # Nombre esperado por el cliente:
    def obtener_departamento(self, id_departamento: int) -> Optional[Departamento]:
        return self.repo.obtener_por_id(id_departamento)

    # Alias para compatibilidad con llamadas que usen obtener_por_id
    def obtener_por_id(self, id_departamento: int) -> Optional[Departamento]:
        return self.obtener_departamento(id_departamento)

    def actualizar_departamento(self, id_departamento: int, nombre: str, gerente: str) -> bool:
        dept = Departamento(id=id_departamento, nombre=nombre, gerente=gerente)
        return self.repo.actualizar(dept)

    def eliminar_departamento(self, id_departamento: int) -> bool:
        return self.repo.eliminar(id_departamento)
