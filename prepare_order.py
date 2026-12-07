"""
Ejercicio 1: Sistema de comida rápida
 
Implementar un paquete llamado ‘products' que tiene dos módulos: ‘food_package.py' y ‘product.py', con la siguiente estructura:

products/
        __init__.py
        food_package.py
        product.py

El módulo food_package.py contendrá una clase abstracta denominada 'FoodPackage' con dos funciones abstractas: 'def pack(self)  -> str ' y 'def material(self) -> str '. 
Esta clase nos permite crear un tipo específico de paquete o envoltura dependiendo del tipo de alimento a empacar, por ejemplo:

Un vaso de soda puede ser empacado en un paquete tipo vaso y el material puede ser cartón. 
Una hamburguesa puede ser empacada en un paquete tipo envoltura de papel y el material puede ser aluminio.

En el mismo módulo se deberán incluir las implementaciones concretas para cada una de las siguientes clases ‘Wrapping’, ‘Bottle’, ‘Glass’ y ‘Box’, es decir, estas deben implementar los métodos anteriores y devolver un valor. Por ejemplo, la clase ‘Wrapping’ se puede definir como:

class Wrapping(FoodPackage):  
  def pack(self):
    return "Food Wrap Paper"
  def material(self):
    return "Aluminium" 

El módulo 'product.py’ contendrá una clase abstracta denominada 'Product' con dos funciones abstractas: 'def type(self) -> str' y 'def foodPackage(self)-> FoodPackage. Esta clase nos permita crear un producto específico y relacionarlo con su tipo de empaque por ejemplo:

Un producto con código de barras G1, es una soda Sprite cuyo precio es de 5 euros, pertenece al tipo Soda y puede ser empacado en un paquete tipo vaso y el material puede ser cartón. 
Un producto con código de barras H1, es una hamburguesa Bacon  cuyo precio es de 15 euros, pertenece al tipo Hamburger y puede ser empacado en un paquete un paquete tipo envoltura de papel y el material puede ser aluminio.

En el mismo módulo se deberán incluir las implementaciones concretas para cada una de las clases ‘Hamburger’, ‘Soda’, ‘Drink’ y ‘HappyMeal’, es decir, de forma parecida al módulo anterior, estas deben implementar los métodos anteriores y devolver un valor. Por ejemplo, la clase ‘Hamburger’, se puede definir como:

class Hamburger(Product):
    def __init__(self, id:str, name:str, price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "Hamburger"
    def foodPackage(self) -> FoodPackage:
        return Wrapping()
        
Implementar un paquete llamado ‘users' que tiene un módulo ‘user.py', con la siguiente estructura:

users/
        __init__.py
        user.py

El módulo 'user.py' contendrá una clase abstracta denominada ‘User’ que tiene un constructor por defecto para los siguientes datos 'def __init__(self, dni:str, name:str, age:int) ', con una función abstracta: 'def describe(self) '.

Luego en el mismo módulo se deberán incluir las implementaciones concretas para cada una de las clases ‘Cashier’ y ‘Customer’, es decir, estas deben implementar los métodos anteriores y devolver un valor. Adicionalmente, estas clases se diferencian por los parámetros que reciben sus constructores, por tanto, debemos hacer uso de herencia para inicializar el constructor de la clase padre y agregar características propias a cada clase.  

Implementar un paquete llamado 'util' que tiene dos módulos, denominados 'file_manager.py' y 'converter.py’, con la siguiente estructura:

util/
        __init__.py
        file_manager.py
        converter.py

El módulo ‘file_manager.py' contendrá una clase ‘CSVFileManager’ la cual es una implementaciòn libre y debe incluir las funciones:

La función 'def read(self)' lee un archivo en formato CSV y permite exportar su resultado como un Data Frame.
La función 'def write(self, dataFrame)' convierte un Data Frame en un archivo CSV. Esta es una función opcional, se deja al estudiante la implementación.

Los archivos en formato CSV se encuentran en la ruta “data/”, a continuación, se describe el contenido de cada archivo:

cashiers.csv: Información de los cajeros que harán uso del sistema.
customers.csv: Información de los clientes que harán uso del sistema.
drinks.csv: Información de los diferentes tipos de bebidas.
sodas.csv: Información de los diferentes tipos de gaseosas.
hamburgers.csv: Información de los diferentes tipos de hamburguesas.
happyMeal.csv: Información de los diferentes tipos de happy meals.

El módulo 'converter.py' contendrá una clase denominada ‘Converter’ con una función abstracta para convertir las filas de un Data Frame en instancias de objetos. 
La función sería ‘def convert(self, dataFrame, *args) -> list’. Adicionalmente esta clase debe incluir un método que permite imprimir la información de los objetos ‘def print(self, list)’. 
En el mismo módulo se deberán incluir las implementaciones específicas que permitan leer los archivos en formato CSV y convertir sus filas en objetos de cada clase utilizando los paquetes product y users.

Implementar un paquete llamado 'orders' que tiene un módulo 'order.py', con la siguiente estructura:

orders/
        __init__.py
        order.py

El módulo 'order.py' contendrá una clase denominada ‘Order’ con un constructor ‘def __init__(self, cashier:Cashier, customer:Customer):’, el cual permite inicializar la clase con los datos del cajero, del cliente y la lista de productos vacía por defecto. 
Además, debe incluir tres funciones para agregar productos, calcular el total de la orden solicitada y mostrar la información de la orden que está siendo procesada. 
Las funciones son ‘def add(self, product: Product)', ' def calculateTotal(self) -> float' y ‘def show(self)’, respectivamente.

Finalmente tendremos una clase principal que se llamará ‘PrepareOrder’ en la cual se deberá realizar una implementación que permita integrar los diferentes módulos empleados para leer los archivos en formato CSV y convertirlos en objetos. La implementación de esta clase es libre, es decir, no indicaremos las funciones que debe contener, pero la funcionalidad de la clase debe permitir crear una opción de menú que permita buscar los clientes, los cajeros y los productos para finalmente crear una orden. 

Se sugiere utilizar los métodos de entrada de teclado para leer los datos del dni cajero, cliente e id de los productos. 


A grandes rasgos, la aplicación seguiría los siguientes pasos:

1)	Leer archivos en formato csv: 
a.	Leer cada archivo en formato csv: Utilizar una instancia de la clase 'CSVFileManager' y llamar al método 'read()'.
2)	Convertir a listas de objetos:
a.	Convertir cajeros: Función creada por el alumno  
b.	Convertir clientes: Función creada por el alumno 
c.	Convertir productos: Función creada por el alumno 
3)	Preparar Orden:
a.	Buscar cajero por dni: Función creada por el alumno y debe devolver una instancia de tipo cajero.
b.	Buscar cliente por dni. Función creada por el alumno y debe devolver una instancia de tipo cliente.
c.	Inicializar Orden: Utilizar una instancia la clase 'Order', e inicializar con su constructor por defecto.
d.	Mostrar productos a vender: Función creada por el alumno.
e.	Escoger productos: Función creada por el alumno.
f.	Agregar productos: Utilizar la instancia la clase 'Order', del paso c y llamar al método 'add()'.
4)	Mostrar Orden: Utilizar la instancia la clase 'Order', del paso c y llamar al método 'show()'


"""
from datetime import datetime
import pandas as pd
from orders import Order
from products import Drink, Hamburger, HappyMeal, Soda
from users import Cashier, Customer
from util import *


