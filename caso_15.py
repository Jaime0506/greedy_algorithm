"""
CASO 15: Asignación de Servidores en la Nube

Contexto del problema:
Un administrador de sistemas tiene un presupuesto mensual de $2,000 para contratar instancias en la nube
(AWS/GCP). Hay 7 tipos de instancias disponibles, cada una con su costo mensual y su capacidad de
procesamiento en unidades de cómputo (vCPUs). El objetivo es maximizar la capacidad de procesamiento total
contratada.

Explicación de la resolución:
Para resolver una selección en donde se pueden elegir artículos de forma repetida (unbounded knapsack concept), 
calculamos las vCPUs que obtenemos por dólar invertido. Clasificamos las instancias por este ratio de forma descendente.
En un ciclo iterativo, mientras sea posible comprar una nueva o reiterar una misma instancia altamente rentable 
bajo el presupuesto vigente, lo haremos. Cuando el tipo más rentable ya no pueda ser pagado, se pasa a la siguiente opción.
"""

def ejecutar():
    print("--- CASO 15: Asignación de Servidores en la Nube ---")
    
    # 1. Crear lista de instancias
    instancias = [
        {'nombre': 't3.micro', 'costo': 8, 'vcpus': 2},
        {'nombre': 't3.medium', 'costo': 30, 'vcpus': 4},
        {'nombre': 'c5.large', 'costo': 70, 'vcpus': 8},
        {'nombre': 'c5.xlarge', 'costo': 140, 'vcpus': 16},
        {'nombre': 'm5.large', 'costo': 80, 'vcpus': 8},
        {'nombre': 'r5.large', 'costo': 110, 'vcpus': 8},
        {'nombre': 'c5.2xlarge', 'costo': 270, 'vcpus': 32}
    ]

    # 2. Calcular ratio vCPUs/costo
    for i in instancias:
        i['ratio'] = i['vcpus'] / i['costo']

    # 3. Ordenar
    instancias_ordenadas = sorted(instancias, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    presupuesto_restante = 2000
    gasto_total = 0
    capacidad_total = 0
    contratadas = {}

    # 5. Seleccionar instancias (pueden repetirse)
    for i in instancias_ordenadas:
        # Calcular cuántas veces podemos costear la instancia con este presupuesto particular
        cantidad_posible = int(presupuesto_restante // i['costo'])
        if cantidad_posible > 0:
            contratadas[i['nombre']] = cantidad_posible
            costo_instancias = cantidad_posible * i['costo']
            
            presupuesto_restante -= costo_instancias
            gasto_total += costo_instancias
            capacidad_total += cantidad_posible * i['vcpus']

    # 6. Mostrar instancias
    print("Instancias contratadas:")
    for inst, count in contratadas.items():
        print(f" - {count} x {inst}")
    print(f"\nGasto total: ${gasto_total:,.2f} de $2,000")
    print(f"Capacidad total obtenida: {capacidad_total} vCPUs")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
