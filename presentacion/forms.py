import re
from datetime import datetime

def validar_correo(correo: str) -> bool:
    """Valida formato básico de correo electrónico."""
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(patron, correo))

def validar_contrasena(contrasena: str) -> bool:
    """Requiere al menos 8 caracteres y una mayúscula."""
    if len(contrasena) < 8:
        return False
    if not any(c.isupper() for c in contrasena):
        return False
    return True

def validar_fecha(fecha_str: str) -> bool:
    """Valida formato YYYY-MM-DD. Devuelve False si cadena vacía o None."""
    if not fecha_str:
        return False
    try:
        datetime.strptime(fecha_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def parsear_fecha_opcional(fecha_str: str):
    """Devuelve fecha como cadena si válida, o None si vacía."""
    fecha_str = (fecha_str or "").strip()
    if fecha_str == "":
        return None
    if validar_fecha(fecha_str):
        return fecha_str
    return None

def validar_telefono(telefono: str) -> bool:
    """
    Validación básica de teléfono: permite dígitos, espacios, +, -, ().
    Considerar ajustar según formato local.
    """
    if not telefono:
        return False
    patron = r'^[\d\+\-\s\(\)]+$'
    return bool(re.match(patron, telefono))

def solicitar_float_opcional(valor: str):
    """Convierte a float si valor no vacío; devuelve None si vacío; lanza ValueError si inválido."""
    v = (valor or "").strip()
    if v == "":
        return None
    return float(v)

def solicitar_int_opcional(valor: str):
    """Convierte a int si valor no vacío; devuelve None si vacío; lanza ValueError si inválido."""
    v = (valor or "").strip()
    if v == "":
        return None
    return int(v)

def formulario_empleado():
    """
    Devuelve:
    (nombre, direccion, telefono, correo, fecha_inicio, salario, contrasena, dept_id)
    """
    nombre = ""
    while not nombre:
        nombre = input("Nombre: ").strip()
        if not nombre:
            print("❌ El nombre no puede estar vacío.")

    direccion = input("Dirección: ").strip() or None

    telefono_raw = input("Teléfono (opcional): ").strip()
    telefono = None
    if telefono_raw:
        if validar_telefono(telefono_raw):
            telefono = telefono_raw
        else:
            print("⚠️ Teléfono con formato no reconocido. Se guardará como texto crudo.")
            telefono = telefono_raw 

    correo = None
    while True:
        correo_raw = input("Correo (opcional): ").strip()
        if correo_raw == "":
            correo = None
            break
        if validar_correo(correo_raw):
            correo = correo_raw
            break
        else:
            print("❌ Correo inválido. Ejemplo válido: usuario@dominio.com")

    fecha_inicio_raw = input("Fecha inicio (YYYY-MM-DD)").strip()
    fecha_inicio = None
    if fecha_inicio_raw:
        if validar_fecha(fecha_inicio_raw):
            fecha_inicio = fecha_inicio_raw
        else:
            print("⚠️ Fecha inválida. Se guardará como None.")
            fecha_inicio = None

    salario = None
    while True:
        salario_raw = input("Salario (opcional, ej. 450000): ").strip()
        if salario_raw == "":
            salario = None
            break
        try:
            salario = float(salario_raw)
            break
        except ValueError:
            print("❌ Salario inválido. Ingresa un número (puede tener decimales).")

    contrasena = ""
    while True:
        contrasena = input("Contraseña temporal (mín 8 caracteres y 1 mayúscula): ").strip()
        if validar_contrasena(contrasena):
            break
        else:
            print("❌ La contraseña debe tener al menos 8 caracteres y una letra mayúscula.")

    dept_id = None
    while True:
        dept_raw = input("ID Departamento (opcional): ").strip()
        if dept_raw == "":
            dept_id = None
            break
        try:
            dept_id = int(dept_raw)
            break
        except ValueError:
            print("❌ ID de departamento inválido. Debe ser un número entero.")

    return nombre, direccion, telefono, correo, fecha_inicio, salario, contrasena, dept_id


def formulario_departamento():
    """
    Devuelve: (nombre, gerente)
    Ambos campos obligatorios (según tu diseño original). Ajusta si alguno debe ser opcional.
    """
    nombre = ""
    while not nombre:
        nombre = input("Nombre departamento: ").strip()
        if not nombre:
            print("❌ El nombre del departamento no puede estar vacío.")

    gerente = ""
    while not gerente:
        gerente = input("Gerente: ").strip()
        if not gerente:
            print("❌ El nombre del gerente no puede estar vacío.")

    return nombre, gerente


def formulario_proyecto():
    """
    Devuelve: (nombre, descripcion, fecha_inicio)
    - nombre: obligatorio
    - descripcion: opcional
    - fecha_inicio: opcional, validado si se entrega
    """
    nombre = ""
    while not nombre:
        nombre = input("Nombre proyecto: ").strip()
        if not nombre:
            print("❌ El nombre del proyecto no puede estar vacío.")

    descripcion = input("Descripción (opcional): ").strip() or None

    fecha_inicio = None
    fecha_raw = input("Fecha inicio (YYYY-MM-DD) (opcional): ").strip()
    if fecha_raw:
        if validar_fecha(fecha_raw):
            fecha_inicio = fecha_raw
        else:
            print("⚠️ Fecha inválida. Se guardará como None.")
            fecha_inicio = None

    return nombre, descripcion, fecha_inicio
