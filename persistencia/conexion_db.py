# persistencia/conexion_db.py
import os
import mysql.connector
from mysql.connector import Error
from contextlib import contextmanager
from dotenv import load_dotenv

# Carga variables desde el archivo .env
load_dotenv()

class ConexionBD:
    def __init__(self, host=None, usuario=None, contrasena=None, base_datos=None, puerto=None):
        """
        Si no se pasan parámetros al constructor, usa las variables de entorno del .env.
        Puedes seguir sobreescribiendo valores pasando argumentos a __init__.
        """
        self.config = {
            "host": host or os.getenv("DB_HOST", "localhost"),
            "user": usuario or os.getenv("DB_USER"),
            "password": contrasena or os.getenv("DB_PASSWORD"),
            "database": base_datos or os.getenv("DB_NAME"),
            "port": int(puerto or os.getenv("DB_PORT", 3306)),
            "autocommit": False,
            "raise_on_warnings": True,
            "use_pure": True,
        }

    @contextmanager
    def obtener_conexion(self):
        """
        Uso con context manager:

        from persistencia.conexion_db import ConexionBD

        conexion = ConexionBD()
        with conexion.obtener_conexion() as conn:
            ...
        """
        conn = None
        try:
            conn = mysql.connector.connect(**self.config)
            yield conn
        except Error as e:
            print(f"[ERROR] Error al conectar a la BD: {e}")
            raise
        finally:
            if conn and conn.is_connected():
                conn.close()


# Instancia global para usar en helpers
_conexion_bd = ConexionBD()


def get_connection():
    """
    Helper para código que importa:
        from persistencia.conexion_db import get_connection

    Devuelve un objeto connection sin context manager.
    """
    try:
        conn = mysql.connector.connect(**_conexion_bd.config)
        return conn
    except Error as e:
        print(f"[ERROR] Error al conectar a la BD: {e}")
        raise
