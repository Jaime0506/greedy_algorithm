"""
CASO 7: Maratón de Codificación — Selección de Tareas

Contexto del problema:
En una hackathon de 48 horas, un equipo de desarrolladores debe elegir qué funcionalidades implementar para
su producto. Cada funcionalidad tiene un tiempo de desarrollo estimado (en horas) y un puntaje de impacto que
los jueces valoran. El equipo dispone de exactamente 48 horas y quiere maximizar el puntaje final.

Explicación de la resolución:
La meta es obtener el mayor puntaje posible dentro del tiempo restringido. Calculamos la densidad del puntaje 
para cada tarea (puntaje dividido por horas estimadas). Clasificamos las tareas en orden decreciente basándonos en 
esta métrica. Usando la estrategia voraz, intentaremos incorporar las funcionalidades con el ratio más alto a 
nuestro plan de trabajo, siempre evitando superar las 48 horas totales disponibles.
"""

def ejecutar():
    print("--- CASO 7: Maratón de Codificación — Selección de Tareas ---")
    
    # 1. Definir funcionalidades
    funcionalidades = [
        {'nombre': 'Login con OAuth', 'horas': 6, 'puntaje': 80},
        {'nombre': 'Dashboard principal', 'horas': 10, 'puntaje': 95},
        {'nombre': 'Módulo de reportes', 'horas': 8, 'puntaje': 85},
        {'nombre': 'Notificaciones push', 'horas': 4, 'puntaje': 70},
        {'nombre': 'API REST', 'horas': 12, 'puntaje': 100},
        {'nombre': 'Diseño UX', 'horas': 5, 'puntaje': 75},
        {'nombre': 'Exportar a PDF', 'horas': 3, 'puntaje': 60},
        {'nombre': 'Modo oscuro', 'horas': 2, 'puntaje': 45},
        {'nombre': 'Tests unitarios', 'horas': 7, 'puntaje': 65},
        {'nombre': 'Deploy en la nube', 'horas': 4, 'puntaje': 78}
    ]

    # 2. Calcular ratio puntaje/hora
    for f in funcionalidades:
        f['ratio'] = f['puntaje'] / f['horas']

    # 3. Ordenar funcionalidades
    funcionalidades_ordenadas = sorted(funcionalidades, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    horas_disponibles = 48
    horas_usadas = 0
    puntaje_total = 0
    plan = []

    # 5. Seleccionar funcionalidades
    for f in funcionalidades_ordenadas:
        if f['horas'] <= horas_disponibles:
            plan.append(f['nombre'])
            horas_disponibles -= f['horas']
            horas_usadas += f['horas']
            puntaje_total += f['puntaje']

    # 6. Reportar plan
    print("Plan de desarrollo:")
    for p in plan:
        print(f" - {p}")
    print(f"\nHoras usadas: {horas_usadas}h (Disponibles: 48h)")
    print(f"Puntaje total esperado: {puntaje_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
