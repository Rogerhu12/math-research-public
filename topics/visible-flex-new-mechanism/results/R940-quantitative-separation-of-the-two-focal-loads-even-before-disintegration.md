# Quantitative separation of the two focal loads even before disintegration

**Proved.** Use the positive-infimum alternative on the [fixed metric and prescribed sphere motion](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md). Fix in advance a function $\Psi(r)\ge1$ with
$$
        \log\Psi(r)=o(\log(1/r)).
$$
For the Hausdorff measure conclusion assume $g(r)=r^2\Psi(r)$ is a gauge, nondecreasing in $r$ near zero. One may include several such requirements by majorization. For almost every tube threshold in the same window, if the log infimum is positive one can select a [doubly saturated peak](./R940-the-selected-thick-peak-can-be-forced-to-have-both-principal-curvatures-extremal-almost-everywhere.md) with the following properties. As usual $\mu_\pm$ are the two projected positive focal loads, in a chart off the finite observation set and mirrors. Work on a closed square inside a fixed graph chart, normalized to unit side, and let $\mathcal D_n$ be the dyadic squares of side $r=2^{-n}$.

There are levels $n_l\to\infty$ for which
$$
  \mathcal O_n(\Psi)=
  \sum_{Q\in\mathcal D_n}\min\{\mu_+(Q),\mu_-(Q),|Q|\Psi(2^{-n})\}
          \ \longrightarrow\ 0,\qquad n=n_l .                       \tag{1}
$$
The same conclusion holds with the masses taken on fixed concentric enlargements of the squares. In particular the common part of the two measures is carried locally by a set of **zero Hausdorff $g$ measure**. For example one can prescribe $g(r)=r^2\exp((\log(1/r))^{.99})$. This goes beyond [disjointness of their area densities](./R940-opposite-signs-cannot-both-carry-area-density-at-a-focal-pressure-point.md). The two signs may be supported on disjoint sets inside each small test square and still count in (1).

On one such selection, for each fixed $0<\beta<1$ and $\epsilon>0$ the same levels satisfy
$$
    \mathcal O_{n}(\exp((\log(1/r))^\beta))
           \le C_{\beta,\epsilon} n^{-(1-\beta)/2+\epsilon}.           \tag{2}
$$
For the cap $1$, use the exponent $-1/2+\epsilon$. These bounds apply to well-separated interior patches independently of the conditional direction distribution at any single point. Constants may depend on the patch and selected equilibrium. This uses a long-block selection. The [arbitrarily slow lower bounds](./R940-focal-masses-on-the-saddle-phase-above-area-times-any-prescribed-vanishing-factor.md) use a different scalar, so they cannot be invoked on this peak without a further argument.

## The retained information on a long block

Use the double saturation proof with the same weights $K_l^{-1/4}$ and with
$$
       K_1=256,\qquad K_{l+1}\ge 2^{2^{K_l}},\qquad
       n=n_l=\left\lfloor\tfrac18\log_2 K_{l+1}\right\rfloor .
$$
Enlarge each $K_{l+1}$ below if needed. Only faster growth than in that proof is used. Both earlier-frequency sums divided by the current powers and later-frequency sums multiplied by the current powers still tend to zero. In particular the [moving graph bound](./R940-a-necessary-quadratic-scale-budget-for-focal-defects-using-a-moving-graph-average.md) gives, with $L=K_l^{3/4}$,
$$
 \int d_h\,d\rho\le C L h^2,\qquad
       d_h(p,a,\sigma)=\dashint_{B(p,8h)}
                  (kG+\sigma B)_y(a,a)\,dy ,                        \tag{3}
$$
for $h=2^{-j}$ with $n/3\le j\le 2n/3$. Here $k=1/R$, $G$ is the induced matrix, $S=dX^{-1}dN$, $B=GS$, $a$ is the tagged unit tangent vector extended constantly in graph coordinates, and $\rho$ is the positive joint tag measure with signs $\sigma=\pm1$. The two matrices $kG+\sigma B$ are positive semidefinite. Any fixed enlargement of the radius is permitted due to the strict room in the block. The coordinate change from the original estimate is $C^{1,1}$ with bounded inverse differential. Its $O(h)$ variation in the extended vector adds at most $O(h^2)$ after doubling the positive form. All balls used in (3) stay inside a larger chart.

## One parent square with a charge of each sign in every child

Here is a local estimate independent of the area of a union of good parents. Let $P$ be a square of side $H=A h$, $A=2^m$, $m\ge1$, contained in the patch. For **each** of its $A^2$ children of side $h$, take one tag of each sign anywhere in that child. They need not have the same base point. Let $D_Q$ be the sum of their two values of $d_h$ and let $\bar D$ be the unweighted mean over children. For $H$ sufficiently small and $A$ sufficiently large we claim
$$
                         \bar D\ge c H h.                          \tag{4}
$$

