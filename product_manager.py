from product import Product

class ProductManager:
    def __init__(self) -> None:
        self.products: list[Product] = []
        
    def add_product(self, product:Product)-> list[Product]:
        """Dodaje proizvod u listu proizvoda"""
        self.products.append(product)
        return self.products   
    
    def show_all_products(self) -> None:
        """Prikazuje sve proizvode"""
        print("Trenutno imate na raspolaganju sledece proizvode:")
        for product in self.products:
            name, price, quantity = product.product_description()
            print(f"Proizvod: {name}, cena: {price}, kolicina: {quantity}.")

        
    def total_value(self) -> float:
        """Prikazuje ukupne vrednosti svih proizvoda"""
        total_value = 0 
        for product in self.products:
            total_value += product.price*product.quantity
        return total_value
    
    def remove_product(self,product_name:str) ->None:    ### Add new method
        """Uklanja proizvod prema imenu"""
        for product in self.products:
            if product.name == product_name:
                self.products.remove(product)
                print(f"Uklonili ste proizvod {product_name} iz liste proizvoda")
                break
        else:
            print(f"Proizvod koji pokusavate da uklonite {product_name}, nije u listi proizvoda")
        self.show_all_products()


