# online_sales_analysis

Jednostavna Python aplikacija za upravljanje proizvodima i korpom kupca u online prodavnici. Projekat računa ukupnu vrednost inventara i iznos za naplatu korpe.

Projekat je urađen kao vežba iz verzionisanja koda pomoću alata Git i GitHub.

## Funkcionalnosti

- čuvanje podataka o proizvodu (ime, cena, količina)
- ažuriranje količine proizvoda nakon prodaje, uz proveru stanja na zalihama
- dodavanje proizvoda u inventar i uklanjanje proizvoda prema imenu
- prikaz svih proizvoda i računanje ukupne vrednosti inventara
- dodavanje proizvoda u korpu i prikaz njenog sadržaja
- računanje ukupnog iznosa za naplatu

## Struktura projekta

```
online_sales_analysis/
├── product.py            # klasa Product
├── product_manager.py    # klasa ProductManager
├── cart.py               # klasa Cart
├── main.py               # pokretanje programa
├── .gitignore
└── README.md
```

## Klase

### Product

Predstavlja jedan proizvod.

| Atribut | Tip | Opis |
|---|---|---|
| `name` | `str` | ime proizvoda |
| `price` | `float` | cena po jedinici |
| `quantity` | `int` | količina |

| Metod | Opis |
|---|---|
| `product_description()` | Vraća ime, cenu i količinu proizvoda kao `tuple`. |
| `update_product_quantity(prodata_kolicina)` | Umanjuje količinu za prodatu količinu i vraća novo stanje. Ako je prodata količina veća od zaliha ili nije veća od nule, ispisuje poruku, a stanje ostaje nepromenjeno. |

### ProductManager

Upravlja inventarom. Lista dostupnih proizvoda čuva se u atributu `products`.

| Metod | Opis |
|---|---|
| `add_product(product)` | Dodaje proizvod u listu i vraća ažuriranu listu. |
| `show_all_products()` | Ispisuje ime, cenu i količinu svih proizvoda. |
| `total_value()` | Vraća ukupnu vrednost inventara (za svaki proizvod cena × količina, pa zbir). |
| `remove_product(product_name)` | Uklanja prvi proizvod sa zadatim imenom, a zatim ispisuje preostale proizvode. Ako proizvod nije u listi, ispisuje poruku o tome. |

### Cart

Upravlja korpom kupca. Lista proizvoda u korpi čuva se u atributu `cart_items`.

| Metod | Opis |
|---|---|
| `add_product_cart(product, quantity)` | Dodaje proizvod i kolicinu u korpu i vraća ažuriranu listu. |
| `total_cart_value()` | Vraća ukupnu vrednost korpe, tj. iznos za naplatu. (sabira: proizvod cena x kolicina za sve sto je u korpi) |
| `display_cart_items()` | Ispisuje sadržaj korpe. |

## Tok programa

Datoteka `main.py`:

1. kreira šest proizvoda i dodaje ih u instancu klase `ProductManager`
2. uklanja jedan proizvod iz inventara prema imenu
3. kreira instancu klase `Cart` i pomocu funkcije add_random_cart dodaje u nju tri nasumična proizvoda, uz smanjenje zaliha
4. ispisuje sadržaj korpe i ukupan iznos za naplatu

## Git grane

| Grana | Namena |
|---|---|
| `main` | glavna grana projekta |
| `add-product-removal` | uklanjanje proizvoda prema imenu |
| `add-cart-functionality` | klasa `Cart` i rad sa korpom |

## Ignorisane datoteke

Pored uobičajenih Python datoteka, `.gitignore` isključuje iz praćenja:

- `config.json`, jer sadrži API ključeve i poverljive podatke
- direktorijum `screen_shots`, u kome se nalaze snimci ekrana
