from math import pi


def area_circulo(radio: float) -> float:
    """Calcula el área de un círculo."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo")
    # TODO: devuelve el área con pi y el radio
    return 0.0


def area_rectangulo(base: float, altura: float) -> float:
    """Calcula el área de un rectángulo."""
    if base < 0 or altura < 0:
        raise ValueError("Las medidas no pueden ser negativas")
    # TODO: devuelve el área con la base y la altura
    return 0.0
