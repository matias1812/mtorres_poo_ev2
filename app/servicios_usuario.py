# aplicacion/usuario_service.py
import hashlib
from dominio.usuario import Usuario
from dominio.excepciones_usuario import (
    UsuarioDuplicadoError,
    UsuarioNoEncontradoError,
    EntradaInvalidaError,
)
from persistencia.repositorio_usuario import UsuarioRepository

class UsuarioService:
    def __init__(self):
        self.repo = UsuarioRepository()

    def _hash_password(self, password_plano: str) -> str:
        # Debe coincidir con SHA2(…,256) usado en MySQL
        return hashlib.sha256(password_plano.encode("utf-8")).hexdigest()

    def crear_usuario(self, username: str, password_plano: str, rol: str = "operador"):
        if not username or len(username.strip()) == 0:
            raise EntradaInvalidaError("El nombre de usuario no puede estar vacío.")
        if len(password_plano) < 6:
            raise EntradaInvalidaError("La contraseña debe tener al menos 6 caracteres.")
        
        password_hash = self._hash_password(password_plano)
        usuario = Usuario(username=username, password_hash=password_hash, rol=rol, estado="ACTIVO")
        return self.repo.crear_usuario(usuario)

    def actualizar_usuario(self, id_usuario: int, nuevo_username: str, nuevo_rol: str, nuevo_estado: str):
        usuario = self.repo.buscar_por_id(id_usuario)
        usuario.username = nuevo_username
        usuario.rol = nuevo_rol
        usuario.estado = nuevo_estado
        self.repo.actualizar_usuario(usuario)

    def eliminar_usuario(self, id_usuario: int):
        self.repo.eliminar_usuario(id_usuario)

    def buscar_usuario_por_id(self, id_usuario: int) -> Usuario:
        return self.repo.buscar_por_id(id_usuario)

    def listar_usuarios(self) -> list[Usuario]:
        return self.repo.listar_todos()
