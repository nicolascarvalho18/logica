#ex 1 

numero = int(input("Digite um número: "))
numero2 = int(input("Digite um número: "))


print(numero + numero2)
print(numero - numero2)
print(numero * numero2)
print(numero / numero2)



#ex 2

numero_float = float(input("digite um numero decimal: "))

numero_arredondado = round(numero_float, 2)

print(numero_float)
print(numero_arredondado)


#ex 3

numero_int = int(input("digite um numero inteiro:"))

numero_convertido_float = float(numero_int)

print(numero_convertido_float)

numero_float = float(input("digite outro numero decimal: "))

numero_convertido_int = int(numero_float)

print(numero_convertido_float, numero_convertido_int)


#ex 4

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

delta = b**2 - 4*a*c

if delta < 0:
    print("Não existem raízes reais.")
else:
    x1 = (-b + delta**0.5) / (2*a)
    x2 = (-b - delta**0.5) / (2*a)
    print("As raízes são:", x1, x2)