# Actual six-chart continuations of the R459 space equators

The complete target is b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db. The two parent motions have different equatorial shapes. Their quantitative exact annulus conclusions are in R459. The figures below come from evaluations of actual positions on finite grids.

## Time interpolation at the incoming rim

For the first family the 96-mode physical front contains nine actual time nodes on each side. The time spline interpolates the displacements from the exact moving binormal Cauchy jets. The displacement and its first two radial derivatives vanish at the equator. In field 36dfd3406d6301080ed83d44da6d42a51278bec764aafdc4873054bb0c6ef05b the 19-phase plateau maximum is .000167493939 at latitudes $v\ge.973$, with maximum absolute principal curvature 1.712113. The full short joining belt has .015127500 and 2.344509. The six seam jet discrepancies in a common length coordinate are at most $2.23\cdot10^{-15}$. The sample material bound is .18575766.

For the explicit vertical wave of amplitude .02 the 64-mode front has five time nodes on each side. The complete field e1c4280facc2cd988a2f60e527a0d0591314496c3feb100204414a68b498b4a7 gives .000117437973 and 2.688401 on the plateau, and .537797647 and 9.081565 on the joining belt. Its separate eleven-phase six-chart pass gives .536103531 and 9.081559. The actual input, time representation and nonzero material motion are those of the explicit family.

## Wider closed return

For $v$ below a genuine incoming edge $e$, write $D=X_{\rm incoming}-X_{\rm exterior}$ on the received band. Evaluate
$$
  6D(e+a\tanh((e-v)/a))-8D(e+2a\tanh((e-v)/a))+3D(e+3a\tanh((e-v)/a)),
  \qquad a=(1-e)/3.
$$
Multiply by the quintic smooth step from zero at the far latitude to one at $e$. Add the result to the registered exterior. The coefficients give $\sum a_i(-d_i)^k=1$ for $k=0,1,2$. The hyperbolic tangent has zero second derivative at the splice. All six spatial jets come from one position. The exterior splice has zero displacement through order two. The two equatorial charts retain their original incoming positions beyond the splice.

With the undeformed 13b outer body as the exterior, the explicit family at edges .85, .91 and .96 and far latitude zero gives full-grid peaks .3662500, .2180432 and .1298797. Their curvature maxima are 3.98545, 4.11175 and 5.62491. The grid has both radial offsets, all six charts, 37 angular nodes and 9 phases. A separate explicit $C^2$ Hermite return of the Cauchy two-jet in signed meridian length gives .112453 and 2.95335 on an outer-region grid, with its far splice at .65. The reference ODE calculation in standard JavaScript reproduces $\beta=-.38830296936$, $G(1)=2.23396703319$ and $K_g(1)=-.60327018155$. The meridian integral in that prototype uses trapezoidal quadrature. The material and curvature evaluations are numerical.

## Physical Gram steps

Use the complete signed native radius and the original diagonal $(E,G)$. Each trial adds Cartesian quintic radial splines times complete sine/cosine angular columns to the actual position. Three coefficients at each radial end are removed, making every correction vanish through order two. The Jacobian contains all three entries of the normalized first form, including $\sqrt2 F/\sqrt{EG}$. Each physical direction comes from a sparse coupled normal equation. Two distinct angular/radial grids evaluate the true nonlinear metric and principal curvatures. At the end a cubic time spline in the rotating frame defines every intermediate physical position.

For the explicit family, far latitude .22 and incoming edge .91 give the physical parent 53ad79e4007698248c3a0e369f18ea23a999dc18055972c9170c5992559adb88. Five phases on each side, 14 radial spans and angular orders through 9 gave 28 accepted steps. The actual archive 2b807ee540f2a71b5ac19ce65bc3b66e59820fb9b886cffeecfa9870f29afc68 defines dc18ecb50288feb3c7cfeb18c778efc9ddb182d2da1a77bedd28e1daaf0f89b7. A separate full 27 by 61 by 13 observer found Gram peak .199104297 and curvature 4.120040. On the positive target curvature nodes the minimum signed root was $-.213245$. These numbers leave both the precision and the thickness conditions open.

The source commands are
```
python scripts/3f95_strong_waist_reflected_cauchy_return.py explicit FRONT --edges .85 .91 .96 --grid 20 37 9
python scripts/3f95_strong_waist_cauchy_return_solve.py explicit FIT.npz FRONT --left .22 --edge .91 --spans 14 --modes 9 --steps 7
node scripts/3f95_strong_waist_geodesic_space_return.cjs
```
