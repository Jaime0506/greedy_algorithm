"""
CASO 4: Selección de Proyectos en una Empresa

Contexto del problema:
Un departamento de TI tiene un presupuesto anual de $500,000 para implementar proyectos tecnológicos. Hay 8
proyectos propuestos, cada uno con un costo y un beneficio estimado medido en puntos de valor para el
negocio. El equipo directivo quiere saber cuáles proyectos aprobar para maximizar el valor obtenido.

Explicación de la resolución:
La resolución de este problema consiste en priorizar los proyectos basándose en su "Retorno de Inversión"
aproximado o ratio de valor generado por cada dólar de costo. Se calculará el ratio (valor / costo) para
cada proyecto y se ordenarán descendentemente. Posteriormente, se irán aprobando los proyectos que encajen
dentro del presupuesto restante, garantizando la mayor cantidad de puntos de negocio posible con el dinero
disponible.
"""

def ejecutar():
    print("--- CASO 4: Selección de Proyectos en una Empresa ---")
    
    # 1. Representar proyectos con nombre, costo y valor
    proyectos = [
        {'nombre': 'Proyecto ERP', 'costo': 120000, 'valor': 200},
        {'nombre': 'Proyecto CRM', 'costo': 80000, 'valor': 170},
        {'nombre': 'Proyecto BI', 'costo': 60000, 'valor': 150},
        {'nombre': 'Proyecto Seguridad', 'costo': 50000, 'valor': 180},
        {'nombre': 'Proyecto App Móvil', 'costo': 90000, 'valor': 190},
        {'nombre': 'Proyecto Infraestructura', 'costo': 150000, 'valor': 160},
        {'nombre': 'Proyecto Chatbot', 'costo': 30000, 'valor': 100},
        {'nombre': 'Proyecto Automatización', 'costo': 70000, 'valor': 175}
    ]

    # 2. Calcular ratio valor/costo
    for prod in proyectos:
        prod['ratio'] = prod['valor'] / prod['costo']

    # 3. Ordenar de mayor a menor ratio
    proyectos_ordenados = sorted(proyectos, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar y recorrer
    presupuesto_disponible = 500000
    presupuesto_utilizado = 0
    valor_total = 0
    proyectos_aprobados = []

    for p in proyectos_ordenados:
        if p['costo'] <= presupuesto_disponible:
            proyectos_aprobados.append(p['nombre'])
            presupuesto_disponible -= p['costo']
            presupuesto_utilizado += p['costo']
            valor_total += p['valor']

    # 5 & 6. Mostrar plan de proyectos y ROI
    print("Plan de proyectos aprobados:")
    for proj in proyectos_aprobados:
        print(f" - {proj}")
    print(f"\nPresupuesto utilizado: ${presupuesto_utilizado:,} de $500,000")
    print(f"Valor total obtenido (ROI estimado): {valor_total} pts")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
