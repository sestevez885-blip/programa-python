def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesión.
    """

    if duracion > 180 and clics > 8:
        return "ALTO"

    elif duracion < 60 or clics < 3:
        return "BAJO"

    else:
        return "MEDIO"


def solicitar_numero(mensaje):
    """
    Solicita un número entero válido.
    """

    while True:

        try:
            numero = int(input(mensaje))

            if numero < 0:
                print(
                    "Entrada no valida. "
                    "Debe ingresar numeros positivos.\n"
                )
                continue

            return numero

        except ValueError:
            print(
                "Entrada no valida. "
                "Solo se permiten numeros.\n"
            )


def solicitar_identificacion():
    """
    Solicita una identificación válida.
    """

    while True:

        identificacion = input(
            "Identificacion del cliente: "
        )

        if identificacion.isdigit():
            return identificacion

        print(
            "Entrada no valida. "
            "Solo se permiten numeros.\n"
        )


def mostrar_reporte(sesiones):
    """
    Muestra el informe final.
    """

    print("\n")
    print("|-------------------------------|")
    print("|      INFORME DE               |")
    print("|   NIVEL DE COMPROMISO         |")
    print("|---------------|---------------|")
    print("| IDENTIFICADOR |    NIVEL      |")
    print("|---------------|---------------|")

    for sesion in sesiones:

        cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(
            duracion,
            clics
        )

        print(
            f"| {cliente:^13} | {nivel:^13} |"
        )

    print("|---------------|---------------|")


def main():
    """
    Función principal del programa.
    """

    print("PROGRAMA No 1\n")

    # MATRIZ INICIAL CON 5 FILAS
    sesiones = [
        ["1001", 240, 10],
        ["1002", 45, 2],
        ["1003", 120, 5],
        ["1004", 300, 12],
        ["1005", 80, 1]
    ]

    print("Sesiones iniciales cargadas correctamente.\n")

    opcion = input(
        "Desea agregar nuevas sesiones? (s/n): "
    ).lower()

    if opcion == "s":

        cantidad = solicitar_numero(
            "Cuantas sesiones desea agregar? "
        )

        for i in range(cantidad):

            print(f"\n--- NUEVA SESION {i + 1} ---")

            cliente = solicitar_identificacion()

            duracion = solicitar_numero(
                "Cuanto duro la sesion? "
            )

            clics = solicitar_numero(
                "Cantidad de clics? "
            )

            sesiones.append([
                cliente,
                duracion,
                clics
            ])

    mostrar_reporte(sesiones)


if __name__ == "__main__":
    main()