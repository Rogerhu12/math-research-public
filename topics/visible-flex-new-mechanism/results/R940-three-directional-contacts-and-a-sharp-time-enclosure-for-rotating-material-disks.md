# Three directional contacts and a sharp time enclosure for rotating material disks

**Proved.** This gives a whole-time comparison and a separation oracle for the physical solve in [this script](https://github.com/Rogerhu12/math-research-public/blob/9c0e424a1b667182ebc9c098cdbd354c5746d65c/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/9c0e424a1b667182ebc9c098cdbd354c5746d65c/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48859429718. The script uses the sufficient three-matrix test below. The exact oracle does not require adding time samples. The comparison is restricted to rotationally invariant metrics, with no imposed meridian speed. This is a restriction on the current construction.

## One latitude at all times

Write $Z_s(v,\theta)=(1-s)Y_0(v,\theta)+sY_1(v,\theta)$ in common physical coordinates, with material angle $\theta=\phi+\gamma(s)$, where $\gamma$ is any continuous phase. Assume the prescribed maps have the same two vertical mirrors and the affine physical maps are immersions. Use a rotation-invariant scaled coordinate frame at a fixed regular latitude. Let the matrices of the two physical derivatives there be $A(\theta),B(\theta)$, each with two columns in $\mathbb R^3$. Write
$$
 D=B-A,\qquad H_s=(A+sD)^T(A+sD).
$$
The set of comparisons at a fixed latitude for a rotational tensor is independent of the phase since every body angle is tested at every time. The vertical mirror replaces $H_s$ by its conjugate by $\operatorname{diag}(1,-1)$ at the reflected argument. Thus if any positive matrix works, its diagonal part works by averaging. The unknown comparison is just $\operatorname{diag}(g_1,g_2)$.

For every body angle and unit vector $u$ in the scaled parameter plane let
$$
 p=u_1^2,\quad a=Au,\quad b=Bu,\quad d=b-a,\quad
 U=\max(|a|^2,|b|^2),\qquad
 L=|a+\tau d|^2,
$$
where $\tau$ is $-a\cdot d/|d|^2$ clipped to the unit interval, taken as zero if $d=0$. These are the exact upper and lower directional squared speeds on the whole segment, by scalar convexity. In particular $L$ is continuous even when the minimizing time is indeterminate.

The minimum relative error at this latitude is $(\rho_*-1)/(\rho_*+1)$ where
$$
 \rho_*=\max
 \frac{\sum_i \alpha_i U_i}{\sum_j\beta_j L_j},\qquad
 \sum_i\alpha_i p_i=\sum_j\beta_j p_j,\qquad
 \sum_i\alpha_i=\sum_j\beta_j=1.
$$
The weights are nonnegative and **at most three contacts in total** are needed. A contact specifies the side, angle and direction. In particular the upper contacts only require physical end times. A single lower contact on one side can compare with two upper end contacts on the other, or vice versa. Three cannot be replaced by two in the general diagonal comparison problem.

Indeed, for a proposed error $\epsilon<1$ put $\rho=(1+\epsilon)/(1-\epsilon)$. The affine function $f(p)=(1+\epsilon)(pg_1+(1-p)g_2)$ must satisfy
$$
 U\le f(p)\le \rho L
$$
at every contact. This is equivalent to the two Loewner bounds, and any solution is positive at $p=0,1$. For a finite set of half-planes in the two coefficients of $f$, infeasibility is equivalent by linear separation to nonnegative weights balancing $(p,1-p)$ with strictly positive excess of the lower constraints over the upper constraints. Normalizing each side gives exactly the comparison of sums in the formula. For completeness the set of balanced probabilities has two normalization equations and one balance equation. Any feasible vector with more than three positive weights has a nonzero perturbation on that support annihilating all three equations. Moving in either sign until one weight vanishes decomposes the original vector as a convex combination. The ratio, with positive denominator, cannot exceed both new ratios. This proves the three-contact assertion for finite sets. Adding axis constraints confines $f$ to a compact rectangle, so if the infinite set is infeasible some finite subset already is. The three-contact parameter space is compact after allowing zero weights, and the immersion condition keeps all denominators positive. This proves the formula with attainment.

As a sharpness example for diagonal comparison take the two forms $\operatorname{diag}(2,1)$ and $\operatorname{diag}(1,2)$ together with the two forms $I\pm\frac14\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. The axis upper contacts force $f(0),f(1)\ge2$, while the diagonal lower contact gives $f(1/2)\le3\rho/4$. The constant 2 attains $\rho=8/3$. Any two-contact equality would need the same $p$ and simultaneously $U=2$ and $L=3/4$ at this $p$, which is impossible. This example concerns the comparison problem alone.

## Exact time separation and a bound using only three matrices

For testing a given diagonal comparison at an angle, the upper Loewner inequality needs only the endpoints. For the lower inequality form
$$
 Q(s)=H_s-(1-\epsilon)g .
$$
It is necessary and sufficient that both diagonals and the determinant be nonnegative at the endpoints and their respective internal stationary points. These are scalar polynomials of degrees at most $2,2,4$. Their nonconstant derivative root problems have degree at most three. A constant polynomial needs only one value. A negative eigenvector at any failure supplies a new contact by the clipped formula. This reduction leaves the angular and radial continua to be controlled.

There is also a quantitative certificate with no root solves. For $n\ge2$ the degree-$n$ Bernstein matrices of $H_s$ are exactly
$$
 P_j=H_{j/n}-\frac{j(n-j)}{n^2(n-1)}D^TD,\qquad 0\le j\le n.
$$
Indeed in the Bernstein expansion of $s^2$ the coefficients are $j(j-1)/(n(n-1))$, by the second factorial moment of a binomial variable. At degree two the middle coefficient is the symmetric mixed matrix $(A^TB+B^TA)/2$. If all $P_j$ pass, the full segment passes by convexity. Conversely if the entire segment passes at error $\epsilon$, then
$$
 \tfrac14D^TD=\tfrac12(H_0+H_1)-H_{1/2}\preceq2\epsilon g,
 \qquad
 (1-\epsilon-8\epsilon\,\lfloor n^2/4\rfloor/(n^2(n-1)))g
 \preceq P_j\preceq (1+\epsilon)g.
$$
The lower constant is sharp for even $n$. In orthonormal parameter coordinates let the first column of $A+sD$ be $\sqrt{1-\epsilon}\,e_1+(2s-1)\sqrt{2\epsilon}\,e_3$ and the second $e_2$. At the midpoint both the loss bound and the lower coefficient bound are equalities. In the actual disk application the mixed coefficient can therefore overstate the error by a factor up to three. A failed mixed test alone never justifies rejecting the segment.

These estimates compare a single fixed $g$ over the whole time interval. At zero error they force $D=0$ in the physical frame for any fixed affine span. For approximation to a true nonconstant physical path the number of spans or the time space itself must be allowed to refine, with the metric and physical data fixed as required in the topic. A pure angular phase on one stationary image cannot supply the image motion.