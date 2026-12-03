# Airfoil Lift Integration

How many points along an airfoil chord do you need to get a good estimate of lift? This small Python project looks at what happens to the error as you divide the chord into smaller intervals.

## Try it

All you need is Python 3.9 or later.

```bash
python lift.py
python lift.py --panels 16
```

The first command starts with 8 panels and doubles the count three times. The second starts with 16. The output shows the lift coefficient, its absolute error and how quickly the error falls.

## What the script calculates

At zero angle of attack, the lift coefficient due to pressure is the integral along the chord of the lower-surface pressure coefficient minus the upper-surface pressure coefficient. Here, `s = x/c` is the position along the chord, from 0 at the leading edge to 1 at the trailing edge.

The example uses `6s(1 - s)` for the pressure difference. Its antiderivative is `3s² - 2s³`, so the exact lift coefficient is 1. The Python script estimates that integral using the composite trapezoidal rule.

## What happens when the panel count doubles

| Panels | Lift coefficient | Absolute error |
| ---: | ---: | ---: |
| 8 | 0.984375 | 0.015625 |
| 16 | 0.996094 | 0.00390625 |
| 32 | 0.999023 | 0.0009765625 |

Each time the panel count doubles, the error drops to a quarter of its previous value. That is the second-order convergence expected from the trapezoidal rule for this curve.

The pressure curve is synthetic and was chosen because its integral can be checked by hand. In a CFD mesh study, the pressure distribution can also change as the mesh is refined.

A natural follow-up would be to try Simpson’s rule. Because the pressure curve is quadratic, Simpson’s rule should recover the exact integral up to rounding error.
