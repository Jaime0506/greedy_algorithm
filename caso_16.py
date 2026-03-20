"""
CASO 16: Programación de Charlas en una Conferencia

Contexto del problema:
El organizador de una conferencia tecnológica tiene 8 horas disponibles en el auditorio principal. Hay 10 charlas
propuestas, cada una con su duración y un puntaje de relevancia votado por los asistentes. Debe construir el
programa del día maximizando el puntaje de relevancia total.

Explicación de la resolución:
Calculamos la densidad de relevancia de cada charla dividiendo el puntaje obtenido por la duración en horas de 
la ponencia. Posteriormente clasificamos las opciones de mayor a menor según este valor. El organizador agendará 
estas charlas de forma secuencial en el auditorio, siempre y cuando la duración de la exposición elegida no exceda 
el tiempo que le queda a la jornada.
"""

def ejecutar():
    print("--- CASO 16: Programación de Charlas en una Conferencia ---")
    
    # 1. Definir las charlas
    charlas = [
        {'id': 'Charla A', 'horas': 1, 'relevancia': 80},
        {'id': 'Charla B', 'horas': 2, 'relevancia': 95},
        {'id': 'Charla C', 'horas': 0.5, 'relevancia': 60},
        {'id': 'Charla D', 'horas': 1.5, 'relevancia': 88},
        {'id': 'Charla E', 'horas': 2, 'relevancia': 90},
        {'id': 'Charla F', 'horas': 1, 'relevancia': 75},
        {'id': 'Charla G', 'horas': 0.5, 'relevancia': 70},
        {'id': 'Charla H', 'horas': 1, 'relevancia': 82},
        {'id': 'Charla I', 'horas': 1.5, 'relevancia': 78},
        {'id': 'Charla J', 'horas': 2, 'relevancia': 85}
    ]

    # 2. Calcular ratio
    for c in charlas:
        c['ratio'] = c['relevancia'] / c['horas']

    # 3. Ordenar
    charlas_ordenadas = sorted(charlas, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    horas_disponibles = 8.0
    horas_usadas = 0
    puntaje_total = 0
    programa = []

    # 5. Agregar charlas
    for c in charlas_ordenadas:
        if c['horas'] <= horas_disponibles:
            programa.append(c['id'])
            horas_disponibles -= c['horas']
            horas_usadas += c['horas']
            puntaje_total += c['relevancia']

    # 6. Imprimir programa
    print("Programa de la conferencia:")
    for p in programa:
        print(f" - {p}")
    print(f"\nHoras usadas: {horas_usadas}h (Disponibles: 8h)")
    print(f"Puntaje total de relevancia: {puntaje_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
