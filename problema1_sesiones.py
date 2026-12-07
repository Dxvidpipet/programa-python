"""
Clasifica el nivel de compromiso de sesiones de clientes.
"""


def clasificar_compromiso(duracion_segundos: int, cantidad_clics: int) -> str:
    """Clasifica una sesion segun su duracion y numero de clics."""
    if duracion_segundos < 60 or cantidad_clics < 3:
        return "Bajo"
    if duracion_segundos > 180 and cantidad_clics > 8:
        return "Alto"
    return "Medio"


def generar_informe(sesiones: list[list]) -> None:
    """Muestra el ID y la clasificacion de cada sesion."""
    print("Informe de nivel de compromiso")
    print("-" * 31)
    for id_cliente, duracion, clics in sesiones:
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente}: {clasificacion}")


def main() -> None:
    # [ID del cliente, duracion en segundos, numero de clics]
    sesiones = [
        ["C001", 240, 12],
        ["C002", 45, 6],
        ["C003", 120, 5],
        ["C004", 210, 7],
        ["C005", 95, 2],
        ["C006", 180, 8],
    ]
    generar_informe(sesiones)


if __name__ == "__main__":
    main()
