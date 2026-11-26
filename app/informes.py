

def resumen_inventario(productos):
    
    a = [producto for producto in productos if producto["stock"] > 0]

    b = [f"{producto["nombre"]} | {producto["stock"]} uds | {(producto["stock"] * producto["precio"]):.2f} USD" for producto in a ]
    return b

