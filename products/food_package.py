from abc import ABC, abstractmethod

class FoodPackage (ABC): 
    """Clase abstracta que sirve como base para los distintos tipos de empaquetado.
    Según lo explicado en el apartado 4c de los apuntes sobre objetos,
    no se pueden crear directamente de esta clase, las clases que hereden
    de ella tendrán que implementar los métodos pack() y material()
    """

    @abstractmethod
    def pack(self)  -> str:
      pass
    
    @abstractmethod
    def material(self) -> str:
      pass
    
    def describe(self):
      #Construye un texto resumen con el envase y el material
      return f"Empaque: {self.pack()} , Material: {self.material()}"    

"""Ahora con las siguientes clases, creamos diferentes tipos de empaquetado 
para los productos.
Todas estas clases heredan de FoodPackage y definen sus propios métodos
pack() y material(), siguiendo lo visto sobre herencia y sobreescritura
en el apartado 4c de los apuntes.
"""    
class Wrapping(FoodPackage):  
  def pack(self) -> str:
    return 'Food Wrap Paper'
  def material(self) -> str:
    return 'Aluminium'
   
class Bottle(FoodPackage):  
  def pack(self) -> str:
    return 'Bottle'
  def material(self) -> str:
    return 'Plastic'
      
class Glass(FoodPackage):  
  def pack(self) -> str:
    return 'Glass'
  def material(self) -> str:
    return 'Crystal' 
      
class Box(FoodPackage):  
  def pack(self) -> str:
    return 'Box'
  def material(self) -> str:
     return 'Carton Package' 
