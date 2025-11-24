from app.servicio_auth import AuthService
from app.servicios_usuario import UsuarioService
from app.servicio_api_externa import ApiExternaService
from dominio.excepciones_usuario import (
    CredencialesInvalidasError,
    EntradaInvalidaError,
    UsuarioNoEncontradoError,
)
from presentacion.cli import iniciar_menu
def login_inicial():
    auth_service = AuthService()
    intentos = 0
    while intentos < 3:
        print("===== LOGIN ECO-TECH =====")
        username = input("Usuario: ")
        password = input("Contraseña: ")

        try:
            usuario = auth_service.login(username, password)
            print(f"\nBienvenido, {usuario.username} (rol: {usuario.rol})\n")
            return usuario
        except CredencialesInvalidasError as e:
            print(f"[ERROR] {e}\n")
            intentos += 1
        except Exception as e:
            print(f"[ERROR] Error inesperado durante el login: {e}")
            intentos += 1

    print("Has excedido el número máximo de intentos. Saliendo...")
    exit(0)

def menu_usuarios():
    service = UsuarioService()
    while True:
        print("===== MANTENEDOR DE USUARIOS =====")
        print("1. Agregar usuario")
        print("2. Modificar usuario")
        print("3. Buscar usuario por ID")
        print("4. Eliminar usuario")
        print("5. Listar usuarios")
        print("0. Volver")
        opcion = input("Opción: ")

        try:
            if opcion == "1":
                username = input("Nuevo username: ")
                password = input("Contraseña: ")
                rol = input("Rol [admin/operador]: ") or "operador"
                usuario = service.crear_usuario(username, password, rol)
                print(f"Usuario creado con id {usuario.id}\n")

            elif opcion == "2":
                id_usuario = int(input("ID usuario a modificar: "))
                nuevo_username = input("Nuevo username: ")
                nuevo_rol = input("Nuevo rol: ")
                nuevo_estado = input("Nuevo estado [ACTIVO/INACTIVO]: ")
                service.actualizar_usuario(id_usuario, nuevo_username, nuevo_rol, nuevo_estado)
                print("Usuario actualizado.\n")

            elif opcion == "3":
                id_usuario = int(input("ID usuario a buscar: "))
                usuario = service.buscar_usuario_por_id(id_usuario)
                print(usuario, "\n")

            elif opcion == "4":
                id_usuario = int(input("ID usuario a eliminar: "))
                service.eliminar_usuario(id_usuario)
                print("Usuario eliminado.\n")

            elif opcion == "5":
                usuarios = service.listar_usuarios()
                for u in usuarios:
                    print(u)
                print()

            elif opcion == "0":
                break
            else:
                print("Opción inválida.\n")
        except (EntradaInvalidaError, UsuarioNoEncontradoError) as e:
            print(f"[ERROR] {e}\n")
        except Exception as e:
            print(f"[ERROR] Error inesperado: {e}\n")

def menu_api_externa():
    api_service = ApiExternaService()
    print("===== CONSULTA API EXTERNA =====")
    lat = input("Latitud (enter para valor por defecto): ")
    lon = input("Longitud (enter para valor por defecto): ")

    lat = float(lat) if lat.strip() != "" else None
    lon = float(lon) if lon.strip() != "" else None

    datos = api_service.obtener_info_clima(lat, lon)
    if datos is None:
        print("No se pudo obtener información de la API.\n")
    else:
        print("Información del clima:")
        print(f"  Temperatura: {datos['temperatura']}°C")
        print(f"  Viento: {datos['vel_viento']} km/h")
        print(f"  Hora: {datos['hora']}")
        print()

def menu_principal(usuario_logueado):
    while True:
        print("===== MENU PRINCIPAL ECO-TECH =====")
        print("1. Menú entidades (Departamentos/Proyectos/Empleados) ")
        print("2. Mantenedor de usuarios")
        print("3. Consultar datos externos (API)")
        print("0. Salir")
        opcion = input("Opción: ")

        if opcion == "1":
            iniciar_menu()
        elif opcion == "2":
            menu_usuarios()
        elif opcion == "3":
            menu_api_externa()
        elif opcion == "0":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida.\n")

if __name__ == "__main__":
    usuario = login_inicial()
    menu_principal(usuario)
