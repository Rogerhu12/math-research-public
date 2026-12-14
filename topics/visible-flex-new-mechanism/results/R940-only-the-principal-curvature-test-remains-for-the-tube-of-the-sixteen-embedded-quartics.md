# Only the principal curvature test remains for the tube of the sixteen embedded quartics

**Proved by interval arithmetic.** In the notation of the [first derivative embedding test](./R940-the-sixteen-whole-quartic-pieces-form-an-embedded-motion-with-a-uniform-first-derivative-margin.md), on all sixteen whole physical quartic pieces, allow independent additive errors up to $.003$ in each of the eight quantities $x,y,U,W,z,a,b,c$. Throughout this window, off the two poles,
$$
                   X_h\cdot N_h>.396\,|N_h|^2,                       \tag{1}
$$
where $X_h$ is the horizontal projection of position and $N_h$ that of the outward unit normal. The vertical derivative and the sign of cylindrical support are already positive by the earlier result.

Consequently for any $C^2$ changes of this size satisfying the waist and pole conditions in that result, preserving the pole heights and the initial surface, the only remaining requirement for the tube at $R=.298699$ is the actual curvature bound $R|\kappa_i|\le1$ on both principal curvatures. Indeed the vertical derivative leaves no other critical height points, the poles are regular with vertical normal, and their separation exceeds $2.68$ by the [height verification](./R940-the-true-initial-diameter-and-the-third-axis-on-all-sixteen-physical-quartic-pieces.md). Apply the [cylindrical tube theorem](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md). The same diameter gives $R>.1D_0$. No curvature estimate is inferred from (1), and no common metric comparison is made here.

## Computation

[Run 49255507441](https://github.com/Rogerhu12/math-research-public/actions/runs/49255507441), [source](https://github.com/Rogerhu12/math-research-public/blob/0f133ac3093d66cca40526b058983cc64ee6f469/topics/visible-flex-new-mechanism/scripts/r940_cylindrical_support_with_a_uniform_first_jet_margin_over_the_quartic_chain.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/0f133ac3093d66cca40526b058983cc64ee6f469/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml). All inputs and interval operations up through the eight regularized components are as in the embedding test. The only modification at that stage is the smaller window.

Set
$$
 \ell=bz-cW,\qquad m=cU-az,\qquad n=aW-bU,\qquad H=\ell^2+m^2 .
$$
The outward unit normal is the normalization of $(\rho\ell,\rho m,n)$ since this is the cross product of the angle and radial derivatives scaled by positive factors. Its horizontal part is nonzero off the poles by $S=x\ell+ym>0$. Calling $T=xm-y\ell$, we have
$$
 \left(\frac{X_h\cdot N_h}{|N_h|^2}\right)^2
 =\left(\rho^2+\frac{n^2}{H}\right)\frac{S^2}{H},\qquad
 \frac{S^2}{H}=\frac{(x^2+y^2)S^2}{S^2+T^2}.
$$
The second expression retains information about the horizontal angle between the two directions.

Form two enclosures each for $S$ and $T$, using also
$$
 S=z(xb-ya)-c(xW-yU),\qquad
 T=c(xU+yW)-z(xa+yb).
$$
Take a common lower bound $s>0$ for $S$ by choosing the better lower endpoint, and the smaller of the two absolute upper bounds $t$ for $|T|$. If $A$ is an upper bound for $H$, and $u,v,r$ are lower bounds for $n^2,x^2+y^2,\rho$ respectively, all nonnegative, use
$$
     (r^2+u/A)\max\left\{\frac{s^2}{A},\frac{v s^2}{s^2+t^2+10^{-13}}\right\}.       \tag{2}
$$
For numerical enclosure the lower endpoints for the absolute values give the lower bounds after squaring. The upper bound for $H$ includes $10^{-13}$ and $r$ is rounded down by $10^{-9}$ before clamping to zero. On the accepted boxes all subsequent operations of (2) involve nonnegative operands and denominators at least $10^{-13}$ up to last-bit rounding. Even allowing $10^{-10}$ relative error on the positive expression and $10^{-12}$ absolute error from underflow and the final square root, the following rounded-down lower bounds for the unsquared ratio hold.

| Piece | Ratio greater than |
|---:|---:|
| 0 | 0.72223 |
| 1 | 0.71526 |
| 2 | 0.60019 |
| 3 | 0.49239 |
| 4 | 0.55448 |
| 5 | 0.51225 |
| 6 | 0.47262 |
| 7 | 0.39620 |

In all eight independent pieces every one of the $417\cdot480=200160$ panels passed at the initial time width, with zero unresolved panels. The exchange and mirror copies give the claimed full coverage.
