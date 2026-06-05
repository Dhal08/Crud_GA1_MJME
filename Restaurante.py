import pyfiglet
import ConexionSQL

from rich.console import Console

console = Console()

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Melany")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLACK + "- Ejercicio 6 ")
# ----------------------------------------------------------------

# ─── Menú Administrador ──────────────────────────────────────
def Menu_Administrador():
    """
    Acceso completo: agregar, eliminar y ver platos.
    También puede registrar nuevos usuarios.
    """
    Menu = ConexionSQL.Obtener_platos()   # carga platos existentes al iniciar

    while True:
        print("\n===== 🍽 MENÚ ADMINISTRADOR =====")
        print("1. Agregar un plato")
        print("2. Eliminar un plato")
        print("3. Mostrar el menú actual")
        print("4. Registrar un nuevo usuario")
        print("5. Salir")

        Opcion = input("- 🍽 Seleccione una opción: ").strip()

        # Opcion 1
        if Opcion == "1":
            Nuevo_Plato = input("- 🍽 Ingrese el nombre del plato a agregar: ").strip()
            if Nuevo_Plato:
                ConexionSQL.Agregar_plato(Nuevo_Plato)
                Menu.append(Nuevo_Plato)
                print(f"- ✅ Plato '{Nuevo_Plato}' agregado correctamente.")
            else:
                print("- ❌ El nombre no puede estar vacío.")

        # Opcion 2
        elif Opcion == "2":
            Eliminar = input("- 🍽 Ingrese el nombre del plato a eliminar: ").strip()
            if Eliminar in Menu:
                ConexionSQL.Eliminar_plato(Eliminar)
                Menu.remove(Eliminar)
                print(f"- ✅ Plato '{Eliminar}' eliminado del menú.")
            else:
                print(f"- ❌ El plato '{Eliminar}' no se encuentra en el menú.")

        # Opcion 3
        elif Opcion == "3":
            if not Menu:
                print("- 🔎 El menú está vacío. No hay platos registrados.")
            else:
                print("\n🍽 Menú del Restaurante:")
                for idx, plato in enumerate(Menu, start=1):
                    print(f"  {idx}. {plato}")

        # Opcion 4 — NUEVO: registrar usuario
        elif Opcion == "4":
            nuevo_user = input("- 👤 Nombre del nuevo usuario: ").strip()
            nueva_pass = input("- 🔑 Contraseña: ").strip()
            if not nuevo_user or not nueva_pass:
                print("- ❌ No puede dejar campos vacíos.")
            else:
                print("  Roles disponibles: administrador / usuario")
                rol = input("- 🎭 Rol del usuario (Enter = usuario): ").strip().lower()
                if rol not in ("administrador", "usuario"):
                    rol = "usuario"
                ConexionSQL.Registrar_usuario(nuevo_user, nueva_pass, rol)
                print(f"- ✅ Usuario '{nuevo_user}' registrado con rol '{rol}'.")

        # Opcion 5
        elif Opcion == "5":
            print("- 👋 Cerrando sesión de administrador...")
            break

        else:
            print("- ❗ Opción inválida. Ingrese un número del 1 al 5.")


# ─── Menú Usuario normal ─────────────────────────────────────
def Menu_Usuario():
    """
    Acceso limitado: solo puede ver el menú actual.
    """
    while True:
        print("\n===== 🍽 MENÚ USUARIO =====")
        print("1. Ver el menú del restaurante")
        print("2. Salir")

        Opcion = input("- Seleccione una opción: ").strip()

        if Opcion == "1":
            Menu = ConexionSQL.Obtener_platos()
            if not Menu:
                print("- 🔎 El menú está vacío por el momento.")
            else:
                print("\n🍽 Menú del Restaurante:")
                for idx, plato in enumerate(Menu, start=1):
                    print(f"  {idx}. {plato}")

        elif Opcion == "2":
            print("- 👋 Cerrando sesión...")
            break

        else:
            print("- ❗ Opción inválida. Ingrese 1 o 2.")


# ─── Función original (se mantiene por compatibilidad) ───────
def Iniciar_Sistema():
    """Se conserva intacta para no romper nada."""
    Menu = []
    print("Bienvenido al Sistema de Menú de Restaurante")
    while True:
        print("\n - 📌 Seleccione una opción: ")
        print("1. Agregar un plato")
        print("2. Eliminar un plato")
        print("3. Mostrar el menú actual")
        print("4. Salir")
        Opcion = input("- 🍽 Ingrese el número de la opción deseada: ")
        if Opcion == "1":
            Nuevo_Plato = input("- 🍽 Ingrese el nombre del plato a agregar: ").strip()
            ConexionSQL.Agregar_plato(Nuevo_Plato)
            Menu.append(Nuevo_Plato)
            print(f"- ✅ Plato '{Nuevo_Plato}' Agregado Correctamente al menú.")
        elif Opcion == "2":
            Eliminar_plato = input("- 🍽 Ingrese el nombre del plato a eliminar: ").strip()
            if Eliminar_plato in Menu:
                Menu.remove(Eliminar_plato)
                print(f"- ✅ Plato '{Eliminar_plato}' eliminado del menú.")
            else:
                print(f"- ❌ El plato '{Eliminar_plato}' no se encuentra en el menú.")
        elif Opcion == "3":
            if len(Menu) == 0:
                print("- 🔎 El menú está vacío. No hay platos registrados.")
            else:
                print("\n🍽 Menú del Restaurante:")
                for idx, plato in enumerate(Menu, start=1):
                    print(f"{idx}. {plato}")
        elif Opcion == "4":
            print("Gracias por usar el sistema. ¡Hasta pronto!")
            break
        else:
            print("- ❗ Opción inválida. Por favor ingrese un número del 1 al 4.")

# ----------------------------------------------------------------

