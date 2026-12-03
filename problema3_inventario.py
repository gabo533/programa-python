"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 3: Reabastecimiento de inventario

Formato de cada fila de la matriz:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
"""

# Posiciones de cada dato dentro de una fila (evita "números mágicos")
COD = 0
NOMBRE = 1
STOCK_ACTUAL = 2
STOCK_MINIMO = 3


def crear_inventario():
    """Devuelve la matriz inicial con 6 artículos."""
    return [
        ["A001", "Teclado", 12, 20],
        ["A002", "Mouse", 30, 25],
        ["A003", "Monitor", 5, 10],
        ["A004", "Cable HDMI", 8, 8],
        ["A005", "Memoria USB", 3, 15],
        ["A006", "Impresora", 0, 4],
    ]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir de un artículo.
    - Si stock_actual < stock_minimo -> stock_minimo - stock_actual
    - Si stock_actual >= stock_minimo -> 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reporte(inventario):
    """Recorre la matriz y muestra el nombre y la cantidad a pedir."""
    print("=" * 45)
    print("   REPORTE DE REABASTECIMIENTO")
    print("=" * 45)
    print(f"{'Artículo':<20}{'Cantidad a pedir':>20}")
    print("-" * 45)

    total_a_reabastecer = 0
    for fila in inventario:
        cantidad = calcular_cantidad_a_pedir(fila[STOCK_ACTUAL], fila[STOCK_MINIMO])
        print(f"{fila[NOMBRE]:<20}{cantidad:>20}")
        if cantidad > 0:
            total_a_reabastecer += 1

    print("-" * 45)
    print(f"Artículos que requieren reabastecimiento: {total_a_reabastecer}")


def main():
    inventario = crear_inventario()
    mostrar_reporte(inventario)


main()
