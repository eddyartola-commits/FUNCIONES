#Programa de iva

numero = int(input("Ingresa el monto de su factura: "))

def iva():

    total = numero /1.12
    total2= total *0.12
    print("Su total sin iva es: ", round(total,2))
    print("Iva a pagar: ", round(total2,2))

    return
print(iva())

