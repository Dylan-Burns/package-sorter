"""Package sorting module for robotic arm dispatch system.

Classifies packages into handling stacks (STANDARD, SPECIAL, REJECTED)
based on physical dimensions and mass, enabling automated routing
in a warehouse fulfillment pipeline.

Thresholds are defined as module-level constants to allow easy
reconfiguration without modifying control-flow logic.
"""

# --- Classification thresholds ---
# These values determine the bulky/heavy boundaries per business rules.
# Adjust here if warehouse policy changes — no logic changes required.
VOLUME_THRESHOLD = 1_000_000  # cm³  (Width × Height × Length)
DIMENSION_THRESHOLD = 150     # cm   (any single axis)
MASS_THRESHOLD = 20           # kg


def sort(width: float, height: float, length: float, mass: float) -> str:
    """Classify a package into the appropriate handling stack.

    The function applies two independent checks:
      1. **Bulky** — volume >= 1,000,000 cm³ OR any single dimension >= 150 cm.
      2. **Heavy** — mass >= 20 kg.

    Dispatch matrix:
        | Bulky | Heavy | Stack    |
        |-------|-------|----------|
        |  No   |  No   | STANDARD |
        |  Yes  |  No   | SPECIAL  |
        |  No   |  Yes  | SPECIAL  |
        |  Yes  |  Yes  | REJECTED |

    Args:
        width:  Package width in centimeters (>= 0).
        height: Package height in centimeters (>= 0).
        length: Package length in centimeters (>= 0).
        mass:   Package mass in kilograms (>= 0).

    Returns:
        One of ``"STANDARD"``, ``"SPECIAL"``, or ``"REJECTED"``.

    Raises:
        TypeError:  If any argument is not a numeric type (int or float).
        ValueError: If any argument is negative.
    """
    # --- Input validation (fail fast at system boundary) ---
    for name, value in [("width", width), ("height", height),
                        ("length", length), ("mass", mass)]:
        if not isinstance(value, (int, float)):
            raise TypeError(f"{name} must be a number, got {type(value).__name__}")
        if value < 0:
            raise ValueError(f"{name} must not be negative, got {value}")

    # --- Bulky check: volume OR any single oversized dimension ---
    volume = width * height * length
    bulky = volume >= VOLUME_THRESHOLD or max(width, height, length) >= DIMENSION_THRESHOLD

    # --- Heavy check: mass at or above threshold ---
    heavy = mass >= MASS_THRESHOLD

    # --- Dispatch decision (most restrictive first) ---
    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"
