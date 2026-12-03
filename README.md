# Airfoil Lift Integration in Python

How does the resolution of a pressure distribution affect the calculated lift? This project integrates a synthetic pressure distribution along an airfoil chord and compares the numerical result with an exact answer.

## Run the example

Use Python 3.9 or later. No third-party packages are required.

```bash
python lift.py
python lift.py --panels 16
```

With the default settings, the error falls from 0.015625 at 8 panels to 0.00390625 at 16 panels. Doubling the number of panels reduces the error by a factor of four.

## Model and exact check

Let `s = x/c` denote the position along the chord. For a two-dimensional section, the chordwise integral of the lower minus upper pressure coefficients gives the normal pressure-force coefficient. At zero angle of attack, that normal direction is the lift direction. This example considers pressure forces only.

The synthetic difference is `6s(1 - s)` for `0 ≤ s ≤ 1`. Its antiderivative is `3s² - 2s³`, so the exact lift coefficient is 1. The script divides the chord into equal panels and uses the composite trapezoidal rule. For consecutive grids, it estimates the order as `log2(coarse_error / fine_error)`. The error ratio of four corresponds to second-order convergence.

The example verifies the integration against an analytic result. The synthetic pressure curve does not represent a particular airfoil or an ANSYS Fluent result. This study measures integration error for a known curve. A CFD mesh study would also need to account for how the computed pressures change with mesh refinement.

## A first extension

Add composite Simpson's rule, then compare it with the trapezoidal rule on the same grids. Predict the result before running the code. Why should a rule that integrates polynomials up to degree three exactly recover the lift for this quadratic pressure curve?
