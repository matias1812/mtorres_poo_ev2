from dominio.empleado import Empleado
from persistencia.conexion_db import ConexionBD
from typing import List, Optional
import mysql.connector

class RepositorioEmpleado:
    def __init__(self, conexion: ConexionBD):
        self.conexion = conexion

    def crear(self, empleado: Empleado) -> int:
        sql = """
        INSERT INTO empleados (nombre, direccion, telefono, correo, fecha_inicio, salario, contrasena_hash, departamento_id)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (
                    empleado.nombre,
                    empleado.direccion,
                    empleado.telefono,
                    empleado.correo,
                    empleado.fecha_inicio,
                    empleado.salario,
                    empleado.contrasena_hash,
                    empleado.departamento_id
                ))
                conn.commit()
                return cursor.lastrowid
            except mysql.connector.IntegrityError as e:
                conn.rollback()
                raise
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()

    def obtener_todos(self) -> List[Empleado]:
        sql = """
        SELECT id, nombre, direccion, telefono, correo, fecha_inicio, salario, contrasena_hash, departamento_id
        FROM empleados
        """
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            filas = cursor.fetchall()
            cursor.close()
        empleados = []
        for f in filas:
            empleados.append(Empleado(
                id=f[0], nombre=f[1], direccion=f[2], telefono=f[3],
                correo=f[4], fecha_inicio=str(f[5]) if f[5] else None,
                salario=float(f[6]) if f[6] is not None else None,
                contrasena_hash=f[7],
                departamento_id=f[8]
            ))
        return empleados

    def obtener_por_id(self, id_empleado: int) -> Optional[Empleado]:
        sql = """
        SELECT id, nombre, direccion, telefono, correo, fecha_inicio, salario, contrasena_hash, departamento_id
        FROM empleados WHERE id=%s
        """
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (id_empleado,))
            fila = cursor.fetchone()
            cursor.close()
        if fila:
            return Empleado(
                id=fila[0], nombre=fila[1], direccion=fila[2], telefono=fila[3],
                correo=fila[4], fecha_inicio=str(fila[5]) if fila[5] else None,
                salario=float(fila[6]) if fila[6] is not None else None,
                contrasena_hash=fila[7],
                departamento_id=fila[8]
            )
        return None

    def actualizar(self, empleado: Empleado) -> bool:
        sql = """
        UPDATE empleados SET nombre=%s, direccion=%s, telefono=%s, correo=%s, fecha_inicio=%s, salario=%s, contrasena_hash=%s, departamento_id=%s
        WHERE id=%s
        """
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (
                    empleado.nombre, empleado.direccion, empleado.telefono, empleado.correo,
                    empleado.fecha_inicio, empleado.salario, empleado.contrasena_hash, empleado.departamento_id,
                    empleado.id
                ))
                conn.commit()
                return cursor.rowcount > 0
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()

    def eliminar(self, id_empleado: int) -> bool:
        sql = "DELETE FROM empleados WHERE id=%s"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (id_empleado,))
                conn.commit()
                return cursor.rowcount > 0
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()

    def asignar_a_proyecto(self, id_empleado: int, id_proyecto: int) -> bool:
        sql = "INSERT IGNORE INTO empleado_proyecto (empleado_id, proyecto_id) VALUES (%s, %s)"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (id_empleado, id_proyecto))
                conn.commit()
                return cursor.rowcount > 0
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()

    def remover_de_proyecto(self, id_empleado: int, id_proyecto: int) -> bool:
        sql = "DELETE FROM empleado_proyecto WHERE empleado_id=%s AND proyecto_id=%s"
        with self.conexion.obtener_conexion() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(sql, (id_empleado, id_proyecto))
                conn.commit()
                return cursor.rowcount > 0
            except Exception:
                conn.rollback()
                raise
            finally:
                cursor.close()
