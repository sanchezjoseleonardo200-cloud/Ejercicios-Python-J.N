## Inventario para tienda

inventario = []
ventas_del_dia = []

def registrar_producto():
    print("--Registrar producto--")
    codigo = input(int("Ingrese codigo unico del producto.")).strip()

    for prod in inventario:
        if prod["codigo"] == codigo:
            print("Error: ya esxiste un producto con este codigo.")
            return
    
    nombre = input("Ingrese el nombre del producto").strip()
    precio = float(input("Ingrese el precio unitario: $"))
    stok = int(input("Ingrese la cantidad inicial disponible (stok): "))


    nuevo_producto = {
        "codigo": codigo,
        "nombre": nombre,
        "precio": stok,
        "stok": stok,
    }

    inventario.append(nuevo_producto)
    print("¡producto'{nombre}' agregado con exito al inventario! ")

def realizar_venta():
    print("--Procesando nueva venta--")
    if len(inventario) == 0:
        print(" ERROR: NO HAY PRODUCTOS EN STOK PARA VENTA.")
        return
    codigo_buscar = input("Ingrese codigo del producto a vender.")
    producto_encontrado = None

    for prod in inventario:
        if prod["codigo"] == codigo_buscar:
            producto_encontrado = prod
            break

    if producto_encontrado is None:
        print("ERROR: el codigo ingresado no correponde a ningun producto. ")
        return
    print(f"Producto seleccionado: {producto_encontrado['nombre']} | stock actual: {producto_encontrado['stok']} ")
    cantidad_vender = int(input("Ingrese la cantidad de unidades a vender: "))

    if cantidad_vender <= 0:
        print("Error: la cantidad a vender debe ser mayor a cero. ")
        return
    if cantidad_vender > producto_encontrado['stok']:
        print("Venta rechazada: no hay suficiente stok para la venta. ")
        print(f"solo disponible")








        opcion = 0
while opcion != 5:
    print("====================================")
    print("    SISTEMA DE VENTAS Y CONTROL     ")
    print("====================================")
    print("1. Registrar Producto")
    print("2. Realizar Venta")
    print("3. Consultar Inventario")
    print("4. Ver Reporte de Ventas Diarias")
    print("5. Salir")
    print("====================================")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        registrar_producto()
    elif opcion == 2:
        realizar_venta()
    elif opcion == 3:
        consultar_inventario()
    elif opcion == 4:
        generar_reporte_diario()
    elif opcion == 5:
        print("Cerrando el sistema de ventas comercial... ¡Caja cuadrada con éxito!")
    else:
        print("Opción inválida. Intente marcando del 1 al 5.\n")