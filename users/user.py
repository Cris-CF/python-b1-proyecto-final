from abc import ABC, abstractmethod

class User(ABC):
  """Clase abstracta que que recoge los datos comunes de cualquier usuario

    Tal como se indica en el apartado 4c sobre clases abstractas, sirve como
    plantilla común para compartir atributos y exigir el método describe()
    """

  def __init__(self,dni:str,name:str,age:int):
    #Inicializamos DNI, nombre y edad como atributos
    self.dni = dni
    self.name = name
    self.age = age    
   
  @abstractmethod
  def describe(self):
    pass

#Clase que representa a trabajadores de caja que atienden pedidos:
class Cashier(User): 

  def __init__(self,dni:str,name:str,age:int,timeTable:str,salary:float):
    super().__init__(dni, name, age) # atributos ya definidos en la clase user
    self.timeTable = timeTable
    self.salary = salary  
 
  def describe(self):
    """Sobrescribimos el método describe() para mostrar los atributos 
    específicos de Cashier en lugar de la descripción general"""
    return (
            f"Cashier - Name: {self.name}, DNI: {self.dni} , "
            f"Timetable: {self.timeTable}, Salary: {self.salary}."
        )
    
# Clase que representa a un cliente que realiza un pedido:
class Customer(User):

  def __init__(self,dni:str,name:str,age:int,email:str,postalCode:str):
    super().__init__(dni, name, age)
    self.email = email
    self.postalCode = postalCode

  def describe(self):
    return (
            f"Customer - Name: {self.name}, DNI: {self.dni} , "
            f"Age: {self.age}, Email: {self.email}, "
            f"Postal Code: {self.postalCode}"
        )