# R3227 — Compatible global integral presentations of the original orbit quotients with a quarter exponent at every depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-compatible-global-integral-presentations-of-the-original-orbit-quotients-with-a-quarter-exponent-at-every-depth.md)。以下保留全部证明正文。

# Compatible global integral presentations of the original orbit quotients with a quarter exponent at every depth

Fix a sufficiently large split study prime $p$ on the strong ray of the [ordinary orbit quotient](../notes/2026-12-13-global-descent-of-the-classical-orbit-quotients-and-the-exact-local-index-of-the-genuine-eisenstein-reference-lattice.md). Let $J$ be the fixed field of the old data, $G_b=C_{p^{b-1}}$, and $q_b\in J[G_b]$ the compatible genuine quotients for the original $A=E_{225}$ and the reference $C=E_{25}$. There is a compatible sequence of pairs
$$
 D_b,P_b\in\mathcal O_J[G_b],\qquad D_b\in J[G_b]^\times,\qquad
 \operatorname{aug}D_b=1,\qquad P_b=D_bq_b,\qquad\operatorname{aug}P_b=0.
$$
Compatibility means that the quotient map $G_b\to G_{b-1}$ sends both entries to the preceding pair, for all $b$. Simultaneously at every depth,
$$
 \max_{\iota:J\hookrightarrow\mathbf C,\ k\in G_b}
           \max(|\iota D_{b,k}|,|\iota P_{b,k}|)
 \ll_J p^{b/4+1/2+1/(p-1)}(1+b\log p)^2.                         \tag{1}
$$
The size in (1) concerns the individual coefficients in every archimedean embedding. The leading depth exponent is $1/4$. The exact augmentation keeps the original first-derivative residue unchanged modulo $p^{b-1}$.

## A metric on one new primitive component

For $b\ge2$ put $h=b-1$, $n=p^h$, $e=\varphi(n)$, $M=J(\zeta_n)$ and $r=[M:\mathbf Q]=[J:\mathbf Q]e$. We exclude the fixed ramified primes of $J$, so that $J$ and the $p$-power cyclotomic fields are linearly disjoint. Let $q\in M$ be the primitive value of $q_b$ at a chosen generator of the primitive characters, and put $\mathfrak d=\{z\in\mathcal O_M:qz\in\mathcal O_M\}$. We use two arithmetic inputs. The [study-place integrality of the group-ring quotient](../notes/2026-12-13-an-augmentation-one-integral-polynomial-removes-all-external-denominators-of-the-true-orbit-quotient-at-polynomial-height.md) gives $(p,\mathfrak d)=1$. The [joint projective height estimate](../notes/2026-12-13-a-strict-three-quarter-exponent-for-the-simultaneous-archimedean-coefficients-of-an-integral-unit-augmentation-presentation.md) gives
$$
 \exp h(q)\ll_J p^{b/4+1/2}\sqrt{1+b\log p}.                       \tag{2}
$$
Both formulas allow $q=0$.

On $M\otimes_{\mathbf Q}\mathbf R$ use the Euclidean norm
$$
 \|z\|^2=n^{-1}\sum_{\tau:M\hookrightarrow\mathbf C}
                        W_\tau^2|\tau z|^2,\qquad
             W_\tau=\max(1,|\tau q|).
$$
The sum counts both embeddings in each complex pair. Take the full lattice $\Lambda=(1-\zeta_p)\mathfrak d$ in this metric, and set $V=(\det\Lambda)^{1/r}$. In the unweighted Minkowski norm with both conjugates counted the covolume of an ideal is its absolute norm times the square root of the absolute discriminant. Thus
$$
 V=n^{-1/2}\operatorname{rd}(M)^{1/2}p^{1/(p-1)}\exp h(q)
       \ll_J p^{1/(p-1)}\exp h(q).                                 \tag{3}
$$
Here the archimedean weight product times $\mathrm N\mathfrak d$ gives the full absolute height product. The root discriminant bound $\operatorname{rd}(M)\ll_J n$ follows from the cyclotomic different and the product order with $J$.

## Determinants in the dual lattice

Every nonzero sublattice $U$ of the Euclidean dual satisfies
$$
                 (\det U)^{1/\mathrm{rk}U}\ge (C_J V)^{-1}.           \tag{4}
$$
The constant is independent of the conductor and the archimedean weights. For a proof, let $\delta$ be the minimum of the left side. It is attained, since the nonzero exterior products at each rank lie in a discrete lattice. Saturating only decreases determinant. Among the primitive minimizers choose one of largest rank. This choice is unique. In fact two sublattices $U_1,U_2$ satisfy
$$
        \det(U_1+U_2)\det(U_1\cap U_2)\le\det U_1\det U_2,
$$
where the zero lattice has determinant one. To see the inequality, factor out the real span of the intersection orthogonally and bound the joint volume by the product of the two projected volumes. As the spaces here are rational with respect to the ambient lattice, their real intersection is spanned by the lattice intersection. If both inputs attain the minimum, their saturated sum attains it too. This proves uniqueness at largest rank.

