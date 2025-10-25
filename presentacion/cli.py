from persistencia.conexion_db import ConexionBD
from app.servicios_empleado import ServiciosEmpleado
from app.servicios_departamento import ServiciosDepartamento
from app.servicios_proyecto import ServiciosProyecto
from tabulate import tabulate
from dominio.empleado import Empleado
from presentacion.forms import formulario_empleado, formulario_departamento, formulario_proyecto

def solicitar_datos_empleado():
    return formulario_empleado()

def mostrar_menu():
    opciones = {
        # Departamentos
        "1": "Crear departamento",
        "2": "Listar departamentos",
        "3": "Ver departamento por ID",
        "4": "Actualizar departamento",
        "5": "Eliminar departamento",
        # Empleados
        "6": "Crear empleado",
        "7": "Listar empleados",
        "8": "Ver empleado por ID",
        "9": "Actualizar empleado",
        "10": "Eliminar empleado",
        # Proyectos
        "11": "Crear proyecto",
        "12": "Listar proyectos",
        "13": "Ver proyecto por ID",
        "14": "Actualizar proyecto",
        "15": "Eliminar proyecto",
        # Asignaciones
        "16": "Asignar empleado a proyecto",
        "17": "Remover empleado de proyecto",
        "18": "Salir"
    }
    print("\n--- Menú principal ---")
    for k, v in opciones.items():
        print(f"{k}. {v}")
    return opciones

