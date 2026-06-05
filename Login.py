import Restaurante
import ConexionSQL

def Iniciar_sesion():
    Usuario_Correcto  = "Mokke"
    Contrasena_Correcta = "0201"

    while True:
        Usuario  = input("- 📌 Ingrese su usuario: ").strip()
        Password = input("- 📌 Ingrese su contraseña: ").strip()

        if not Usuario or not Password:
            print("\n - ❌ No puede dejar campos vacíos.\n")
            continue

        rol = ConexionSQL.Verificar_usuario(Usuario, Password)

        if rol:
            print(f"\n - ✔ Acceso permitido.")
            print(f"¡Bienvenido, {Usuario}! 🎉")
            print(f"🔑 Rol: {rol}\n")
            return rol   # ✅ Ahora sí funciona dentro de una función
        else:
            print("\n - ❌ Usuario o contraseña incorrectos.")
            print("Intente nuevamente.\n")

            