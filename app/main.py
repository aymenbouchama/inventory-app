from app.models.product import Product
from app.services.inventory import Inventory


def main():
    print("Inventory application started!")

    inventory = Inventory()

    laptop = Product("Laptop", 800, 5)
    mouse = Product("Mouse", 20, 10)

    inventory.add_product(laptop)
    inventory.add_product(mouse)

    found_product = inventory.find_product("Laptop")

    mouse.price = 30
    mouse.stock = 20

    if found_product:
        print("Found:", found_product.name)
        print("Price:", found_product.price)


if __name__ == "__main__":
    main()