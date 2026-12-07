from users import *
from products import *

class Order: 
  """Modela un pedido asociando un cajero, un cliente y sus productos.

    Aplica el principio de alta cohesión (apartado 5a) al reunir en una
    misma clase la gestión de la cesta, el cálculo del total y el ticket.
    """

  def __init__(self, cashier:Cashier, customer:Customer):
    self.cashier = cashier
    self.customer = customer
    self.products = [] # lista vacía por defecto

  def add(self, product : Product):
    # Agrega producto seleccionado a la lista mutable del pedido (apartado 4a)
      self.products.append(product)

  def calculateTotal(self) -> float:
    # Suma el precio de los productos y redondea a 2 decimales con round()
    total = 0.0
    for product in self.products:
      total += product.price
    return round(total,2)
  
  def show(self):    
    """ Lo que muestra la consola cuando finaliza el pedido""" 
    width =35
    print ()
    print ('=' * width)
    print ()
    print("Hello! Here's your order summary:")
    print ('_' * width)
    print ()
    print (self.customer.describe())
    print("Was attended by : " + self.cashier.describe())
    print ()
    print ('PRODUCTS:')
    for product in self.products:
      print(product.describe())
    print ()
    print("TOTAL".center (width, '='))
    print(f"Total price : {self.calculateTotal()}")
    print ('_' * width)
    print ()


