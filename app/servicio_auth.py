
import hashlib
from dominio.excepciones_usuario import CredencialesInvalidasError
from persistencia.repositorio_usuario import UsuarioRepository

class AuthService:
    def __init__(self):
        self.repo = UsuarioRepository()

    def _hash_password(self, password_plano: str) -> str:
        return hashlib.sha256(password_plano.encode("utf-8")).hexdigest()

    def login(self, username: str, password_plano: str):
        usuario = self.repo.buscar_por_username(username)
        if usuario is None:
            raise CredencialesInvalidasError("Usuario o contraseña incorrectos.")

        password_hash_ingresada = self._hash_password(password_plano)
        if password_hash_ingresada != usuario.password_hash:
            raise CredencialesInvalidasError("Usuario o contraseña incorrectos.")

        if usuario.estado != "ACTIVO":
            raise CredencialesInvalidasError("El usuario no está activo.")

        return usuario  # login correcto
