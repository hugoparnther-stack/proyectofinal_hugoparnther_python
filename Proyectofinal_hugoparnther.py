# ============================================================
#  SISTEMA DE GESTIÓN DE ALMACÉN
#  Proyecto Final - Programación I
#  Estudiante: Hugo Parnther
#  Universidad Politécnica Internacional
# ============================================================

# --- Listas para almacenar los productos registrados ---
nombres_productos = []      # Almacena el nombre de cada producto
precios_productos = []      # Almacena el precio unitario de cada producto
cantidades_productos = []   # Almacena la cantidad en stock de cada producto

# --- Variable de control del menú principal ---
ejecutando = True


# ============================================================
#  FUNCIÓN: Mostrar encabezado
# ============================================================
def mostrar_encabezado(titulo):
    """Muestra un encabezado con el título recibido."""
    print("\n" + "=" * 50)
    print(f"  {titulo}")
    print("=" * 50)


# ============================================================
#  FUNCIÓN: Agregar producto al almacén
# ============================================================
def agregar_producto():
    """
    Solicita nombre, precio y cantidad de un producto
    y lo registra en las listas del almacén.
    """
    mostrar_encabezado("AGREGAR PRODUCTO")

    nombre = input("Nombre del producto: ").strip()

    # Validar que el nombre no esté vacío
    if nombre == "":
        print("  ✘  El nombre no puede estar vacío.")
        return

    # Validar precio con ciclo while
    while True:
        try:
            precio = float(input("Precio unitario ($): "))
            if precio <= 0:
                print("  ✘  El precio debe ser mayor a 0.")
                continue
            break
        except ValueError:
            print("  ✘  Ingrese un número válido.")

    # Validar cantidad con ciclo while
    while True:
        try:
            cantidad = int(input("Cantidad en stock: "))
            if cantidad < 0:
                print("  ✘  La cantidad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("  ✘  Ingrese un número entero válido.")

    # Agregar el producto a las listas
    nombres_productos.append(nombre)
    precios_productos.append(precio)
    cantidades_productos.append(cantidad)

    print(f"\n  ✔  Producto '{nombre}' registrado correctamente.")


# ============================================================
#  FUNCIÓN: Mostrar inventario
# ============================================================
def mostrar_inventario():
    """
    Muestra todos los productos registrados en el almacén
    con su precio y cantidad disponible.
    """
    mostrar_encabezado("INVENTARIO DEL ALMACÉN")

    # Verificar si hay productos registrados
    if len(nombres_productos) == 0:
        print("  No hay productos registrados aún.")
        return

    # Encabezado de la tabla
    print(f"  {'#':<4} {'Producto':<20} {'Precio':>10} {'Stock':>8}")
    print("  " + "-" * 44)

    # Recorrer productos con ciclo for
    for i in range(len(nombres_productos)):
        print(f"  {i+1:<4} {nombres_productos[i]:<20} ${precios_productos[i]:>9.2f} {cantidades_productos[i]:>8}")

    print("  " + "-" * 44)
    print(f"  Total de productos registrados: {len(nombres_productos)}")


# ============================================================
#  FUNCIÓN: Calcular compra con descuento
# ============================================================
def calcular_compra():
    """
    Permite al usuario seleccionar productos y cantidades,
    aplica descuentos según el total y muestra el resumen.
    """
    mostrar_encabezado("CALCULAR COMPRA")

    # Verificar si hay productos disponibles
    if len(nombres_productos) == 0:
        print("  No hay productos registrados. Agregue productos primero.")
        return

    # Mostrar productos disponibles
    mostrar_inventario()

    # Listas temporales para la compra actual
    compra_nombres = []
    compra_cantidades = []
    compra_subtotales = []

    # Ciclo para agregar productos a la compra
    while True:
        print("\n  Ingrese el número del producto (0 para terminar):")
        
        try:
            opcion = int(input("  Producto #: "))
        except ValueError:
            print("  ✘  Ingrese un número válido.")
            continue

        # Salir del ciclo de compra
        if opcion == 0:
            break

        # Validar que el número esté en rango
        if opcion < 1 or opcion > len(nombres_productos):
            print("  ✘  Número de producto inválido.")
            continue

        # Índice real en la lista (base 0)
        idx = opcion - 1

        # Validar cantidad a comprar
        while True:
            try:
                cant = int(input(f"  Cantidad de '{nombres_productos[idx]}': "))
                if cant <= 0:
                    print("  ✘  La cantidad debe ser mayor a 0.")
                    continue
                if cant > cantidades_productos[idx]:
                    print(f"  ✘  Stock insuficiente. Disponible: {cantidades_productos[idx]}")
                    continue
                break
            except ValueError:
                print("  ✘  Ingrese un número entero válido.")

        # Calcular subtotal del producto
        subtotal = precios_productos[idx] * cant

        # Registrar en la compra
        compra_nombres.append(nombres_productos[idx])
        compra_cantidades.append(cant)
        compra_subtotales.append(subtotal)

        print(f"  ✔  Agregado: {cant} x {nombres_productos[idx]} = ${subtotal:.2f}")

    # Verificar si se seleccionó al menos un producto
    if len(compra_nombres) == 0:
        print("  No se agregaron productos a la compra.")
        return

    # Calcular total antes del descuento
    total_antes = 0
    for s in compra_subtotales:
        total_antes += s

    # Aplicar descuento según el total (operadores lógicos y condicionales)
    if total_antes >= 100 and total_antes < 200:
        descuento_pct = 5
    elif total_antes >= 200 and total_antes < 500:
        descuento_pct = 10
    elif total_antes >= 500:
        descuento_pct = 15
    else:
        descuento_pct = 0

    descuento_valor = total_antes * (descuento_pct / 100)
    total_final = total_antes - descuento_valor

    # Mostrar resumen de la compra
    mostrar_encabezado("RESUMEN DE COMPRA")
    print(f"  {'Producto':<20} {'Cant':>6} {'Subtotal':>10}")
    print("  " + "-" * 38)

    for i in range(len(compra_nombres)):
        print(f"  {compra_nombres[i]:<20} {compra_cantidades[i]:>6} ${compra_subtotales[i]:>9.2f}")

    print("  " + "-" * 38)
    print(f"  {'Total antes de descuento:':<28} ${total_antes:>8.2f}")

    if descuento_pct > 0:
        print(f"  {'Descuento aplicado (' + str(descuento_pct) + '%):':<28} ${descuento_valor:>8.2f}")

    print(f"  {'TOTAL A PAGAR:':<28} ${total_final:>8.2f}")
    print("=" * 50)

    # Informar sobre el descuento aplicado
    if descuento_pct == 0:
        print("  💡 Compras desde $100 obtienen descuentos.")
    else:
        print(f"  ✔  Se aplicó un descuento del {descuento_pct}%.")


# ============================================================
#  FUNCIÓN: Reporte de precios
# ============================================================
def reporte_precios():
    """
    Muestra el producto más caro, el más económico
    y el valor total del inventario.
    """
    mostrar_encabezado("REPORTE DE PRECIOS")

    if len(nombres_productos) == 0:
        print("  No hay productos registrados.")
        return

    # Calcular precio más alto y más bajo con ciclo for
    precio_max = precios_productos[0]
    precio_min = precios_productos[0]
    nombre_max = nombres_productos[0]
    nombre_min = nombres_productos[0]
    valor_total_inventario = 0

    for i in range(len(nombres_productos)):
        valor_total_inventario += precios_productos[i] * cantidades_productos[i]

        if precios_productos[i] > precio_max:
            precio_max = precios_productos[i]
            nombre_max = nombres_productos[i]

        if precios_productos[i] < precio_min:
            precio_min = precios_productos[i]
            nombre_min = nombres_productos[i]

    print(f"  Producto más caro:    {nombre_max} (${precio_max:.2f})")
    print(f"  Producto más económico: {nombre_min} (${precio_min:.2f})")
    print(f"  Valor total del inventario: ${valor_total_inventario:.2f}")


# ============================================================
#  MENÚ PRINCIPAL
# ============================================================
mostrar_encabezado("SISTEMA DE GESTIÓN DE ALMACÉN")
print("  Bienvenido al sistema de control de inventario.")

while ejecutando:
    print("\n" + "-" * 50)
    print("  MENÚ PRINCIPAL")
    print("-" * 50)
    print("  1. Agregar producto")
    print("  2. Ver inventario")
    print("  3. Calcular compra")
    print("  4. Reporte de precios")
    print("  5. Salir")
    print("-" * 50)

    opcion = input("  Seleccione una opción: ").strip()

    if opcion == "1":
        agregar_producto()
    elif opcion == "2":
        mostrar_inventario()
    elif opcion == "3":
        calcular_compra()
    elif opcion == "4":
        reporte_precios()
    elif opcion == "5":
        print("\n  ✔  Gracias por usar el sistema. ¡Hasta luego!")
        ejecutando = False  # Termina el ciclo principal con break lógico
    else:
        print("  ✘  Opción inválida. Intente nuevamente.")
        # 'pass' implícito: el ciclo continúa sin interrumpirse
