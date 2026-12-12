# R2962. Separating the tangent planes of double and isotropic contacts forces whole-movie descent

**Theorem.** In R2902 use the fixed initial metric on a material sphere, with whole peak $0<E<1$. At each positive time let $K$ consist of simultaneous opposite contacts, and $I$ of the points with both relative eigenvalues equal to $1+E$ or both equal to $1-E$. If at each time there is a point $p$ such that
$$
 (X-p)\cdot N>0\quad\text{on }K,\qquad (X-p)\cdot N<0\quad\text{on }I
$$
for $X=F_t$ and one choice of normal $N$, there is a strictly descending first variation of the whole movie. Neither $p$ nor the orientation need be continuous in time. This allows open double patches and ruled patches. For example on strictly star-shaped frames the absence of same-sign isotropic contacts suffices. The theorem gives a test for corrected physical movies, without a uniform step estimate.

**Proof.** Otherwise take the nonzero signed stress of R2902 at a positive time. Write it as the sum of signed rank-one masses $\pm U\otimes U$ for unit physical tangent directions. Denote the total unsigned measure by $\mu$. In oriented material charts let $u$ be the preimage of $U$ by $dX$. The ambient-valued one-form measure
$$
 \alpha=\int \pm U\otimes\iota_u dA
$$
uses any smooth positive area element, taking the masses as densities relative to that element in the integral notation. Equivalently its coefficients as distributions against coordinate Lebesgue measure are sums of $\pm U(-u^2,u^1)$ times the coordinate pushforwards of the masses. It is closed by equilibrium. It satisfies $dX\times\alpha=0$, where cross products of forms include exterior multiplication, since $dX(u)\times U=0$. There are no atoms of $\mu$. At an atom the columns of the signed stress must vanish by testing with a prescribed derivative cut off in shrinking balls, with uniformly bounded derivatives. Opposite signs act on orthogonal spaces there, so cannot cancel.

On the sphere $\alpha=dY$ with $Y$ of bounded variation and thus in $L^2$. For instance smooth by averaging pullbacks under small rotations of the parameter sphere, integrate the closed smooth forms and normalize to mean zero. Uniform total variation gives the assertion by the BV Poincaré inequality and compactness. Write $Y_h$ for rotation averages of $Y$ with smooth nonnegative kernels of radius $h$, normalized to mass one and comparable to $h^{-3}$ on the half ball, bounded by $Ch^{-3}$ everywhere. The corresponding point kernels are bounded by $C/h^2$ and dominate $c/h^2$ within $ch$, by the local product coordinates of the rotation action with one-dimensional fibers.

Let $m_h=C h^{-2}\mu(B_h(\cdot))$ in round distance, enlarging the constant or radius as needed. We have $\int m_h=O(1)$ and $h^2\int m_h^2=o(1)$ by uniform nonatomicity. Since $X$ is $C^2$, $|dX\times dY_h|\le Chm_h$ by commuting $dX$ through this averaging. Integration by parts yields
$$
 \int (X-p)\cdot (dY_h\times dY_h)=\int Y_h\cdot (dX\times dY_h)=o(1).
$$

We estimate the left integrand as an oriented density. Near $K$ the positive and negative directions are separate $C^1$ principal lines. For two averaged summands at a point the unsigned product before inserting the two signs is, up to a bounded positive area factor,
$$
 ((X-p)\cdot (U_1\times U_2))\,\det(\tilde u_1,\tilde u_2),
$$
where the tilde denotes transport to the point by inverse parameter rotations. Near $K$ opposite signs give a uniformly negative contribution after signs are inserted, by orthogonality and strict support. Like signs contribute at most $Ch^2$ per pair, since both alternating factors are $O(h)$ after orienting along the same smooth field. Away from $K$ only like signs can meet for small $h$. Away also from $I$ the same smooth line argument applies. Near $I$ put $d=\det(\tilde u_1,\tilde u_2)$. The signed product is at most $-c d^2+Ch|d|\le C'h^2$ by substituting $U_j=dX(\tilde u_j)+O(h)$ and using negative support. All estimates are uniform by finite covering. Consequently the mixed product of the two averaged masses near $K$ has integral tending to zero.

This is impossible even for singular masses. Use the coordinates and pushforwards $m,n$ of R2942 near a point of the support of the nonzero common divergence, which is supported on $K$. If its normal component is nonzero, on a smaller rectangle the two masses are comparable and nonzero by the normal equation there. The product integral is bounded below by a positive constant by Cauchy–Schwarz on that rectangle. Otherwise one tangential component is nonzero. Up to interchange and orientation we have $\partial_r(bn)=k_u m$ with $k_u\ge c>0$, $b$ continuous positive and $m$ nonzero on an inner rectangle. Mollify the two masses in these coordinates by the same nonnegative smooth kernel of radius $\epsilon h$, for a sufficiently small fixed $\epsilon$. These mollifications are dominated by a constant times the respective rotation averages by the point kernel lower bound. Write $M$ for the mollified $m$ and $B$ for the mollified $bn$. On the inner rectangle $\partial_r B\ge cM$, so
$$
 \iint MB\,dr\,ds\ \ge\ \tfrac c2\int\left(\int M\,dr\right)^2 ds
$$
by integrating from the lower edge. The right side stays positive by the mass in the interior. This contradicts vanishing of the mixed product and proves the result.
