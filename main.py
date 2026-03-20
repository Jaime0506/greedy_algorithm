import importlib

def main():
    while True:
        print("=== MENÚ DE ALGORITMOS GOLOSOS (GREEDY) ===")
        print("0. Salir del programa")
        print("1. CASO 1: Mochila del Explorador de Selva")
        print("2. CASO 2: Almacén de Tienda en Línea")
        print("3. CASO 3: Maletín del Agente de Ventas")
        print("4. CASO 4: Selección de Proyectos en una Empresa")
        print("5. CASO 5: Carga de un Barco Mercante")
        print("6. CASO 6: Planificación de Menú Nutricional")
        print("7. CASO 7: Maratón de Codificación — Selección de Tareas")
        print("8. CASO 8: Selección de Cursos en Plataforma Educativa")
        print("9. CASO 9: Selección de Anuncios en Campaña Publicitaria")
        print("10. CASO 10: Equipaje para Vuelo Internacional")
        print("11. CASO 11: Selección de Inversiones en una Cartera")
        print("12. CASO 12: Selección de Reparaciones en un Edificio")
        print("13. CASO 13: Carga de un Dron de Reparto")
        print("14. CASO 14: Portafolio de Fotografías para Exhibición")
        print("15. CASO 15: Asignación de Servidores en la Nube")
        print("16. CASO 16: Programación de Charlas en una Conferencia")
        print("17. CASO 17: Selección de Apps con Almacenamiento Limitado")
        print("18. CASO 18: Carga de Misión Espacial")
        print("19. CASO 19: Selección de Recetas para Catering")
        print("20. CASO 20: Juego de Rol — Inventario del Personaje")
        
        opcion = input("\nSeleccione un caso para ejecutar (0-20): ")
        
        if opcion == '0':
            print("Saliendo del programa...")
            break
            
        try:
            opcion_int = int(opcion)
            if 1 <= opcion_int <= 20:
                print("\n" + "="*70)
                modulo = importlib.import_module(f"caso_{opcion_int}")
                modulo.ejecutar()
                print("="*70 + "\n")
            else:
                print("Opción inválida. Ingrese un número entre 0 y 20.\n")
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número.\n")
        except ModuleNotFoundError:
            print(f"Error: El archivo caso_{opcion}.py no fue encontrado o no pudo importarse.\n")
        except Exception as e:
            print(f"Ocurrió un error al ejecutar el caso: {e}\n")

if __name__ == "__main__":
    main()
