import socket
import sqlite3
from datetime import datetime

# Inicializar la base de datos SQLite
def inicializar_db():
    try:
        conn = sqlite3.connect('chat.db')
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS mensajes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contenido TEXT NOT NULL,
                fecha_envio TEXT NOT NULL,
                ip_cliente TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()
    except sqlite3.Error as e:
        print(f"Error al inicializar la base de datos: {e}")
        exit(1)

# Guardar mensaje en la base de datos
def guardar_mensaje(contenido, ip_cliente):
    try:
        conn = sqlite3.connect('chat.db')
        cursor = conn.cursor()
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('''
            INSERT INTO mensajes (contenido, fecha_envio, ip_cliente)
            VALUES (?, ?, ?)
        ''', (contenido, timestamp, ip_cliente))
        conn.commit()
        conn.close()
        return timestamp
    except sqlite3.Error as e:
        print(f"Error al guardar el mensaje: {e}")
        return None

# Inicializar socket TCP/IP
def inicializar_socket():
    try:
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.bind(('localhost', 5000))  
        servidor.listen(5)
        print("Servidor escuchando en localhost:5000...")
        return servidor
    except socket.error as e:
        print(f"Error al configurar el socket: {e}")
        exit(1)

# Aceptar conexiones de clientes
def aceptar_conexiones(servidor):
    while True:
        cliente_socket, direccion = servidor.accept()
        print(f"Conexión establecida desde {direccion}")
        manejar_cliente(cliente_socket, direccion)

# Manejar cliente: recibir y responder
def manejar_cliente(cliente_socket, direccion):
    with cliente_socket:
        while True:
            try:
                mensaje = cliente_socket.recv(1024).decode()
                if not mensaje:
                    break
                print(f"Mensaje recibido de {direccion}: {mensaje}")
                timestamp = guardar_mensaje(mensaje, direccion[0])
                if timestamp:
                    respuesta = f"Mensaje recibido: {timestamp}"
                else:
                    respuesta = "Error al guardar el mensaje"
                cliente_socket.sendall(respuesta.encode())
            except Exception as e:
                print(f"Error al recibir datos: {e}")
                break

# Punto de entrada del servidor
if __name__ == "__main__":
    inicializar_db()
    servidor = inicializar_socket()
    aceptar_conexiones(servidor)
