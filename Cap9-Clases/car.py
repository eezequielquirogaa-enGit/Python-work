# class Car:
#     """Un simple intento de representar un coche."""
    
#     def __init__(self, make, model, year):
#         """Inicializa atributos para describir un coche."""
#         self.make = make
#         self.model = model
#         self.year = year
        
#     def get_descriptive_name(self):
#         """Devuelve un nombre descriptivo con el formato adecuado."""
#         long_name = f"{self.year} {self.make} {self.model}"
#         return long_name.title()
    
# my_new_car = Car('audi', 'a4', 2019)
# print(my_new_car.get_descriptive_name())

# ---------------------------------------------------------
# -- Establecer un valor predeterminado para un atributo --
# class Car:
#     def __init__(self, make, model, year):
#         """Inicializa atributos para describir un coche."""
#         self.make = make
#         self.model = model
#         self.year = year
#         self.odometer_reading = 0
    
#     def get_descriptive_name(self):
#         """Devuelve un nombre descriptivo con el formato adecuado."""
#         long_name = f"{self.year} {self.make} {self.model}"
#         return long_name.title()
     
#     def read_odometer(self):
#         """Imprime una oración que indica el kilometraje del coche."""
#         print(f"This car has {self.odometer_reading} miles on it.")

# my_new_car = Car('audi', 'a4', 2024)
# print(my_new_car.get_descriptive_name())
# my_new_car.read_odometer()

# ---------------------------------------
# -- Modificar el valor de un atributo --

# my_new_car.odometer_reading = 23
# my_new_car.read_odometer()

# -------------------------------------------------------------
# -- Modificar el valor de un atributo a travéz de un método --
# class Car:
#     def __init__(self, make, model, year):
#         """Inicializa atributos para describir un coche."""
#         self.make = make
#         self.model = model
#         self.year = year
#         self.odometer_reading = 0
    
#     def get_descriptive_name(self):
#         """Devuelve un nombre descriptivo con el formato adecuado."""
#         long_name = f"{self.year} {self.make} {self.model}"
#         return long_name.title()
     
#     def read_odometer(self):
#         """Imprime una oración que indica el kilometraje del coche."""
#         print(f"This car has {self.odometer_reading} miles on it.")
        
#     def update_odometer(self, mileage):
#         """Configura el kilometraje con el valor dado."""
#         self.odometer_reading = mileage

# my_new_car = Car('audi', 'a4', 2024)
# print(my_new_car.get_descriptive_name())

 
# my_new_car.update_odometer(23)
# my_new_car.read_odometer()

# -------------------------------------------------------------
# -- Aumentar el valor de un atributo a travéz de un método --
class Car:
    def __init__(self, make, model, year):
        """Inicializa atributos para describir un coche."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0
    
    def get_descriptive_name(self):
        """Devuelve un nombre descriptivo con el formato adecuado."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()
     
    def read_odometer(self):
        """Imprime una oración que indica el kilometraje del coche."""
        print(f"This car has {self.odometer_reading} miles on it.")
        
    def update_odometer(self, mileage):
        """Configura el kilometraje con el valor dado."""
        self.odometer_reading = mileage
        
    def increment_odometer(self, miles):
        """Añade la cantidad dada a la lectura del cuentakilómetros."""
        self.odometer_reading += miles
 
my_used_car = Car('subaru', 'outback', 2019)
print(my_used_car.get_descriptive_name())
 
my_used_car.update_odometer(23_500)
my_used_car.read_odometer()

my_used_car.increment_odometer(100)
my_used_car.read_odometer()