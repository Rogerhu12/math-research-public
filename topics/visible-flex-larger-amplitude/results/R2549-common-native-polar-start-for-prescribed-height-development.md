# R2549. A common two-pole start for the prescribed-height development on the native material sphere

Keep the R2151 sphere, its original material coordinates, the fixed initial metric $g$, and the actual physical height $z_t$. On both polar disks there is a common $R_*>0$ and a unique mirror-symmetric horizontal development with the initial horizontal polar differential on $0\le r\le R_*$. It exactly realizes $g_{qq},g_{rq}$, retains the entire prescribed height, and extends in Cartesian material coordinates through each pole with two continuous derivatives. The radial price is the scalar in R2545. Any bigger closed polar interval on which the R2545 coefficients $\sigma,k$ have strictly positive lower bounds is also admissible. A positive lower bound for $H$ is useful when estimating the radial error but is unnecessary for existence. At $t=0$ the construction returns the original embedding wherever its horizontal polar sections retain positive turning. This is a result for two disks of one closed material movie. It gives no estimate for all three Gram entries on the complementary annulus.

Use a vertical reflection if necessary and orient the horizontal plane so the initial horizontal polar ellipse $A(q)=(a\cos q,b\sin q)$ has positive turning. Set $T_0=A_q/|A_q|$, $N_0=JT_0$, $y_0=N_0\cdot (T_0)_q>0$, $\sigma_0=|A_q|$, $a_0=A\cdot T_0$, $k_0=-y_0 A\cdot N_0>0$. The letter $a_0$ here is the mixed-speed coefficient. The matching polar differential has positive singular values by regularity of the original sphere at its pole. For the native R2151 polar material jets, the two vertical coordinate mirrors force the horizontal quadratic jet and the vertical linear jet to vanish. Its finite radial Hermite and angular spectral words therefore give
$$
 (\sigma,a,k)=(\sigma_0,a_0,k_0)+O(r^2),\quad s=r\sigma,\quad
 a=(g_{rq}-z_rz_q)/s,\quad k=s_r-a_q .
$$
These bounds hold after any fixed number of angular derivatives and after applications of $r\partial_r$ on the first native radial cell, uniformly over the three compact time slabs. Only spatial derivatives and continuous time dependence are needed. In particular their common positive range has nonzero width. The strict native bounds for more radial cells can be tested by the explicit finite-frame formula in R2545.

Put $\tau=\log r$. The exact equation for the turning density is
$$
 y_\tau=\mathcal F_r(y)=\partial_q[(a y-\partial_q(k/y))/\sigma].
$$
The leading ellipse is stationary for $\mathcal F_0$, by $X=rA$. Its linearization is
$Lv=\partial_q[(a_0v+(Dv)_q)/\sigma_0]$, $D=k_0/y_0^2>0$.
The two mirror lines make $a_0/D$ odd about each endpoint of the quadrant. Hence
$\psi=D^{-1}\exp(-\int_0^q a_0/D)>0$ is periodic, mirror-even and $L\psi=0$.
Take $C$ larger than a uniform bound for $|\mathcal F_r(y_0)|/(r^2\min\psi)$ and the starting discrepancy below. At sufficiently small positive $r$, $y_0\pm Cr^2\psi$ are strict super- and subsolutions. Their left sides are $\pm2Cr^2\psi$, whereas expansion of their right sides gives $\mathcal F_r(y_0)+O((C+C^2)r^4)$. These inequalities give a directly testable starting radius from coefficient bounds in the first radial cell.

At $r=\delta>0$, start with a positive scalar multiple of the curve $\delta A$, chosen to have length $\int s(\delta,q)\,dq$. Relabel by the two normalized arc lengths starting at the same mirror. This is a closed positively turning planar starting curve of speed $s(\delta,q)$. Its turning density is $y_0+O(\delta^2)$, with uniform angular derivative estimates. The parabolic comparison principle places its solution between the two barriers until the common small radius. R2545 continues it farther on every compact annulus with positive $\sigma,k$. In particular, writing $w=y/k$ bounds $w$ above and below by the endpoint data times exponentials of the suprema of $\left|\partial_q(ak/s)-k_r\right|/k$ integrated with respect to $r$ away from zero. The equation for $h=1/w$ there is a uniformly parabolic scalar equation with smooth coefficients on each native piece. The original radial interfaces have matching coefficients, with the required angular derivatives.

For completeness the pole limit has the derivative control required for a physical $C^2$ surface. Write $y=y_0+r^2 v$. Its equation is
$$
 v_\tau+2v=r^{-2}\mathcal F_r(y_0)+
 \partial_q[(a v+\partial_q(D_r v))/\sigma],\qquad
 D_r=k/(y_0(y_0+r^2v)).
$$
The comparison above bounds $v$. Viewed in divergence form with independent variable $v$, the diffusion coefficient of $v_q$ in this equation is $k/[\sigma(y_0+r^2v)^2]$, uniformly elliptic. All smooth coefficient bounds on unit $\tau$-intervals are independent of the interval, including for the divided forcing. Interior Hölder estimates and then scalar parabolic Schauder estimates bound $v_q,v_{qq},v_\tau$ on shorter intervals. Iterating gives the finitely many further derivatives used in reconstructing the spatial two-jet. The same estimates apply to limits of initial radii tending to zero on compact interior cylinders. They first give an ancient limit, and then $y-y_0=O(r^2)$ with the corresponding angular and $\tau$ derivatives. For two positive limits the difference $d$ solves
$$
 d_\tau=\partial_q[(a d+\partial_q(kd/(y_1y_2)))/\sigma].
$$
On every finite cylinder its evolution preserves positivity and total integral. Thus its $L^1$ norm is nonincreasing (apply positivity to the two parts of initial data). At $\tau\to-\infty$ the norm tends to zero. This proves uniqueness and, by compactness, continuous dependence on the time parameter, including at the common initial time and the two native time seams.

Recover the tangent angle from $y$, fixing the direction on a mirror. Both reflections are preserved by uniqueness. Its total turning is $2\pi$ by conservation. Quadrant turns are $\pi/2$ by symmetry. The vector $sT$ integrates to a closed curve by opposite-quarter cancellation. Normalize the horizontal translation by the two mirrors. The compatibility equation ensures $X_r=aT-(k/y)N$: the discrepancy would be a constant vector in $q$ fixed by both reflections, hence zero. From $\int X_q\,dq$ with the mirror center and from the radial formula,
$X=rA+O(r^3)$, $X_r=A+O(r^2)$, $X_{rr}=O(r)$, with angular derivatives. Therefore the horizontal difference from the fixed linear map has Cartesian second derivatives $O(r)$. Together with the prescribed vertical jet this yields a genuine second-order material extension at each pole. Initial-time recovery follows from uniqueness by inserting the true base enclosure's horizontal positions. The two poles use the same radius by reflection, or the lesser of the two radii without that reflection. The independent interval and physical development programs measure the admissible radius and the remaining radial error on the fixed sphere.
