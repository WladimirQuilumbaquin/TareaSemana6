"""
Clase GestorAnimales - Gestiona la colección de animales
"""

class GestorAnimales:
    def __init__(self):
        """
        Constructor del gestor
        Inicializa una lista vacía para almacenar animales
        """
        self.animales = []
    
    def agregar_animal(self, animal):
        """
        Agrega un animal a la lista
        
        Args:
            animal: Objeto de tipo Animal o sus clases derivadas
        """
        self.animales.append(animal)
        print(f"✓ {animal.nombre} agregado al sistema")
    
    def listar_animales(self):
        """
        Lista todos los animales registrados en el sistema
        """
        print("\n" + "="*60)
        print("📋 LISTADO DE ANIMALES EN EL SISTEMA")
        print("="*60)
        
        if not self.animales:
            print("No hay animales registrados")
        else:
            for i, animal in enumerate(self.animales, 1):
                print(f"{i}. {animal}")
        
        print("="*60)
    
    def hacer_sonidos_todos(self):
        """
        Demuestra polimorfismo haciendo que todos los animales emitan su sonido
        """
        print("🔊 Todos los animales haciendo sonidos:")
        for animal in self.animales:
            print(f"  - {animal.hacer_sonido()}")
    
    def obtener_total(self):
        """
        Retorna el total de animales registrados
        
        Returns:
            int: Cantidad de animales
        """
        return len(self.animales)