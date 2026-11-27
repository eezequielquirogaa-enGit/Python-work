class Restaurante:
    def __init__(self, nombre_restaurante,tipo_cocina):
        self.nombre_restaurante = nombre_restaurante
        self.tipo_cocina = tipo_cocina
    def describir_restaurante(self):
        print(f"Nombre: {self.nombre_restaurante}\nTipo de cocina: {self.tipo_cocina}\n")
    def abrir_restaurante(self):
        print(f"¡{self.nombre_restaurante} está abierto!")
        
mi_restaurante = Restaurante('Mc Donald','Comidas Rápidas')
mi_restaurante.describir_restaurante()
mi_restaurante.abrir_restaurante()