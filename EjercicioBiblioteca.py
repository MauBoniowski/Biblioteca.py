Libros_Max = 20

def cargar_titulos(titulos, ejemplares, cantidad_libros):
    print("Carga de titulos (max. 20)")
    while cantidad_libros < Libros_Max:
        titulo = input("Ingrese el titulo del libro (o ENTER para terminar): ")
        if titulo == "":
            break
        cantidad = int(input("Ingrese la cantidad de ejemplares: "))
        titulos[cantidad_libros] = titulo
        ejemplares[cantidad_libros] = cantidad
        cantidad_libros += 1
    return cantidad_libros

def mostrar_catalogo(titulos, ejemplares, cantidad_libros):
    if cantidad_libros == 0:
        print("El catalogo esta vacio.")
    else: 
        print("Catalogo de la biblioteca:")
        for i in range(cantidad_libros):
            print(f"{i+1}. {titulos[i]} - {ejemplares[i]} ejemplares.")

def consultar_disponibilidad(titulos, ejemplares, cantidad_libros):
    titulo = input("Ingrese el Titulo a consultar: ")
    for i in range(cantidad_libros):
        if titulos[i] == titulo:
            print(f"{titulo} tiene {ejemplares[i]} copias disponibles.")
            return
    print(f"El libro {titulo} no esta en el catalogo.")



def listar_agotados(titulos, ejemplares, cantidad_libros):
    print("Libros Agotados.")
    agotados = False
    for i in range(cantidad_libros):
        if ejemplares[i] == 0:
            print(f"{titulos[i]} AGOTADO.")
            agotados = True
    if not agotados:
        print("No hay libros agotados.")

def agregar_titulo(titulos, ejemplares, cantidad_libros):
    if cantidad_libros >= Libros_Max:
        print("No se pueden agregar mas libros (max. 20).")
    else:
        titulo = input("Ingrese el nuevo titulo: ")
        cantidad = int(input("Ingrese la cantidad de ejemplares: "))
        titulos[cantidad_libros] = titulo
        ejemplares[cantidad_libros] = cantidad
        cantidad_libros += 1
        print(f"Libro {titulo} agregado con {cantidad} ejemplares.")
    return cantidad_libros

def actualizar_ejemplares(titulos, ejemplares, cantidad_libros):
    titulo = input("Ingrese el titulo a actualizar: ")
    for i in range(cantidad_libros):
        if titulos[i] == titulo:
            print(f"Ejemplares actuales de {titulo}: {ejemplares[i]} copias.")
            cambio = int(input("Ingrese el cambio de ejemplares (+ para devolucion, - para prestamo): "))
            ejemplares[i] += cambio
            if ejemplares[i] < 0:
                ejemplares[i] = 0
            print(f"Nuevo total de {titulo}: {ejemplares[i]} copias.")
            return
    print(f"El libro {titulo} no esta en el catalogo.")


def menu():
    titulos = [""] * Libros_Max
    ejemplares = [0] * Libros_Max
    cantidad_libros = 0

    while True:
        print("Menu Biblioteca:")
        print("1. Cargar Titulo y Ejemplares.")
        print("2. Mostrar Catalogo Completo.")
        print("3. Consultar Disponibilidad.")
        print("4. Listar Titulos Agotados .")
        print("5. Agregar un nuevo Titulo.")
        print("6. Actualizar ejemplares (prestamo / devolucion).")
        print("7. Salir.")

        opcion = input("Elija una opcion: ")
        if opcion == "1":
            cantidad_libros = cargar_titulos(titulos, ejemplares, cantidad_libros)
        elif opcion == "2":
            mostrar_catalogo(titulos, ejemplares, cantidad_libros)
        elif opcion == "3":
            consultar_disponibilidad(titulos, ejemplares, cantidad_libros)
        elif opcion == "4":
            listar_agotados(titulos, ejemplares, cantidad_libros)
        elif opcion == "5":
            cantidad_libros = agregar_titulo(titulos, ejemplares, cantidad_libros)
        elif opcion == "6":
            actualizar_ejemplares(titulos, ejemplares, cantidad_libros)
        elif opcion == "7":
            print("Saliendo del sistema.")
            break
        else:
            print("Opcion no valida. Intente nuevamente.")


