# dominio/usuario.py
class Usuario:
    def __init__(self, id=None, username=None, password_hash=None, rol="operador", estado="ACTIVO"):
        self.id = id
        self.username = username
        self.password_hash = password_hash
        self.rol = rol
        self.estado = estado

    def __str__(self):
        return f"Usuario(id={self.id}, username='{self.username}', rol='{self.rol}', estado='{self.estado}')"
