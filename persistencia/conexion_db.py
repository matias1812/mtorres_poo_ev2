import mysql.connector
from mysql.connector import Error
from contextlib import contextmanager

class ConexionBD:
    def __init__(self, host="localhost", usuario="matiast", contrasena="Agustian1812", base_datos="eco_tech", puerto=3306):
        self.config = {
            "host": host,
            "user": usuario,
            "password": contrasena,
            "database": base_datos,
            "port": puerto,
            "autocommit": False,
            "raise_on_warnings": True,
            "use_pure": True
        }

    @contextmanager
    def obtener_conexion(self):
        conn = None
        try:
            conn = mysql.connector.connect(**self.config)
            yield conn
        except Error as e:
            raise
        finally:
            if conn and conn.is_connected():
                conn.close()
