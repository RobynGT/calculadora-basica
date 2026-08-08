# main.py - Versión 3: Cálculo del promedio
print("=== Calculadora de Promedios ===")

nombre = input("Ingrese el nombre del estudiante: ")
nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))

# Cálculo y salida
promedio = (nota1 + nota2 + nota3) / 3
print(f"El promedio de {nombre} es: {promedio:.2f}")

if promedio >= 7.0:
    print("Estado: Aprobado")
else:
    print("Estado: Reprobado")