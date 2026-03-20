"""
CASO 19: Selección de Recetas para Catering

Contexto del problema:
Un chef de catering tiene un evento con presupuesto de ingredientes de $800. Hay 9 recetas posibles en el
menú, cada una con su costo de ingredientes y un puntaje de satisfacción del cliente (estimado según encuestas
previas). El chef quiere maximizar la satisfacción del cliente dentro del presupuesto.

Explicación de la resolución:
La resolución por optimización greedy implica encontrar la mayor utilidad de los clientes con el menor costo 
monetario. Hallamos la división del puntaje generado entre el costo para cada platillo. Procedemos a ordenar las
recetas basadas en sus cocientes de mayor a menor y seleccionamos los primeros platos encontrados, confirmando
si el remanente en nuestro presupuesto es suficiente para poder integrar un nuevo plato a nuestro menú.
"""

def ejecutar():
    print("--- CASO 19: Selección de Recetas para Catering ---")
    
    # 1. Crear lista de recetas
    recetas = [
        {'nombre': 'Salmón al horno', 'costo': 120, 'satisfaccion': 95},
        {'nombre': 'Pollo con trufa', 'costo': 90, 'satisfaccion': 90},
        {'nombre': 'Risotto', 'costo': 60, 'satisfaccion': 82},
        {'nombre': 'Carpaccio', 'costo': 70, 'satisfaccion': 85},
        {'nombre': 'Pasta al pesto', 'costo': 40, 'satisfaccion': 75},
        {'nombre': 'Tarta de queso', 'costo': 50, 'satisfaccion': 88},
        {'nombre': 'Ensalada caprese', 'costo': 30, 'satisfaccion': 70},
        {'nombre': 'Filete Wellington', 'costo': 150, 'satisfaccion': 98},
        {'nombre': 'Ceviche', 'costo': 65, 'satisfaccion': 87}
    ]

    # 2. Calcular ratio
    for r in recetas:
        r['ratio'] = r['satisfaccion'] / r['costo']

    # 3. Ordenar
    recetas_ordenadas = sorted(recetas, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    presupuesto = 800
    gasto_total = 0
    satisfaccion_total = 0
    menu_final = []

    # 5. Seleccionar recetas greedy
    for r in recetas_ordenadas:
        if r['costo'] <= presupuesto:
            menu_final.append(r['nombre'])
            presupuesto -= r['costo']
            gasto_total += r['costo']
            satisfaccion_total += r['satisfaccion']

    # 6. Mostrar el menú final
    print("Menú final de catering seleccionado:")
    for m in menu_final:
        print(f" - {m}")
    print(f"\nGasto total: ${gasto_total} de $800")
    print(f"Satisfacción total esperada: {satisfaccion_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
