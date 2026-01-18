"""
Clase Perro - Hereda de Animal
"""

from .Animal import Animal


class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        """
        Constructor de la clase Perro
        
        Args:
            nombre (str): Nombre del perro
            edad (int): Edad del perro en años
            raza (str): Raza del perro
        """
        super().__init__(nombre, edad)  # Llamada al constructor de la clase padre
        self.raza = raza
    
    def hacer_sonido(self):
        """
        Sobrescribe el método hacer_sonido de la clase Animal
        Demuestra polimorfismo
        
        Returns:
            str: Sonido específico del perro
        """
        return f"{self.nombre} dice: ¡Guau guau!"
    
    def traer_pelota(self):
        """
        Método específico de la clase Perro
        
        Returns:
            str: Acción de traer la pelota
        """
        return f"{self.nombre} está trayendo la pelota 🎾"
    
    def __str__(self):
        """
        Representación en cadena del objeto Perro
        
        Returns:
            str: Información completa del perro
        """
        return f"Perro: {self.nombre}, Edad: {self.edad} años, Raza: {self.raza}"