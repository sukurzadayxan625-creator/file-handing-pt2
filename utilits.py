def validateName(name):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Mehsul adi bos ola bilmez.")

    return name.strip()


def validatePrice(value):
    try:
        price = float(value)
    except (TypeError, ValueError):
        raise ValueError("Qiymet eded olmalidir.") from None
    if price < 0:
        raise ValueError("Qiymet menfi ola bilmez.")



    return price


def validateQuantity(value):
    try:
        quantity = int(value)

        if str(value).strip() != str(quantity):
            raise ValueError("Miqdar tam ədəd olmalıdır.")
    except (TypeError, ValueError):
        raise ValueError("Miqdar tam ədəd olmalıdır.") from None

    if quantity < 0:
        raise ValueError("Miqdar menfi ola bilmez.")

    return quantity


def validateId(value):
    try:
        productId = int(value)

        if str(value).strip() != str(productId):
            raise ValueError

    except (TypeError, ValueError):
        raise ValueError("ID musbet tam eded olmalidir.") from None

    if productId <= 0:
        raise ValueError("ID musbet tam eded olmalidir.")

    return productId


def createId(products):
    return max(
        (int(product["id"]) for product in products),
        default=0
    ) + 1


validate_name = validateName
validate_price = validatePrice
validate_quantity = validateQuantity
validate_id = validateId
create_id = createId