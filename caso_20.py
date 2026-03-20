"""
CASO 20: Juego de Rol — Inventario del Personaje

Contexto del problema:
En un videojuego de rol (RPG), un personaje tiene una mochila con capacidad de 50 unidades de peso. En la
tienda del pueblo hay 12 objetos disponibles para comprar (armas, pociones, armaduras, etc.), cada uno con su
peso y su valor de poder en el juego. El jugador quiere maximizar el poder total de su inventario.

Explicación de la resolución:
El objetivo es elevar de la manera más rápida posible el daño o poder mágico que ostenta nuestro personaje,
sin acaparar celdas en el inventario. Obtenemos el coeficiente de rendimiento de cada equipamiento y se ordenan. 
Nuestra lógica voraz equipará estos ítems uno por uno, partiendo por los que posean mayor eficiencia, y 
haciéndolo mientrastanto no estemos copando el límite del peso actual del inventario (50 unidades).
"""

def ejecutar():
    print("--- CASO 20: Juego de Rol — Inventario del Personaje ---")
    
    # 1. Definir los objetos
    objetos = [
        {'nombre': 'Espada legendaria', 'peso': 10, 'poder': 95},
        {'nombre': 'Escudo de acero', 'peso': 8, 'poder': 80},
        {'nombre': 'Poción de vida', 'peso': 2, 'poder': 70},
        {'nombre': 'Arco élfico', 'peso': 5, 'poder': 88},
        {'nombre': 'Armadura de cuero', 'peso': 7, 'poder': 75},
        {'nombre': 'Bastón mágico', 'peso': 6, 'poder': 92},
        {'nombre': 'Botas velocidad', 'peso': 3, 'poder': 65},
        {'nombre': 'Casco de hierro', 'peso': 4, 'poder': 60},
        {'nombre': 'Gema de fuego', 'peso': 1, 'poder': 85},
        {'nombre': 'Mapa del tesoro', 'peso': 0.5, 'poder': 55},
        {'nombre': 'Guantes de sigilo', 'peso': 2, 'poder': 72},
        {'nombre': 'Anillo de poder', 'peso': 0.5, 'poder': 90}
    ]

    # 2. Calcular ratio poder/peso
    for o in objetos:
        o['ratio'] = o['poder'] / o['peso']

    # 3. Ordenar
    objetos_ordenados = sorted(objetos, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    capacidad_mochila = 50.0
    peso_usado = 0
    poder_total = 0
    inventario = []

    # 5. Equipar objetos greedy
    for o in objetos_ordenados:
        if o['peso'] <= capacidad_mochila:
            inventario.append(o['nombre'])
            capacidad_mochila -= o['peso']
            peso_usado += o['peso']
            poder_total += o['poder']

    # 6. Mostrar el inventario final
    print("Inventario del personaje equipado:")
    for i in inventario:
        print(f" - {i}")
    print(f"\nPeso total usado: {peso_usado:.2f} (Capacidad: 50)")
    print(f"Poder total del personaje: {poder_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
