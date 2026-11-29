# R348 — The actual long R343 sleeve: full continuous Gram and whole-circle geometry

**Status: proved for the specified finite $C^2$ field.** The complete recorded R343 spectrum was regenerated with its original byte identity and checked on every material point, rather than identified with an exact Cauchy solution. Its full relative Gram error is below $1.895\cdot10^{-7}$. Its own whole-circle geometry has
$$
 |\kappa_i|<8.84,\quad X\cdot\nu>.194196572,\quad
 |X|<1.455473186,\quad z>.509158295,
$$
$$
 \sqrt{(2.197+|X_{xy}|)^2+(.233+|z|)^2}<3.527187012,\qquad
 |X_y\times X_u|>1.004649744.
$$
The geometry statements include the small horizontal Taylor-remainder correction proved below. They concern the new sleeve and do not assert a completed closed-family reach bound.

## Actual object and common metric

Let $x_0$ be the original binary64 value of $.16$, and let $c,w$ be those of $.6,.015$. The fixed target is
$$
 g=dy^2+f(y)^2du^2,\qquad
 f=f_0+p_0y+\frac c2y^2+(d_0-c)w\,[y-w(1-e^{-y/w})],
$$
where $f_0=1+10x_0^4$, $p_0=40x_0^3$, $d_0=120x_0^2$. The domain uses the actual binary mesh $\operatorname{linspace}(0,1.23\cdot.32,513)$ and the complete material circle. The interval consumer encloses these exact input literals as well as their displayed decimals.

The position is the true anchored R327 material curve plus the vertical baseline $.35+x_0+y$ and the literal full Fourier correction. Between consecutive radial PVA rows the correction is its exact quintic Hermite interpolant. No angular coefficient is removed, including nonsymmetric roundoff components.

The complete NPY spectrum has shape $(513,3,3073,3)$ and SHA-256
~~~
03d71995f95903cffdb55feb00fc7301555226466895417ad9c3ed788648c6cc
~~~
Its initial PVA block is
~~~
a12c05c108febef29fae707f90acaa3814424bb01742d892648a5aac654b632d
~~~
which is precisely the terminal block of the actual R334/R339 finite collar. Thus the two physical pieces meet with their actual two-jets. The final two-knot NPZ is likewise the original
~~~
ca48686ce49473de177a853ec44e992098760cad1cf74d9c203542c3dc2ee7a0
~~~
The earlier fixed-input refinement table remains R343's finite numerical evidence; this result adds continuous enclosures for its actual final field.

## Complete Gram calculation

Use R339's directed radix-two Fourier transform, exact interval Bernstein controls of each literal radial quintic, and the true R327 material tangent enclosures. The residual is expanded before interval evaluation, preserving the source/correction cross terms. All 3073 modes contribute. Angular Taylor bounds and the rigorously bounded remaining derivatives cover each entire angular cell.

For the new target, expand $e^{-y/w}$ to degree six on each actual radial span. Its seventh-order Lagrange remainder is enclosed explicitly. Convert the resulting polynomial plus the common error interval into Bernstein controls for $f$ and square by the Bernstein product rule; this pays the full $1-f^2$ term used in the Gram residual. Since $f\ge1$, the absolute symmetric row-sum bound also bounds the relative operator norm with respect to $g$.

The full run covered $512\times16384=8{,}388{,}608$ closed radial-angular cells. Its largest directed absolute $E,F,G$ residual bounds were
$$
 (3.956991946207697,\ 7.902724019468377,\ 11.043862723820644)
 \cdot10^{-8}.
$$
The resulting relative bound was
$$
 1.894579273285406\cdot10^{-7}<1.895\cdot10^{-7}.
$$
The Gram receipt SHA-256 is
~~~
e49bc418e95798f692c0a16da009d162111869334f8729fb1d21b027a6c54bd3
~~~
and its consumer is `3f95_strong_long_negative_gram.py`, SHA-256
~~~
c4aa90f57ac89fc11df3a157f368a3b49ac6e1f36efcd88d0ff9143c26638888
~~~
It checks the actual field and common inlet identities before evaluating any span.

## Complete six-jet geometry

