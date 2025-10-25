from dominio.proyecto import Proyecto 
from persistencia.conexion_db import ConexionBD 
from typing import List, Optional
import mysql.connector

class RepositorioProyecto:
    def __init__(self, conexion: ConexionBD):
        self.conexion = conexion

    def crear(self, proyecto: Proyecto) -> int:
        sql = "INSERT INTO proyectos (nombre, descripcion, fecha_inicio) VALUES (%s, %s, %s)"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (proyecto.nombre, proyecto.descripcion, proyecto.fecha_inicio))
                conn.commit()
                return cursor.lastrowid
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()

    def obtener_todos(self) -> List[Proyecto]:
        sql = "SELECT id, nombre, descripcion, fecha_inicio FROM proyectos"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            filas = cursor.fetchall()
            cursor.close()
        return [Proyecto(id=f[0], nombre=f[1], descripcion=f[2], fecha_inicio=str(f[3]) if f[3] else None) for f in filas]

    def obtener_por_id(self, id_proyecto: int) -> Optional[Proyecto]:
        sql = "SELECT id, nombre, descripcion, fecha_inicio FROM proyectos WHERE id=%s"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (id_proyecto,))
            fila = cursor.fetchone()
            cursor.close()
        if fila:
            return Proyecto(id=fila[0], nombre=fila[1], descripcion=fila[2], fecha_inicio=str(fila[3]) if fila[3] else None)
        return None

    def actualizar(self, proyecto: Proyecto) -> bool:
        sql = "UPDATE proyectos SET nombre=%s, descripcion=%s, fecha_inicio=%s WHERE id=%s"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (proyecto.nombre, proyecto.descripcion, proyecto.fecha_inicio, proyecto.id))
                conn.commit()
                return cursor.rowcount > 0
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()

    def eliminar(self, id_proyecto: int) -> bool:
        sql = "DELETE FROM proyectos WHERE id=%s"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (id_proyecto,))
                conn.commit()
                return cursor.rowcount > 0
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()
