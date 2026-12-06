# ==============================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Escuela de Ciencias Basicas, Tecnologia e Ingenieria - ECBTI
# Curso: Fundamentos de Programacion - Codigo 213022
# Fase 5 - Evaluacion Final POA
# Problema 3 - Reabastecimiento de inventario
#
# Nombre del estudiante: Carlos Daniel Hernandez Rayo
# Grupo: 213022_721
# Programa: Ingenieria de Sistemas
# Codigo Fuente: autoria propia
# ==============================================================

# Matriz de inventario.
# Cada fila tiene el formato:
# [Codigo del articulo, Nombre del articulo, Stock actual, Stock minimo requerido]
INVENTARIO = [
    ["A-101", "Teclado mecanico", 12, 20],
    ["A-102", "Mouse inalambrico", 35, 25],
    ["A-103", "Monitor 24 pulgadas", 4, 10],
    ["A-104", "Cable HDMI 2 metros", 18, 18],
    ["A-105", "Diadema con microfono", 0, 15]
]

# Posicion de cada dato dentro de la fila
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Determina cuantas unidades se deben pedir de un articulo.

    Args:
        stock_actual (int): unidades disponibles en bodega.
        stock_minimo (int): unidades minimas que se deben mantener.

    Returns:
        int: diferencia entre el minimo y el actual cuando hay faltante,
             o cero cuando el stock actual alcanza o supera el minimo.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_informe_reabastecimiento(matriz_inventario):
    """Recorre el inventario e informa que articulos se deben pedir.

    Args:
        matriz_inventario (list): matriz donde cada fila contiene el
            codigo, el nombre, el stock actual y el stock minimo.

    Returns:
        tuple: (articulos_por_pedir, unidades_totales).
    """
    articulos_por_pedir = 0
    unidades_totales = 0

    print("=" * 66)
    print("   INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 66)
    print("")
    print("Codigo   Articulo                  Actual  Minimo  Pedir")
    print("-" * 66)

    fila = 0
    while fila < len(matriz_inventario):
        codigo = matriz_inventario[fila][COL_CODIGO]
        nombre = matriz_inventario[fila][COL_NOMBRE]
        stock_actual = matriz_inventario[fila][COL_STOCK_ACTUAL]
        stock_minimo = matriz_inventario[fila][COL_STOCK_MINIMO]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        if cantidad > 0:
            articulos_por_pedir = articulos_por_pedir + 1
            unidades_totales = unidades_totales + cantidad

        print(codigo.ljust(9) + nombre.ljust(26) +
              str(stock_actual).rjust(6) + str(stock_minimo).rjust(8) +
              str(cantidad).rjust(7))

        fila = fila + 1

    print("-" * 66)
    print("")
    print("=" * 66)
    print("   ARTICULOS QUE REQUIEREN PEDIDO")
    print("=" * 66)

    if articulos_por_pedir == 0:
        print("Ningun articulo requiere reabastecimiento.")
    else:
        fila = 0
        while fila < len(matriz_inventario):
            nombre = matriz_inventario[fila][COL_NOMBRE]
            stock_actual = matriz_inventario[fila][COL_STOCK_ACTUAL]
            stock_minimo = matriz_inventario[fila][COL_STOCK_MINIMO]
            cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

            if cantidad > 0:
                print("  " + nombre + ": pedir " + str(cantidad) + " unidades")

            fila = fila + 1

    print("")
    print("Articulos por pedir: " + str(articulos_por_pedir) +
          " de " + str(len(matriz_inventario)))
    print("Unidades totales a solicitar: " + str(unidades_totales))
    print("=" * 66)

    return articulos_por_pedir, unidades_totales


if __name__ == "__main__":
    generar_informe_reabastecimiento(INVENTARIO)
