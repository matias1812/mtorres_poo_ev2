# persistencia/usuario_repository.py
from persistencia.conexion_db import get_connection
from dominio.usuario import Usuario
from dominio.excepciones_usuario import UsuarioNoEncontradoError, UsuarioDuplicadoError

class UsuarioRepository:

    def crear_usuario(self, usuario: Usuario):
        query = """
            INSERT INTO usuarios (username, password_hash, rol, estado)
            VALUES (%s, %s, %s, %s)
        """
        params = (usuario.username, usuario.password_hash, usuario.rol, usuario.estado)

        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params)
                conn.commit()
                usuario.id = cursor.lastrowid
                return usuario
        except Exception as e:
            if "Duplicate entry" in str(e):
                raise UsuarioDuplicadoError(f"El usuario '{usuario.username}' ya existe.")
            raise
        finally:
            conn.close()

    def actualizar_usuario(self, usuario: Usuario):
        query = """
            UPDATE usuarios
            SET username = %s, rol = %s, estado = %s
            WHERE id = %s
        """
        params = (usuario.username, usuario.rol, usuario.estado, usuario.id)

        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params)
                if cursor.rowcount == 0:
                    raise UsuarioNoEncontradoError(f"Usuario con id {usuario.id} no existe.")
                conn.commit()
        finally:
            conn.close()

    def eliminar_usuario(self, id_usuario: int):
        query = "DELETE FROM usuarios WHERE id = %s"

        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, (id_usuario,))
                if cursor.rowcount == 0:
                    raise UsuarioNoEncontradoError(f"Usuario con id {id_usuario} no existe.")
                conn.commit()
        finally:
            conn.close()

    def buscar_por_id(self, id_usuario: int) -> Usuario:
        query = "SELECT id, username, password_hash, rol, estado FROM usuarios WHERE id = %s"

        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, (id_usuario,))
                row = cursor.fetchone()
                if not row:
                    raise UsuarioNoEncontradoError(f"Usuario con id {id_usuario} no existe.")
                return Usuario(*row)
        finally:
            conn.close()

    def buscar_por_username(self, username: str) -> Usuario | None:
        query = "SELECT id, username, password_hash, rol, estado FROM usuarios WHERE username = %s"

        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, (username,))
                row = cursor.fetchone()
                if not row:
                    return None
                return Usuario(*row)
        finally:
            conn.close()

    def listar_todos(self) -> list[Usuario]:
        query = "SELECT id, username, password_hash, rol, estado FROM usuarios ORDER BY id"

        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query)
                rows = cursor.fetchall()
                return [Usuario(*row) for row in rows]
        finally:
            conn.close()
