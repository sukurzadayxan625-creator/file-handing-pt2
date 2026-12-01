from products import addProduct, filterByPrice, removeProduct, showAllProducts, showProduct
from utilits import validateId, validatePrice, validateQuantity


def printProducts(products):
    if not products:
        print("Mehsul tapilmadi.")
        return

    print("\nID | Ad | Qiymet | Say")
    print("-" * 36)

    for product in products:
        print(
            f'{product["id"]} | {product["name"]} | '
            f'{product["price"]:.2f} | {product["quantity"]}'
        )


def main():
    print("Mehsul Idareetme Sistemi")

    while True:
        print("\n1. Mehsul elave et")
        print("2. Mehsul sil")
        print("3. Butun mehsullari goster")
        print("4. ID ile mehsul axtar")
        print("5. Qiymete gore filterle")
        print("0. Cixis")

        choice = input("Seciminiz: ").strip()

        try:
            if choice == "1":
                name = input("Mehsul adi: ")
                price = validatePrice(input("Qiymet: "))
                quantity = validateQuantity(input("Say: "))

                product = addProduct(name, price, quantity)
                print(f'Mehsul elave edildi. ID: {product["id"]}')

            elif choice == "2":
                productId = validateId(input("Silinecek mehsulun ID-si: "))

                if removeProduct(productId):
                    print("Mehsul silindi.")
                else:
                    print("Bu ID ile mehsul tapilmadi.")

            elif choice == "3":
                printProducts(showAllProducts())

            elif choice == "4":
                productId = validateId(input("Axtarilan mehsulun ID-si: "))
                product = showProduct(productId)
                printProducts([product] if product else [])

            elif choice == "5":
                minPrice = input("Minimum qiymet (bosdursa 0): ").strip() or "0"
                maxPrice = input(
                    "Maksimum qiymet (bosdursa serhedsiz): "
                ).strip() or None

                printProducts(filterByPrice(minPrice, maxPrice))

            elif choice == "0":
                print("Proqram baglandi.")
                break

            else:
                print("Yanlis secim. Menyudaki reqemlerden birini daxil edin.")

        except ValueError as error:
            print(f"Xeta: {error}")
        except OSError as error:
            print(f"Fayl xetasi: {error}")


if __name__ == "__main__":
    main()