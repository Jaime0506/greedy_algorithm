"""
CASO 11: Selección de Inversiones en una Cartera

Contexto del problema:
Un inversor dispone de $100,000 para invertir. Tiene 9 opciones de inversión disponibles, cada una con un
monto mínimo requerido y un retorno anual esperado en porcentaje. Quiere distribuir su capital de forma que el
retorno total sea máximo.

Explicación de la resolución:
Calculamos la ganancia neta absoluta estimada para cada opción de inversión multiplicando el monto mínimo por el
retorno anual (%). Luego calculamos la eficiencia de inversión dividiendo ese retorno absoluto entre la cantidad 
requerida para invertir. Los iteramos en orden descendente y los seleccionamos uno por uno, validando siempre que
nuestro saldo restante cubra el monto requerido por la inversión en turno.
"""

def ejecutar():
    print("--- CASO 11: Selección de Inversiones en una Cartera ---")
    
    # 1. Definir inversión con monto requerido y retorno
    inversiones = [
        {'nombre': 'Acciones Tech', 'monto': 15000, 'retorno_pct': 18},
        {'nombre': 'Bonos del Estado', 'monto': 10000, 'retorno_pct': 5},
        {'nombre': 'Fondo de índices', 'monto': 8000, 'retorno_pct': 12},
        {'nombre': 'ETF Internacional', 'monto': 12000, 'retorno_pct': 14},
        {'nombre': 'Inmobiliario REIT', 'monto': 20000, 'retorno_pct': 10},
        {'nombre': 'Criptomonedas', 'monto': 5000, 'retorno_pct': 35},
        {'nombre': 'Commodities', 'monto': 7000, 'retorno_pct': 8},
        {'nombre': 'Startup seed', 'monto': 10000, 'retorno_pct': 40},
        {'nombre': 'Acciones dividendos', 'monto': 9000, 'retorno_pct': 9}
    ]

    # 2 & 3. Calcular retorno absoluto y ratio
    for i in inversiones:
        i['retorno_abs'] = i['monto'] * i['retorno_pct'] / 100
        i['ratio'] = i['retorno_abs'] / i['monto']

    # 4. Ordenar de mayor a menor ratio
    inversiones_ordenadas = sorted(inversiones, key=lambda x: x['ratio'], reverse=True)

    # 5. Invertir
    capital_restante = 100000
    cartera = []
    capital_invertido = 0
    retorno_total = 0

    for i in inversiones_ordenadas:
        if i['monto'] <= capital_restante:
            cartera.append(i['nombre'])
            capital_restante -= i['monto']
            capital_invertido += i['monto']
            retorno_total += i['retorno_abs']

    # 6. Mostrar cartera final
    print("Cartera final:")
    for c in cartera:
        print(f" - {c}")
    print(f"\nCapital invertido: ${capital_invertido:,} de $100,000")
    print(f"Retorno total esperado: ${retorno_total:,.2f}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
