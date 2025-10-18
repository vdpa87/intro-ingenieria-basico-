# calculadora.py
# Programa que realiza operaciones básicas con dos números

try:
    a = float(input("Ingrese el primer número: "))
    b = float(input("Ingrese el segundo número: "))

    print("Suma:", a + b)
    print("Resta:", a - b)
    print("Multiplicación:", a * b)
    print("División:", a / b)

except ValueError:
    print("Error: Debes ingresar solo números.")
except ZeroDivisionError:
    print("Error: No se puede dividir entre cero.")
