# An inward cone at the actual seam, without a third derivative across it

**Proved.** Use the [seven-component convex hull](R940-a-single-boundary-mixture-must-reproduce-all-seven-infinitesimal-motions-of-every-interior-cap-point.md), with $\phi$ the positive period-$2\pi$ material angle, $z=0$ at the rim and $z>0$ inward. Write $n=S(V,V)$ and $U=(Y,C,H)$. The immersion is only assumed $C^2$ up to the rim. Assume the **one-dimensional rim data** $U_0$ are $C^2$ on the tested arc and $k,m,n$ are $C^1$ there; there is no third spatial derivative assumption up to the rim. Put
$$
 E_x(v)=(v,-v\times X(x), v\cdot W(x)),\qquad
 r_x=k_\phi T+m_\phi V,\qquad p=m/k .
$$
Whenever $k>0$, $r_x\ne0$ and
$$
 \Delta=m_\phi^2-k_\phi n_\phi=
 (m_\phi-p k_\phi)^2+ K(k_\phi/k)^2>0,
 \tag{1}
$$
one obtains the following necessary condition if the rim point $x$ is strictly quadratically exposed in the seven entries:
$$
 E_x(r_x)\in\overline{{\rm cone}}\{U_0(y)-U_0(x): y\ \text{on the entire rim}\}.
 \tag{2}
$$
Here cone means all finite nonnegative sums. Strict quadratic exposure means that some linear functional $\ell$ satisfies
$$
 \ell\cdot(U_0(x)-U_0(y))\ge c(1-\cos(y-x))\quad(c>0)
 \tag{3}
$$
for all arclength angles $y$. A single such vector $\ell=(a,b,\lambda)$ with
$$
 (a+b\times X(x)+\lambda W(x))\cdot r_x>0
 \tag{4}
$$
rules out the disk. Testing (3)–(4) is linear in seven real multipliers. The simultaneous strict margins can be scaled. Geometrically, it costs nothing to test on a smaller projection of the seven coordinates if that already exposes the point in the forbidden direction.

At a parabolic rim the nondegeneracy in (1) just says $(m/k)_\phi\ne0$. For a transverse parabolic belt one does not need to stipulate the order of growth of curvature on the **cap** side. In particular (2) is stronger than a test on a hypothesized pole.

## Proof, including the weak normal trace

On each interior ring use the orthonormal polar frame. Its two vectors commute with the material action as intrinsic fields. For $W=\partial_\phi$, $D=\mathcal L_W S$ therefore has entries $k_\phi,m_\phi,n_\phi$. The rotation differential in the preceding proof and the formulas for $C,H$ give the exact vector equations
$$
 U_\phi=L E(-m_\phi T+k_\phi V),\qquad
 U_z=E(-n_\phi T+m_\phi V).
 \tag{5}
$$
Their rim versions hold in the following sense. For either right side integrate in $\phi$ against any compactly supported $C^1$ vector test on the arc. Move the angular derivative off the curvature entry and onto the test times its coefficient. All coefficients use only $X$, its first derivatives and the intrinsic chart, so converge with one angular derivative, while the curvature entries converge uniformly. Move the derivative back on the rim. This gives the ordinary tangential identity by uniqueness of the distributional derivative, and
$$
 \lim_{z\downarrow0}\int b_0(\phi)\cdot
 \frac{U(z,\phi)-U_0(\phi)}{z}\,d\phi=
 \int b_0(\phi)\cdot E(-n_\phi T+m_\phi V)\big|_0\,d\phi
 \tag{6}
$$
by integrating the tested second equation first on an interior interval and then to zero. It is not necessary that the integrand on the left converge pointwise.

Fix any witness of (3). Near $x$ define
$$
 \ell(t)=\ell-\frac{\ell\cdot U_0'(t)}{|U_0'(t)|^2}U_0'(t).
$$
The denominator is positive by (5); $\ell(x)=\ell$ by tangency. This $C^1$ family exposes every sufficiently close $t$ with a positive quadratic margin. Indeed the second derivative at $x$ of the original scalar trace is at most $-c$; by continuity it stays strictly negative on a product neighborhood for the adjusted multipliers. Away from the neighborhood use compactness and the original strict gap.

The convex hull principle says $\ell(t)\cdot(U(z,t)-U_0(t))\le0$ throughout this neighborhood. Apply (6) with any nonnegative smooth cutoff times $\ell(t)$. The continuous output is nonpositive, in particular at $x$. The tangency condition is $Z\cdot(-m_\phi T+k_\phi V)=0$, where $Z=a+b\times X+\lambda W$. Hence $Z^\top=\mu r_x$ and (6) gives $\mu\Delta\le0$. The identity (1) follows by differentiating $kn-m^2=K$ along a radial metric circle. Thus every strict quadratic support has $\ell\cdot E_x(r_x)\le0$. Adding an arbitrarily small positive multiple of one such support to any weak supporting functional proves the same for the latter. Closed-cone separation is exactly (2).

Two useful consequences:

* If (3) holds and $Z^\top=0$ at a nondegenerate point, adding a small multiple of $(r_x,0,0)$ preserves tangency and (3) and gives (4). Thus **every** strict quadratic support must have $\mu<0$.
* Even if $\Delta=0$ at the tested point, the exclusion by (3) and (4) holds if $r_x\ne0$ and points with $\Delta>0$ accumulate there. Use the same adjusted multipliers and continuity. In particular an isolated stationary slope on the parabolic boundary need not be lost to an exact zero.

The inequalities use the exact rim and the material clock. A finite linear program on discretized data is a way to choose multipliers and a contact point. It does not prove the required quadratic margin arbitrarily near the actual contact, still less a stability estimate for inexact one-ppm metrics.
