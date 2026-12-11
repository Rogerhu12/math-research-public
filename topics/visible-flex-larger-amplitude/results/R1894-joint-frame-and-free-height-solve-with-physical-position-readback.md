# R1894. Simultaneous development of the actual meridian frames and a free disk height

**Numerical failure at both orders.** This joins the [R1886](R1886-one-scalar-conormal-condition-for-a-complete-elliptic-cap-and-its-shoulder.md) systems in one solve, including the two height derivative conditions on their shared latitude. The actual integrated shoulder already misses one part per million. There is no claim of tube control, exact cap development or uniform convergence.

## Physical data and unknowns

Use the fixed polynomial profile WORD=0 from R1736, with $b=.004$, $e=.332$, $L=.2415(1+\delta_0)$ and numerical $d=.00000294301450533$ inside the balanced bracket. The computation uses this one representative throughout. It does not identify the exact zero $d_*$. The two aligned endpoint formulas are differentiated first. Their common metric is taken from the first, including its nonzero mixed coefficient. Both the intrinsic shoulder arrays and the polar metric, curvature and connection arrays are checked against the second end.

On $0\le x\le3.2$ the frame angles interpolate along the continuous small angular differences. Add Legendre polynomials of $2x/3.2-1$ times sines in elevation and azimuth and cosines in conormal angle. Except for even azimuthal modes these perturbations have a factor $x/3.2$. On the entire upper disk take the affine interpolant of the actual two vertical coordinates, plus
$$
 \rho^m P_k^{(0,m)}(2\rho^2-1)\cos(mq),\qquad
 \rho=G_{\rm ode}(3.2)/G_{\rm ode}(x).
$$
The constant is omitted. All corrections are multiplied by $4t(1-t)$ times a Chebyshev polynomial of $2t-1$. Unlike a fixed Dirichlet solve, the unknown disk changes both its boundary values and its transverse derivatives. It is regular at the tip by construction.

Use the three exterior derivative components divided by $vh$ and the scalar height equation $\det_g H(Z)/K-(1-|dZ|_g^2)$. The polar derivatives used with the metric inverse $(a,b;b,c)$ in orthonormal *parameter-plane* directions are $u=Z_r,v_0=Z_q/r$. At the rim use both
$$
 \sin\alpha-v_0\sqrt{c-b^2/a},\qquad
 \cos\omega\cos\alpha+(au+bv_0)/\sqrt a .
$$
These formulas are tangent and inward conormal matching in the actual metric. The solve uses the explicit numerical weights, Gauss defect and one-sided curvature, slope and sign penalties in the [source](../scripts/r1894/coupled.py). The local Jacobians are assembled before the temporal normal equations. Directional differences at $2\cdot10^{-7}$ gave errors below $9\cdot10^{-11}$ in both tested contractions, normalized by one plus the magnitude of the compared scalar.

| Shoulder orders | Disk orders | Time coefficients | Fit grid $(x,q,\rho,t)$ | Accepted steps | Final squared objective |
|---|---|---|---|---|---|
| 8,8 | 8,4 | 1 | 16,23,10,3 | 14 of 20 | .00139943708 |
| 12,11 | 10,5 | 3 | 23,35,13,6 | 22 of 28 | .00024960032 |

The squared objectives use different grids and phase counts. In both jobs the next 18 damped trials gave no strict floating point decrease. The jobs exited with ArithmeticError and uploaded the last accepted states. No remaining step was counted as paid. The independent return restored those exact archives by SHA256, verified their accepted counts and executed **only** the post-fit diagnostics, with no minimization.

## Independent positions

The independent field grids are $(37,65,20,11)$ and $(49,83,23,15)$ with shifted angles and different phases. The finer model still has a normalized exterior derivative component above .03417, disk height defect above .02226 and conormal mismatch above .000362. Penalties on the eigenvalues of a formal second form are not physical curvature bounds.

To test the spatial positions, integrate $vT$ at the waist by periodic Fourier antidifferentiation, fixing the center. At each material angle integrate $aT+hD$ in $x$ by a Chebyshev antiderivative, then differentiate those **positions** by Fourier differentiation in $q$. Use the actual $F_x$, and compare the mixed and angular products to the fixed metric, scaled by $\sqrt{g_{xx}g_{qq}}$ and $g_{qq}$ respectively. The longitudinal metric is built in. On the $65\times256$ and $89\times320$ grids the two physical endpoints were recovered within $5.1\cdot10^{-15}$ in position. Their angular errors are below $1.8\cdot10^{-13}$.

| Order | Phase | Mixed error | Angular error |
|---|---|---|---|
| First | 1/4 | .0253354 | .0819256 |
| First | 1/2 | .0165036 | .0327850 |
| Second | 1/8 | .0103243 | .0304641 |
| Second | 1/4 | .0079335 | .0096747 |
| Second | 1/2 | .0055750 | .0068735 |

Even on the second grid the early phases are worse than the middle. These are direct sampled obstructions for these fitted fields. They do not rule out a different phase law or different coefficients for this metric.

[Run, input and archive identities](../notes/r1894-coupled-returns.json) include both unsuccessful exits and the two independent returns. The immutable workflow supplies the WORD=0 source and its dependency by pinned commit and blob, using Python 3.12. To reconstruct the return source, replace the consecutive lines in the first source starting at the four-space-indented assignment of zeros to z and ending immediately before the four-space-indented assignment to fitted by [the restoration block](../scripts/r1894/restore.inc). The saved state is the numerical input to any continuation. Original runs 48755610242 and 48756423799 are separate.
