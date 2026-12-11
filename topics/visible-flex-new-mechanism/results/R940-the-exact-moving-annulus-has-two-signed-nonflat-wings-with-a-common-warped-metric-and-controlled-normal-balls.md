# Two nonflat additions to the moving annulus with an exact common metric

The [continuously solved return](./R940-the-twenty-one-unit-rolling-annulus-closes-exactly-and-stays-embedded-throughout-the-motion.md) admits an explicit **nonflat** enlargement along a positive-length interval of each of the two free rims, throughout the original signed time interval. The extended portions have strictly negative intrinsic curvature away from the original seam. They share one exact metric, keep the full material path on the old annulus and preserve its [radius $.92$ ordered normal balls](./R940-both-orders-of-the-radius-point-nine-two-normal-ball-hold-on-the-actual-whole-time-rolling-annulus.md). The construction and verification are independent of the changing return controls.

The additions have depth $.36$ over the central $.44$ of each rim. This leaves the rest of the free disk to be determined. In particular it does not make a positive-curvature end, or address the changes of ruling on the far side of the opening.

## Physical coordinates

Use the material coordinates $u,v$ and the signed phase offset $|t|\le.43$ of the original roll. Put $c=\cos t$, $\tau=\sin t$, $W=2.245$, $k=.9995$, $\omega=kc$. Increase the smooth half-width $w(u)$ by
$$
 .36\,[1-S((|u|-.22)/.23)]
$$
with the clamped quintic step $S$. The new width is $C^2$. On the top addition use $r=v-W$. Use the half turn of the original family and $(u,v)\mapsto(-u,-v)$ on the lower addition.

The central planar directrix is circular where the absolute value of $x=cu-\tau v$ is less than $7(3.88/18)-10^{-5}$. Even on the entire new rectangle $|u|\le.45$, $0\le r\le.36$ one has
$$
 |x|\le.45\cos(.43)+2.605\sin(.43)<1.496 .
$$
The maximizing angle here is the endpoint by differentiation. In a frame $e,Y,H$ with $Y$ the axis and $e$ the mid-tangent write
$$
 E(\psi)=\sin\psi\, e-\cos\psi\, H,\qquad D=E',\qquad
 O=\Gamma(0)+k^{-1}H .
$$
The old cylinder extended to the rectangle would be
$$
 X^0=O+k^{-1}E(\omega u-k\tau v)+(\tau u+cv)Y,\qquad N^0=E(\omega u-k\tau v).
