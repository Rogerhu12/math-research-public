# R2187. Five material tangent directions control every motion in a fixed two-dimensional space of positions

**Proved.** Fix a connected compact material surface without boundary, a $C^2$ immersion $P:M\to\mathbb R^3$, and $g=P^*e$. Fix two $C^2$ displacement fields $U,V$ independent modulo constant translations. For $z=(a,b)$ put $F_z=P+aU+bV$. All coefficients are allowed. The conclusions concern positions and the full first form, with no assumption on time derivatives or curvature sign.

1. At most five fixed material tangent directions suffice to determine the exact locus $F_z^*e=g$. With an appropriate choice of $r\le5$ such directions their largest absolute relative squared-length error bounds the full relative operator error from below and, after multiplication by $r$, from above. These same directions work for every $z$.
2. The exact locus either has at most four points or is an entire ellipse of mutually congruent material immersions. In particular every exact continuous path in this affine plane is congruent to its initial map.
3. For any specified $z_1$ such that $F_{z_1}$ and $P$ induce $g$ but are noncongruent, at most five measured tangents and three coefficient circles give a strictly positive lower bound on the worst whole-surface metric error of **every** continuous coefficient path joining the ends. The formula below requires only finite one-variable minimizations after selecting the tangents.

These statements strengthen the position result [R1264](R1264-every-exact-single-frequency-circle-pencil-on-a-closed-surface-is-a-rigid-movie.md), which treated a specified circular parametrization. [R1649](R1649-finiteness-in-every-affine-plane-of-second-forms-on-any-closed-surface.md) instead concerns the second fundamental forms of realized isometric immersions.

## Tangent directions for the complete coefficient plane

For a $g$-unit tangent $v$ at any material point, put $p=dP(v),u=dU(v),w=dV(v)$. Its signed squared-length error equals
$$
 e_v(z)=s(v)\cdot m(z),\qquad
 s(v)=(2p\cdot u,\ 2p\cdot w,\ |u|^2,\ 2u\cdot w,\ |w|^2),\quad
 m(z)=(a,b,a^2,ab,b^2).
$$
The whole relative operator error is $E(z)=\max_v|e_v(z)|$ by the Rayleigh principle. The set of rows $s(v)$ is compact since the unit tangent bundle is compact. Let $r$ be the dimension of its span, $1\le r\le5$. In any fixed orthonormal coordinates of that span, choose $r$ actual rows maximizing the absolute determinant. Its maximum is positive by the definition of $r$. Write any other row as $\sum_i c_i s(v_i)$. Cramer's rule replaces the $i$th selected row by this other actual row in the numerator, so maximality gives $|c_i|\le1$. It follows simultaneously for all $z$ that
$$
 m_*(z):=\max_{1\le i\le r}|e_{v_i}(z)|\ \le E(z)\ \le r\,m_*(z).
$$
In particular a zero of these finitely many quadratics is a true exact immersion with metric $g$. For a lower bound alone any spanning choice of $r$ rows works; determinant maximality is needed only for the explicit upper factor $r$.

## At most four points unless the entire ellipse is rigid

The integrated energy $Q(z)=\int_M\operatorname{tr}_g(F_z^*e-g)\,dA_g$ vanishes on the exact locus. Its quadratic part is the integral of $|a\,dU+b\,dV|_g^2$. This form is positive definite by connectedness and independence modulo translations. Thus $Q=0$ is either the single point $0$ or a nondegenerate ellipse containing $0$. In the latter case parametrize it by $z=c+l\cos t+k\sin t$ with $l,k$ independent. On the ellipse each $e_v$ is a real trigonometric polynomial of degree at most two. Five distinct coefficient values give five distinct points modulo $2\pi$. Multiplication by $\exp(2it)$ makes a polynomial of degree at most four in $\exp(it)$; hence vanishing at five points forces each directional error to vanish on the entire ellipse.

The corresponding entire family is $X+Y\cos t+Z\sin t$ of $C^2$ immersions with the same positive metric. The compact connected boundaryless hypotheses are exactly those of R1264, including the case of rank-deficient center $X$ and spatial rank changes. Its theorem implies a common-axis rotation and translations, or translations alone, on the full coefficient ellipse. Since any connected coefficient set containing two distinct points is infinite, this also proves the assertion about continuous exact paths. A one-dimensional position space, treated by the same positive energy quadratic on a line, has at most two exact coefficients.

## A positive error bound for all clocks joining two exact, noncongruent ends

