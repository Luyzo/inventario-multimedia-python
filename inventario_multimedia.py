# ==========================================
# Fase 5 - Evaluación Final POA
# Fundamentos de Programación
# Problema 3 - Inventario Multimedia
# Autor: Luis Angel Gonzalez Barrios
# ==========================================

# Matriz de inventario audiovisual
inventario = [
    ["CAM01", "Cámara Sony A7III", 1, 2],
    ["DRO01", "Drone DJI Mini", 0, 1],
    ["GMB01", "Gimbal DJI RS3", 2, 2],
    ["LUZ01", "Luz LED RGB", 3, 5],
    ["BAT01", "Batería Sony NP-FZ100", 4, 8],
    ["MIC01", "Micrófono Inalámbrico", 2, 3]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Mostrar reporte de inventario
print("==============================================")
print(" REPORTE DE REABASTECIMIENTO DE INVENTARIO ")
print("      PRODUCCIÓN MULTIMEDIA")
print("==============================================")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(
        stock_actual,
        stock_minimo
    )

    print(f"\nCódigo: {codigo}")
    print(f"Artículo: {nombre}")
    print(f"Stock Actual: {stock_actual}")
    print(f"Stock Mínimo: {stock_minimo}")
    print(f"Cantidad a solicitar: {cantidad_pedir}")