$$
Instead take the following helicoidal surfaces with different pitches but the same intrinsic coefficient:
$$
 \begin{gathered}
 J=1+.008r^3,\qquad p=\sqrt{J^2-\tau^2},\qquad
 \rho=p/\omega,\qquad d=\sqrt{1-\rho'^2},\\
 \phi(0)=-k\tau W,\quad Z(0)=cW,\qquad
 \phi'=-d\tau/(\rho J),\qquad Z'=dp/J,\\
 X=O+\rho E(\omega u+\phi)+(\tau u+Z)Y .
 \end{gathered}
$$
Primes on functions of $r$ are derivatives in $r$. At zero $\rho=1/k$ and $\rho'=\rho''=0$. The values and the two full spatial jets agree with $X^0$, so the new maps are $C^2$ across the seam. They depend continuously on the original phase in spatial $C^2$.

With $V=(-\tau D+pY)/J$ evaluated at the new angle,
$$
 X_u=pD+\tau Y,\qquad X_r=\rho'E+dV,\qquad N=dE-\rho' V .
$$
In particular $N$ extends the old chosen normal. The metric is exactly $J^2du^2+dr^2$ and $K=-.048r/J<0$ in the new interiors. In the orthonormal material frame the shape tensor with sign $-\langle N,X_{ij}\rangle$ has first two entries
$$
 A=\omega p d/J^2,\qquad B=-\omega\tau/J^2
$$
and last entry $(K+B^2)/A$. These formulas follow directly by differentiation and the Gauss equation. They yield an absolute curvature bound of one. In fact $A>.82$, $p/J^2\le c$ by differentiation, and
$$
 A+B^2/A\le k(c^2+\tau^2/d)<1 .
$$
Here $B^2/A=\omega\tau^2/(pJ^2 d)$ and $d>.99999$. The positive rank-one part has this trace, and the only remaining term is $K/A$ in the last diagonal slot, between $-.022$ and zero.

## Quantitative comparison

Throughout the rectangle one has the following Euclidean and operator norm bounds:
$$
 |X-X^0|\le .011r^3,\quad |N-N^0|\le .031r^2,\quad
 \|DX-DX^0\|\le .005,\quad \|DN-DN^0\|\le .024 .
$$
Here are details with slack for the numerical constants. The estimates $c>.9089$, $|\tau|<.417$, $\omega>.908$, $p\ge c$, $1\le J<1.00038$ give
$$
 \begin{aligned}
 0\le\rho-1/k&\le .0098r^3, &
 0\le\rho'=JJ'/(\omega p)&\le .0293r^2,\\
 |\rho''|=\left|JJ''/(\omega p)-\tau^2J'^2/(\omega p^3)\right|&<.0211, &
 1-d&\le .00044 r^4 .
 \end{aligned}
$$
Consequently $|d'|<.000082$,
$|\phi'+k\tau|\le.0076r^3$ and $|Z'-c|<.0018r^3$ for $r>0$, using
$p/J-c=\tau^2(J^2-1)/(J^2(p/J+c))$.
Integration gives the first two comparison bounds by the unit speed of $E$. More explicitly, the angular discrepancy is at most $.0019r^4$ and the axial one at most $.00045r^4$.

For the first derivatives, the $u$ column of $X$ changes by at most $.00052$. For the $r$ column use $|V-V^0|<.00028$, where $V^0=-\tau D(\omega u-k\tau v)+cY$. This bound follows from $|p/J-c|\le .00156r^3$, $|\tau|(1-1/J)$ and the angular discrepancy. Thus the $r$ column changes by less than $.0042$. Also
$$
 N_u=d\omega D-\rho'\tau\omega E/J,\qquad
 N_r=d'E+d\phi'D-\rho''V-\rho' V_r .
$$
The $u$ column differs from its old value by less than $.0017$. Direct differentiation of $V$ gives $|V_r|<.19$ (bound the terms by $|\tau\phi'|/J$, $|\tau J'|/J^2$ and $\tau^2|J'|/(pJ^2)$). Thus the $r$ column differs by less than $.0224$. The Frobenius bounds on the two changes imply the stated operator bounds.

## Opposite centers inside one addition

For $R=.92$ we prove the stronger inequalities $|(P+RN_P)-(Q-RN_Q)|\ge2R$ in both orders on each enlarged rectangle. On a straight unit-speed **material** segment of length $l$, write $A(s)=X'(s)$, $B(s)=N'(s)$ just in this paragraph. The squared center distance minus $4R^2$ in one order is
$$
 2\int_{0<s<t<l}(A(s)+RB(s))\cdot(A(t)-RB(t))\,ds\,dt .
$$
To verify it, expand the square using $N(0)+N(l)$, use $A(s)\cdot N(s)=0$, and split the normal increments on the two sides of $s$. The other order replaces $R$ by $-R$.

For the reference cylinder the mixed term in the square is zero since its chord is orthogonal to the sum of the normals. Also $|N^0(P)-N^0(Q)|\le k|X^0(P)-X^0(Q)|$. Here $l\le\sqrt{.9^2+.36^2}<1$, and the reference chord has length at least $l(1-l^2/24)$ by midpoint tangent projection. Thus the reference excess is at least $(1-R^2)(23/24)^2l^2$. Each factor of the integral changes by less than $\eta=.005+.92(.024)$ and previously had norm at most $1+R$. The resulting error is at most $\eta(2+2R+\eta)l^2$, strictly smaller than the reference lower bound. This proves both comparisons and injectivity. It is legitimate to use the full fictitious rectangle when a segment leaves the narrower material graph. The two opposite additions are already separated axially by at least $2(cW-.45|\tau|)>3.70$ since $Z'>0$.

## Pairs against the old surface

For a point at height $r$ on the addition and any point of the old rolling core put $L=|X^0(P)-X^0(Q)|$. On the old core the notation $X^0$ denotes the true axial extrusion of the whole directrix. First $L\ge .99 r$. Indeed for any subarc of directrix length $m$ and turning angle $\delta\le\min(m,\pi)$ project its tangent onto the angular bisector. Curvature at most one gives the lower bound
$$
 2\sin(\delta/2)+(m-\delta)\cos(\delta/2)\ge 2\sin(\min(m,\pi)/2).
$$
The last function of $\delta$ on the left is nonincreasing. Include the axial square in the distance and use the material separation at least $r$ to get $L\ge2\sin(r/2)$. Also $|\Delta N^0|\le L$ by the same bisector estimate. The [single-cylinder comparison](./R940-one-common-planar-projection-separates-opposite-centers-across-any-two-successive-cylinders.md) at radius one gives the opposite-center test for this full extrusion. Thus in either order the reference excess at $R$ is at least $(1-R)L^2$ by expansion.

For $\alpha=.011r^3,\ \nu=.031r^2$, changing one point and one normal loses at most
$$
 2L\alpha+2R(2\alpha+L\nu+\alpha\nu)+R^2(2L\nu+\nu^2)
 < .060 L^2
$$
when $r>0$, by $r\le.36$ and $L\ge.99r$. This leaves a strict margin even for opposite centers, hence also for the ordered balls by the triangle inequality.

Finally the reference point of the addition is on the curved core at $|x|<1.496$. Relative to the exit chord its $H$ coordinate is below $-2.38$, whereas the full return has nonnegative $H$ coordinate by the [plate reduction](./R940-all-mixed-normal-ball-tests-of-the-even-roll-reduce-to-two-flat-graphs.md). The positional change is below $.001$. This suffices for ordered balls against the return, and separates the new points. The half turn gives the lower side. The old annulus was already embedded and compact, so the complete enlarged annulus is embedded at every phase. The prescribed material marks and the remote rigid windows of the old family are untouched.

The result gives a nonflat exact piece of each moving cap along the central **circular** part of the directrix. Both remaining boundary components are still present and the rest of either disk cannot be replaced by referring to these local comparisons.
