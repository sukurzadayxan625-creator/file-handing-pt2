import csv
import os


DATA_FILE = os.path.join(os.path.dirname(__file__), "products.txt")
FIELDS = ("id", "name", "price", "quantity")


def loadProducts(filePath=DATA_FILE):
    if not os.path.exists(filePath):
        return []

    products = []

    try:
        with open(filePath, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file, delimiter="\t")

            if reader.fieldnames != list(FIELDS):
                return []

            for row in reader:
                try:
                    product = {
                        "id": int(row["id"]),
                        "name": row["name"],
                        "price": float(row["price"]),
                        "quantity": int(row["quantity"]),
                    }

                    if (
                        product["id"] > 0
                        and product["price"] >= 0
                        and product["quantity"] >= 0
                        and product["name"].strip()
                    ):
                        products.append(product)

                except (TypeError, ValueError, KeyError):
                    continue

    except (OSError, UnicodeError, csv.Error):
        return []

    return products


def saveProducts(products, filePath=DATA_FILE):
    with open(filePath, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=FIELDS,
            delimiter="\t",
            lineterminator="\n"
        )

        writer.writeheader()

        for product in products:
            writer.writerow({field: product[field] for field in FIELDS})


load_products = loadProducts
save_products = saveProducts
