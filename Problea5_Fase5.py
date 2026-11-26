# NOMBRE:ANDRES LEONARO LINDARTE BALMACEDA
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# CURSO: FUNDAMENTOS DE PROGRAMACIÓN
# CÓDIGO DEL CURSO: 213022
# ACTIVIDAD: FASE 5 - EVALUACIÓN FINAL POA
# PROBLEMA 5: MATRIZ DE REGISTRO DE HORAS TRABAJADAS SEMALES


# Función para calcular el total de horas
def calcular_total(horas):
    return sum(horas)


# Función para clasificar las horas trabajadas
def clasificar_horas(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


# Matriz para almacenar los cuatro recursos
matriz = []

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

print("======================================")
print(" REGISTRO DE HORAS SEMANALES")
print("======================================")

# Ciclo para registrar los cuatro recursos
for i in range(4):
    print(f"\nRecurso {i + 1}")
    nombre = input("Ingrese el nombre del recurso: ")

    horas = []

    # Ciclo para registrar las horas de los cinco días
    for dia in dias:
        while True:
            try:
                cantidad = float(input(f"Horas trabajadas el {dia}: "))
                horas.append(cantidad)
                break
            except ValueError:
                print("Ingrese un valor numérico válido.")

    matriz.append([nombre] + horas)


# Mostrar los resultados
print("\n========== RESULTADOS SEMANALES ==========")

for recurso in matriz:
    nombre = recurso[0]
    horas = recurso[1:]

    total = calcular_total(horas)
    clasificacion = clasificar_horas(total)

    print("------------------------------------------")
    print(f"Recurso: {nombre}")
    print(f"Total semanal: {total:g} horas")
    print(f"Clasificación: {clasificacion}")

print("------------------------------------------")
print("Proceso finalizado correctamente.")
