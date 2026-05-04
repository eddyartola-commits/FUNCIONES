# Numero factorial

numero = int(input(" Ingrese su numero: "))

def factorial(n):

    con = 1
    for i in range(n):
        con *= i+1
    return con

print(factorial(numero))