def iniciar_menu():
    conexion = ConexionBD(host="localhost", usuario="root", contrasena="", base_datos="eco_tech", puerto=3306)
    serv_emp = ServiciosEmpleado(conexion)
    serv_dept = ServiciosDepartamento(conexion)
    serv_proj = ServiciosProyecto(conexion)

    while True:
        opciones = mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        try:
            # --------------------
            # Departamentos CRUD
            # --------------------
            if opcion == "1":  # Crear departamento
                nombre, gerente = formulario_departamento()
                idn = serv_dept.crear_departamento(nombre, gerente)
                print(f"✅ Departamento creado con id {idn}")
                input("\nPresione Enter para continuar...")

            elif opcion == "2":  # Listar departamentos
                departamentos = serv_dept.listar_departamentos()
                tabla = [[d.id, d.nombre, d.gerente] for d in departamentos]
                print(tabulate(tabla, headers=["ID", "Nombre", "Gerente"], tablefmt="grid"))
                input("\nPresione Enter para continuar...")

            elif opcion == "3":  # Ver departamento por ID
                idd = int(input("ID departamento: ").strip())
                d = serv_dept.obtener_por_id(idd)
                if d:
                    print(f"ID: {d.id}\nNombre: {d.nombre}\nGerente: {d.gerente}")
                else:
                    print("⚠️ Departamento no encontrado.")
                input("\nPresione Enter para continuar...")

            elif opcion == "4":  # Actualizar departamento
                idd = int(input("ID departamento a actualizar: ").strip())
                d = serv_dept.obtener_departamento(idd)
                if not d:
                    print("⚠️ Departamento no encontrado.")
                    input("\nPresione Enter para continuar...")
                    continue
                print("Deja en blanco para conservar el valor actual.")
                nombre = input(f"Nombre [{d.nombre}]: ").strip() or d.nombre
                gerente = input(f"Gerente [{d.gerente}]: ").strip() or d.gerente
                actualizado = serv_dept.actualizar_departamento(idd, nombre, gerente)
                print("✅ Departamento actualizado." if actualizado else "⚠️ No se actualizó (quizá no hubo cambios).")
                input("\nPresione Enter para continuar...")

            elif opcion == "5":  # Eliminar departamento
                idd = int(input("ID departamento a eliminar: ").strip())
                confirm = input(f"¿Seguro que desea eliminar el departamento {idd}? (s/N): ").strip().lower()
                if confirm == "s":
                    eliminado = serv_dept.eliminar_departamento(idd)
                    print("✅ Departamento eliminado." if eliminado else "⚠️ No se pudo eliminar (ID no encontrado o FK).")
                else:
                    print("Operación cancelada.")
                input("\nPresione Enter para continuar...")

            # --------------------
            # Empleados CRUD
            # --------------------
            elif opcion == "6":  # Crear empleado
                datos = formulario_empleado()
                idn = serv_emp.crear_empleado(*datos)
                print(f"✅ Empleado creado con id {idn}")
                input("\nPresione Enter para continuar...")

            elif opcion == "7":  # Listar empleados
                empleados = serv_emp.listar_empleados()
                tabla = [[e.id, e.nombre, e.correo, e.departamento_id, e.fecha_inicio, e.salario] for e in empleados]
                print(tabulate(tabla, headers=["ID","Nombre","Correo","Dept ID","Fecha Inicio","Salario"], tablefmt="grid"))
                input("\nPresione Enter para continuar...")

            elif opcion == "8":  # Ver empleado por ID
                ide = int(input("ID empleado: ").strip())
                e = serv_emp.obtener_empleado(ide)
                if e:
                    print(f"ID: {e.id}\nNombre: {e.nombre}\nDirección: {e.direccion}\nTeléfono: {e.telefono}\nCorreo: {e.correo}\nFecha inicio: {e.fecha_inicio}\nSalario: {e.salario}\nDepartamento ID: {e.departamento_id}")
                else:
                    print("⚠️ Empleado no encontrado.")
                input("\nPresione Enter para continuar...")

            elif opcion == "9":  # Actualizar empleado
                ide = int(input("ID empleado a actualizar: ").strip())
                e = serv_emp.obtener_empleado(ide)
                if not e:
                    print("⚠️ Empleado no encontrado.")
                    input("\nPresione Enter para continuar...")
                    continue
                print("Deja en blanco para conservar el valor actual.")
                nombre = input(f"Nombre [{e.nombre}]: ").strip() or e.nombre
                direccion = input(f"Dirección [{e.direccion or ''}]: ").strip() or e.direccion
                telefono = input(f"Teléfono [{e.telefono or ''}]: ").strip() or e.telefono
                correo = input(f"Correo [{e.correo or ''}]: ").strip() or e.correo
                fecha_inicio = input(f"Fecha inicio [{e.fecha_inicio or ''}]: ").strip() or e.fecha_inicio
                salario_raw = input(f"Salario [{e.salario if e.salario is not None else ''}]: ").strip()
                salario = float(salario_raw) if salario_raw != "" else e.salario
                # Contraseña: si deja en blanco, no cambiar (servicio debe manejarlo)
                contrasena = input("Contraseña temporal (dejar en blanco para no cambiar): ").strip() or None
                dept_raw = input(f"ID Departamento [{e.departamento_id if e.departamento_id is not None else ''}]: ").strip()
                departamento_id = int(dept_raw) if dept_raw != "" else e.departamento_id
                empleado = Empleado(
                    id=ide,
                    nombre=nombre,
                    direccion=direccion,
                    telefono=telefono,
                    correo=correo,
                    fecha_inicio=fecha_inicio,
                    salario=salario,
                    contrasena_hash=e.contrasena_hash,  # se actualizará si hay nueva contraseña
                    departamento_id=departamento_id
                )   
                actualizado = serv_emp.actualizar_empleado(empleado, nueva_contrasena=contrasena)
                print("✅ Empleado actualizado." if actualizado else "⚠️ No se actualizó (quizá no hubo cambios).")
                input("\nPresione Enter para continuar...")

            elif opcion == "10":  # Eliminar empleado
                ide = int(input("ID empleado a eliminar: ").strip())
                confirm = input(f"¿Seguro que desea eliminar el empleado {ide}? (s/N): ").strip().lower()
                if confirm == "s":
                    eliminado = serv_emp.eliminar_empleado(ide)
                    print("✅ Empleado eliminado." if eliminado else "⚠️ No se pudo eliminar (ID no encontrado).")
                else:
                    print("Operación cancelada.")
                input("\nPresione Enter para continuar...")

            # --------------------
            # Proyectos CRUD
            # --------------------
            elif opcion == "11":  # Crear proyecto
                nombre, descripcion, fecha_inicio = formulario_proyecto()
                idp = serv_proj.crear_proyecto(nombre, descripcion, fecha_inicio)
                print(f"✅ Proyecto creado con id {idp}")
                input("\nPresione Enter para continuar...")

            elif opcion == "12":  # Listar proyectos
                proyectos = serv_proj.listar_proyectos()
                tabla = [[p.id, p.nombre, p.fecha_inicio] for p in proyectos]
                print(tabulate(tabla, headers=["ID","Nombre","Fecha Inicio"], tablefmt="grid"))
                input("\nPresione Enter para continuar...")

            elif opcion == "13":  # Ver proyecto por ID
                idp = int(input("ID proyecto: ").strip())
                p = serv_proj.obtener_proyecto(idp)
                if p:
                    print(f"ID: {p.id}\nNombre: {p.nombre}\nDescripción: {p.descripcion}\nFecha inicio: {p.fecha_inicio}")
                else:
                    print("⚠️ Proyecto no encontrado.")
                input("\nPresione Enter para continuar...")

            elif opcion == "14":  # Actualizar proyecto
                idp = int(input("ID proyecto a actualizar: ").strip())
                p = serv_proj.obtener_proyecto(idp)
                if not p:
                    print("⚠️ Proyecto no encontrado.")
                    input("\nPresione Enter para continuar...")
                    continue
                print("Deja en blanco para conservar el valor actual.")
                nombre = input(f"Nombre [{p.nombre}]: ").strip() or p.nombre
                descripcion = input(f"Descripción [{p.descripcion or ''}]: ").strip() or p.descripcion
                fecha_inicio = input(f"Fecha inicio [{p.fecha_inicio or ''}]: ").strip() or p.fecha_inicio
                Proyecto = (idp, nombre, descripcion, fecha_inicio)
                actualizado = serv_proj.actualizar_proyecto(Proyecto)
                print("✅ Proyecto actualizado." if actualizado else "⚠️ No se actualizó (quizá no hubo cambios).")
                input("\nPresione Enter para continuar...")

            elif opcion == "15":  # Eliminar proyecto
                idp = int(input("ID proyecto a eliminar: ").strip())
                confirm = input(f"¿Seguro que desea eliminar el proyecto {idp}? (s/N): ").strip().lower()
                if confirm == "s":
                    eliminado = serv_proj.eliminar_proyecto(idp)
                    print("✅ Proyecto eliminado." if eliminado else "⚠️ No se pudo eliminar (ID no encontrado o FK).")
                else:
                    print("Operación cancelada.")
                input("\nPresione Enter para continuar...")

            # --------------------
            # Asignaciones
            # --------------------
            elif opcion == "16":  # Asignar empleado a proyecto
                id_emp = int(input("ID empleado: ").strip())
                id_proj = int(input("ID proyecto: ").strip())
                ok = serv_emp.asignar_a_proyecto(id_emp, id_proj)
                print("✅ Asignación realizada." if ok else "⚠️ No se realizó la asignación (quizá ya existía).")
                input("\nPresione Enter para continuar...")

            elif opcion == "17":  # Remover empleado de proyecto
                id_emp = int(input("ID empleado: ").strip())
                id_proj = int(input("ID proyecto: ").strip())
                ok = serv_emp.remover_de_proyecto(id_emp, id_proj)
                print("✅ Removido de proyecto." if ok else "⚠️ No se removió (quizá no existía).")
                input("\nPresione Enter para continuar...")

            elif opcion == "18":
                print("Saliendo...")
                break

            else:
                print("Opción no válida.")
                input("\nPresione Enter para continuar...")

        except Exception as e:
            print(f"Error: {e}")
            input("\nPresione Enter para continuar...")

