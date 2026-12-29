from product import Product
from inventory import Inventory


def main():
    inventory = Inventory()

    laptop = Product("Laptop", 800, 5)
    mouse = Product("Mouse", 20, 10)

    inventory.add_product(laptop)
    inventory.add_product(mouse)

    

    found_product = inventory.find_product("Laptop")
    found_product = inventory.find_product("mouse")
    mouse.price = 30
    mouse.stock = 20

    if found_product:
        print("Found:", found_product.name)
        print("Price:", found_product.price)
    def calculat_inventory_value(self):
        total = 0
        for product in self.products:
            total += product.price * product.stock
        return total
    
    
if __name__ == "__main__":
    main()