from abc import ABC, abstractmethod
from users.user import Cashier, Customer
from products.product import Drink, Hamburger, HappyMeal, Soda

class Converter(ABC):
  """Clase abstracta que establece como transformar DataFrames en objetos.

    Siguiendo el diseño de interfaces con ABC (apartado 4c), obliga a cada
    conversor específico a implementar su propio método convert().
    """
  @abstractmethod
  def convert(self,dataFrame,*args) -> list:
      #Convierte las filas de un DataFrame en una lista de instancias
      pass  
  
  def print(self, objects):
    """Recorre la lista e imprime cada objeto usando describe().

        Aplica el polimorfismo de sustitución (apartado 4c), ya que funciona
        con cualquier objeto que implemente el método describe()"""
    for item in objects:
      print(item.describe())

class CashierConverter(Converter): 
  #Convierte el DataFrame de los Cashiers en una lista
  
  def convert(self,dataFrame,*args) -> list:    
    cashiers = []
    for _, row in dataFrame.iterrows():
      cashier = Cashier(
        #paso atributos en este orden porque lo defini en este orden en users:
        str(row["dni"]), 
        row["name"],
        int(row["age"]),
        str(row["timetable"]),
        float(row["salary"]),
      )
      cashiers.append(cashier)
    return cashiers

class CustomerConverter(Converter):

  def convert(self,dataFrame,*args) -> list:
    #Recorre los registros del DataFrame y construye cada cliente
    customers = [] 
    for _, row in dataFrame.iterrows(): 
      #vamos fila a fila almacenando, evitando la cabecera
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
  """Transforma las filas de los CSV de productos en subclases de Product."""
  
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