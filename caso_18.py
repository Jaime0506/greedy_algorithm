"""
CASO 18: Carga de Misión Espacial

Contexto del problema:
Una agencia espacial debe planificar la carga de un cohete que puede llevar como máximo 500 kg de
equipamiento científico. Hay 8 instrumentos propuestos por los científicos, cada uno con su peso y su valor
científico (puntaje asignado por el comité de investigación). La misión debe maximizar el valor científico dentro
del límite de peso.

Explicación de la resolución:
La resolución consta de catalogar cada uno de los instrumentos por su valor aportado por kilogramo que ocupan
en la nave. A continuación se sitúan descriptivamente de mayor a menor aportación, y se empiezan a integrar a
los preparativos de la misión aquellos insumos con mayor calificación que físicamente sigan cabiendo dentro 
de las restricciones de la carga útil del cohete.
"""

def ejecutar():
    print("--- CASO 18: Carga de Misión Espacial ---")
    
    # 1. Definir instrumentos
    instrumentos = [
        {'nombre': 'Telescopio infrarrojo', 'peso': 80, 'valor': 90},
        {'nombre': 'Sonda de suelo', 'peso': 60, 'valor': 85},
        {'nombre': 'Cámara espectral', 'peso': 40, 'valor': 95},
        {'nombre': 'Analizador atmosférico', 'peso': 70, 'valor': 88},
        {'nombre': 'GPS de alta precisión', 'peso': 20, 'valor': 78},
        {'nombre': 'Sistema de comunicación', 'peso': 100, 'valor': 70},
        {'nombre': 'Panel solar extra', 'peso': 150, 'valor': 60},
        {'nombre': 'Brazo robótico', 'peso': 110, 'valor': 92}
    ]

    # 2. Calcular ratio valor/peso
    for i in instrumentos:
        i['ratio'] = i['valor'] / i['peso']

    # 3. Ordenar
    instrumentos_ordenados = sorted(instrumentos, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    peso_disponible = 500
    peso_total = 0
    valor_mision = 0
    manifiesto = []

    # 5. Seleccionar instrumentos
    for i in instrumentos_ordenados:
        if i['peso'] <= peso_disponible:
            manifiesto.append(i['nombre'])
            peso_disponible -= i['peso']
            peso_total += i['peso']
            valor_mision += i['valor']

    # 6. Mostrar manifiesto
    print("Manifiesto de carga del cohete:")
    for m in manifiesto:
        print(f" - {m}")
    print(f"\nPeso total: {peso_total} kg (Capacidad: 500 kg)")
    print(f"Valor científico de la misión: {valor_mision}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
