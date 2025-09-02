def add(a, b):
    return a + b


def substract(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    return a / b


def calculator():
    while True:
        print("Seleccione una operacion")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplication")
        print("4. Divition")
        print("5. Salir")

        option = input("Ingrese su option (1,2,3,4,5): ")

        if option == "5":
            print("Saliendo de la calculadora")
            break

        if option in ["1", "2", "3", "4"]:
            num1 = float(input("Ingrese el primero numero: "))
            num2 = float(input("Ingrese el segundo numero: "))

            if option == "1":
                print("La suma es:", add(num1, num2))
            elif option == "2":
                print("La resta es:", substract(num1, num2))
            elif option == "3":
                print("La multiplication es:", multiplication(num1, num2))
            elif option == "4":
                print("La division es:", division(num1, num2))
        else:
            print("option no válida, intenta de nuevo")
calculator()
