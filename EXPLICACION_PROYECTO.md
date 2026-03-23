# Explicacion del proyecto - Gestion de estudiantes

## Objetivo
Este proyecto permite administrar estudiantes desde consola (CMD) con un menu simple. Las opciones son:
- Registrar estudiante.
- Buscar estudiante por documento.
- Listar todos los estudiantes.
- Salir.

## Estructura de archivos
- `clases.py`: define la clase `Estudiante` (atributos y forma de mostrarlo en pantalla).
- `funciones.py`: contiene la logica del programa (registrar, buscar y listar).
- `principal.py`: muestra el menu y llama a las funciones segun la opcion elegida.

## Flujo general
1. Se ejecuta `principal.py`.
2. El programa muestra el menu en un ciclo infinito.
3. El usuario selecciona una opcion.
4. Segun la opcion, se llama a una funcion de `funciones.py`.
5. Si elige salir, se rompe el ciclo y termina el programa.

---

## Codigo comentado: clases.py

```python
class Estudiante:
    def __init__(self, documento, nombre, edad, programa):
        # Constructor: guarda los datos recibidos en atributos del objeto
        self.documento = documento
        self.nombre = nombre
        self.edad = edad
        self.programa = programa

    def __str__(self):
        # Define como se imprime el estudiante cuando usamos print(estudiante)
        return (
            f"Documento: {self.documento} | "
            f"Nombre: {self.nombre} | "
            f"Edad: {self.edad} | "
            f"Programa: {self.programa}"
        )
```

### Que hace cada parte clave

#### `__init__` (Constructor)
Recibe los parametros iniciales (documento, nombre, edad, programa) y los guarda como atributos del objeto (con `self.`). 
Se ejecuta automaticamente cuando creas una nueva instancia: `Estudiante("123", "Juan", 20, "Python")`.

#### `self.algo` (Atributos)
Representa caracteristicas unicas de cada objeto. Por ejemplo, `self.documento` guarda el documento del estudiante.
Sin `self`, seria una variable local que desapareceria al terminar la funcion.

#### `__str__` (Representacion en texto)
**Este metodo es especial en Python.** Define como se ve el objeto cuando lo imprime o lo conviertes a texto:

- **Sin `__str__`**: Si haces `print(estudiante)`, ves algo como: `<__main__.Estudiante object at 0x7f8b6f5d1f40>` (poco util).
- **Con `__str__`**: Ves el resultado legible: `Documento: 123 | Nombre: Juan | Edad: 20 | Programa: Python`.

El metodo se ejecuta **automaticamente** cuando:
```python
print(estudiante)
print(f"Info: {estudiante}")
str(estudiante)
```

En este proyecto, `__str__` devuelve una cadena con todos los datos formateados con `|` como separador, lo que hace facil leer la informacion en consola.

**Ejemplo practico:**
```python
# Crear un objeto Estudiante
juan = Estudiante("123456", "Juan Perez", 20, "Python")

# Esto llama automaticamente a __str__
print(juan)
# Salida: Documento: 123456 | Nombre: Juan Perez | Edad: 20 | Programa: Python

# Tambien funciona dentro de listas:
lista = [juan]
for estudiante in lista:
    print(estudiante)  # Usa __str__ automaticamente
```

## Codigo comentado: funciones.py

```python
from clases import Estudiante

# Lista en memoria donde se guardan los estudiantes registrados
estudiantes = []


def registrar_estudiante():
    # Captura el documento y elimina espacios al inicio/final
    documento = input("Ingrese el documento del estudiante: ").strip()

    # Valida que el documento no este vacio
    if not documento:
        print("El documento no puede estar vacio.")
        return

    # Evita registrar duplicados por documento
    if buscar_estudiante_por_documento(documento, mostrar_mensaje=False) is not None:
        print("Ya existe un estudiante con ese documento.")
        return

    nombre = input("Ingrese el nombre del estudiante: ").strip()
    if not nombre:
        print("El nombre no puede estar vacio.")
        return

    # Pide la edad hasta que sea un entero positivo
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

    # Crea el objeto Estudiante y lo guarda en la lista
    estudiante = Estudiante(documento, nombre, edad, programa)
    estudiantes.append(estudiante)
    print("Estudiante registrado correctamente.")


def buscar_estudiante_por_documento(documento=None, mostrar_mensaje=True):
    # Si no llega documento por parametro, lo pide por consola
    if documento is None:
        documento = input("Ingrese el documento a buscar: ").strip()

    # Recorre toda la lista para comparar por documento
    for estudiante in estudiantes:
        if estudiante.documento == documento:
            if mostrar_mensaje:
                print("Estudiante encontrado:")
                print(estudiante)
            return estudiante

    if mostrar_mensaje:
        print("No se encontro ningun estudiante con ese documento.")

    # Retorna None cuando no encuentra coincidencias
    return None


def listar_estudiantes():
    # Si la lista esta vacia, informa y termina
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return

    print("\nLista de estudiantes registrados:")
    # enumerate agrega numeracion automatica desde 1
    for indice, estudiante in enumerate(estudiantes, start=1):
        print(f"{indice}. {estudiante}")
```

### Que hace cada parte clave
- `estudiantes = []`: almacenamiento temporal en memoria (se pierde al cerrar el programa).
- `return`: finaliza la funcion en validaciones fallidas.
- `while True`: repite hasta que la entrada sea valida.
- `documento=None`: permite reutilizar la funcion para buscar por parametro o por teclado.

---

## Codigo comentado: principal.py

```python
from funciones import (
    registrar_estudiante,
    buscar_estudiante_por_documento,
    listar_estudiantes,
)


def mostrar_menu():
    # Imprime las opciones disponibles para el usuario
    print("\n--- MENU PRINCIPAL ---")
    print("1. Registrar estudiante")
    print("2. Buscar estudiante por documento")
    print("3. Listar todos los estudiantes")
    print("4. Salir")


def ejecutar_menu():
    # Bucle principal del programa
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        # Segun la opcion, llama la funcion correspondiente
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


# Punto de entrada: solo se ejecuta si este archivo es el principal
if __name__ == "__main__":
    ejecutar_menu()
```

### Que hace cada parte clave
- `mostrar_menu()`: separa la parte visual del menu.
- `ejecutar_menu()`: controla la interaccion del usuario.
- `if __name__ == "__main__"`: evita que el menu se ejecute al importar este archivo desde otro modulo.

---

## Como ejecutar en CMD
1. Abre la terminal en la carpeta `Clases`.
2. Ejecuta:

```bash
python principal.py
```

## Nota importante
Actualmente los datos se guardan en memoria (lista `estudiantes`).
Si cierras el programa, los registros se pierden. Para conservarlos, se puede agregar guardado en archivo (por ejemplo JSON).
