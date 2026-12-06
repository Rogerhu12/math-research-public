# All opposite half-radius balls on the complete Enneper hard disk are separated by 399 exact simplex coefficients

For the scale-one Enneper disk \(|z|^2\le751/1000\), every inward ball of radius \(1/2\) is disjoint from every outward open ball of radius \(1/2\), including different material feet. At different feet the centers are strictly more than one apart; at the same foot the two balls are tangent at the surface point.

This is stronger than the already proved ordinary point-to-tangent-ball inequality on the larger disk \(|z|\le\sqrt2\). It is a new all-pair statement on the smaller domain. Its radius includes the entire present hard cover \(q=.8662\), because \(.8662^2=.75030244<.751\). It does not transfer automatically to a perturbed nonanalytic Face.

## Exact statement and the needed core consequence

Use
\[
F_h(z)=z-\bar z^3/3,\qquad F_z(z)=\Re(z^2),\qquad
N(z)=\frac{(-2\Re z,\ 2\Im z,\ 1-|z|^2)}{1+|z|^2}.
\]
For all feet \(z,\zeta\) in that disk,
\[
\left|F(\zeta)-\tfrac12N(\zeta)
       -F(z)-\tfrac12N(z)\right|\ge1,                 \tag{1}
\]
strictly if \(z\ne\zeta\). Ordered feet are arbitrary, so this includes both inward/outward orders.

Shrinking each ball toward its surface tangency point gives, for any \(0<R,r\le1/2\),
\[
|F(\zeta)-RN(\zeta)-F(z)-rN(z)|\ge R+r.              \tag{2}
\]
Indeed the smaller inward/outward balls are contained in their respective half-radius balls. Equivalently, the same inequality follows from (1) and the triangle inequality, subtracting \((1/2-R)+(1/2-r)\). It is still strict at distinct feet.

For the actual upper core \(C_R=F-RN\), the proposed exterior core ball has center
\[
C_R(z)+(R+r)N(z)=F(z)+rN(z).
\]
Equation (2) proves that its open radius-\(R+r\) ball misses every upper-core surface point \(C_R(\zeta)\). Thus the whole upper-core self-surface condition is closed, at the actual \(R=.4999,r=.4997\). Clearing all other core boundary pieces, and clearing the solid core rather than just this surface, remain separate tasks.

## Retaining the full three-dimensional phase

For distinct feet write
\[
z=e^{i\phi}(a-h+ib),\qquad
\zeta=e^{i\phi}(a+h+ib),\qquad h>0.
\]
Then
\[
a^2+b^2+h^2=\tfrac12(|z|^2+|\zeta|^2)\le751/1000.    \tag{3}
\]
No condition on the sign of \(a\) or \(b\) is dropped. Set
\[
\begin{aligned}
\mu_-&=1+(a-h)^2+b^2,\qquad \mu_+=1+(a+h)^2+b^2,\\
A&=1+a^2+b^2-h^2/3,\qquad
D=A^2+4a^2h^2/3,\qquad K=4h^2/3,\qquad \theta=2\phi.
\end{aligned}
\]
The exact chord and normal identities from the previous Enneper calculation give, with \(V=F(\zeta)-F(z)\),
\[
\frac{|V|^2}{4h^2}=D+K\sin^2\theta,\qquad
|N(\zeta)-N(z)|^2=\frac{16h^2}{\mu_-\mu_+}.
\]
Also
\[
\begin{aligned}
\frac{N(z)\cdot V}{4h^2}
&=\frac{A-2ah/3}{\mu_-}\cos\theta
 +\frac{4hb}{3\mu_-}\sin\theta,\\
\frac{N(\zeta)\cdot V}{4h^2}
&=-\frac{A+2ah/3}{\mu_+}\cos\theta
 +\frac{4hb}{3\mu_+}\sin\theta .
\end{aligned}
\]
Expanding the left side of (1) squared and subtracting one yields
\[
\begin{aligned}
&\frac{\mu_-\mu_+}{4h^2}
\left(\left|V-\tfrac12[N(\zeta)+N(z)]\right|^2-1\right)\\
&\qquad=\mathcal M+\mathcal C\cos\theta+\mathcal E\sin\theta
        +\mu_-\mu_+K\sin^2\theta,                     \tag{4}\\
\mathcal M&=\mu_-\mu_+D-1,\\
\mathcal C&=-\tfrac83 ah(1+a^2+b^2-h^2),\\
\mathcal E&=-\tfrac83 hb(1+a^2+b^2+h^2).
\end{aligned}
\]
Consequently \(\mathcal M\ge0\) and
\(\mathcal M^2\ge\mathcal C^2+\mathcal E^2\) suffice for every phase simultaneously. The nonnegative final phase term in (4) is retained in the identity; discarding it is only a sufficient bound on this smaller domain.

