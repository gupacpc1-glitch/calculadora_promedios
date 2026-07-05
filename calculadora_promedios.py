def ingresar_calificaciones():
    """Solicita al usuario el nombre y la calificación de las materias."""
    materias = []
    calificaciones = []

    while True:
        nombre = input("Ingrese el nombre de la materia: ")

        while True:
            try:
                calificacion = float(input("Ingrese la calificación (0.0 a 10.0): "))
                if 0.0 <= calificacion <= 10.0:
                    break
                else:
                    print("Calificación inválida. Debe estar entre 0 y 10.")
            except ValueError:
                print("Por favor, ingrese un número válido.")

        materias.append(nombre)
        calificaciones.append(calificacion)

        continuar = input("¿Desea continuar ingresando más materias? (s/n): ").strip().lower()
        if continuar != 's':
            break

        print()  # Línea en blanco para separar iteraciones

    return materias, calificaciones


def calcular_promedio(calificaciones):
    """Calcula el promedio de una lista de calificaciones."""
    if not calificaciones:
        return 0.0
    return sum(calificaciones) / len(calificaciones)


def determinar_estado(calificaciones, umbral=5.0):
    """Determina los índices de las materias aprobadas y reprobadas."""
    aprobadas = []
    reprobadas = []

    for i, nota in enumerate(calificaciones):
        if nota >= umbral:
            aprobadas.append(i)
        else:
            reprobadas.append(i)

    return aprobadas, reprobadas


def encontrar_extremos(calificaciones):
    """Encuentra los índices de la calificación más alta y más baja."""
    if not calificaciones:
        return None, None

    cal_max = max(calificaciones)
    cal_min = min(calificaciones)

    indice_max = calificaciones.index(cal_max)
    indice_min = calificaciones.index(cal_min)

    return indice_max, indice_min


def main():
    print("--- Calculadora de Promedios Escolares ---\n")

    materias, calificaciones = ingresar_calificaciones()

    if not materias:
        print("\nNo se ingresaron materias. ¡Hasta luego!")
        return

    # Cálculos
    promedio = calcular_promedio(calificaciones)
    indices_aprobadas, indices_reprobadas = determinar_estado(calificaciones)
    idx_max, idx_min = encontrar_extremos(calificaciones)

    # Mostrar resultados
    print("\n" + "=" * 40)
    print("           RESUMEN FINAL")
    print("=" * 40)

    print("\nNotas por materia:")
    for i, materia in enumerate(materias):
        print(f"- {materia}: {calificaciones[i]:.1f}")

    print(f"\nPromedio general: {promedio:.2f}")

    print(f"\nMateria(s) Aprobada(s):")
    if indices_aprobadas:
        for i in indices_aprobadas:
            print(f"- {materias[i]} ({calificaciones[i]:.1f})")
    else:
        print("Ninguna")

    print(f"\nMateria(s) Reprobada(s):")
    if indices_reprobadas:
        for i in indices_reprobadas:
            print(f"- {materias[i]} ({calificaciones[i]:.1f})")
    else:
        print("Ninguna")

    if idx_max is not None and idx_min is not None:
        print(f"\nMejor calificación: {materias[idx_max]} con {calificaciones[idx_max]:.1f}")
        print(f"Peor calificación: {materias[idx_min]} con {calificaciones[idx_min]:.1f}")

    print("\n¡Gracias por utilizar la calculadora de promedios. ¡Hasta pronto!")


if __name__ == "__main__":
    main()