To prove this, suppose a sequence has $H\to0$, $A\to\infty$ and $\bar D=o(Hh)$. We give the local estimates in graph coordinates, so no uniform bound on the average of the second derivatives of a conformal factor over shrinking parents is needed. Use a smooth nonnegative unit mass convolution kernel supported in the $h$ disk, writing $B_h$ for the convolution and $S_h=G^{-1}B_h$. Constants are uniform on the compact graph patch.

When $D_Q$ is small, the two tagged vectors form a uniformly conditioned basis. Indeed on the concentric enlargement $3Q$ the mean squares of $(S+\sigma k I)a_\sigma$ are at most $C D_Q$, by positivity and boundedness of the forms in (3). Both averaging disks cover this enlargement. Self-adjointness gives
$$
     2k |G_y(a_+,a_-)|\le
       C\big(|(S+kI)a_+|+|(S-kI)a_-|\big).
$$
Thus at some $y$ their metric inner product is $O(\sqrt{D_Q})$ in absolute value, and each length is $1+O(h)$ there. Let $S_Q$ take these two vectors to $-k a_+$ and $k a_-$. The mean of $|S-S_Q|^2$ on $3Q$ is at most $C D_Q$. We then have on $Q$
$$
        |S_h-S_Q|\le C(\sqrt{D_Q}+h),\qquad
        \dashint_Q |K+k^2|\le C\sqrt{D_Q},                         \tag{5}
$$
by convolution, Lipschitz continuity of $G$ and $K=\det S$. The $\sqrt{D_Q}$ estimate on $K$ also follows directly from its determinant. When $D_Q$ exceeds the fixed small threshold we can use any fixed bounded traceless saddle matrix with eigenvalues $\pm k$ in (5), at the cost of a constant factor.

We also have
$$
               \dashint_Q|\nabla S_h|
                \le C(D_Q/h+\sqrt{D_Q}+h).                          \tag{6}
$$
For the large $D_Q$ case this follows from the crude $C/h$ bound. In the small case take a graph $X=(x_1,x_2,u)$ up to a fixed rigid motion and constant coordinate scaling. The connection coefficients are Lipschitz functions of the slope times second derivatives of $u$, and $B$ is a signed nonvanishing Lipschitz multiple of the same Hessian. Hence on $3Q$ the coefficients $\Gamma$ are within $C(\sqrt{D_Q}+h)$ in **mean** of one constant array, by the mean square estimate just proved. Consequently
$$
 U_h(x)=\dashint_{B(x,h)}|\Gamma(x)-\Gamma(y)|\,dy,\qquad
          \dashint_Q U_h\le C(\sqrt{D_Q}+h).
$$
Weak Codazzi makes $\nabla B_h$ symmetric in all slots up to $C U_h$ by commuting the products with $\Gamma$ through the convolution. The same operation gives $|\nabla G_h|\le C U_h$. For each of the two constant tagged vectors, the ordinary derivative of the convolution of $(kG+\sigma B)(a_\sigma,a_\sigma)$ is bounded by $C D_Q/h$. Both connection terms on the vector slots cost at most $C\sqrt{D_Q}$ by the positive form bound. This estimates the covariant derivative of $B_h$ with two equal slots from that basis up to $C U_h$. Approximate symmetry suffices in dimension two since each component of a symmetric three-tensor has a repeated index. Raising the first form index with $G$ proves (6).

Averaging (5) and (6) gives
$$
    \dashint_P |K+k^2|=o(1),\qquad \dashint_P|\nabla S_h|=o(H).
$$
Since $\Gamma$ and $S_h$ are bounded, the ordinary derivative is bounded in mean. The square Poincaré inequality gives mean oscillation $O(H)$ of $S_h$. After taking a subsequence its averages tend to a constant $S_*$, self-adjoint in the limiting metric with trace zero and determinant $-k^2$, by (5). The metric converges uniformly to a constant on these parents after rescaling.

Use the endomorphism identity
$$
   (\nabla_1\nabla_2-\nabla_2\nabla_1)S_h=[\mathcal R_{12},S_h],
   \qquad \mathcal R_{12}=\pm\sqrt{\det G}\,KJ_G ,
$$
where $J_G$ is the metric quarter turn in the chart. The weak Codazzi and curvature equations used here hold by ordinary smooth graph approximation. The Hessians converge locally in every finite $L^p$ with a uniform bound, giving convergence of all products and of distributional derivatives. To multiply the curvature equation by $S_h$, which is Lipschitz for each fixed $h$, one can first apply it to smooth approximations of $S_h$ converging uniformly and in $W^{1,1}$. All undifferentiated connection coefficients are bounded and the curvature matrix is bounded. The displayed commutator then follows by the product rule. No derivative of a pressure direction occurs.

Pair the equation with a smooth nonnegative bump of positive mean supported strictly in the unit square, dilated to $P$, and divide by $|P|$. The left side is $o(1)$ by integration by parts and the $o(H)$ mean bound, since the cutoff derivative costs only $C/H$. The right side tends up to sign to the positive mean times $\sqrt{\det G_*}\,k^2[J_{G_*},S_*]$, nonzero because the eigenvalues are distinct. This contradiction proves (4). The choice of parents and the tags was arbitrary.

