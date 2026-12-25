from product import Product
from product_manager import ProductManager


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