## Two integer polynomials on one simplex

Write \(X=a^2,\ Y=b^2,\ Z=h^2,\ U=1+X+Y\). On the entire simplex
\[
X,Y,Z\ge0,\qquad X+Y+Z\le751/1000,
\]
define
\[
\begin{aligned}
P&=(U+Z)^2-4XZ,\\
Q&=(3U-Z)^2+12XZ,\\
M_9&=PQ-9=9\mathcal M,\\
H_{81}&=M_9^2-576Z\{X(U-Z)^2+Y(U+Z)^2\}\\
&=81(\mathcal M^2-\mathcal C^2-\mathcal E^2).
\end{aligned}
\]
All coefficients are integers. The total degrees are four and eight.

Put \(X=(751/1000)\xi,\ Y=(751/1000)\eta,\ Z=(751/1000)\zeta\), with barycentric coordinates
\(\xi,\eta,\zeta,\omega=1-\xi-\eta-\zeta\). For an integer power polynomial
\(\sum c_{\alpha\beta\gamma}X^\alpha Y^\beta Z^\gamma\), its degree-\(n\) simplex Bernstein coefficient at \(i+j+k+\ell=n\) is
\[
\beta_{ijk\ell}
=\sum c_{\alpha\beta\gamma}
 \left(\frac{751}{1000}\right)^d
 \frac{(i)_\alpha(j)_\beta(k)_\gamma}{(n)_d},
\qquad d=\alpha+\beta+\gamma.
\]
After multiplying by the common positive denominator \(1000^n n!\), its numerator is exactly
\[
\sum c_{\alpha\beta\gamma}\,
751^d1000^{n-d}(i)_\alpha(j)_\beta(k)_\gamma(n-d)! .   \tag{5}
\]
Here a falling factorial is zero if its order exceeds its argument. Formula (5) requires only integer additions and multiplications.

The complete exact calculation gives:

| Polynomial | Bernstein degree | All coefficients | Negative | Zero | Common denominator |
|---|---:|---:|---:|---:|---:|
| \(M_9\) | 4 | 35 | 0 | 1 | 24000000000000 |
| \(H_{81}\) | 11 | 364 | 0 | 4 | 39916800000000000000000000000000000000000 |

The minimum positive numerators are respectively
**54072000000000** and
**32828104507986751106468487456000000000000**.

The sole zero of the first coefficient list is at \((0,0,0,4)\). The four zeros in the second list are
\[
(0,0,0,11),\quad(1,0,0,10),\quad(0,1,0,10),\quad(0,0,1,10).
\]
Every other coefficient is strictly positive. Bernstein basis functions are nonnegative on the closed simplex, proving both required polynomial inequalities over the full domain. Moreover \(H_{81}>0\) whenever \(X+Y+Z>0\): at any such point some degree-two or higher nonzero-coordinate basis term has positive weight and positive coefficient. In particular \(h>0\) implies strict positivity. Equation (4) then proves (1), including arbitrary phase and arbitrary ordered distinct feet.

## Complete retained certificate and scope

The actual BigInt calculation was executed in this session. The entire coefficient set and the integer power coefficients are retained; the numbers above are not a sample of the coefficient array.

- [Exact executable kernel](../scripts/r940_certify_all_opposite_half_radius_Enneper_balls_with_399_exact_simplex_coefficients.cjs), git blob **faba6b1bf45a377d29bf265432b22ecd90de4746**.
- [All 399 exact coefficients and both power polynomials](../computations/20261206-all-399-exact-opposite-half-ball-simplex-coefficients.json), git blob **2ef061a7ac230e916d52efea8c490508b84bf197**, **54,987 bytes**.

The first degree-eight coefficient attempt on the smaller simplex \(X+Y+Z\le3/4\) had one negative coefficient. Degree nine and ten each still had one; degree eleven had none. The degree-eleven certificate was then evaluated on the larger exact simplex \(751/1000\), where all 364 coefficients again passed. A negative Bernstein coefficient in an earlier sufficient certificate was not a geometric counterexample. No curvature fit, original physical field or completed interval cover was rerun.

