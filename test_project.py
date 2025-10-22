import project

def test_load_catalog():
    catalog_data = {
        "products": [
            {"id": 1, "name": "Apple", "price": 0.5, "stock": 50, "category": "Fruits"},
            {"id": 2, "name": "Banana", "price": 0.3, "stock": 30, "category": "Fruits"}
        ]
    }
    with open("catalog.json", "w") as f:
        import json
        json.dump(catalog_data, f)

    products = project.load_catalog()
    assert len(products) == 2, "El catálogo debería tener 2 productos."
    assert products[0]["name"] == "Apple", "El primer producto debería ser 'Apple'."
    assert products[1]["price"] == 0.3, "El precio del segundo producto debería ser 0.3."

def test_view_catalog():
    catalog_data = {
        "products": [
            {"id": 1, "name": "Apple", "price": 0.5, "stock": 50, "category": "Fruits"},
            {"id": 2, "name": "Banana", "price": 0.3, "stock": 30, "category": "Fruits"}
        ]
    }
    with open("catalog.json", "w") as f:
        import json
        json.dump(catalog_data, f)

    print("\nSelecciona categoría 1 cuando se pida:")
    products = project.view_catalog()
    assert len(products) == 2, "Debería haber 2 productos en la categoría seleccionada."

def test_add_product():
    project.cart = {}
    catalog_data = {
        "products": [
            {"id": 1, "name": "Apple", "price": 0.5, "stock": 50, "category": "Fruits"},
            {"id": 2, "name": "Banana", "price": 0.3, "stock": 30, "category": "Fruits"}
        ]
    }
    with open("catalog.json", "w") as f:
        import json
        json.dump(catalog_data, f)

    print("\nSelecciona categoría 1 y producto 1, y añade 3 unidades:")
    project.add_product()
    assert 1 in project.cart, "El carrito debería contener el producto con ID 1."
    assert project.cart[1]["quantity"] == 3, "El carrito debería contener 3 unidades del producto."

def test_view_cart():
    project.cart = {
        1: {"name": "Apple", "price": 0.5, "quantity": 3},
        2: {"name": "Banana", "price": 0.3, "quantity": 2}
    }
    print("\nVerifica si el carrito muestra correctamente:")
    project.view_cart()

def test_complete():
    project.cart = {
        1: {"name": "Apple", "price": 0.5, "quantity": 3},
        2: {"name": "Banana", "price": 0.3, "quantity": 2}
    }
    print("\nCompleta la compra:")
    project.complete()
    assert not project.cart, "El carrito debería estar vacío después de completar la compra."

if __name__ == "__main__":
    print("Ejecutando pruebas...\n")
    test_load_catalog()
    print("test_load_catalog pasó.\n")

    test_view_catalog()
    print("test_view_catalog pasó.\n")

    test_add_product()
    print("test_add_product pasó.\n")

    test_view_cart()
    print("test_view_cart pasó.\n")

    test_complete()
    print("test_complete pasó.\n")
