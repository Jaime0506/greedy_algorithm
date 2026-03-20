"""
CASO 2: Almacén de Tienda en Línea

Contexto del problema:
Un negocio de e-commerce tiene un camión de reparto con capacidad de 200 kg para hacer entregas del día.
Hay 10 pedidos pendientes, cada uno con su peso y la ganancia que genera para la tienda. El algoritmo greedy
debe seleccionar qué pedidos incluir para maximizar la ganancia diaria sin sobrecargar el camión.

Explicación de la resolución:
El enfoque codicioso (greedy) consiste en maximizar el valor obtenido por unidad de peso. Se calculará el
ratio de ganancia sobre el peso para cada pedido. Luego, se ordenará la lista de pedidos de mayor a menor 
según este ratio. Se irá llenando el camión de manera secuencial, tomando siempre el pedido con mejor 
rendimiento (ratio) que aún quepa en la capacidad restante hasta que ya no sea posible añadir más.
"""

def ejecutar():
    print("--- CASO 2: Almacén de Tienda en Línea ---")
    
    # 1. Definir la lista de pedidos
    pedidos = [
        {'id': 'Pedido A', 'peso': 30, 'ganancia': 150},
        {'id': 'Pedido B', 'peso': 50, 'ganancia': 180},
        {'id': 'Pedido C', 'peso': 20, 'ganancia': 130},
        {'id': 'Pedido D', 'peso': 60, 'ganancia': 200},
        {'id': 'Pedido E', 'peso': 25, 'ganancia': 170},
        {'id': 'Pedido F', 'peso': 15, 'ganancia': 90},
        {'id': 'Pedido G', 'peso': 45, 'ganancia': 210},
        {'id': 'Pedido H', 'peso': 10, 'ganancia': 80},
        {'id': 'Pedido I', 'peso': 35, 'ganancia': 160},
        {'id': 'Pedido J', 'peso': 40, 'ganancia': 190}
    ]

    # 2. Calcular el ratio ganancia/peso
    for p in pedidos:
        p['ratio'] = p['ganancia'] / p['peso']

    # 3. Ordenar de mayor a menor ratio
    pedidos_ordenados = sorted(pedidos, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar variables
    capacidad_restante = 200
    ganancia_total = 0
    pedidos_seleccionados = []
    peso_total_cargado = 0

    # 5. Recorrer la lista y añadir al camión
    for p in pedidos_ordenados:
        if p['peso'] <= capacidad_restante:
            pedidos_seleccionados.append(p['id'])
            capacidad_restante -= p['peso']
            peso_total_cargado += p['peso']
            ganancia_total += p['ganancia']

    # 6. Imprimir resultados
    print("Pedidos incluidos en el camión:")
    for ped in pedidos_seleccionados:
        print(f" - {ped}")
    print(f"\nPeso total cargado: {peso_total_cargado} kg (Capacidad límite: 200 kg)")
    print(f"Ganancia total obtenida: ${ganancia_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
