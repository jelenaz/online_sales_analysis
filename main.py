from product import Product
from product_manager import ProductManager
from cart import Cart
import random

product1 = Product("kruska", 300, 3)  # instanciranje klase Product
product2 = Product("mango", 900, 5)   # instanciranje klase Product
product3 = Product("kiwi", 400, 4)     # instanciranje klase Product
product4 = Product("kokosov orah", 1500, 5)   # instanciranje klase Product
product5 = Product("lubenica", 300, 7)  # instanciranje klase Product
product6 = Product("papaja", 3000, 2)    # instanciranje klase Product

manager1 = ProductManager()        # instanciranje klase ProductManager
manager1.add_product(product1)     # dodavanje proizvoda
manager1.add_product(product2)     # dodavanje proizvoda
manager1.add_product(product3)     # dodavanje proizvoda
manager1.add_product(product4)     # dodavanje proizvoda
manager1.add_product(product5)     # dodavanje proizvoda
manager1.add_product(product6)     # dodavanje proizvoda

manager1.show_all_products()      # prikaz svih proizovoda
value = manager1.total_value()    # racuna ukupnu vrednost inventara
print(f"Ukupna vrednost inventara je {value}")  # prikaz ukupne vrednosti inventara

manager1.remove_product("kiwi")   # uklanja proizvod "kiwi" i ispisuje dosputpne proizvode

cart1 = Cart()

# funkcija koja ce da doda 3 nasumicna proizvoda i njihove nasumicne kolicine
def add_random_cart(manager1, cart1):
    available_product = [product for product in manager1.products if product.quantity > 0]
    
    random_product = (random.sample(available_product, k=3))  # pravi listu slucajnih proizvoda

    for product in random_product:
            new_quantity = random.randint(1, product.quantity)
            cart1.add_product_cart(product, new_quantity)
            product.quantity -= new_quantity

            
add_random_cart(manager1, cart1)
cart1.display_cart_items()                 # ispisuje proizvode u korpi
cart_value = cart1.total_cart_value()  # racuna vrednost korpe
print(f"Ukupna suma za naplatu: {cart_value}")  # ispisuje ukupnu vrednost korpe