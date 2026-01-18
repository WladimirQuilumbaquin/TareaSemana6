"""
PROGRAMA PRINCIPAL
Sistema de Gestión de Animales - POO
"""

from Modelos.Animal import Animal
from Modelos.Perros import Perro
from Servicios.Gestor import GestorAnimales


def main():
    """
    Función principal del programa
    Demuestra:
    - Creación de objetos
    - Herencia
    - Polimorfismo
    - Encapsulamiento
    """
    print("="*60)
    print("     SISTEMA DE GESTIÓN DE ANIMALES - POO")
    print("="*60)
    
    # Crear el gestor
    gestor = GestorAnimales()
    
    # Crear animales
    print("\n📌 CREANDO ANIMALES...")
    animal1 = Animal("León", 5)
    perro1 = Perro("Max", 3, "Labrador")
    perro2 = Perro("Luna", 2, "Chihuahua")
    
    # Agregar al sistema
    print("\n📌 AGREGANDO AL SISTEMA...")
    gestor.agregar_animal(animal1)
    gestor.agregar_animal(perro1)
    gestor.agregar_animal(perro2)
    
    # Listar todos los animales
    gestor.listar_animales()
    
    # Demostrar polimorfismo
    print("\n📌 DEMOSTRACIÓN DE POLIMORFISMO")
    gestor.hacer_sonidos_todos()
    
    # Métodos específicos de Perro
    print("\n📌 MÉTODOS ESPECÍFICOS DE PERRO")
    print(f"  - {perro1.traer_pelota()}")
    print(f"  - {perro2.traer_pelota()}")
    
    # Resumen final
    print("\n" + "="*60)
    print(f"📊 Total de animales registrados: {gestor.obtener_total()}")
    print("="*60)


if __name__ == "__main__":
    main()