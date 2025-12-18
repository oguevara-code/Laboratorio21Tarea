class OperadorInvalido(Exception):
    pass

operacion = input("Ingresa la operación (ej: 10 / 2): ")

try:
    # Separar componentes
    partes = operacion.split()

    if len(partes) != 3:
        raise ValueError("Formato incorrecto")

    num1 = float(partes[0])
    operador = partes[1]
    num2 = float(partes[2])

    # Validar operador
    if operador not in ["+", "-", "*", "/"]:
        raise OperadorInvalido("Operador no válido")

    if operador == "+":
        resultado = num1 + num2
    elif operador == "-":
        resultado = num1 - num2
    elif operador == "*":
        resultado = num1 * num2
    else: 
        if num2 == 0:
            print("Error: no se puede dividir entre cero")
        else:
            resultado = num1 / num2
            print("Resultado:", resultado)

    # Mostrar resultado si no es división por cero
    if operador != "/" or num2 != 0:
        print("Resultado:", resultado)

except ValueError:
    print("Error: los valores deben ser números válidos")

except OperadorInvalido:
    print("Error: operador inválido. Use + - * /")