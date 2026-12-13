# A radial metric direction transverse to the optical row at a stationary waist

**Proved.** In either single negative waist setup of the [backward test](./R940-one-backward-propagation-from-the-parabolic-circle-tests-the-entire-negative-waist.md), suppose the optical variation is zero on all infinitesimal isometries of the closed negative belt. Then there is a **rotational** perturbation of the meridian profile, analytic wherever the assignment varies and keeping the parabolic circles fixed, with the following property. In the geometric linear solve with this perturbation, free pole and any fixed spanning cokernel controls in the terminal positive band, the optical row before assignment recovery is nonzero. It is independent of the chosen global solution and even of the correcting strain on the outer positive ends.

The geometric hypotheses are those of the backward test, with smooth data and analytic material metric on neighborhoods of the moving regions as there. The perturbation can vanish on a fixed positive band before the cokernel controls and on the whole polar end beyond it. This direction is for changing the **static** rotational background. It is not itself an allowed time-dependent correction to the metric of a common-metric flex.

## The optical row in the presence of direct strain

Use signed meridian arclength $r$, positive towards the northern pole and zero on the physical waist, and write the metric as $dr^2+R(r)^2d\theta^2$. Take a profile differential $R\mapsto R+\beta f$ with $f$ even, $f''(r_*)=0$ at the northern simple turn $r_*$, and its reflected condition at the southern turn. The profile is analytic on the required intervals when we use the final choice below. Holding the turn fixed is exact since $K=-R''/R$ and the zero remains simple.

In the fixed original computational chart write $B=\rho(t\,dt^2+dz^2)$ on $l\le t\le0$. For the actual geometric variation at fixed chart let
$$
   b_1=\delta B_{zz},\quad b_2=\delta B_{tz},\qquad
   m=\tfrac12\big(\delta K/K+\operatorname{tr}_g\delta g\big).
$$
Here $m$ is smooth through the turn. Since the assigned second form follows the factor $\rho$ under a direct metric change, the optical row before assignment recovery is
$$
          \mathcal I=\int_l^0 \sqrt{-t}\,
                           \langle b_1/\rho-m\rangle_z\,dt.             \tag{1}
$$
Indeed $s p=b_1-m\rho$ in (8) of the [strip calculation](./R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md), and its (10) holds for both exchanges. This is also obtained by differentiating the two null slopes. The mixed term cancels in the optical mean. The assumed stationarity implies that any two actual variations with the same strain on the closed belt give the same (1), by subtracting their displacements.

## Localized trial profile

First allow smooth metric inputs. For a fixed smooth nonnegative nonzero function $\varphi$ compactly supported in $(1,2)$, take the northern variation
$$
                     f_\epsilon(r)=\epsilon^2
                          \varphi((r_*-r)/\epsilon)
$$
and the prescribed reflection, with $\epsilon$ small. It vanishes near the computational seam. Use zero initial second form variation there and propagate toward the northern turn. We check that the change $b_1$ is negligible in (1).

Write $x=-t$ and $r_*-r(-x,z)=x c(x,z)$ with $c(0,z)>0$. This factorization follows from the regular assignment carrying the turn to the physical latitude. It holds uniformly in $z$ near the whole circle. The changed metric is supported on the northern half in $c_1\epsilon\le x\le c_2\epsilon$ for fixed positive $c_1,c_2$. It has $O(\epsilon^2)$ size there and $O(\epsilon)$ first derivatives, also after any fixed number of angular derivatives, because $\partial_z^j r=O(x)$ for $j>0$. The direct determinant change $\delta(K\det g)$ is bounded with all such angular derivatives.

For the two **total** variations in the signed system take $(p_*,q_*)=(b_1/s,b_2/s)$. The transverse variation is
$$
                  \delta B_{tt}=-t b_1+\delta(K\det g)/\rho .