class PrepareOrder:
    """Clase principal que coordina la lectura de datos y la toma de pedidos.

    Siguiendo los principios de modularidad y bajo acoplamiento, delega 
    la lectura de CSV, la conversión de objetos y el cálculo de órdenes 
    a sus respectivos paquetes """

    def __init__(self):  
        #lee los csv desde el directorio 'data' y los convierte en objetos
        df_cashiers = CSVFileManager("data/cashiers.csv").read()
        df_customers = CSVFileManager("data/customers.csv").read()
        df_hamburgers = CSVFileManager("data/hamburgers.csv").read()
        df_sodas = CSVFileManager("data/sodas.csv").read()
        df_drinks = CSVFileManager("data/drinks.csv").read()
        df_happy_meals = CSVFileManager("data/happyMeal.csv").read()

        # Punto 2: conversión de DataFrames a listas de objetos
        cashier_converter = CashierConverter()
        self.cashiers = cashier_converter.convert(df_cashiers)
        cashier_converter.print(self.cashiers)

        customer_converter = CustomerConverter()
        self.customers = customer_converter.convert(df_customers)
        customer_converter.print(self.customers)

        product_converter = ProductConverter()
        hamburgers = product_converter.convert(df_hamburgers, Hamburger)
        sodas = product_converter.convert(df_sodas, Soda)
        drinks = product_converter.convert(df_drinks, Drink)
        happy_meals = product_converter.convert(df_happy_meals, HappyMeal)

        self.products = hamburgers + sodas + drinks + happy_meals
        product_converter.print(self.products)

    def find_cashier_by_dni(self) -> Cashier:
        """Busca cashier por DNI; devuelve '' si se cancela con '0'.
        Según el apartado 4d, input() devuelve siempre una cadena de texto,
        por lo que se usa strip() para limpiar espacios antes de comparar.
        """
        while True:
            dni = input(
                "Introduce DNI cashier (press 0 to go back to the menu): "
            ).strip()
            if dni == "0":
                print("Operation cancelled.")
                return '' # sale del bucle
            for cashier in self.cashiers:
                if cashier.dni == dni:
                    print(cashier.describe())
                    return cashier
            print("Cashier not found. Try again.")

    def find_customer_by_dni(self) -> Customer:
        """Busca un cliente por DNI; devuelve '' si se cancela con '0'.
        Utiliza un bucle while True para repetir la consulta hasta encontrar 
        una coincidencia o recibir '0' para volver al menu """
        while True:
            dni = input(
                "Introduce customer DNI (0 to go back to the menu): "
            ).strip()
            if dni == "0":
                print("Operation cancelled.")
                return ''
            for customer in self.customers:
                if customer.dni == dni:
                    print(customer.describe()) 
                    return customer
            print("Customer not found. Try again.")

    def show_products(self):
        """ muestra todos los productos y sus especificaciones"""
        print("Product list:")
        for product in self.products:
            print(product.describe())

    def select_products(self) -> list:
        """Permite seleccionar varios productos introduciendo su ID hasta
    que el usuario decida finalizar pulsando 0.
    Utiliza estructuras de control para recorrer los productos, comprobar 
    si existe el ID introducido y gestionar la selección mediante break y 
    continue """
        selected_products = []
        while True:
            product_id = input(
                "Introduce product id (0 to finish selection): "
            ).strip().upper()
            if product_id == "0":
                # Sale del bucle y devuelve la lista a prepare_order:
                break

            found_product = ""
            for product in self.products:
                if product.id.upper() == product_id:
                    found_product = product
                    break

            if found_product != "":
                print(found_product.describe())
                selected_products.append(found_product)
            else:
                print("Product not found. Try again or press 0 to finish")
                continue

            answer = input(
                "Please type a code if you want to add another product or press 0 to exit: "
            ).strip().lower()
            if answer == "0":
                # Finaliza la selección para calcular el total y volver al menú
                break
            else:
                print("Please type a correct product code or press 0 to exit")

        return selected_products

    def save_order(self, order):
        """Exporta el resumen de la orden al archivo data>orders.csv.
        Construye un DataFrame de pandas a partir de un diccionario y lo 
        guarda en disco mediante CSVFileManager.write()"""
        df_order = pd.DataFrame([{
            "cashier_dni": order.cashier.dni,
            "customer_dni": order.customer.dni,
            "datetime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total": order.calculateTotal(),
        }])
        CSVFileManager("data/orders.csv").write(df_order)

    # Punto 3: preparar la orden
    def prepare_order(self):
        """Ejecuta paso a paso la creación, visualización y guardado.
        Sigue el diseño algorítmico secuencial del apartado 1a: entrada de
        datos, validación, procesamiento en Order y salida por pantalla y CSV.
        """
        cashier = self.find_cashier_by_dni()
        if cashier == "":
            return

        customer = self.find_customer_by_dni()
        if customer == "":
            return

        order = Order(cashier, customer)

        self.show_products()
        selected_products = self.select_products()
        if not selected_products:
            print("No products selected. Order cancelled.")
            return

        for product in selected_products:
            order.add(product)

        order.show()
        self.save_order(order)
        return True

    def ask_order_again(self) -> bool:
        """Pregunta si se quiere hacer otra orden.
        Si pulsa 1, devuelve True y el usuario vuelve al menú 
        Si pulsa 2, sale completamente
        """
        while True:
            print("Do you want to order again?")
            print("Press 1 if you want to order again (back to the menu)")
            print("Press 2 to finish (exit)")
            option = input("Select an option: ").strip()
            if option == "1":
                return True
            elif option == "2":
                return False
            else:
                print("Invalid option. Try again.")

    def menu(self):
        # Gestiona el menú principal de navegación mediante while True
        while True:
            print("--- MENU ---")
            print("1. New order")
            print("2. Search cashier by DNI")
            print("3. Search customer by DNI")
            print("4. Show products")
            print("0. Exit")

            option = input("Select an option: ").strip()
            if option == "1":
                if self.prepare_order() and not self.ask_order_again():
                    print("Goodbye!")
                    break
            elif option == "2":
                self.find_cashier_by_dni()
            elif option == "3":
                self.find_customer_by_dni()
            elif option == "4":
                self.show_products()
            elif option == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Try again.")


if __name__ == "__main__":
    app = PrepareOrder()
    app.menu()

# python prepare_order.py
# cd python-b1-proyecto-final



