# A new intrinsic-distance system on the restored thin-lid lobe

**Numerical evidence, incomplete.** The actual compensated five-seam surface was reused as one initial physical object. A new joint search varied its Cartesian position, an intrinsic distance function and one radial Gaussian-curvature profile. Its 305-column physical derivative passed a fresh central-difference check with relative error $6.174\,10^{-9}$. One linear minimax system and eight actual step sizes produced no accepted physical change. The complete initial fields, differential check, linear system, every trial and final unchanged state have been preserved. No earlier seam search, spatial optimization or directed geometric cover was repeated.

The object is the [five true transverse seams](2026-12-06-the-five-thin-lid-seam-images-separate-the-true-positive-transverse-diagrams-from-the-failed-interpolated-axial-clock.md), with the same circular Enneper hard disk, raised floor, full curtain, two fans and original arclength neck. The static lid still has $c=.05$. The new calculations do not use the distinct nonround $p=1.4$ wing.

## What was solved

For the actual position two-jet $X$, put
$$
 g_{ij}=X_i\cdot X_j,\quad
 h_{ij}=N\cdot X_{ij},\quad K=\det h/\det g .
$$
The free scalar $s$ was constrained toward $|\nabla s|_g^2=1$, while $K$ was constrained toward a single function $k(s)$. Its two endpoint circles were also tested through the Jacobi equation
$$
 f''+k(s)f=0,\qquad
 f(0)=q(1+q^2),\quad f'(0)=\frac{1+3q^2}{1+q^2},
$$
with desired last values $f(L)=1.04,\ f'(L)=1$. The eikonal and curvature conditions come from the existing intrinsic normal-flow criterion. A genuine regular distance foliation reaching both circles, with all angular Jacobi data fixed at the hard circle, would supply a rotational metric. A small finite residual alone does not establish the required global coordinates or a one-ppm metric.

The physical columns were three independent Cartesian components of eight radial degree-five spline functions and angular orders zero through four. Each scalar basis vanishes through second order at the two material ends. The scalar distance had the same 72 columns, one additional length column and 16 independent radial-curvature columns, giving $216+72+1+16=305$ variables. The finite basis is only a numerical search space. It is not an assertion that a fixed finite angularly analytic continuation can evade the previously proved rigidity statements.

The derivatives use only the existing physical two-jet. For a Cartesian field $V$,
$$
 \dot g_{ij}=X_i\cdot V_j+X_j\cdot V_i,\qquad
 \dot N=-X_i g^{ij}(N\cdot V_j),\qquad
 \dot h_{ij}=N\cdot V_{ij}+\dot N\cdot X_{ij}.
$$
Thus
$$
 \dot K=\frac{h_{22}\dot h_{11}+h_{11}\dot h_{22}-2h_{12}\dot h_{12}}
                  {\det g}
            -K\,\mathrm{tr}(g^{-1}\dot g),
$$
and, writing $v=g^{-1}ds$,
$$
 \frac{d}{da}\big|_{a=0}|d(s+a\dot s)|^2_{g+a\dot g}
 =2v^i\partial_i\dot s-v^i\dot g_{ij}v^j .
$$
The two eigenvalue derivatives were evaluated in their actual generalized unit directions as $v^\top(\dot h-\kappa\dot g)v$. The endpoint Jacobi sensitivities were integrated with the same profile, not inferred from separate fitted circles.

The source two-jets use numerical quadrature of a specified continuous $C^2$ seam surgery. This calculation checks the new Cartesian columns on those values. It does not identify a finite quadrature sum with an exact differentiated integral.

## Actual outcome

The initialization integrated the geometric mean of the radial perpendicular speed over the *native* material parallels. Its total proposed distance was $2.99204131417$. On the work and independent layouts the eikonal residuals were respectively $715.040111817$ and $714.796608428$. The independent Gaussian-curvature residual, divided by four in the objective, was $.961737241$. The mean-curvature fit used to initialize $k$ is a fit to the actual **Gaussian** curvature; no radial mean-curvature restriction was imposed.

The corresponding Jacobi endpoint was
$$
 f(L)=31.4977819181,\qquad f'(L)=38.0585775456,
$$
far from the prescribed last circle. These values are diagnostics of this proposed scalar clock and radial target. They are not an intrinsic invariant of the closed physical image and do not exclude other coordinates or other physical shapes.

The unchanged initial images were geometrically well behaved at the new finite points. Maximum absolute curvature was $2.000551346$, all six self-ball orders differed from zero by less than $8\,10^{-16}$, and the new upper/lower comparisons were positive. The finite enclosure expression for initial diameter was $4.985181326$; this sample-dependent value is not substituted for the already proved continuous closed-body diameter.

The linearized work-grid curvature bounds did not control the independent points after moving the actual surface. At the smallest tested step $1/128$, the independent eikonal residual decreased to $710.096148450$, but curvature rose to $2.001817574$ and a self-ball surplus became less than $-8.67\,10^{-7}$. All eight step sizes were rejected. In particular the source is not another purported successful metric-refinement sequence.

The next calculation must use the retained arrays and linear system. Native clock conditioning is a material issue; its large residual should first be addressed with coordinates adapted to the real surface. Independent curvature and the actual closest ball pairs must enter the next physical linear constraints, rather than only rejecting them after the work-grid solve. A different physical basis may use ambient derivatives to avoid turning a moderate native coefficient into a large spatial derivative. Any new initial metric remains a search input until one target is actually fixed.

## Reproduction and saved data

Source: [the full initial-lobe solver](../scripts/r940_solve_the_actual_initial_thin_lid_lobe_for_an_intrinsic_distance_and_one_radial_curvature_with_true_cartesian_two_jet_columns.py), Git blob **be0a50ae8d0e55f6b59db80a45046976f65862b6**; source SHA256 **c8db1bef39b1c72841e3b9660b2a99900bbf62b4b0472a1e626a34659764c695**.

Input: [one actual initial lobe](../computations/20261206-one-actual-initial-lobe-with-free-intrinsic-distance-and-radial-curvature.json), Git blob **5a130d9aeede717f343c8a68956a8c9df54c45cd**. The physical parent is core blob **ae0da66be45ad95c9b4bed389268fc8812b9b258**, implicit-source blob **c6efb1d39031cf4c628aaf5891d5eab800f67254**, and compensated-source blob **41dbc95d07879d63294fc6eda70e17196b41c2ac**. The five width factors were $[1/8192,1/128,1/128,1/128,1/128]$, with each tail $.020$ times its piece width.

Actual run **47641375718**, job **146056334748**, trigger **16c74d3a6350080cce42c1397bd8342c09452990**; scientific wall time **160.867537299 seconds**. The constructor and new layouts made **16,746** actual seed point queries. There was one new finite-difference check, one new minimax solve, eight new actual amplitudes and zero accepted changes.

Artifact **15984740090**, **77,345,942 bytes**, SHA256 **0fd5d8540f1c332f6f9bd405a7d0038b65184a79c8250d191f203e0ed4143bca**. It contains the scalar-clock initialization, both complete initial six-jet layouts, all new differential data, the exact finite linear system, eight complete trial states and the unchanged final state. Generated arrays remain outside the repository.
