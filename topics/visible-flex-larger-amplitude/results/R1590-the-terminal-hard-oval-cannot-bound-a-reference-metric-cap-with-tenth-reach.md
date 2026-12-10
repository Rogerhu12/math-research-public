# R1590. A cap-wide curvature bound excludes the prescribed terminal oval on the complete R1586 metric

**Status: proved.** The test concerns every $k\in[1.65,1.80]$ on the fixed $u=.42,\eta=.006$ R1586 meridian and its actual matched $J$. Use the orientation of the initial closed surface along a continuous family of $C^2$ isometric embeddings, with reach at least one tenth the actual initial whole diameter. The material waist and its straight cylinder at the terminal time are the prescribed arclength-parametrized oval of R1586, up to one ambient Euclidean motion and its specified material marks. No finite angular degree, smooth time derivative, or global mirror condition on a moving cap is assumed.

## A necessary weak integral on the whole upper cap

Start at the upper end of the circular waist cylinder and use meridian arclength $s$ directed toward the pole. The material metric is $ds^2+r^2dq^2$. Write $d\tau=ds/r$, $p=r_s$, and denote the two diagonal and the off-diagonal entries of the actual shape in the orthonormal meridian/parallel frame by $l,n,m$, with $m$ off diagonal. In the inward orientation of the initial cap the nonlinear Gauss and the linear Codazzi equations are
$$
 ln-m^2=K,\qquad (r^2n)_\tau=r^2m_q+pr^2(l+n),\qquad
 (r^2m)_\tau=r^2 l_q.
$$
They follow from the Christoffel symbols of the radial metric. For a $C^2$ immersion the second-form components are continuous. Commuting the distributional derivatives of its $C^1$ orthonormal frame proves the same Codazzi equations weakly; products differentiated in the formula have $C^1$ frame factors and continuous connection coefficients. The fixed positive-radius domain of each test below suffices. At its initial edge $r=1$, $m=0$, $n=\kappa(q)$, the inward signed curvature of the true planar waist. These values also follow directly from the planar unit-speed curve times a vertical interval.

For real, compactly supported meridian tests $\phi,\psi$, periodic in $q$ and continuous piecewise Lipschitz in $\tau$, put
$$
 a=\psi_q-\phi_\tau-2p\phi,\quad b=\psi_q+\phi_\tau,\quad
 c=\phi_q-\psi_\tau,\qquad H=(l+n)/2,\quad Y=((l-n)/2,m).
$$
Integration by parts gives the exact physical equality
$$
 \langle\kappa\phi(0,\cdot)\rangle =
 \int_0^\infty r^2\langle aH+bY_1+cY_2\rangle\,d\tau,\qquad
 \langle v\rangle=(2\pi)^{-1}\int_0^{2\pi}v(q)\,dq .
$$
Piecewise-linear tests are legitimate by cancellation of their common traces at every interior edge. This is the weak full-cap version of the linear Codazzi equations also used on a two-rim bridge in [R1308](R1308-a-continuous-codazzi-tensor-with-the-strong-waist-and-both-actual-crossed-caps.md). The actual rigid waist, the curvature bound and the positive-curvature orientation of the present complete cap enter the following estimate.

Reach gives $|k_1|,|k_2|\le C=3.64$. Indeed the actual initial diameter is at least twice the radial distance of the point with outer-ellipse latitude $x=1/2$, by central symmetry. Its smallest axial coordinate over this scale interval occurs at $k=1.8$. The directed source checks that this diameter lower bound exceeds $10/3.64$. A normal curvature larger than the reciprocal reach would violate the tangent-plane chord formula locally.

For $K>0$ in the outer elliptic region both principal curvatures have the initial positive sign, since along the whole material motion their product is the same positive $K$. Write $A=(C+K/C)/2,\ B=(C-K/C)/2$. In this region the convex hull of the admissible pairs $(H,Y)$ is exactly
$$
 \sqrt{K+|Y|^2}\le H\le A .
$$
Every point on the lower boundary is a real Gauss value. Its rotation circle at each fixed $H$ fills the whole disk by convex combinations; concavity of $\sqrt{H^2-K}$ on $H\ge\sqrt K$ gives the stated hull. For $K<0$ the convex hull is instead $|H|\le A,\ |Y|\le B$. The endpoint circles at $H=\pm A$ have the common radius $B$ and fill each intervening disk. For either sign the upper constraints follow from $|k_i|\le C$ and $H^2-|Y|^2=K$. The symmetric box bounds remain valid at $K=0$ without choosing a sign there.

Consequently the right hand side is bounded above by integrating the support function of the appropriate hull, at the vector $(a,b,c)$. With $d=\sqrt{b^2+c^2}$, the negative-curvature support is $A|a|+Bd$. On positive curvature it is the maximum of $ah+d\sqrt{h^2-K}$ on $\sqrt K\le h\le A$. This is a necessary bound on every continuous shape, including infinite angular spectra. No regularity of individual principal directions is required. Angular Fejer averaging at any radius preserves each convex set and the weak Codazzi equations when applied also to the boundary data; the direct adjoint integral avoids truncating the unknown shape at all.

## An explicit compact material test

The registered physical terminal curve has support function
$$
 h(\theta)=1/3+\lambda\sqrt{\delta^2+\cos^2\theta},\qquad
 \delta=1/20,\qquad \langle h\rangle_\theta=1 .
$$
Put $\rho=h+h''=1/3+\lambda\delta^2(1+\delta^2)(\delta^2+\cos^2\theta)^{-3/2}$ and $q(\theta)=\int_0^\theta\rho(v)\,dv$. Then $\kappa(q(\theta))\,dq=d\theta$. All four quadrants contribute equally to the test, so the left hand side is the average of $\phi(0,q(\theta))$ over $0\le\theta\le\pi/2$.

