VOLUME_THRESHOLD = 1_000_000  # cm³
DIMENSION_THRESHOLD = 150     # cm
MASS_THRESHOLD = 20           # kg


def sort(width, height, length, mass):
    """Dispatch a package to the correct stack based on its dimensions and mass.

    Args:
        width:  package width in cm
        height: package height in cm
        length: package length in cm
        mass:   package mass in kg

    Returns:
        "STANDARD", "SPECIAL", or "REJECTED"
    """
    volume = width * height * length
    bulky = volume >= VOLUME_THRESHOLD or max(width, height, length) >= DIMENSION_THRESHOLD
    heavy = mass >= MASS_THRESHOLD

    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"
