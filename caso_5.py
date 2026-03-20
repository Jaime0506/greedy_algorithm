"""
CASO 5: Carga de un Barco Mercante

Contexto del problema:
Un barco mercante tiene una capacidad de carga de 5,000 toneladas. En el puerto hay 12 contenedores
disponibles para transportar, cada uno con su peso en toneladas y el valor de la mercancía que contiene en
miles de dólares. El capitán debe decidir cuáles contenedores embarcar para maximizar el valor del viaje.

Explicación de la resolución:
El objetivo es llevar la mercancía de mayor rentabilidad por tonelada. Para ello, se asigna a cada contenedor un
ratio de eficiencia (valor en dólares divido por peso en toneladas). Se ordenan los contenedores utilizando este
indicador en orden decreciente y se procesa la lista iterativamente, sumando aquellos contenedores que no superen
la capacidad límite de 5,000 toneladas del barco.
"""

def ejecutar():
    print("--- CASO 5: Carga de un Barco Mercante ---")
    
    # 1. Definir lista de contenedores
    contenedores = [
        {'id': 'Contenedor C1', 'peso': 800, 'valor_mil': 3200},
        {'id': 'Contenedor C2', 'peso': 600, 'valor_mil': 2800},
        {'id': 'Contenedor C3', 'peso': 400, 'valor_mil': 2000},
        {'id': 'Contenedor C4', 'peso': 1000, 'valor_mil': 3800},
        {'id': 'Contenedor C5', 'peso': 500, 'valor_mil': 2500},
        {'id': 'Contenedor C6', 'peso': 700, 'valor_mil': 2600},
        {'id': 'Contenedor C7', 'peso': 300, 'valor_mil': 1800},
        {'id': 'Contenedor C8', 'peso': 450, 'valor_mil': 2200},
        {'id': 'Contenedor C9', 'peso': 650, 'valor_mil': 2900},
        {'id': 'Contenedor C10', 'peso': 550, 'valor_mil': 2400},
        {'id': 'Contenedor C11', 'peso': 350, 'valor_mil': 1900},
        {'id': 'Contenedor C12', 'peso': 900, 'valor_mil': 3500}
    ]

    # 2. Calcular ratio valor/peso
    for c in contenedores:
        c['ratio'] = c['valor_mil'] / c['peso']

    # 3. Ordenar de mayor a menor ratio
    contenedores_ordenados = sorted(contenedores, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar capacidad
    capacidad_restante = 5000
    tonelaje_total = 0
    valor_total_mil = 0
    manifiesto = []

    # 5. Agregar contenedores mientras haya espacio
    for c in contenedores_ordenados:
        if c['peso'] <= capacidad_restante:
            manifiesto.append(c['id'])
            capacidad_restante -= c['peso']
            tonelaje_total += c['peso']
            valor_total_mil += c['valor_mil']

    # 6. Mostrar manifiesto
    print("Manifiesto de carga:")
    for cont in manifiesto:
        print(f" - {cont}")
    print(f"\nTonelaje total embarcado: {tonelaje_total} ton (Capacidad: 5000 ton)")
    print(f"Valor total embarcado: ${valor_total_mil},000")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
