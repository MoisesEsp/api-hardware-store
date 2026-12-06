from app.informes import resumen_inventario, productos_bajo_stock

prod1 = {
    "nombre": "Mouse Redragon Centrophorus II",
    "especificaciones": "6000 DPI, RGB",
    "precio": 25.50,
    "stock": 15,
}
prod2 = {
    "nombre": "Teclado Mecánico SMC - 1C",
    "especificaciones": "Switches Outemu Red",
    "precio": 45.00,
    "stock": 8,
}
prod3 = {
    "nombre": "Cargador Samsung",
    "especificaciones": "USB - C, 40W",
    "precio": 15.00,
    "stock": 0,
}
productos = [prod1, prod2, prod3]

def test_resumen_inventario():
    assert ['Mouse Redragon Centrophorus II | 15 uds | 382.50 USD', 'Teclado Mecánico SMC - 1C | 8 uds | 360.00 USD'] == resumen_inventario(productos)


def test_productos_bajo_stock_en_el_limite():
    assert ["Teclado Mecánico SMC - 1C"] == productos_bajo_stock(productos, 8)

def test_productos_bajo_stock_omite_agotados():
    assert ["Mouse Redragon Centrophorus II", "Teclado Mecánico SMC - 1C"] == productos_bajo_stock(productos, 100)