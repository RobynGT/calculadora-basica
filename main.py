# main.py - Versión 4: Validación de datos
print("=== Calculadora de Promedios ===")

def solicitar_nota(mensaje):
    while True:
        try:
            nota = float(input(mensaje))
            if 0 <= nota <= 10:
                return nota
            print("Error: La nota debe estar entre 0 y 10.")
        except ValueError:
            print("Error: Ingrese un número válido.")

nombre = input("Ingrese el nombre del estudiante: ")
nota1 = solicitar_nota("Ingrese la nota 1 (0-10): ")
nota2 = solicitar_nota("Ingrese la nota 2 (0-10): ")
nota3 = solicitar_nota("Ingrese la nota 3 (0-10): ")

promedio = (nota1 + nota2 + nota3) / 3
print(f"El promedio de {nombre} es: {promedio:.2f}")

if promedio >= 7.0:
    print("Estado: Aprobado")
else:
    print("Estado: Reprobado")