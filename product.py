class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def display_info(self):
        print(self.name, self.price, self.stock)
    def display_info(self):
        print(f"Product: {self.name}")
        print(f"Price: {self.price}")
        print(f"Stock: {self.stock}")
    def sell(self, quantity):
            if quantity <= 0:
                return "Invalid quantity"
    
            if quantity > self.stock:
                return "Not enough stock"
    
            self.stock -= quantity
            return "Sale completed"
    
        def restock(self, quantity):
            if quantity <= 0:
                return "Invalid quantity"
    
            self.stock += quantity
            return "Restock completed"
    