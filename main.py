def sumar(a, b):
return a + b

def restar(a, b):
return a - b

def multiplicar(a, b):
return a * b

def dividir(a, b):
if b == 0:
return "Error: No se puede dividir entre cero"
return a / b

def menu():
print("=== Calculadora Básica ===")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")
print("5. Salir")

if name == "main":
menu()