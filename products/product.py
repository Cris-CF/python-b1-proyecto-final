from abc import ABC, abstractmethod
from products.food_package import (
    Box,
    Bottle,
    FoodPackage,
    Glass,
    Wrapping,
)

class Product(ABC):
    """Clase abstracta que moldea las características base de un producto.

    Tal como se indica en el apartado 4c sobre clases abstractas, sirve como
    plantilla común y obliga a las subclases a definir su tipo y su empaque.
    """

    def __init__(self,id:str,name:str,price:float):
      """Inicializa los atributos comunes de cualquier producto con self"""
      self.id = id
      self.name = name
      self.price = price     
    
    def describe(self):
        """Utilizamos el polimorfismo (apartado 4c), ya que se llaman a los
        métodos type() y foodPackage() según la clase concreta del producto"""
        return (
            f"Product - Type: {self.type()}, Name: {self.name}, "
            f"Id: {self.id} , Price: {self.price} , "
            f"{self.foodPackage().describe()}."
        )
    
    @abstractmethod
    def type(self) -> str:
        pass
    
    @abstractmethod
    def foodPackage(self)->FoodPackage:
        pass  

"""A partir de la clase Product, definimos los distintos tipos de productos.

Todas heredan de Product y sobrescriben los métodos type() y foodPackage()
para indicar el tipo de producto y el empaque que le corresponde"""

class Hamburger(Product):
    def __init__(self,id:str,name:str,price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "Hamburger"
    def foodPackage(self) -> FoodPackage:
        return Wrapping()
        
class Soda(Product):
    def __init__(self,id:str,name:str,price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "Soda"
    def foodPackage(self) -> FoodPackage:
        return Bottle()

class Drink(Product):
    def __init__(self,id:str,name:str,price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "Drink"
    def foodPackage(self) -> FoodPackage:
        return Glass()

class HappyMeal(Product):
    def __init__(self,id:str,name:str,price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "happyMeal"
    def foodPackage(self) -> FoodPackage:
        return Box()