import os
from product_manager import ProductManager

def main():
    print("----------Product Management----------")
    # create a product manager object
    product_manager = ProductManager()
    # load the products from the file
    product_manager.load_from_file("products.txt")

    # print the products
    print("Products list:")
    for entry in product_manager.products:
        print(entry)

if __name__ == "__main__":
    main()