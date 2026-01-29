import sqlite3
from datetime import datetime

# Importar funciones de base de datos
import base_datos as bd

def sumar(a, b):
    """Suma dos números"""
    return a + b

def restar(a, b):
    """Resta dos números"""
    return a - b

def multiplicar(a, b):
    """Multiplica dos números"""
    return a * b

def dividir(a, b):
    """Divide dos números"""
    if b == 0:
        return "Error: No se puede dividir entre cero"
    return a / b

def potencia(a, b):
    """Calcula la potencia de un número"""
    return a ** b

def modulo(a, b):
    """Calcula el módulo (residuo) de una división"""
    if b == 0:
        return "Error: No se puede dividir entre cero"
    return a % b

def mostrar_menu():
    """Muestra el menú de opciones"""
    print("\n" + "="*50)
    print("         🧮 CALCULADORA CON BASE DE DATOS")
    print("="*50)
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Potencia")
    print("6. Módulo (Residuo)")
    print("7. Ver Historial")
    print("8. Ver Estadísticas")
    print("9. Limpiar Historial")
    print("10. Salir")
    print("="*50)

def ejecutar_calculadora():
    """Función principal que ejecuta la calculadora"""
    # Crear la base de datos
    bd.crear_base_datos()
    
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una operación (1-10): ")
        
        if opcion == '10':
            print("\n¡Hasta luego! 👋\n")
            break
        
        elif opcion == '7':
            bd.mostrar_historial()
            input("Presiona Enter para continuar...")
            
        elif opcion == '8':
            bd.mostrar_estadisticas()
            input("Presiona Enter para continuar...")
            
        elif opcion == '9':
            bd.eliminar_historial()
            input("Presiona Enter para continuar...")
        
        elif opcion in ['1', '2', '3', '4', '5', '6']:
            try:
                num1 = float(input("\nIngresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
                
                if opcion == '1':
                    resultado = sumar(num1, num2)
                    operacion = "+"
                elif opcion == '2':
                    resultado = restar(num1, num2)
                    operacion = "-"
                elif opcion == '3':
                    resultado = multiplicar(num1, num2)
                    operacion = "*"
                elif opcion == '4':
                    if num2 == 0:
                        print("\n❌ Error: No se puede dividir entre cero\n")
                        continue
                    resultado = dividir(num1, num2)
                    operacion = "/"
                elif opcion == '5':
                    resultado = potencia(num1, num2)
                    operacion = "^"
                elif opcion == '6':
                    if num2 == 0:
                        print("\n❌ Error: No se puede dividir entre cero\n")
                        continue
                    resultado = modulo(num1, num2)
                    operacion = "%"
                
                print(f"\n✅ Resultado: {num1} {operacion} {num2} = {resultado}\n")
                
                # Guardar en la base de datos
                bd.guardar_operacion(num1, num2, operacion, resultado)
                
            except ValueError:
                print("\n❌ Error: Debes ingresar números válidos.\n")
        else:
            print("\n❌ Opción no válida. Por favor, selecciona una opción del 1 al 10.\n")
            break
        
        if opcion in ['1', '2', '3', '4', '5', '6']:
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
                
                if opcion == '1':
                    resultado = sumar(num1, num2)
                    operacion = "Suma"
                elif opcion == '2':
                    resultado = restar(num1, num2)
                    operacion = "Resta"
                elif opcion == '3':
                    resultado = multiplicar(num1, num2)
                    operacion = "Multiplicación"
                elif opcion == '4':
                    resultado = dividir(num1, num2)
                    operacion = "División"
                elif opcion == '5':
                    resultado = potencia(num1, num2)
                    operacion = "Potencia"
                elif opcion == '6':
                    resultado = modulo(num1, num2)
                    operacion = "Módulo"
                
                print(f"\n{operacion}: {num1} → {num2} = {resultado}\n")
                
            except ValueError:
                print("\nError: Debes ingresar números válidos.\n")
        else:
            print("\nOpción no válida. Por favor, selecciona una opción del 1 al 7.\n")

if __name__ == "__main__":
    ejecutar_calculadora()
