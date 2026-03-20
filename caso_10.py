"""
CASO 10: Equipaje para Vuelo Internacional

Contexto del problema:
Un viajero frecuente tiene permitido llevar exactamente 23 kg en su maleta de bodega en un vuelo internacional.
Tiene 12 artículos para empacar, cada uno con su peso y un puntaje de necesidad para el viaje (del 1 al 100).
Debe empacar de forma inteligente para llevar lo más esencial sin exceder el peso.

Explicación de la resolución:
Se evalúa la utilidad relativa de los elementos, dada por el puntaje de necesidad dividido por el peso del artículo. 
Esta valoración (ratio necesidad/peso) asegura que prioricemos objetos de alta necesidad que ocupen poco espacio. 
Tras ordenar los objetos de manera decreciente según el ratio, el algoritmo voraz inserta sucesivamente los artículos en 
el equipaje mientras su peso adicionado no rebase los 23 kg.
"""

def ejecutar():
    print("--- CASO 10: Equipaje para Vuelo Internacional ---")
    
    # 1. Crear lista de artículos
    articulos = [
        {'nombre': 'Ropa formal', 'peso': 3, 'necesidad': 80},
        {'nombre': 'Ropa casual', 'peso': 2, 'necesidad': 70},
        {'nombre': 'Zapatos de vestir', 'peso': 1.5, 'necesidad': 65},
        {'nombre': 'Tenis', 'peso': 1, 'necesidad': 60},
        {'nombre': 'Medicamentos', 'peso': 0.5, 'necesidad': 99},
        {'nombre': 'Adaptador eléctrico', 'peso': 0.3, 'necesidad': 85},
        {'nombre': 'Neceser', 'peso': 1.2, 'necesidad': 75},
        {'nombre': 'Libros', 'peso': 2, 'necesidad': 30},
        {'nombre': 'Laptop', 'peso': 2, 'necesidad': 95},
        {'nombre': 'Cables', 'peso': 0.5, 'necesidad': 70},
        {'nombre': 'Cámara fotográfica', 'peso': 1.5, 'necesidad': 55},
        {'nombre': 'Snacks', 'peso': 1, 'necesidad': 40}
    ]

    # 2. Calcular ratio necesidad/peso
    for a in articulos:
        a['ratio'] = a['necesidad'] / a['peso']

    # 3. Ordenar de mayor a menor ratio
    articulos_ordenados = sorted(articulos, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    peso_usado = 0
    limite = 23
    necesidad_total = 0
    empacados = []

    # 5. Seleccionar artículos
    for a in articulos_ordenados:
        if peso_usado + a['peso'] <= limite:
            empacados.append(a['nombre'])
            peso_usado += a['peso']
            necesidad_total += a['necesidad']

    # 6. Mostrar lista
    print("Artículos empacados:")
    for e in empacados:
        print(f" - {e}")
    print(f"\nPeso total: {peso_usado:.2f} kg (Límite: {limite} kg)")
    print(f"Puntaje de necesidad total: {necesidad_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
