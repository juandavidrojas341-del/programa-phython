# Juan David Rojas Peña
# Grupo: 213022_486
# Programa: Ingenieria en Inteligencia Artificial y Ciencia de Datos
# Codigo fuente: autoria propia


# Matriz de datos del inventartio:
# Columna 0: Codigo del articulo
# Columna 1: Nombre del articulo
# Columna 2: Stock actual
# Columna 3: Stock minimo

INVENTARIO = [
    [101, "Computador", 15, 20],
    [102, "Celular", 45, 50],
    [103, "Tablet", 25, 20],
    [104, "Mouse", 30, 40],
    [105, "Teclado", 35, 30]
]

INDICE_CODIGO = 0
INDICE_NOMBRE = 1
INDICE_STOCK_ACTUAL = 2
INDICE_STOCK_MINIMO = 3

def calcular_cantidad_de_articulos_a_pedir(stock_actual, stock_minimo):
    """Calcula la cantidad de articulos que se deben pedir para reabastecer en el inventario"""

    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0

    return cantidad_a_pedir

print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
print("--------------------------------")

for articulo in INVENTARIO:
    codigo = articulo[INDICE_CODIGO]
    nombre = articulo[INDICE_NOMBRE]
    stock_actual = articulo[INDICE_STOCK_ACTUAL]
    stock_minimo = articulo[INDICE_STOCK_MINIMO]

    cantidad_a_pedir = calcular_cantidad_de_articulos_a_pedir(stock_actual, stock_minimo)

    print(f"Articulo: {nombre} (Codigo: {codigo})")
    print(f"Cantidad a pedir: {cantidad_a_pedir}")
    print("--------------------------------")
