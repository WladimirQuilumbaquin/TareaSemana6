"""
Clase Animal - Clase base
"""

class Animal:
    def __init__(self, nombre, edad):
        """
        Constructor de la clase Animal
        
        Args:
            nombre (str): Nombre del animal
            edad (int): Edad del animal en años
        """
        self.nombre = nombre
        self.edad = edad
    
    def hacer_sonido(self):
        """
        Método que retorna el sonido que hace el animal
        Este método será sobrescrito en las clases derivadas (polimorfismo)
        
        Returns:
            str: Descripción del sonido del animal
        """
        return f"{self.nombre} hace un sonido genérico"
    
    def __str__(self):
        """
        Representación en cadena del objeto Animal
        
        Returns:
            str: Información del animal
        """
        return f"Animal: {self.nombre}, Edad: {self.edad} años"