class Product:
    def __init__(self, name: str, price: float, quantity: int) -> None: 
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def product_description(self) -> tuple:
        """Metod za prikaz informacija o proizvodu"""
        return self.name, self.price, self.quantity
        
    def update_product_quantity(self, prodata_kolicina: int) -> int | None:
        """Metod za azuriranje kolicine proizvoda"""
        if prodata_kolicina > 0 and prodata_kolicina <= self.quantity:
            self.quantity -= prodata_kolicina  
            return self.quantity
        elif prodata_kolicina > self.quantity:
            print(f"Nemate dovoljnu kolicinu proizvoda {self.name} na zalihama")
        elif prodata_kolicina <= 0:
            print("Prodata kolicina mora biti veca od nule")
