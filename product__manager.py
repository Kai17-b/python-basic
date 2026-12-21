from product import Product

class ProductManager:

    def __init__(self):
        self.product = []

    def load_from_file(self, filename):
        # clear the products list
        self.product.clear()
        # read the products from the file
        with open(filename, "r", encoding="utf-8") as my_new_file:
            for line in my_new_file:
                line = line.strip()
                if not line:
                    continue
                id, name, price = line.split("!")
                product_entry = Product(id.strip(), name.strip(), price.strip())
                self.product.append(product_entry)

