"""
CASO 1: Mochila del Explorador de Selva

Contexto del problema:
Un explorador debe adentrarse en la selva amazónica durante 5 días. Tiene una mochila con capacidad máxima
de 15 kg. Dispone de una lista de objetos de supervivencia, cada uno con un peso específico y un valor de
utilidad (del 1 al 100) que determina qué tan esencial es para la supervivencia. El objetivo es maximizar el valor
total de utilidad sin exceder el límite de peso.

Explicación de la resolución:
Para resolver este problema de optimización, se utiliza un algoritmo goloso (greedy) basado en la relación 
utilidad/peso de cada objeto. La idea es siempre elegir primero el objeto que aporte mayor utilidad por 
cada kilogramo de peso. Por lo tanto, se calculará el ratio para cada objeto y se ordenará la lista de 
manera descendente según este valor. A continuación, se iterará sobre los objetos ordenados, añadiéndolos a la 
mochila si el peso del objeto más el peso actual acumulado no supera la capacidad máxima (15 kg).
"""

def ejecutar():
    print("--- CASO 1: Mochila del Explorador de Selva ---")
    
    # 1. Representar cada objeto como un diccionario
    # 2. Crear una lista con todos los objetos disponibles
    objetos = [
        {'nombre': 'Tienda de campaña', 'peso': 4, 'utilidad': 80},
        {'nombre': 'Botiquín', 'peso': 2, 'utilidad': 90},
        {'nombre': 'Brújula', 'peso': 0.5, 'utilidad': 70},
        {'nombre': 'Comida (raciones)', 'peso': 3, 'utilidad': 85},
        {'nombre': 'Machete', 'peso': 1.5, 'utilidad': 75},
        {'nombre': 'Linterna', 'peso': 1, 'utilidad': 65},
        {'nombre': 'Cuerda', 'peso': 2, 'utilidad': 60},
        {'nombre': 'Filtro de agua', 'peso': 1, 'utilidad': 95}
    ]

    # 3. Calcular la relación utilidad/peso para cada objeto
    for obj in objetos:
        obj['ratio'] = obj['utilidad'] / obj['peso']

    # 4. Ordenar la lista de mayor a menor ratio
    objetos_ordenados = sorted(objetos, key=lambda x: x['ratio'], reverse=True)

    # 5. Inicializar variables
    peso_actual = 0
    valor_total = 0
    mochila = []
    capacidad_maxima = 15

    # 6. Iterar y seleccionar greedy
    for obj in objetos_ordenados:
        if peso_actual + obj['peso'] <= capacidad_maxima:
            mochila.append(obj['nombre'])
            peso_actual += obj['peso']
            valor_total += obj['utilidad']

    # 7. Imprimir resultados
    print("Objetos seleccionados en la mochila:")
    for item in mochila:
        print(f" - {item}")
    print(f"\nPeso total usado: {peso_actual} kg (Capacidad: {capacidad_maxima} kg)")
    print(f"Valor total de utilidad obtenido: {valor_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
