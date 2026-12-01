from storage import loadProducts, saveProducts
from utilits import createId, validateId, validateName, validatePrice, validateQuantity


def addProduct(name, price, quantity, products=None, filePath=None):
    if products is None:
        if filePath is None:
            items = loadProducts()
        else:
            items = loadProducts(filePath)
    else:
        items = products

    product = {
        "id": createId(items),
        "name": validateName(name),
        "price": validatePrice(price),
        "quantity": validateQuantity(quantity),
    }

    items.append(product)

    if products is None:
        if filePath is None:
            saveProducts(items)
        else:
            saveProducts(items, filePath)

    return product


def removeProduct(productId, products=None, filePath=None):
    if products is None:
        if filePath is None:
            items = loadProducts()
        else:
            items = loadProducts(filePath)
    else:
        items = products

    targetId = validateId(productId)

    for index, product in enumerate(items):
        if int(product["id"]) == targetId:
            del items[index]

            if products is None:
                if filePath is None:
                    saveProducts(items)
                else:
                    saveProducts(items, filePath)

            return True

    return False


def showAllProducts(products=None, filePath=None):
    if products is not None:
        return list(products)

    if filePath is None:
        return loadProducts()

    return loadProducts(filePath)


def showProduct(productId, products=None, filePath=None):
    items = showAllProducts(products, filePath)
    targetId = validateId(productId)

    for product in items:
        if int(product["id"]) == targetId:
            return product

    return None


def filterByPrice(minPrice=0, maxPrice=None, products=None, filePath=None):
    low = validatePrice(minPrice)

    if maxPrice is None or maxPrice == "":
        high = None
    else:
        high = validatePrice(maxPrice)

    if high is not None and high < low:
        raise ValueError("Yuxari qiymet asagi qiymetden az ola bilmez.")

    items = showAllProducts(products, filePath)

    filteredProducts = []

    for product in items:
        if product["price"] >= low:
            if high is None or product["price"] <= high:
                filteredProducts.append(product)

    return filteredProducts


add_product = addProduct
remove_product = removeProduct
show_all_products = showAllProducts
show_product = showProduct
filter_by_price = filterByPrice