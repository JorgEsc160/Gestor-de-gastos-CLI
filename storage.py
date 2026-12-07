import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="tu_contraseña",
        database="gestor_gastos"
    )

def insertar(tabla, monto, categoria):
    # tabla solo puede ser "ingresos" o "gastos" (nunca viene del usuario)
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        f"INSERT INTO {tabla} (monto, categoria) VALUES (%s, %s)",
        (monto, categoria)
    )
    conn.commit()
    cursor.close()
    conn.close()

def listar(tabla):
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(f"SELECT monto, categoria FROM {tabla}")
    filas = cursor.fetchall()
    cursor.close()
    conn.close()
    return filas