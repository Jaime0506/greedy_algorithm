"""
CASO 8: Selección de Cursos en una Plataforma Educativa

Contexto del problema:
Un estudiante universitario tiene un semestre con 40 créditos disponibles. Una plataforma de educación en línea
ofrece 10 cursos, cada uno con sus créditos y un puntaje de empleabilidad que mejora el perfil del estudiante. El
algoritmo debe ayudarle a elegir los mejores cursos para maximizar su empleabilidad.

Explicación de la resolución:
El objetivo es aprovechar los 40 créditos maximizando el retorno en términos de perfil profesional (empleabilidad). 
Se divide el puntaje de empleabilidad de cada curso entre su costo en créditos para obtener una tasa de 
"empleabilidad por crédito". Los cursos se ordenan en base a esta tasa de forma descendente y el estudiante los 
matricula en ese orden hasta que los créditos del curso superen los créditos que aún le sobran en el semestre.
"""

def ejecutar():
    print("--- CASO 8: Selección de Cursos en una Plataforma Educativa ---")
    
    # 1. Crear lista de cursos
    cursos = [
        {'nombre': 'Python para Data Science', 'creditos': 5, 'empleabilidad': 95},
        {'nombre': 'Machine Learning', 'creditos': 8, 'empleabilidad': 100},
        {'nombre': 'SQL Avanzado', 'creditos': 3, 'empleabilidad': 85},
        {'nombre': 'Cloud Computing', 'creditos': 6, 'empleabilidad': 90},
        {'nombre': 'Ciberseguridad', 'creditos': 7, 'empleabilidad': 88},
        {'nombre': 'React.js', 'creditos': 4, 'empleabilidad': 80},
        {'nombre': 'DevOps', 'creditos': 5, 'empleabilidad': 87},
        {'nombre': 'Tableau', 'creditos': 3, 'empleabilidad': 72},
        {'nombre': 'Inglés de negocios', 'creditos': 4, 'empleabilidad': 78},
        {'nombre': 'Gestión de proyectos', 'creditos': 6, 'empleabilidad': 82}
    ]

    # 2. Calcular ratio
    for c in cursos:
        c['ratio'] = c['empleabilidad'] / c['creditos']

    # 3. Ordenar
    cursos_ordenados = sorted(cursos, key=lambda x: x['ratio'], reverse=True)

    # 4. Inicializar 
    creditos_restantes = 40
    creditos_utilizados = 0
    puntaje_alcanzado = 0
    plan_academico = []

    # 5. Agregar cursos
    for c in cursos_ordenados:
        if c['creditos'] <= creditos_restantes:
            plan_academico.append(c['nombre'])
            creditos_restantes -= c['creditos']
            creditos_utilizados += c['creditos']
            puntaje_alcanzado += c['empleabilidad']

    # 6. Mostrar plan
    print("Plan académico seleccionado:")
    for curso in plan_academico:
        print(f" - {curso}")
    print(f"\nCréditos utilizados: {creditos_utilizados} (Límite: 40)")
    print(f"Puntaje de empleabilidad alcanzado: {puntaje_alcanzado}")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    ejecutar()
