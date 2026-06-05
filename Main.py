import Login
import Restaurante

# Ejecuta el login y obtiene el rol del usuario
rol = Login.Iniciar_sesion()

# Dirige al menú según el rol
if rol == "administrador":
    Restaurante.Menu_Administrador()

elif rol == "usuario":
    Restaurante.Menu_Usuario()

else:
    print("❌ Rol no reconocido. Contacte al administrador.")