The transpose of multiplication by $\zeta_n$ is an isometry of the dual lattice, so it preserves this unique sublattice. Its rational span therefore has dimension a multiple of $e$. Fix an integral $\mathbf Q$-basis of $J$. Multiplication by each basis element preserves $\Lambda$ and has operator norm bounded by a constant depending only on $J$. The corresponding transposes preserve the dual lattice, have the same operator norms and commute with the cyclotomic action. The rational representation generated by these transposes and the transpose of multiplication by $\zeta_n$ is irreducible. Indeed its annihilator in the primal rational space would be invariant under multiplication by $M$, whose regular representation on itself is irreducible as an $M$-module.

If the current cyclotomic-stable lattice $U$ has proper rational span, one of these transposes $T$ strictly enlarges the span in $U+TU$. Every basis element used is nonzero, so $TU$ has the same rank $k$ as $U$. If $\det U\le(A\delta)^k$, with $A\ge1$, the determinant inequality and $\det(U\cap TU)\ge\delta^{\mathrm{rk}(U\cap TU)}$ bound the determinant root of the saturated sum by $C_J A^2\delta$. Its rank rises by at least $e$. Starting with $A=1$, after at most $[J:\mathbf Q]-1$ enlargements we obtain the full dual, whose determinant root is $1/V$. Absorbing the fixed number of enlargements in $C_J$ proves (4).

## Simultaneous inverse Fourier bounds in a prescribed coset

The [reverse Minkowski theorem of Regev and Stephens-Davidowitz](https://annals.math.princeton.edu/2024/199-1/p01) applied to $C_JV\Lambda^*$ by (4) gives, for $s=C'_J V(1+\log r)$,
$$
               \sum_{y\in\Lambda^*,\,y\ne0}e^{-\pi s^2\|y\|^2}
                         \le\tfrac12.
$$
Poisson summation now puts the Gaussian mass $\rho_s(\Lambda+t)$ of every translate between one half and three halves of $s^r/\det\Lambda$, where $\rho_s(z)=\exp(-\pi\|z\|^2/s^2)$. Choose $z$ in any prescribed translate with point probabilities proportional to $\rho_s$. For each real linear functional $L$, completing the square in the sum for its moment generating function gives
$$
 \mathbf E\exp(uL(z))\le3\exp\big(s^2u^2\|L\|^2/(4\pi)\big).
$$
Consequently $\mathbf P(|L(z)|>R)\le6\exp(-\pi R^2/(s^2\|L\|^2))$.

For an embedding $\iota$ of $J$ and an index $k\bmod n$, consider the two complex-valued real linear maps
$$
 z\longmapsto\frac1n\sum_{\tau\mid\iota}
               \tau(\zeta_n)^{-k}\tau(z),\qquad
 z\longmapsto\frac1n\sum_{\tau\mid\iota}
               \tau(\zeta_n)^{-k}\tau(qz).
$$
Each has operator norm at most one by Cauchy–Schwarz, $|\tau(q)|\le W_\tau$ and $e\le n$. There are $O_J(n)$ real and imaginary parts in total. The tail bound and a union bound supply a single point in any prescribed coset of $\Lambda$ for which all these absolute values are
$$
                  \ll_J V(1+\log n)^{3/2}.                            \tag{5}
$$
The metric controls the numerator and denominator at the same point.

## Compatible lifting

Start with $D_1=1$, $P_1=0$. Lift $D_{b-1}$ to an arbitrary integral polynomial on $G_b$, and denote its evaluation at $\zeta_n$ by $d$. Since $\mathfrak d$ is coprime to $p$, the elements
$$
                     z\in\mathfrak d,\qquad z\equiv d\bmod(1-\zeta_p)
$$
form one nonempty translate of $\Lambda$. Each such $z$ is nonzero, since $d\equiv1$ at every prime above $1-\zeta_n$ by its augmentation. Choose one satisfying (5). Retain all lower character coordinates of $D_{b-1}$ and assign $z$ to the top primitive coordinate. This defines $D_b\in J[G_b]^\times$. At the primes over $p$ the difference from the integral polynomial lift is supported on the top primitive orbit and is divisible there by $1-\zeta_p$. Its inverse Fourier coefficients are integral by the exact different identity
$$
            n\mathfrak D_{\mathbf Q_p(\zeta_n)/\mathbf Q_p}^{-1}
                          =(1-\zeta_p)\mathbf Z_p[\zeta_n],
$$
which persists under unramified base change. Away from $p$ inverse Fourier introduces no denominators there. For $P_b=D_bq_b$ integrality over $p$ follows from the original group-ring integrality, and away from $p$ it follows from $zq\in\mathcal O_M$ and the integral lower character values. These constructions preserve augmentation and both projections.

The lower character components in either row contribute precisely $1/p$ times the coefficient of the preceding row at the reduced index. Its new primitive component satisfies (5). Thus the maximum $H_b$ in (1) satisfies
$$
 H_b\le H_{b-1}/p+C_J p^{b/4+1/2+1/(p-1)}(1+b\log p)^2
$$
by (2) and (3). Summing the geometric tail proves (1) for a single sequence at every depth. In particular no later choice changes an earlier coefficient after projection. A nonvanishing statement for the original derivative still requires control of the weighted first moment in addition to this simultaneous bound on the coefficients.
