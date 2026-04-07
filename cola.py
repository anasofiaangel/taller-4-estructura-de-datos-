# Implementación de una cola simple para pacientes en urgencias

MAX = 100
cola = [None] * MAX
frente = -1
fin = -1

def encolar(paciente):
    global frente, fin
    if fin == MAX - 1:
        print("La cola está llena")
    else:
        if frente == -1:
            frente = 0
        fin += 1
        cola[fin] = paciente
        print(f"Paciente {paciente} agregado a la cola")

def desencolar():
    global frente, fin
    if frente == -1 or frente > fin:
        print("No hay pacientes en espera")
    else:
        print(f"Atendiendo al paciente {cola[frente]}")
        frente += 1

# Ejemplo de uso
encolar("Paciente1")
encolar("Paciente2")
encolar("Paciente3")

desencolar()
desencolar()
desencolar()
desencolar()  # Intento extra para mostrar cola vacía
