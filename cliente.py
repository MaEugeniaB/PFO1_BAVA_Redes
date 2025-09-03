import socket

# Conexión al servidor
def conectar_al_servidor():
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect(('localhost', 5000))  
        return cliente
    except socket.error as e:
        print(f"No se pudo conectar al servidor: {e}")
        exit(1)

# Envío de mensajes
def enviar_mensajes(cliente):
    print("Escribí mensajes para enviar al servidor. Escribí 'exito' para salir.")
    while True:
        mensaje = input("Mensaje: ")
        if mensaje.strip().lower() == 'exito':
            break
        try:
            cliente.sendall(mensaje.encode())
            respuesta = cliente.recv(1024).decode()
            print("Respuesta del servidor:", respuesta)
        except Exception as e:
            print(f"Error al enviar/recibir mensaje: {e}")
            break
    cliente.close()

# Punto de entrada del cliente
if __name__ == "__main__":
    cliente = conectar_al_servidor()
    enviar_mensajes(cliente)
