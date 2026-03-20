"""
CASO 9: Selección de Anuncios en una Campaña Publicitaria

Contexto del problema:
Una agencia de publicidad tiene un presupuesto de $20,000 para una campaña digital. Cuenta con una lista de
formatos de anuncios (video, banner, post, etc.), cada uno con su costo y el alcance esperado en miles de
personas. El objetivo es maximizar el alcance total de la campaña.

Explicación de la resolución:
Se debe elegir la mejor combinación de anuncios para maximizar el alcance con un presupuesto limitado ($20,000). 
Se crea una métrica de "rendimiento de anuncio" calculando el número de visualizaciones potenciales por cada dólar 
invertido (alcance/costo). Se ordenan los anuncios de mayor a menor rendimiento y se van incorporando a la campaña 
hasta que el presupuesto se agote, adoptando así la estrategia greedy clásica del problema de la mochila fraccionada.
"""

def ejecutar():
    print("--- CASO 9: Selección de Anuncios en una Campaña Publicitaria ---")
    
    # 1. Definir formatos
    anuncios = [
        {'formato': 'Video YouTube 30s', 'costo': 3000, 'alcance': 800},
        {'formato': 'Banner Google Ads', 'costo': 1500, 'alcance': 500},
        {'formato': 'Post patrocinado Instagram', 'costo': 2000, 'alcance': 700},
        {'formato': 'Story Instagram', 'costo': 800, 'alcance': 350},
        {'formato': 'Anuncio Facebook', 'costo': 1200, 'alcance': 450},
        {'formato': 'Email marketing', 'costo': 500, 'alcance': 200},
        {'formato': 'Influencer micro', 'costo': 2500, 'alcance': 600},
        {'formato': 'Video TikTok', 'costo': 1800, 'alcance': 900},
        {'formato': 'Google Search Ads', 'costo': 2200, 'alcance': 650},
        {'formato': 'Display programático', 'costo': 1000, 'alcance': 400}
    ]

    # 2. Calcular ratio alcance/costo
    for a in anuncios:
        a['ratio'] = a['alcance'] / a['costo']

    # 3. Ordenar de mayor a menor ratio
    anuncios_ordenados = sorted(anuncios, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    presupuesto_restante = 20000
    inversion_total = 0
    alcance_total = 0
    seleccion = []

    # 5. Seleccionar greedy
    for a in anuncios_ordenados:
        if a['costo'] <= presupuesto_restante:
            seleccion.append(a['formato'])
            presupuesto_restante -= a['costo']
            inversion_total += a['costo']
            alcance_total += a['alcance']

    # 6. Mostrar combinación
    print("Combinación de anuncios seleccionada:")
    for s in seleccion:
        print(f" - {s}")
    print(f"\nInversión total: ${inversion_total:,} de $20,000")
    print(f"Alcance total estimado: {alcance_total}k personas")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