Use dimensionless meridian coordinate $v=y-.105$ on the two transitions and their intervening constant part, with $v=0$ at the upper cylinder rim. On the ellipse use $v=.426+w-w_e$, where $w=\operatorname{atanh}x$ and $w_e$ is the initial ellipse value. This gives a continuous strictly increasing coordinate; its one-sided rates may differ at the join, which is allowed for a weak test. The literal integer arrays in [the directed source](../scripts/r1590/certify.py) define six cosine coefficients of $\phi$ and six sine coefficients of $\psi$, of orders $0,2,4,6,8,10$. Divide the listed test coefficients by $1000$ and the listed $v$-nodes by $10^7$. Interpolate linearly in $v$ between adjacent rows, and take the identically zero extension beyond the last all-zero row. These finite tests are independent of both $k$ and the unknown shape.

On the inner pieces write $Q=r_{yy}/r$ and $V=\sqrt{1+(kr_y)^2}$. The complete geometry in the integral is
$$
 r=r(y),\quad p=kr_y/V,\quad K=-k^2Q/V^4,\quad d\tau/dv=V/(kr).
$$
On the ellipse let $H=H_0/k$, $S=\sqrt{\tanh^2 w+(H\operatorname{sech}w/R)^2}$. Here $H$ is the axis semilength and is unrelated to the mean curvature in the support formula. Then
$$
 r=R\operatorname{sech}w,\quad p=-\tanh w/S,\quad
 K=H^2/(RS)^4,\quad d\tau/dv=S.
$$
The code uses these exact intrinsic formulas on the prescribed R1586 radius, its directed matching interval in $J$, and the original positive-width Volterra polynomial envelopes. The finite test can be reconstructed without any dual optimizer. The independent optimization and both of its original failed or unresolved preliminaries are retained in the associated [source and return ledger](../notes/2026-12-10-r1590-full-cap-and-polar-returns.md).

## Directed integration

Monotone endpoint sums on 16384 normal-angle cells enclose $\lambda$, $\rho$ and the actual material angle throughout each physical quadrant on the left. For the right the six outer jobs cover the consecutive closed scale intervals $[(66+i)/40,(67+i)/40]$, $i=0,\dots,5$. All $q$ cells range over the first quadrant and are extended by the exact symmetries of the **test and the support function**; no such symmetry of an unknown cap was used. Interior meridian cells stay in one physical piece and one test segment. The code forms the scalar Fourier coefficient intervals for
$$
 a_j=j\psi_j-\partial_v\phi_j/(d\tau/dv)-2p\phi_j,\quad
 b_j=j\psi_j+\partial_v\phi_j/(d\tau/dv),\quad
 c_j=-j\phi_j-\partial_v\psi_j/(d\tau/dv)
$$
before multiplying by the directed sine and cosine ranges. On cells containing $K=0$ the symmetric box is applied to the whole cell. Where $K>0$ one may enlarge the convex set by lowering $K$ to its cell lower bound and raising $A$ to its upper bound. The support over that relaxed set is computed by the endpoint derivative test or bounded by the unrestricted Lorentz-cone support when $-a>d$. Signed upper sums retain the positive interval Jacobian $r^2 d\tau/dv$.

All scalar geometry, all trigonometric interval data, and the final signed radial sums use Arb at 112 bits. The vectorized fixed-operation sums and products over angular cells enclose IEEE binary64 arithmetic using outward adjacent representable endpoints on both sides of each operation. The code rejects all nonfinite vectors and verifies the stated magnitude envelope for every angular reduction. For $n\le8192$ angular entries a sum with any binary reduction tree has error bounded by $\gamma_{n-1}\sum|u_i|$, $\gamma_m=m\epsilon/(1-m\epsilon)$, with $\epsilon$ the machine epsilon. The extra $8n\epsilon(1+\max |u_i|)$ after division by $n$ exceeds this and the final division error, including possible subnormals. This is why a signed integral in a favorable shape region may enter with its genuine negative upper bound.

[The directed covering run](https://github.com/Rogerhu12/math-research-public/actions/runs/48547306439) gives a common lower bound $0.4057360642074563$ for the terminal boundary moment. In increasing scale order the six strict upper bounds for the integrated support are
$
 .377318,\quad .392688,\quad .373163,\quad .357124,\quad .346478,\quad .341038.
$
The first scale interval uses eight subintervals, 2560 angle cells on the quadrant and radial density 480. Each of the five others uses four subintervals, 1280 quadrant cells and radial density 240. All meridian knots and both signs of $K$ are included. Thus the necessary equality is impossible everywhere in the certified scale bracket.

The same upper bound constrains other planar waist curvatures on that reference. In particular, if $\kappa_t=1+t(\kappa_*-1)$, then its tested boundary value is $-.594+t(\langle\kappa_*\phi(0)\rangle+.594)$. Every $t\ge.987$ violates the common upper bound. This last family is a convenient physical interpolation with fixed turning and half-turn closure. The prescribed R1586 support interpolation has its own intermediate parametrization and the exactly identical endpoint at $t=1$.

This result preserves the actual initial sphere, its full fourth isometric jet, and its finite hard band and thick free-cap closure. It excludes continuation to that specified oval with both the same full polar metric and the required whole reach. An admissible new terminal waist must satisfy the displayed cap moment, or the reference meridian itself must change. It does not exclude all macroscopic closed isometries of the metric or the distinct pocket metrics.
