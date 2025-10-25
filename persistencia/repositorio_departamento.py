from dominio.departamento import Departamento
from persistencia.conexion_db import ConexionBD
from typing import List, Optional

class RepositorioDepartamento:
    def __init__(self, conexion: ConexionBD):
        self.conexion = conexion

    def crear(self, departamento: Departamento) -> int:
        sql = "INSERT INTO departamentos (nombre, gerente) VALUES (%s, %s)"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (departamento.nombre, departamento.gerente))
                conn.commit()
                return cursor.lastrowid
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()

    def obtener_todos(self) -> List[Departamento]:
        sql = "SELECT id, nombre, gerente FROM departamentos"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            filas = cursor.fetchall()
            cursor.close()
        return [Departamento(id=f[0], nombre=f[1], gerente=f[2]) for f in filas]

    def obtener_por_id(self, id_departamento: int) -> Optional[Departamento]:
        sql = "SELECT id, nombre, gerente FROM departamentos WHERE id = %s"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (id_departamento,))
            fila = cursor.fetchone()
            cursor.close()
        if fila:
            return Departamento(id=fila[0], nombre=fila[1], gerente=fila[2])
        return None

    def actualizar(self, departamento: Departamento) -> bool:
        sql = "UPDATE departamentos SET nombre=%s, gerente=%s WHERE id=%s"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (departamento.nombre, departamento.gerente, departamento.id))
                conn.commit()
                return cursor.rowcount > 0
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()

    def eliminar(self, id_departamento: int) -> bool:
        sql = "DELETE FROM departamentos WHERE id=%s"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (id_departamento,))
                conn.commit()
                return cursor.rowcount > 0
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()
