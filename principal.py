from funciones import (
    registrar_estudiante,
    buscar_estudiante_por_documento,
    listar_estudiantes,
)


def mostrar_menu():
    print("\n--- MENU PRINCIPAL ---")
    print("1. Registrar estudiante")
    print("2. Buscar estudiante por documento")
    print("3. Listar todos los estudiantes")
    print("4. Salir")


def ejecutar_menu():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            registrar_estudiante()
        elif opcion == "2":
            buscar_estudiante_por_documento()
        elif opcion == "3":
            listar_estudiantes()
        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opcion invalida. Intente nuevamente.")


if __name__ == "__main__":
    ejecutar_menu()
