# Definimos la función para la operación de suma
def suma(a, b):
    return a + b
# Definimos la función para la operación de resta
def resta(a, b):
    return a - b

# función para la operación de multiplicacion
def multiplicacion(a, b):
    return a * b

#función para la operación de division
def division(a, b):
    if b == 0:
        return "Error: No se puede dividir por cero."
    return a / b


print("Selecciona una operación:")
print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")

opcion = input("Ingresa el número de la operación (1/2/3/4): ")

try:
    num1 = float(input("Ingresa el primer número: "))
    num2 = float(input("Ingresa el segundo número: "))
except ValueError:
    print("Entrada no válida. Por favor, ingresa solo números.")
else:
    if opcion == '1':
        print(f"Resultado: {num1} + {num2} = {suma(num1, num2)}")
    elif opcion == '2':
        print(f"Resultado: {num1} - {num2} = {resta(num1, num2)}")
    elif opcion == '3':
        print(f"Resultado: {num1} * {num2} = {multiplicacion(num1, num2)}")
    elif opcion == '4':
        print(f"Resultado: {num1} / {num2} = {division(num1, num2)}")
    else:
        print("Opción no válida. Por favor, elige una opción entre 1 y 4.")



