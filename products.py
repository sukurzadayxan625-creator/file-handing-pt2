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


def removeProduct(productId, products=None, filePath=None):
    items = loadProducts(filePath) if products is None else products
    targetId = validateId(productId)

    for index, product in enumerate(items):
        if int(product["id"]) == targetId:
            del items[index]

            if products is None:
                if filePath is not None:
                    saveProducts(items, filePath)
                else:
                    saveProducts(items)

            return True

    return False

def showAllProducts(products=None, filePath=None):
    if products is not None:
        return list(products)

    if filePath is not None:
        return loadProducts(filePath)

    return loadProducts()