## Splitting the two loads inside a terminal cell

Use half-open dyadic cells, with any consistent assignment at outer edges. Let
$$
    m_Q=\min(\mu_+(Q),\mu_-(Q),|Q|\,D),\quad
    M=\sum_{Q\in\mathcal D_n}m_Q,\qquad D\ge1.
$$
If $M>0$, take submeasures $\tau_\pm\le\mu_\pm$ of mass $m_Q$ in each terminal cell, for example by constant reduction of each restriction. Their masses on **all** ancestor cells coincide. Use the resulting probabilities $p_Q=m_Q/M$ and their sums on coarser grids. With natural logarithms their relative entropy to area on the last grid satisfies
$$
             \sum p_Q\log(p_Q/|Q|)\le \log(D/M).
$$
As usual zero terms count as zero. The increment from a level to its refinement $m$ levels farther is the sum over parents, weighted by $p_P$, of the relative entropy of the child proportions to the uniform $A^{-2}$. This follows by inserting $p_Q=p_P(p_Q/p_P)$ and using the analogous identity for areas.

Use disjoint level blocks of length $m$ in $[n/3,2n/3]$, with $m=o(n)$ and $m\to\infty$. In each block call a positive-mass parent good when every final child has at least $1/(2A^2)$ of its mass. On every good parent use both submeasures lifted to the tagged spaces by the same cellwise reduction as above. For each sign and child select one tag with deficit no more than twice its conditional mean. A zero conditional mean is harmless. The child mass lower bound and (4) give
$$
       \int_{\text{tags over }P} d_h\,d\rho
             \ge c\, M p_P\,A h^2 .
$$
Indeed the sum of the $2A^2$ selected deficits is at least $c A^2 Hh$. Thus by (3) the total **unnormalized** mass of good parents in any block is at most $C L/A$.

A bad parent incurs relative entropy at least $c'/A^2$. To see this write the sum as $A^{-2}\sum_i(t_i\log t_i-t_i+1)$, where $t_i=A^2p_i/p_P$ for each child. One $t_i$ is below $1/2$ and every summand is nonnegative. So if $M>2CL/A$, more than half the probability is on bad parents in every block. Summing the entropy increments gives the uniform estimate
$$
      M\le 2CL/A + D\exp\big(-c_1 n/(m A^2)\big).                    \tag{7}
$$
This argument does not require the two signs to share a base point and does not replace either by an area density.

For arbitrary prescribed $\Psi$ take $K_l^2\le A<2K_l^2$ dyadic and $D=\Psi(2^{-n})$. Choose $K_{l+1}$ large enough that $(1+\log D)m A^2/n\le 1/l$. This is possible with $K_l$ fixed. Hence (7) proves (1). For the powers of the logarithm in (2), use the same $n_l$ and now choose a different block length for the estimate only. For $0<\epsilon<(1-\beta)/2$ take $A$ dyadic between $n^{(1-\beta)/2-\epsilon/2}$ and twice that value. Then $L=n^{o(1)}$ and $n/(m A^2)$ dominates $n^\beta$ and $\log n$. The case of cap 1 uses $\beta=0$. Larger $\epsilon$ follow by monotonicity of the claimed upper bound.

To handle fixed enlargements replace the terminal cell by its concentric enlarged square, allowing a fixed larger chart. Sort the centers into finitely many congruence classes modulo a fixed integer larger than the enlargement factor. In each class these squares are disjoint. Perform the two mass reductions in the enlarged squares and **assign** the resulting masses to the original terminal cells. In the ancestor argument the selected tags for an $h$ child may now lie within $O(2^{-n})$ of that child. This is $o(h)$ on the chosen blocks. The $8h$ disks still cover $3Q$ and all estimates are unchanged. The entropy calculation concerns assigned masses only. Summing the finitely many classes proves both assertions with enlargement.

## Hausdorff concentration

Let $\nu$ be a common submeasure, in particular the minimum obtained using the two densities with respect to $\mu_++\mu_-$. On terminal cells where one of the two masses is at most $g(2^{-n})$, its total mass is at most the sum in (1). On the other cells the sum of the gauges of the side lengths is bounded by the same quantity. One can cover each of those cells by four squares of half the side length, so their diameters are below $2^{-n}$ even without a doubling assumption on $g$. Take a subsequence with summable right sides in (1). Almost every point for $\nu$ belongs to the second collection eventually; their limsup is Hausdorff $g$ null by the tail of the covering sum. A fixed Lipschitz change of chart costs only a bounded further subdivision to keep the diameter bound, so the conclusion holds on the physical surface and on the material patch. Exhaust by countably many patches.

In particular the part of the load with both conditional signs positive is concentrated on such a null set, since there the local minimum of the two conditional weights is positive. The conclusion still allows lower-dimensional interlacing of the two signs. It also leaves one-sign loads on the remaining set and does not solve the motion problem by itself.
