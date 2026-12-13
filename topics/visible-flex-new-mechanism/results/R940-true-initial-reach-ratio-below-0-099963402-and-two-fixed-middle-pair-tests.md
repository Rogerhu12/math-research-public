# An initial reach ratio below .099963402 and two fixed-middle pair tests

**Proved.** The [six-field noncentral seventeen-pose trial](../notes/R940-physical-middle-corrections-and-cubic-paths-on-the-refined-disks.md#angular-knots-and-the-physical-seventh-correction-for-seventeen-positions) with sampled error below 46.679 ppm fails the reach ratio already at the initial pose. This statement uses the **actual initial diameter**, not its prescribed upper bound. A uniform change of physical scale, the comparison metric and arbitrary material diffeomorphisms leave this failure intact. This is a different trial from the six-field actual-middle 72 ppm certificate.

Use [the directed point evaluator](https://github.com/Rogerhu12/math-research-public/blob/7d572be4b0d3af6a92a0c40e8ab48b03c741f568/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7d572be4b0d3af6a92a0c40e8ab48b03c741f568/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49054746124, archive 16654816992 SHA-256 545f62ffd15c9c901c8801e372b0c382d398f693cbfcb1b811883bac7579e43c, witnesses.json SHA-256 4b1d258170f8030698498db6b1fbbcc384ee73514d0ec85d2445fb4228f9bf53. The input coefficient files and their hashes are specified by the three tests in that parameter file. The seventeen-pose trial uses the six-layer displacement of run 49018985976. The fixed-middle eleven-layer input below is from run 49033923698.

As in the [material two-form test](./R940-the-tenth-moving-five-positions-need-more-than-1-29500537-ppm-even-on-one-directional-test.md), use exact dyadic coefficient data and the indicated decimal parameters, physical scale $s=\exp(x_0)$, radial Bernstein subdivision and 184-bit ball arithmetic. In the seventeen-pose calculation the angle is $\phi=q\pi/960$ with 480 angular panels per quadrant. The analytic data use the degree-17 angular model and each cubic uses its own angular knot interval. In each physical coordinate take the derivatives of the sum, including every correction. At $(v,q)=(.07577385,114)$ the first derivatives in the common frame are $U=X_v/L$, $W=X_\phi/C$ for $X$ in scale units, and $N=(W\times U)/|W\times U|$. The physical curvature eigenvalues are those of
$$
 \frac1s
 \begin{pmatrix}
 N\cdot X_{vv}/L^2&N\cdot X_{v\phi}/(LC)\\
 N\cdot X_{v\phi}/(LC)&N\cdot X_{\phi\phi}/C^2
 \end{pmatrix}
$$
relative to the Gram of $(U,W)$. In the script the mixed derivative row has an extra $1-v$ and a tangent addition, so its normal projection is divided by $1-v$. The angular second row also contains an immaterial tangent subtraction. At $(.45375,209)$ use the norm of the physical position. The resulting enclosures are

$$
\begin{aligned}
 .41839500261&<\kappa_+<.41839500262,\\
 -3.34971539541&<\kappa_-<-3.34971539540,\\
 1.49321061671&<r<1.49321061672 .
\end{aligned}
$$

The three physical mirrors imply that the negative of the second position is on the same initial surface, so $D_0\ge 2r$. A tangent-direction limit of the normal chord bound gives reach at most $1/|\kappa_-|<.29853282502$. Hence
$$
              \frac{\operatorname{reach}(X_0)}{D_0}
       \le \frac1{2r|\kappa_-|}<\frac1{10.0036611828}<.099963402 .
$$

## The separate five-pose fixed-middle calculation

Use the entries named **frozen**, now with $q\pi/10080$ and 2520 panels per quadrant. For the first test truncate the same archived sequence after ten layers. Evaluate the angular cubic using the interval containing the requested foot, reflected in the exchanged label when appropriate. At the exact radial knot $.128$ evaluate the first Bernstein coefficient on its right, which avoids an indeterminate zeroth power at the endpoint. All layers are $C^2$ across their own interior knots. In the earlier linked two-form test's notation take $A,B$ in the displayed label order. The upper generalized eigenvalue of $(A-B,A+B)$ in ppm lies in the following open intervals, with $A+B$ checked positive definite.

|Layers|Labels|$v$|$q$|$10^6\lambda_+$|
|---:|---|---:|---:|---|
|10|36, 9|.128|846|$(1.75741668887,1.75741668888)$|
|11|36, 9|.128|846|$(1.40114544029,1.40114544030)$|
|11|9, 18|.0461915|486|$(1.40484129415,1.40484129416)$|

A common relative budget $e<1$ implies $(1-e)A\le(1+e)B$, hence $e\ge\lambda_+$. These lower bounds hold even on allowing every positive definite comparison metric, with the five actual labeled maps held fixed. They do not constrain a further change of those maps.