All image phases obtained by the prescribed ambient rotation and material shift inherit the same all-pair conclusion. A genuinely changed Face or changed free bridge needs its own transferred or direct proof. This result closes the upper hard core's self-surface exterior balls; it does not assert the remaining fan, cross-piece, solid-core, \(C^2\), or common-metric conclusions.

## Every original top-face exterior core ball clears both actual solid core pieces

Fix the initial raised core with scale-one hard disk \(q=.865766,\ H=2.15,\ R=.4999,\ r=.4997,\ S=R+r=.9996\) and the actual thin lower lid \(a=1.04,\ r_s=.5002,\ \tau=.0005\). The horizontal projection of \(C_R=F-RN\) is a compact Jordan disk \(D\) on which the top is a single-valued graph of height \(h\). Every outward planar radius-\(S\) disk of \(\partial D\) misses all of \(D\), as shown by the previous divided-secant proof. [Definition of both solids and the completely directed planar bound](R940-the-entire-raised-core-is-vertically-ordered-and-its-floor-and-curtain-have-global-exterior-ball-certificates.md)

For each planar center \(c\), the intersection \(D\cap B_S(c)\) of \(D\) with the **open** disk is either empty or connected. Indeed this set is relatively open and locally path connected. Each component is relatively open in \(D\) and closed in that intersection. A minimizer of distance to \(c\) over its compact closure has distance \(d<S\), so it belongs to the component and is a local minimizer on \(D\). An interior minimizer must be \(c\). At a boundary minimizer \(x\ne c\), first variation along the boundary and into \(D\) gives \(c=x+d\,n_{\rm out}\). The full outward disk at \(x\) gives, for all \(y\in D\),
\[
 |y-c|^2-d^2
 \ge (1-d/S)|y-x|^2 .
\]
In particular every such local minimizer is the unique global minimizer. Different components would produce different ones, which proves the assertion. This argument also covers a boundary minimizer with \(x=c\). It places no star-shapedness requirement on \(D\).

At any original hard point \(x_0\) write the exterior sphere center as \(B=C_R(x_0)+SN(x_0)=F(x_0)+rN(x_0)\), and let \(c=B_h\). Its contact projection belongs to \(D\cap B_S(c)\), because \(N_z=(1-p^2)/(1+p^2)>0\) on \(p\le q<1\). For every \(x\) in this connected intersection, the strict-open-ball conclusion (2) gives
\[
 |h(x)-B_z|\ \ge\ \sqrt{S^2-|x-c|^2}\ >0 .
\]
At the contact projection \(h-B_z=-SN_z<0\). The sign is consequently negative throughout the intersection, and the graph lies at or below the lower hemisphere. All points of the actual upper solid are at or below \(h\) above \(D\), including its floor, curtain and edges. The open ball misses the *whole solid*.

For the lower core, let \(g\) be the original quarter's terminal height, \(g\le r_s+2\tau=.5012\); this is the highest point of the lower core. Its original innermost meridian has radius \(p_0=a-g-R>0\). The radius-\(S\) ball centered at radial coordinate \(p_0+S\), height \(g\), is inside the complementary meridian corridor; the cited floor proof establishes emptiness against the entire three-dimensional lower core after any outward and upward translation. If \(B_z\ge g+S\), height alone proves the claim. Otherwise, writing \(v=\cos(2u)\), the actual hard formula gives
\[
 B_z=H+p^2v+r\frac{1-p^2}{1+p^2},\qquad
 -p^2v>2.15-1.5008+r\frac{1-q^2}{1+q^2}>.720.
\]
Thus \(p>.848,\ -v>.96\), and \(j=2rp/(1+p^2)>.492,\ x=p-p^3/3>.643\). The horizontal center has
\[
 B_\rho^2=(-j+xv)^2+(p+p^3/3)^2(1-v^2)
            \ge(j+.96x)^2>a^2 .
\]
Also \(B_z\ge H-q^2>1.40>g\). Since \(a>p_0+S\) by \(g\ge r_s>r\), the outward and upward translate of the known ball clears the whole lower core in this case too.

This proves all exterior radius-\(S\) balls with source on the original Enneper top-face normal against the two entire solid core pieces. The conditions for normals strictly between the adjoining face normals and for the other source pieces remain distinct. An altered nonanalytic disk requires its own estimate for (2) and its corresponding projected domain.
