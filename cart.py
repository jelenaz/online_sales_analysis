from product import Product
from product_manager import ProductManager

class Cart:
    def __init__(self):
        self.cart_items: list[tuple[Product, int]] = []
        
    def add_product_cart(self,product: Product, quantity: int) -> list[tuple[Product, int]]:
        """Dodaje proizvod i kolicinu u korpu proizvoda"""
        self.cart_items.append((product, quantity))
        return self.cart_items  
    
    def total_cart_value(self) -> float:
        """Prikazuje ukupne vrednosti svih proizvoda"""
        total_value = 0 
        for product, quantity in self.cart_items:
            total_value += product.price*quantity
        return total_value
        
    def display_cart_items(self) -> None:
        """Prikazuje sve proizvode"""
        print("Vasa korpa sadrzi sledece proizvode: ")
        for product, quantity in self.cart_items:
            name, price, _ = product.product_description()
            print(f"Proizvod: {name}, cena: {price}, kolicina: {quantity}.")
