"""
CASO 17: Selección de Apps para Teléfono con Almacenamiento Limitado

Contexto del problema:
Un usuario tiene un teléfono con solo 32 GB de almacenamiento libre. Quiere instalar aplicaciones de una lista
de 11 apps, cada una con su tamaño y un puntaje de utilidad personal (del 1 al 10). El algoritmo greedy debe
ayudarle a elegir qué apps instalar para maximizar su utilidad.

Explicación de la resolución:
La meta es maximizar el puntaje de utilidad que rinde la capacidad del teléfono. Extraemos el ratio de "utilidad
por GB" de cada app y se agrupan ordenadas decrecientemente con base a este número. De igual modo que un problema de 
la mochila convencional, rellenaremos la memoria descargando las aplicaciones en orden de eficiencia, verificando 
previamente no rebasar el límite de almacenamiento total de 32 GB del sistema.
"""

def ejecutar():
    print("--- CASO 17: Selección de Apps para Teléfono con Almacenamiento Limitado ---")
    
    # 1. Crear lista de apps
    apps = [
        {'nombre': 'WhatsApp', 'tamano': 0.2, 'utilidad': 9},
        {'nombre': 'Netflix', 'tamano': 0.5, 'utilidad': 8},
        {'nombre': 'Spotify', 'tamano': 0.3, 'utilidad': 8},
        {'nombre': 'Google Maps', 'tamano': 0.4, 'utilidad': 9},
        {'nombre': 'Juego 3D A', 'tamano': 4.0, 'utilidad': 5},
        {'nombre': 'Juego 3D B', 'tamano': 6.0, 'utilidad': 6},
        {'nombre': 'Banco móvil', 'tamano': 0.1, 'utilidad': 10},
        {'nombre': 'Editor de fotos', 'tamano': 1.2, 'utilidad': 7},
        {'nombre': 'Noticias', 'tamano': 0.2, 'utilidad': 6},
        {'nombre': 'Fitness tracker', 'tamano': 0.3, 'utilidad': 7},
        {'nombre': 'Juego casual', 'tamano': 2.0, 'utilidad': 4}
    ]

    # 2. Calcular ratio utilidad/tamaño
    for a in apps:
        a['ratio'] = a['utilidad'] / a['tamano']

    # 3. Ordenar
    apps_ordenadas = sorted(apps, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    almacenamiento_disponible = 32.0
    espacio_ocupado = 0
    utilidad_total = 0
    instaladas = []

    # 5. Instalar apps greedy
    for a in apps_ordenadas:
        if a['tamano'] <= almacenamiento_disponible:
            instaladas.append(a['nombre'])
            almacenamiento_disponible -= a['tamano']
            espacio_ocupado += a['tamano']
            utilidad_total += a['utilidad']

    # 6. Mostrar apps instaladas
    print("Aplicaciones instaladas:")
    for ins in instaladas:
        print(f" - {ins}")
    print(f"\nEspacio ocupado: {espacio_ocupado:.2f} GB (Límite: 32 GB)")
    print(f"Utilidad total alcanzada: {utilidad_total}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
