"""Estimate section lift from a synthetic airfoil pressure distribution."""

import argparse
from math import log2


def pressure_difference(chord_fraction: float) -> float:
    """Return lower-surface Cp minus upper-surface Cp."""
    return 6 * chord_fraction * (1 - chord_fraction)


def lift_coefficient(panels: int) -> float:
    """Integrate the pressure difference with the composite trapezoidal rule."""
    spacing = 1 / panels
    interior = sum(pressure_difference(i * spacing) for i in range(1, panels))
    endpoints = (pressure_difference(0) + pressure_difference(1)) / 2
    return spacing * (endpoints + interior)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panels", type=int, default=8, help="coarsest grid size")
    args = parser.parse_args()
    if not 2 <= args.panels <= 100_000:
        parser.error("--panels must be between 2 and 100000")

    exact_lift = 1.0
    previous_error = None
    print("Panels        Lift    Absolute error    Observed order")
    for panels in (args.panels * 2**level for level in range(4)):
        lift = lift_coefficient(panels)
        error = abs(exact_lift - lift)
        order = "-" if previous_error is None else f"{log2(previous_error / error):.3f}"
        print(f"{panels:6d}  {lift:10.6f}  {error:16.8g}  {order:>16}")
        previous_error = error


if __name__ == "__main__":
    main()
