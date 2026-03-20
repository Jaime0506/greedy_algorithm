"""
CASO 12: Selección de Reparaciones en un Edificio

Contexto del problema:
El comité de administración de un edificio tiene un presupuesto de mantenimiento de $30,000. Hay 8
reparaciones pendientes, cada una con su costo estimado y una prioridad medida en puntos de urgencia (del 1 al
100). El comité debe decidir cuáles reparaciones realizar este trimestre para maximizar la urgencia atendida.

Explicación de la resolución:
El enfoque más eficiente para arreglar lo más urgente de manera económica es valorar cada reparación evaluando la
urgencia solucionada por cada dólar gastado (ratio urgencia/costo). Las tareas se ordenan descendentemente según 
este ratio. Al operar bajo el principio greedy, aprobamos la primera reparación disponible con mayor rendimiento que
aún entre dentro de los fondos remanentes del presupuesto.
"""

def ejecutar():
    print("--- CASO 12: Selección de Reparaciones en un Edificio ---")
    
    # 1. Crear lista de reparaciones
    reparaciones = [
        {'nombre': 'Techo con goteras', 'costo': 8000, 'urgencia': 95},
        {'nombre': 'Ascensor', 'costo': 12000, 'urgencia': 90},
        {'nombre': 'Pintura fachada', 'costo': 5000, 'urgencia': 40},
        {'nombre': 'Bomba de agua', 'costo': 4000, 'urgencia': 85},
        {'nombre': 'Sistema eléctrico', 'costo': 7000, 'urgencia': 88},
        {'nombre': 'Jardines', 'costo': 2000, 'urgencia': 30},
        {'nombre': 'Salón comunal', 'costo': 3500, 'urgencia': 50},
        {'nombre': 'Parqueadero', 'costo': 6000, 'urgencia': 60}
    ]

    # 2. Calcular ratio urgencia/costo
    for r in reparaciones:
        r['ratio'] = r['urgencia'] / r['costo']

    # 3. Ordenar
    reparaciones_ordenadas = sorted(reparaciones, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    presupuesto_disponible = 30000
    plan_mantenimiento = []
    gasto_total = 0
    urgencia_total = 0

    # 5. Seleccionar reparaciones
    for r in reparaciones_ordenadas:
        if r['costo'] <= presupuesto_disponible:
            plan_mantenimiento.append(r['nombre'])
            presupuesto_disponible -= r['costo']
            gasto_total += r['costo']
            urgencia_total += r['urgencia']

    # 6. Presentar plan
    print("Plan de mantenimiento:")
    for m in plan_mantenimiento:
        print(f" - {m}")
    print(f"\nGasto total: ${gasto_total:,} de $30,000")
    print(f"Urgencia total atendida: {urgencia_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
