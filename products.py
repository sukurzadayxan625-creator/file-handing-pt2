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


def showProduct(productId, products=None, filePath=None):
    items = showAllProducts(products, filePath)
    targetId = validateId(productId)

    return next(
        (product for product in items if int(product["id"]) == targetId),
        None
    )


def filterByPrice(minPrice=0, maxPrice=None, products=None, filePath=None):
    low = validatePrice(minPrice)
    high = None if maxPrice in (None, "") else validatePrice(maxPrice)

    if high is not None and high < low:
        raise ValueError("Yuxari qiymet asagi qiymetden az ola bilmez.")

    items = showAllProducts(products, filePath)

    return [
        product for product in items
        if product["price"] >= low
        and (high is None or product["price"] <= high)
    ]


add_product = addProduct
remove_product = removeProduct
show_all_products = showAllProducts
show_product = showProduct
filter_by_price = filterByPrice