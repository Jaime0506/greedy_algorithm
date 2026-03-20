"""
CASO 13: Carga de un Dron de Reparto

Contexto del problema:
Una empresa de logística usa drones para repartir paquetes en zonas de difícil acceso. Cada dron tiene una
capacidad máxima de 5 kg por vuelo. En la base hay 9 paquetes pendientes, cada uno con su peso y el valor del
envío (tarifa cobrada al cliente). El sistema debe decidir qué paquetes incluir en cada vuelo para maximizar los
ingresos.

Explicación de la resolución:
Similar al problema clásico de la mochila, asignamos la mercancía calculando la tarifa promedio por kilogramo. 
La lista se clasifica según este indicador, de más a menos rentable, y mediante iteración ubicamos los paquetes
en el dron en ese mismo orden, agregándolos únicamente si hay capacidad restante de soporte físico.
"""

def ejecutar():
    print("--- CASO 13: Carga de un Dron de Reparto ---")
    
    # 1. Crear lista de paquetes
    paquetes = [
        {'id': 'Paquete P1', 'peso': 1.2, 'tarifa': 45},
        {'id': 'Paquete P2', 'peso': 0.8, 'tarifa': 38},
        {'id': 'Paquete P3', 'peso': 1.5, 'tarifa': 52},
        {'id': 'Paquete P4', 'peso': 0.5, 'tarifa': 30},
        {'id': 'Paquete P5', 'peso': 2.0, 'tarifa': 60},
        {'id': 'Paquete P6', 'peso': 0.9, 'tarifa': 40},
        {'id': 'Paquete P7', 'peso': 1.1, 'tarifa': 48},
        {'id': 'Paquete P8', 'peso': 0.6, 'tarifa': 35},
        {'id': 'Paquete P9', 'peso': 1.8, 'tarifa': 55}
    ]

    # 2. Calcular ratio tarifa/peso
    for p in paquetes:
        p['ratio'] = p['tarifa'] / p['peso']

    # 3. Ordenar
    paquetes_ordenados = sorted(paquetes, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    capacidad_dron = 5.0
    peso_cargado = 0
    ingresos_viaje = 0
    manifiesto = []

    # 5. Cargar paquetes
    for p in paquetes_ordenados:
        if p['peso'] <= capacidad_dron:
            manifiesto.append(p['id'])
            capacidad_dron -= p['peso']
            peso_cargado += p['peso']
            ingresos_viaje += p['tarifa']

    # 6. Mostrar manifiesto
    print("Manifiesto del vuelo:")
    for m in manifiesto:
        print(f" - {m}")
    print(f"\nPeso total cargado: {peso_cargado:.2f} kg (Límite: 5 kg)")
    print(f"Ingresos totales del viaje: ${ingresos_viaje}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
