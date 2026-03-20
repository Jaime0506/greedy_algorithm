"""
CASO 14: Portafolio de Fotografías para Exhibición

Contexto del problema:
Un fotógrafo profesional tiene espacio en una galería para exhibir fotos que en total no superen 50 MB de
almacenamiento para proyección digital. Tiene 10 fotografías candidatas, cada una con su tamaño en MB y un
puntaje artístico otorgado por el curador. Debe seleccionar cuáles mostrar para maximizar el impacto artístico.

Explicación de la resolución:
El parámetro clave de rentabilidad aquí es el puntaje artístico por unidad de almacenamiento (MB). Calculamos
este ratio, y a continuación, ordenamos la colección de fotos de la mejor valorada por megabyte a la peor. La
inclusión de estas fotografías se realiza vorazmente (greedy) rellenando la capacidad de 50 MB, omitiendo 
cualquier foto que sobrepase el límite remanente de memoria.
"""

def ejecutar():
    print("--- CASO 14: Portafolio de Fotografías para Exhibición ---")
    
    # 1. Definir fotografías
    fotos = [
        {'id': 'Foto F1', 'size': 8, 'puntaje': 88},
        {'id': 'Foto F2', 'size': 5, 'puntaje': 76},
        {'id': 'Foto F3', 'size': 12, 'puntaje': 95},
        {'id': 'Foto F4', 'size': 3, 'puntaje': 65},
        {'id': 'Foto F5', 'size': 7, 'puntaje': 82},
        {'id': 'Foto F6', 'size': 9, 'puntaje': 91},
        {'id': 'Foto F7', 'size': 4, 'puntaje': 70},
        {'id': 'Foto F8', 'size': 6, 'puntaje': 78},
        {'id': 'Foto F9', 'size': 10, 'puntaje': 89},
        {'id': 'Foto F10', 'size': 11, 'puntaje': 93}
    ]

    # 2. Calcular ratio puntaje/MB
    for f in fotos:
        f['ratio'] = f['puntaje'] / f['size']

    # 3. Ordenar
    fotos_ordenadas = sorted(fotos, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    espacio_disponible = 50
    espacio_usado = 0
    puntaje_total = 0
    seleccion = []

    # 5. Seleccionar fotos
    for f in fotos_ordenadas:
        if f['size'] <= espacio_disponible:
            seleccion.append(f['id'])
            espacio_disponible -= f['size']
            espacio_usado += f['size']
            puntaje_total += f['puntaje']

    # 6. Mostrar galería
    print("Selección de la galería:")
    for s in seleccion:
        print(f" - {s}")
    print(f"\nEspacio usado: {espacio_usado} MB de 50 MB")
    print(f"Puntaje artístico total: {puntaje_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
