print("\n=== EJERCICIO 1 ===")

notas = [7, 5, 9, 10, 4, 6, 8, 3, 9, 5]

print("Lista completa:", notas)
promedio = sum(notas) / len(notas)
print("Promedio:", promedio)
print("Nota más alta:", max(notas))
print("Nota más baja:", min(notas))


# ------------------------------

print("\n=== EJERCICIO 2 ===")

productos = []

for i in range(5):
    prod = input(f"Ingrese el producto {i+1}: ")
    productos.append(prod)

print("\nLista ordenada alfabéticamente:", sorted(productos))

actualizar = input("\n¿Desea actualizar un producto? (s/n): ").lower()

if actualizar == "s":
    viejo = input("Producto a reemplazar: ")
    nuevo = input("Nuevo producto: ")

    if viejo in productos:
        pos = productos.index(viejo)
        productos[pos] = nuevo
        print("Lista actualizada:", productos)
    else:
        print("Ese producto no existe en la lista.")


# ------------------------------

print("\n=== EJERCICIO 3 ===")

import random

numeros = [random.randint(1, 100) for _ in range(15)]
print("Lista completa:", numeros)

pares = [n for n in numeros if n % 2 == 0]
impares = [n for n in numeros if n % 2 != 0]

print("Pares:", pares)
print("Impares:", impares)

print("Cantidad de pares:", len(pares))
print("Cantidad de impares:", len(impares))


# ------------------------------

print("\n=== EJERCICIO 4 ===")

datos = [1, 3, 5, 3, 7, 1, 9, 5, 3]

sin_repetidos = list(set(datos))

print("Lista original:", datos)
print("Lista sin repetidos:", sin_repetidos)


# ------------------------------

print("\n=== EJERCICIO 5 ===")

estudiantes = ["Ana", "Luis", "Marta", "Pedro", "Sofía", "Juan", "Ema", "Rosa"]

print("Lista actual:", estudiantes)
op = input("¿Desea agregar (a) o eliminar (e) un estudiante?: ")

if op == "a":
    nuevo = input("Nombre del nuevo estudiante: ")
    estudiantes.append(nuevo)
elif op == "e":
    eliminar = input("Nombre del estudiante a eliminar: ")
    if eliminar in estudiantes:
        estudiantes.remove(eliminar)
    else:
        print("Ese estudiante no está en la lista.")

print("Lista actualizada:", estudiantes)


# ------------------------------

print("\n=== EJERCICIO 6 ===")

lista = [1, 2, 3, 4, 5, 6, 7]

# rotar a la derecha
ultimo = lista[-1]
lista_rotada = [ultimo] + lista[:-1]

print("Lista original:", lista)
print("Lista rotada:", lista_rotada)


# ------------------------------

print("\n=== EJERCICIO 7 ===")

clima = [
    [12, 25],
    [14, 28],
    [10, 22],
    [11, 27],
    [13, 30],
    [15, 29],
    [9, 21]
]

minimas = [fila[0] for fila in clima]
maximas = [fila[1] for fila in clima]

print("Promedio mínimas:", sum(minimas) / 7)
print("Promedio máximas:", sum(maximas) / 7)

amplitudes = [(fila[1] - fila[0]) for fila in clima]
print("Mayor amplitud térmica:", max(amplitudes))


# ------------------------------

print("\n=== EJERCICIO 8 ===")

notas = [
    [7, 8, 6],
    [9, 5, 7],
    [6, 6, 8],
    [10, 9, 9],
    [4, 7, 6]
]

print("Promedio por estudiante:")
for i, fila in enumerate(notas):
    print(f"Estudiante {i+1}: {sum(fila)/3}")

print("\nPromedio por materia:")
for col in range(3):
    materia = [notas[fila][col] for fila in range(5)]
    print(f"Materia {col+1}: {sum(materia)/5}")


# ------------------------------

print("\n=== EJERCICIO 9 ===")

tablero = [["-" for _ in range(3)] for _ in range(3)]

def mostrar_tablero():
    for fila in tablero:
        print(fila)

mostrar_tablero()

for turno in range(9):
    fila = int(input("Fila (0-2): "))
    col = int(input("Columna (0-2): "))
    ficha = input("Ingrese X u O: ").upper()

    if tablero[fila][col] == "-":
        tablero[fila][col] = ficha
    else:
        print("Casilla ocupada, turno perdido.")

    mostrar_tablero()


# ------------------------------

print("\n=== EJERCICIO 10 ===")

ventas = [
    [5, 3, 4, 6, 2, 4, 3],
    [7, 6, 5, 8, 7, 6, 5],
    [2, 3, 1, 2, 4, 3, 1],
    [9, 8, 7, 6, 8, 9, 7]
]

totales = []
print("Total por producto:")
for i in range(4):
    total = sum(ventas[i])
    totales.append(total)
    print(f"Producto {i+1}: {total}")

dia_total = [sum(ventas[fila][col] for fila in range(4)) for col in range(7)]
print("\nDía con mayores ventas:", dia_total.index(max(dia_total)) + 1)

print("Producto más vendido:", totales.index(max(totales)) + 1)
