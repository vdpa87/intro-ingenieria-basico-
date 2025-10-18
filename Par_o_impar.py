# par_o_impar.py

try:
    numero = int(input("Ingrese un número: "))

    if numero % 2 == 0:
        print("El número es par.")
    else:
        print("El número es impar.")

except ValueError:
    print("Error: Debes ingresar un número entero.")