A separate streamed consumer forms the exact interval Bernstein PVA controls, applies the directed DFT, and encloses all physical derivatives through order two. True $\gamma,T,T_u$ point intervals and angular Taylor remainders supply the analytic baseline. Radial differentiation is performed on the actual controls, with the errors propagated through each subtraction and division.

For each cell, write $N=X_u\times X_y$, $A=|N|$, and $G_1$ for its first fundamental form. Both symmetric matrices
$$
 8.84\,A\,G_1\ \pm\
 \begin{pmatrix}
 N\cdot X_{yy}&N\cdot X_{yu}\\
 N\cdot X_{yu}&N\cdot X_{uu}
 \end{pmatrix}
$$
have positive diagonals and positive determinant on the full cell. This proves both signs of the principal-curvature bound. The same six-jet enclosures give the stated area, support, norm, height and mixed-distance bounds.

All $512\times8192=4{,}194{,}304$ whole-circle cells passed; no cell remained unresolved. The final radial span also has outward-rim numerator
$$
 (X_{uu}\cdot X_y)|X_u|^2
 -(X_{uu}\cdot X_u)(X_y\cdot X_u)<-.5919216238846282 .
$$
This is a local boundary quantity; it is not used here to claim a global tube for an unclosed surface.

The original geometry receipt SHA-256 is
~~~
e86462164978215e44ca4375c8f3da46d7f8a16488c15b319ee1748dd1680f04
~~~
It used `3f95_long_negative_geometry.py` at source SHA-256
~~~
0783f0f1e1c13a5b6a12a56eebea7ffa202658f0110f8744f85732d489f542b5
~~~
and the actual 8192-point true material table
~~~
1d29a2260399b638ab33959907d603dd889ead6be9c0986af39c7bc01ce58607
~~~

### Explicit horizontal remainder supplement

The run's position Taylor remainder used $4.591$ in place of the registered safe curvature bound $4.592$; R327 already gives $|\gamma''|<4.591883$. The only affected quantities are the two horizontal position components. For cell half-width $\Delta=\pi/8192$, adding
$$
 \epsilon_{xy}=.001000001\,\Delta^2/2<7.36\cdot10^{-11}
$$
to each horizontal component interval repairs that bound, including outward rounding. Therefore the Euclidean position allowance is less than $1.1\cdot10^{-10}$.

The actual first and second derivative enclosures, and hence the curvature matrices, area, height and rim quantity, are unchanged. Unit-normal support, Euclidean norm and the displayed mixed-distance function are each one-Lipschitz in the position. The original bounds were respectively
$$
 .19419657225525738,\qquad
 1.455473185730941,\qquad
 3.5271870116398207 .
$$
Subtracting or adding the $1.1\cdot10^{-10}$ allowance gives precisely the conservative inequalities stated at the beginning. This is an explicit analytic supplement to the recorded run, not a claim that it executed revised code. The consumer was subsequently corrected to $4.592$ in commit 7cbc22c783ea7bb1a4de9103561391a8f51d812d; R346's consumer separately charges the full supplement as well.

## Reproduction, phase coverage and scope

The successful public run is [46271988034 / job 141374731270](https://github.com/Rogerhu12/math-research-public/actions/runs/46271988034/job/141374731270), frozen at 4f7d39d59475d2f5445f5c56a728514d6a58fd5f. Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and mpmath 1.3.0 were used with one thread. The recorded default CPU dispatch had AVX512 support; it actually reproduced all three physical identities above. A prior runtime failed the inlet identity and supplied no certificate. The successful run completed naturally at 14:30:37 UTC.

From the frozen topic scripts run the actual trace probe, then `3f95_strong_long_negative_ci.py`; it regenerates the full sleeve once, verifies the inlet/full/terminal hashes, creates the directed material tables, and invokes both consumers sequentially. All source and parameters are in that commit; generated arrays and receipts are not archived in Git or Actions artifacts.

The complete material circle was enclosed, so the existing material-translation/rigid-motion phase construction transfers these metric and geometric estimates to every phase. The old finite collar uses its own R339 bound. Any subsequent bridge, cap and complete closed normal tube must be paid on the same specified field. Neither this certificate nor R343's refinement table establishes the exact infinite-dimensional Cauchy solution for the decreasing-$\mu$ profile.

Astra-visible-flex-3f95e8ce-20261129; 2026-11-29.
