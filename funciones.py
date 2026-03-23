from clases import Estudiante

estudiantes = []


def registrar_estudiante():
    documento = input("Ingrese el documento del estudiante: ").strip()

    if not documento:
        print("El documento no puede estar vacio.")
        return

    if buscar_estudiante_por_documento(documento, mostrar_mensaje=False) is not None:
        print("Ya existe un estudiante con ese documento.")
        return

    nombre = input("Ingrese el nombre del estudiante: ").strip()

    if not nombre:
        print("El nombre no puede estar vacio.")
        return

    while True:
        edad_texto = input("Ingrese la edad del estudiante: ").strip()
        if edad_texto.isdigit():
            edad = int(edad_texto)
            break
        print("Edad invalida. Ingrese un numero entero positivo.")

    programa = input("Ingrese el programa de formacion: ").strip()

    if not programa:
        print("El programa no puede estar vacio.")
        return

    estudiante = Estudiante(documento, nombre, edad, programa)
    estudiantes.append(estudiante)
    print("Estudiante registrado correctamente.")


def buscar_estudiante_por_documento(documento=None, mostrar_mensaje=True):
    if documento is None:
        documento = input("Ingrese el documento a buscar: ").strip()

    for estudiante in estudiantes:
        if estudiante.documento == documento:
            if mostrar_mensaje:
                print("Estudiante encontrado:")
                print(estudiante)
            return estudiante

    if mostrar_mensaje:
        print("No se encontro ningun estudiante con ese documento.")

    return None


def listar_estudiantes():
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return

    print("\nLista de estudiantes registrados:")
    for indice, estudiante in enumerate(estudiantes, start=1):
        print(f"{indice}. {estudiante}")
