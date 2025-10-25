from persistencia.repositorio_proyecto import RepositorioProyecto
from dominio.proyecto import Proyecto
from persistencia.conexion_db import ConexionBD
from typing import List, Optional

class ServiciosProyecto:
    def __init__(self, conexion: ConexionBD):
        self.repo = RepositorioProyecto(conexion)

    def crear_proyecto(self, nombre: str, descripcion: str, fecha_inicio: str) -> int:
        proyecto = Proyecto(id=None, nombre=nombre, descripcion=descripcion, fecha_inicio=fecha_inicio)
        return self.repo.crear(proyecto)

    def listar_proyectos(self) -> List[Proyecto]:
        return self.repo.obtener_todos()

    def obtener_proyecto(self, id_proyecto: int) -> Optional[Proyecto]:
        return self.repo.obtener_por_id(id_proyecto)

    # Alias para compatibilidad con llamadas que usen obtener_por_id
    def obtener_por_id(self, id_proyecto: int) -> Optional[Proyecto]:
        return self.obtener_proyecto(id_proyecto)

    def actualizar_proyecto(self, proyecto: Proyecto) -> bool:
        return self.repo.actualizar(proyecto)

    def eliminar_proyecto(self, id_proyecto: int) -> bool:
        return self.repo.eliminar(id_proyecto)
