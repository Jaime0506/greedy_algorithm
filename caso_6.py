"""
CASO 6: Planificación de Menú Nutricional

Contexto del problema:
Un nutricionista debe preparar el menú semanal de un atleta. El atleta puede consumir máximo 14,000 calorías
en la semana. Hay una lista de alimentos candidatos, cada uno con su aporte calórico y su puntaje nutricional
(vitaminas, proteínas, minerales). El objetivo es maximizar el puntaje nutricional sin superar el límite calórico.

Explicación de la resolución:
Para hallar una buena aproximación al menú óptimo, calculamos el rendimiento nutritivo de cada alimento: su
puntaje nutricional dividido por su cantidad de calorías. Luego ordenamos los alimentos de forma descendente 
por este ratio. El algoritmo greedy procederá a seleccionar uno a uno los alimentos ordenados, sumándolos al menú, 
siempre y cuando la suma de sus calorías no exceda el límite semanal de 14,000 calorías impuestas.
"""

def ejecutar():
    print("--- CASO 6: Planificación de Menú Nutricional ---")
    
    # 1. Crear lista de alimentos
    alimentos = [
        {'nombre': 'Pollo a la plancha', 'calorias': 1200, 'nutricion': 90},
        {'nombre': 'Arroz integral', 'calorias': 900, 'nutricion': 70},
        {'nombre': 'Brócoli al vapor', 'calorias': 300, 'nutricion': 95},
        {'nombre': 'Salmón', 'calorias': 1500, 'nutricion': 98},
        {'nombre': 'Huevos revueltos', 'calorias': 600, 'nutricion': 85},
        {'nombre': 'Lentejas', 'calorias': 800, 'nutricion': 88},
        {'nombre': 'Avena', 'calorias': 500, 'nutricion': 80},
        {'nombre': 'Almendras', 'calorias': 700, 'nutricion': 75},
        {'nombre': 'Espinaca', 'calorias': 200, 'nutricion': 92},
        {'nombre': 'Batata', 'calorias': 400, 'nutricion': 78}
    ]

    # 2. Calcular ratio nutrición/caloría
    for a in alimentos:
        a['ratio'] = a['nutricion'] / a['calorias']

    # 3. Ordenar de mayor a menor ratio
    alimentos_ordenados = sorted(alimentos, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar variables
    limite = 14000
    calorias_consumidas = 0
    puntaje_nutricional = 0
    menu = []

    # 5. Seleccionar alimentos greedy
    for a in alimentos_ordenados:
        if calorias_consumidas + a['calorias'] <= limite:
            menu.append(a['nombre'])
            calorias_consumidas += a['calorias']
            puntaje_nutricional += a['nutricion']

    # 6. Mostrar el menú
    print("Menú seleccionado:")
    for m in menu:
        print(f" - {m}")
    print(f"\nCalorías totales: {calorias_consumidas} (Límite: {limite})")
    print(f"Puntaje nutricional total: {puntaje_nutricional}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
