

def resumen_inventario(productos):
    # lista, si se cambia la condicion alteras la siguiente lista
    stock_productos = [producto for producto in productos if producto["stock"] > 0]
     
    # se uso comprension para tener un informe compacto
    info_productos = [f"{producto["nombre"]} | {producto["stock"]} uds | {(producto["stock"] * producto["precio"]):.2f} USD" for producto in stock_productos ]
    
    return info_productos
    

def productos_bajo_stock(productos, umbral):
    productos_umbral = [producto["nombre"] for producto in productos if producto["stock"] > 0  and producto["stock"] <= umbral]  
    return productos_umbral

