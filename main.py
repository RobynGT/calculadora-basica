# main.py - Versión 5: Código refactorizado
def solicitar_nota(mensaje):
    """Solicita una nota y valida que sea un número flotante entre 0 y 10."""
    while True:
        try:
            nota = float(input(mensaje))
            if 0 <= nota <= 10:
                return nota
            print("Error: La nota debe estar entre 0 y 10.")
        except ValueError:
            print("Error: Por favor, ingrese un número válido.")

def calcular_promedio(notas):
    """Calcula la media aritmética de una lista de notas."""
    return sum(notas) / len(notas)

def evaluar_estado(promedio):
    """Retorna la condición académica según el promedio."""
    return "Aprobado" if promedio >= 7.0 else "Reprobado"

def main():
    print("=== Sistema de Registro y Promedios ===")
    nombre = input("Ingrese el nombre del estudiante: ")
    
    notas = []
    for i in range(1, 4):
        nota = solicitar_nota(f"Ingrese la nota {i} (0-10): ")
        notas.append(nota)
        
    promedio = calcular_promedio(notas)
    estado = evaluar_estado(promedio)
    
    print("\n--- RESUMEN ---")
    print(f"Estudiante: {nombre}")
    print(f"Promedio final: {promedio:.2f}")
    print(f"Estado final: {estado}")

if __name__ == "__main__":
    main()