$$
The direct term occurs in the Codazzi equations only undifferentiated or with an angular derivative. The connection variations use at most one metric derivative. Thus the forced system for $p_*,q_*$ is (4) of the backward test with sources bounded at every fixed angular order uniformly in $\epsilon$, supported on the same interval. In particular there is no transverse derivative of the curvature change. This is the reason for using $b_1$ before removing $m\rho$.

The decreasing-direction estimate for $(x\|p_*\|_{H^j_z}^2+\|q_*\|_{H^j_z}^2)^{1/2}$ gives a bound $C_j\epsilon$ by integration of the sources from zero initial variation. The proof there gives a smooth variation through the turn for each fixed $\epsilon$. It has zero periods since both the metric and second form variations vanish near the initial circle. Thus it develops to a displacement on the entire closed belt, with the required copies. It need not solve a homogeneous continuation into the positive parts. Its first contribution to (1) is bounded by
$$
             C\int_0^{c_2\epsilon}\sqrt{x}\,\epsilon x^{-1/2}\,dx
                             =O(\epsilon^2).                            \tag{2}
$$

In contrast, in meridian coordinates
$$
                  m=\tfrac12(f_\epsilon''/R''+f_\epsilon/R).
$$
Put $\kappa=-R'''(r_*)>0$, using the negative-to-positive crossing. With $y=(r_*-r)/\epsilon$ we have $R''=\kappa\epsilon y+O(\epsilon^2)$, $x=\epsilon y/c(0,z)+O(\epsilon^2)$ and $dx/dy=\epsilon/c(0,z)+O(\epsilon^2)$ uniformly on the support. Hence
$$
 \int_l^0\sqrt{-t}\langle m\rangle_z\,dt
  =\frac{\sqrt\epsilon}{2\kappa}
      \langle c(0,z)^{-3/2}\rangle_z
           \int_1^2 y^{-1/2}\varphi''(y)\,dy+O(\epsilon^{3/2}).           \tag{3}
$$
The integral equals $\frac34\int_1^2 y^{-5/2}\varphi(y)\,dy>0$. By (2) and (3) the optical value is strictly negative for sufficiently small fixed $\epsilon$.

## Restoring analyticity on the moving region

Use the [positive collar inverse](./R940-a-positive-collar-detects-the-whole-unbordered-geometric-kernel-through-any-number-of-simple-turns.md) with all its $k$ cokernel controls and gauges in disjoint fixed positive bands beyond the extensions, before any requirement on the optical row. A prescribed direct metric variation supported before these bands gives an actual linearized solution after those corrections. For the smooth trial above the restriction of that solution differs from the local one by a single-valued infinitesimal isometry on the belt. Therefore (1) has the same nonzero value. For this fixed inverse (1) is continuous in a fixed finite smooth norm on profile variations preserving $f''(r_*)=0$. Indeed away from the terminal ellipse the direct forcing uses at most the connection and curvature variation and one further derivative. For the division by the simple zero use the integral Taylor formula with one additional derivative. The direct input may meet the seam. In the planar case the profile stays even and the prescribed zero mixed entry is unchanged. In the interchanging case the symmetric direct inputs obey the same seam conditions under pullback. The forcing and transmission estimates apply to both.

On a compact symmetric meridian interval containing the moving region and its extensions in its interior, approximate $f_\epsilon$ in this finite norm by even polynomials. For example approximate its highest derivative uniformly, integrate with matching lower derivatives at zero and symmetrize. Take the norm through at least order three. Subtract the second derivative discrepancy at $r_*$ times $r^2/2$ to keep both turns fixed. Multiply by an even smooth cutoff one through the extensions and supported before the gauges and controls, taking the approximation on an interval containing this cutoff support. The approximations converge in the required norm. For a sufficiently close one the corrected solution still has nonzero (1). It has analytic metric variation wherever the assignment moves, including through the turns. Division by the fixed simple zero there is analytic as well. This proves the claim.