Identify the initial coefficient with $0$. Two noncongruent exact ends force the finite alternative above. Besides $0,z_1$ there are at most two other exact coefficients. Consider three mutually disjoint circles with radii $\rho_j=j|z_1|/4$ for $j=1,2,3$ centered at $0$. Neither endpoint lies on them, so at least one contains no exact coefficient. With the actual tangents above define
$$
 b(U,V;z_1)=\max_{j=1,2,3}\ \min_{|z|=\rho_j}\ m_*(z).
$$
The minimum is strictly positive on a circle free of common zeros, by compactness and continuity. Every continuous path from $0$ to $z_1$ meets each circle by the intermediate value theorem for $|z|$. Consequently its maximum whole-domain relative metric error is at least $b(U,V;z_1)>0$. Given enclosing evaluations of the selected rows, the three one-variable minima can be bounded by enclosing the trigonometric quadratics on angular subintervals. The statement gives no input-independent bound on their size.

## Two actual waist tangents give a ten-percent floor on the balanced R1808 sphere

Take the R1808 pair $P_S,M_S$ at its specified $b=.004$ and unique balanced $d_*$. In its original Cartesian frames let $X_S=(P_S+M_S)/2$, $Y_S=(P_S-M_S)/2$. The shared initial form is $g=dX_S^TdX_S+dY_S^TdY_S$, by equality of the two endpoint forms. Consider paths
$$
 F_t=A(t)X_S+B(t)Y_S+H_t
$$
with continuous real $A,B$, endpoints $(A,B)=(1,1),(1,-1)$, and the directional derivatives of $H_t$ vanishing on the two waist angular tangents at $q=0,\pi/4$ for all $t$. This includes the whole position plane spanned by the two ends, arbitrary translations, and any number of additional shoulder or disk fields supported away from these two tangents. Subsequent time-dependent ambient rigid motions preserve the test.

The original unboosted waist has midpoint angular tangent $e_q$, and half-difference angular tangent $-(3e/2)\sin(2q)e_r$, with $e=.332$. Here $e_q,e_r$ are unit vectors. This follows by differentiating the exact waist functions $(\cos q,\sin q,0)$ and $e(\cos^3 q,-\sin^3 q,0)$ from R1600; R1736 keeps $r=h=1$ and the vertical mode zero at the waist. At $q=0$ both unboosted endpoint derivatives equal $e_2$, fixed by the actual two R1808 boost formulas. Thus $dY_S(\partial_q)=0$ and $|dX_S(\partial_q)|=1$ there. At $q=\pi/4$ the unboosted half-difference has length $.498$ and the midpoint tangent length one. By the R1796 formula, the change in either endpoint angular tangent under the prescribed R1808 boost is at most $\eta\sqrt{1+.498^2}<.0045$, with $\eta=\|S\|+\sqrt{1+\|S\|^2}-1<.00402$. This bound applies also to the changes in their half-sum and half-difference. Therefore at the second point
$$
 \rho=\frac{|dY_S(\partial_q)|^2}{|dX_S(\partial_q)|^2}
 >\left(\frac{.498-.0045}{1+.0045}\right)^2>.24 .
$$
At any time where $B(t)=0$, the exact relative errors on the two tangents are $|A(t)^2-1|$ and $|A(t)^2/(1+\rho)-1|$. Their minimum possible maximum over $A(t)^2\ge0$ is $\rho/(2+\rho)>.24/2.24=3/28>0.107$. Such a time exists by continuity. Thus the frozen balanced endpoints, even with global midpoint rescaling and unrestricted positions away from the two measured derivatives, cannot approach the one-ppm gate along this class. The alternative R1820 changes the waist angular tangents themselves; its three already isometric patches are consistent with this obstruction. [Balanced unequal-volume endpoints](R1808-a-prescribed-shear-with-equal-curvature-moment-and-unequal-volumes.md) · [Original angular formula](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md) · [R1796 boost](R1796-thick-isometric-endpoints-with-distinct-enclosed-volumes.md) · [Moving isometric waist](R1820-a-closed-motion-of-the-fixed-balanced-pair-with-three-quantitative-isometric-patches.md)

For the alternative proposed from the noncongruent ends $X\pm Y$ of Ghomi, Qiu, Raffaelli and Zhang, *Nonrigidity of smooth tight surfaces* (2026), Theorem 1.1 and equation (1), this excludes every fixed additional spatial field used with those ends, allowing arbitrary continuous coefficients and arbitrary time refinement. Their construction gives the pair and does not assert a connecting path. A truly spatially enlarged family remains possible. The current R2142/R2265 full position movies use time-dependent spatial directions outside this two-dimensional hypothesis; the result supplies no error floor for those movies. [Original paper](https://arxiv.org/html/2611.17269v1) · [R2265 finite-grid refinement](R2265-two-guarded-material-mixes-improve-the-fifth-level-held-metric.md)
