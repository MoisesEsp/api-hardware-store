

def resumen_inventario(productos):
    # extrae productos con condicion
    stock_productos = [producto for producto in productos if producto["stock"] > 0]
     
    # da formato a la informacion de productos
    info_productos = [f"{producto["nombre"]} | {producto["stock"]} uds | {(producto["stock"] * producto["precio"]):.2f} USD" for producto in stock_productos ]
    
    return info_productos
    

