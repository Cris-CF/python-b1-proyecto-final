from abc import ABC, abstractmethod
from users.user import Cashier, Customer
from products.product import Drink, Hamburger, HappyMeal, Soda

class Converter(ABC):
  @abstractmethod
  def convert(self,dataFrame,*args) -> list:
      pass  
  def print(self, objects):
    for item in objects:
      print(item.describe())

class CashierConverter(Converter): #Convierte el DataFrame de los Cashiers en una lista
  def convert(self,dataFrame,*args) -> list:    
    cashiers = []
    for _, row in dataFrame.iterrows():
      cashier = Cashier(
        str(row["dni"]), #paso primero dni porque lo defini en este orden en users
        row["name"],
        int(row["age"]),
        str(row["timetable"]),
        float(row["salary"]),
      )
      cashiers.append(cashier)
    return cashiers

class CustomerConverter(Converter):
  def convert(self,dataFrame,*args) -> list:
    customers = [] 
    for _, row in dataFrame.iterrows(): #vamos fila a fila almacenando, evitando la cabecera
      customer = Customer(
        str(row['dni']),
        row['name'],
        int(row['age']),
        str(row['email']),
        str(row['postalcode'])
      )
      customers.append(customer)
    return customers

class ProductConverter(Converter):
  def convert(self, dataFrame, *args) -> list:
    product_class = args[0]
    products = []
    for _, row in dataFrame.iterrows():
      product = product_class(
        str(row['id']),
        row['name'],
        float(row['price'])
      )
      products.append(product)
    return products