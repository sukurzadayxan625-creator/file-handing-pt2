from storage import loadProducts, saveProducts
from utilits import createId, validateId, validateName, validatePrice, validateQuantity


def addProduct(name, price, quantity, products=None, filePath=None):
    items = loadProducts(filePath) if products is None else products

    product = {
        "id": createId(items),
        "name": validateName(name),
        "price": validatePrice(price),
        "quantity": validateQuantity(quantity),
    }

    items.append(product)

    if products is None:
        if filePath is not None:
            saveProducts(items, filePath)
        else:
            saveProducts(items)

    return product