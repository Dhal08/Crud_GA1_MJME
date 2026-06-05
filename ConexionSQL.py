import mysql.connector

def Iniciar_conexion():
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="Restaurante"
    )
    return conexion
# Crea un cursor, que sirve para enviar instrucciones SQL desde Python hacia MySQL.
def Agregar_plato(nombre_plato):
    conn = Iniciar_conexion()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Platillos (Nombre) VALUES (%s)", (nombre_plato,))
    conn.commit()  # ← Guarda los cambios en MySQL
    cursor.close()
    conn.close()

def Eliminar_plato(nombre_plato):
    conn = Iniciar_conexion()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Platillos WHERE Nombre = %s", (nombre_plato,))
    conn.commit()
    cursor.close()
    conn.close()

def Obtener_platos():
    conn = Iniciar_conexion()
    cursor = conn.cursor()
    cursor.execute("SELECT Nombre FROM Platillos")
    resultados = cursor.fetchall()  # ← CRÍTICO: sin esto no hay datos
    cursor.close()
    conn.close()
    return [fila[0] for fila in resultados]  # Retorna lista de nombres

def Verificar_usuario(usuario, password):
    conn = Iniciar_conexion()
    cursor = conn.cursor()
    sql = "SELECT rol FROM Usuarios WHERE usuario = %s AND password = %s"
    cursor.execute(sql, (usuario, password))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    if resultado:
        return resultado[0]
    return None

def Registrar_usuario(usuario, password, rol="usuario"):
    conn = Iniciar_conexion()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Usuarios (usuario, password, rol) VALUES (%s, %s, %s)",
        (usuario, password, rol)
    )
    conn.commit()
    cursor.close()
    conn.close()