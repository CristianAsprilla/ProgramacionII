catalogo = {
    "Cuaderno": {"precio": 2.50, "stock": 20},
    "Lapiz": {"precio": 0.50, "stock": 100},
}
producto = catalogo.get("Cuaderno")
if producto:
    print(producto["stock"])
else:
    print("Sin registro")
