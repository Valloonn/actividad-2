# ==========================================
# Sistema de Registro de Calificaciones
# ==========================================

# ----- Constantes -----
NOTA_MINIMA_APROBACION = 6.0
TOTAL_ALUMNOS = 15
NOTA_MINIMA = 0.0
NOTA_MAXIMA = 10.0

# ----- Listas para almacenar datos -----
nombres = []
notas = []

# ==========================================
# Captura de datos
# ==========================================
print("=== Registro de Calificaciones ===")

for numero_alumno in range(TOTAL_ALUMNOS):
    print(f"\nAlumno #{numero_alumno + 1}")

    # Solicitar nombre del alumno
    nombre = input("Ingrese el nombre del alumno: ")

    # Solicitar y validar la nota
    while True:
        nota = float(input("Ingrese la nota (0.0 - 10.0): "))

        if NOTA_MINIMA <= nota <= NOTA_MAXIMA:
            break
        else:
            print("Error: la nota debe estar entre 0.0 y 10.0.")

    # Guardar datos en las listas
    nombres.append(nombre)
    notas.append(nota)

# ==========================================
# Cálculo de resultados
# ==========================================
suma_notas = 0
aprobados = 0
reprobados = 0

# Inicializar mejor y peor calificación
mejor_nota = notas[0]
peor_nota = notas[0]

mejor_alumno = nombres[0]
peor_alumno = nombres[0]

for i in range(TOTAL_ALUMNOS):
    suma_notas += notas[i]

    # Contar aprobados y reprobados
    if notas[i] >= NOTA_MINIMA_APROBACION:
        aprobados += 1
    else:
        reprobados += 1

    # Buscar la mejor calificación
    if notas[i] > mejor_nota:
        mejor_nota = notas[i]
        mejor_alumno = nombres[i]

    # Buscar la peor calificación
    if notas[i] < peor_nota:
        peor_nota = notas[i]
        peor_alumno = nombres[i]

# Calcular promedio y porcentaje de aprobación
promedio = suma_notas / TOTAL_ALUMNOS
porcentaje_aprobacion = (aprobados / TOTAL_ALUMNOS) * 100

# ==========================================
# Reporte final
# ==========================================
print("\n=== Reporte Final ===")
print(f"{'Alumno':<20}{'Nota':<10}{'Estado':<12}{'Letra'}")

for i in range(TOTAL_ALUMNOS):

    # Determinar estado
    if notas[i] >= NOTA_MINIMA_APROBACION:
        estado = "Aprobado"
    else:
        estado = "Reprobado"

    # Determinar letra
    if notas[i] >= 9.0:
        letra = "A"
    elif notas[i] >= 8.0:
        letra = "B"
    elif notas[i] >= 7.0:
        letra = "C"
    elif notas[i] >= 6.0:
        letra = "D"
    else:
        letra = "F"

    print(f"{nombres[i]:<20}{notas[i]:<10.1f}{estado:<12}{letra}")

# ==========================================
# Resumen de resultados
# ==========================================
print("\n---------------------------------------")
print(f"Promedio del grupo: {promedio:.2f}")
print(f"Aprobados: {aprobados}")
print(f"Reprobados: {reprobados}")

# ==========================================
# Funcionalidades adicionales
# ==========================================
print(f"\nMejor calificación: {mejor_alumno} con {mejor_nota:.1f}")
print(f"Peor calificación: {peor_alumno} con {peor_nota:.1f}")
print(f"Porcentaje de aprobación: {porcentaje_aprobacion:.1f}%")