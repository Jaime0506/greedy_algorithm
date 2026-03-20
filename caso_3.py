"""
CASO 3: Maletín del Agente de Ventas

Contexto del problema:
Un agente de ventas viaja en avión y puede llevar un maletín de mano de máximo 7 kg. Tiene catálogos de
productos, muestras y materiales de presentación, cada uno con un peso y un puntaje de impacto en ventas.
Debe seleccionar qué llevar para maximizar su efectividad en las reuniones.

Explicación de la resolución:
Para resolver la selección de materiales usando la estrategia greedy, el criterio principal será maximizar el
impacto por cada kilogramo de peso. Se calculará un coeficiente (impacto / peso) para ordenar los materiales
en orden decreciente. Después, se iterará sobre los materiales ordenados agregándolos al maletín siempre que
el peso disponible sea suficiente. Así nos aseguramos de dar prioridad a los elementos con mayor eficiencia.
"""

def ejecutar():
    print("--- CASO 3: Maletín del Agente de Ventas ---")
    
    # 1. Crear estructura de datos con materiales
    materiales = [
        {'nombre': 'Laptop', 'peso': 2, 'impacto': 90},
        {'nombre': 'Catálogo impreso', 'peso': 1.5, 'impacto': 60},
        {'nombre': 'Muestras de producto A', 'peso': 1, 'impacto': 85},
        {'nombre': 'Muestras de producto B', 'peso': 1.2, 'impacto': 70},
        {'nombre': 'Tablet', 'peso': 0.8, 'impacto': 75},
        {'nombre': 'Folletos', 'peso': 0.5, 'impacto': 40},
        {'nombre': 'Proyector portátil', 'peso': 1.5, 'impacto': 80},
        {'nombre': 'Cables y cargadores', 'peso': 0.7, 'impacto': 55}
    ]

    # 2. Calcular ratio impacto/peso
    for m in materiales:
        m['ratio'] = m['impacto'] / m['peso']

    # 3. Ordenar de mayor a menor ratio
    materiales_ordenados = sorted(materiales, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar variables
    peso_disponible = 7
    impacto_total = 0
    materiales_seleccionados = []
    peso_usado = 0

    # 5. Seleccionar greedy
    for m in materiales_ordenados:
        if m['peso'] <= peso_disponible:
            materiales_seleccionados.append(m['nombre'])
            peso_disponible -= m['peso']
            peso_usado += m['peso']
            impacto_total += m['impacto']

    # 6. Mostrar resultados
    print("Materiales seleccionados:")
    for item in materiales_seleccionados:
        print(f" - {item}")
    print(f"\nPeso total en maletín: {peso_usado:.2f} kg (Capacidad: 7 kg)")
    print(f"Impacto total estimado: {impacto_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
