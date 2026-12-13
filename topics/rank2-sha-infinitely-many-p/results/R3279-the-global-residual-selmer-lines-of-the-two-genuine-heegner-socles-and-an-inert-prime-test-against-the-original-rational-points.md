# R3279 — The global residual Selmer lines of the two genuine Heegner socles and an inert-prime test against the original rational points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-global-residual-selmer-lines-of-the-two-genuine-heegner-socles-and-an-inert-prime-test-against-the-original-rational-points.md)。以下保留全部证明正文。

# The global residual Selmer lines of the two genuine Heegner socles and an inert-prime test against the original rational points

Keep the strong split ray for $A=E_{225}$, $C=E_{25}$, $E=E_1$ and the chosen embedding at $\pi$. Put $T_A=A[\bar\pi]$, $T_C=C[\bar\pi]$. Let $\lambda=\lambda(U_A/U_C)$ be the original unary degree, and $d_B,d_C$ the stable codimensions of the two residual wild point orbits from the [inert-prime reading](../notes/2026-12-13-one-inert-rational-prime-preserves-the-entire-residual-wild-orbit-of-each-original-heegner-row-at-all-deep-levels.md). Use now the [integrality of the original normalized tensors](../notes/2026-12-13-no-global-denominators-for-the-normalized-heegner-tensors-and-an-integral-trace-compatible-pair-over-the-original-coefficient-integers.md). There is no row-content division, and $d_C=0$.

The highest nonzero wild difference in each row determines, independently of the deep level, a line
$$
                 \mathcal S_B\subset H^1(K,T_A),\qquad
                 \mathcal S_C\subset H^1(K,T_C)
$$
over $\mathbf F_p$. Both satisfy the finite old conditions and the swapped conditions $(\mathrm{full},0)$ at $(\pi,\bar\pi)$. One has
$$
 \operatorname{loc}_{\pi}\mathcal S_C\ne0,\qquad
 0\le d_B\le\lambda,\qquad
 \operatorname{loc}_{\pi}\mathcal S_B\ne0
                     \quad\Longleftrightarrow\quad d_B=\lambda .        \tag{1}
$$
In particular the B-line is a usual residual Selmer line for the original $A$ precisely when $d_B<\lambda$. In that case it is strict at both places over $p$.

## Descent on the commutator group

Write $G_*=G_{K^{\rm ab}}$ and let $K_{b-1}$ be the anticyclotomic wild layer of order $n_b=p^{b-1}$. In the realization on the elliptic curve $E$ use also the old and tame extension $F_b$ for the point tensors, as in the normalized-tensor calculation. For $D=B,C$ take the highest nonzero vector
$$
              r_D=(s-1)^{n_b-d_D-1}\bar v_{D,b}
$$
in the cyclic residual span of the true normalized tensor. Increasing $b$ changes the resulting vector within its line under the saturated inclusion of point lattices. This follows from the trace formula in the inert-prime reading. After a finite extension of residual coefficients its Kummer functional on $G_*$ transforms by the character of $T_A$ or $T_C$, respectively, and is nonzero on $G_*$. The point character has the inverse of the finite holomorphic twist; multiplying its inverse by the character of $E[\pi]$ gives precisely $\bar\psi_A$ or $\bar\psi_C$ in the residue field, with the bar on the Hecke character denoting the opposite CM line.

For each $T=T_A,T_C$, restriction identifies
$$
        H^1(K,T)=\operatorname{Hom}_{\rm cont}(G_*,T)
                                          ^{\operatorname{Gal}(K^{\rm ab}/K)} .
$$
Indeed $T$ is trivial on $G_*$, and the abelian quotient has vanishing cohomology in positive degrees with coefficients in $T$. It has a central element acting by a nonidentity scalar in $\mathbf F_p^\times$, and the difference of its action and the identity kills cohomology. Inflation–restriction proves the assertion. The line descends to $\mathbf F_p$: the integral normalized-tensor theorem supplies a $\mathbf Z_p$ generator of the same cyclic point submodule after scalar extension. Reducing that generator gives the same unique socle line, and hence a generator over the original residue field. Changing choices rescales the descended class.

Away from $p$ the classes have the unramified finite conditions. To check descent concretely, over $F_b$ they restrict, after the tame twist identification, to the point Kummer classes of $r_D$. This can be checked by restriction further to $G_*$, which is injective on $H^1(F_b,E[\pi])$: a diagonal tame element fixes $F_b$ and acts by $-1$ on $E[\pi]$. At the good places such point classes are unramified. At the old places one may pass first to the fixed extension of prime-to-$p$ degree giving good reduction and trivializing the finite old characters; all ramification away from $p$ in $F_b$ has order prime to $p$. Restriction to inertia detects the unramified condition across this ramification, by restriction and corestriction on inertia. These are the old residual conditions for the original curves as in the [interchange of the two finite conditions](../notes/2026-12-13-the-exact-interchange-of-the-two-original-selmer-conditions-at-every-inverse-weight-wild-character.md).

## The two study-prime localizations

Above $\bar\pi$ the $\pi$-division map on $E$ is étale at good reduction. The local point Kummer classes become trivial over the maximal unramified extension of the relevant local point field. The local compositum of the completion of $K^{\rm ab}$ contains that unramified extension, since cyclotomic fields of order prime to $p$ supply all residue degrees. The local inflation from the abelian quotient has zero $H^1$ for $T_A,T_C$ at this place by the same central-element argument, now using their nontrivial tame inertia. This proves strictness at $\bar\pi$.

At $\pi$ use the actual local ratio field for $F_b$ from the [top-orbit logarithm lattice](../notes/2026-12-13-the-anticyclotomic-local-field-whose-entire-tame-logarithm-lattice-is-generated-by-one-top-heegner-orbit.md). An arithmetic Frobenius lift fixing the original connected division generator, followed by the connected inertia scalar $\bar\pi$, fixes this ratio field and acts on $E[\pi]$ by the nonidentity scalar $\bar\pi\bmod\pi$. The old field splits here. Thus extending from the ratio field to the local compositum of $K^{\rm ab}$ kills no $H^1$ class on $E[\pi]$, by the central element in the abelian local quotient. From the base $K_\pi$ the same injectivity holds for $T_A,T_C$ since their étale Frobenius is nonexceptional. Consequently the localization of the descended line vanishes exactly when its point socle maps to zero in the residual local point lattice.

That lattice is the free regular module of the local top-orbit calculation. Over the residual coefficient field write $X=s-1$. The reference is a generator, and the image of $\bar v_{B,b}$ is the generator multiplied by $\bar V(X)$ times a unit, since $s/\gamma-1\equiv X$. The order of $\bar V$ is $\lambda$. For $n_b>\lambda$ the two lengths of the local cyclic orbits are therefore $n_b$ and $n_b-\lambda$. Comparing the highest nonzero powers with the global lengths $n_b$ and $n_b-d_B$ gives (1). For the original $T_A$ the finite condition at $\pi$ is zero, and at $\bar\pi$ it is full. This proves the usual Selmer statement. If $d_B=\lambda$, the relaxed local image in the two-dimensional plane of the interchange calculation is the swapped axis.

## Comparison with points on the original curve

Fix any finite list $P_1,\dots,P_r\in A(\mathbf Q)$ and let $W\subset H^1(K,T_A)$ be the span of their $\bar\pi$-Kummer classes. Then $\mathcal S_B\not\subset W$ if and only if there is a positive-density set of inert rational primes $q$ for which, at compatible primes, all the following tests hold:

* The ideal $(q)$ splits in the fixed old and tame comparison data and every chosen finite abelian extension of $K$, specified in advance.
* Every $P_i$ reduces into $p A(\mathbf F_q)$.
* The true top residual Heegner socle in the $B$-row has nonzero $\pi$-Kummer reduction in $E(\mathbf F_{q^2})$. The reference socle can simultaneously be required to have nonzero reduction.

Indeed take a basis of $W$ and restrict its classes and a generator of $\mathcal S_B$ to $G_*$. If the line is outside $W$ these are independent $\mathbf F_p$ functionals in the character $T_A$. The conjugated functionals under $c$ lie in the distinct conjugate character; the reference functional and its conjugate lie in the other two distinct characters. The idempotent separation used for the inert-prime reading therefore permits an element $g\in G_*$ on which all $W$ readings and all conjugate readings vanish while both socle readings are nonzero. For the first block this is just linear algebra for independent functionals to $\mathbf F_p$. Chebotarev at $cg$ gives the asserted primes, with $p$-torsion rational over $\mathbf F_{q^2}$. Conversely a relation in $H^1(K,T_A)$ restricts at $(q)$, where the coefficient modules are trivial, to the identical relation among evaluations. To see the point coordinates over $\mathbf F_q$, the rational Frobenius at an inert prime exchanges the two CM components on the reduction over $\mathbf F_{q^2}$. A rational point has both components of its modulo-$p$ class zero if its $\bar\pi$ component is zero. Restriction from $\mathbf F_q$ to $\mathbf F_{q^2}$ detects $p$-divisibility by corestriction and $p>2$.

If the rational points span $A(\mathbf Q)/p$, then they span the original $\bar\pi$ Mordell–Weil Kummer subspace over $K$. Indeed for $Q\in A(K)$ both $Q+cQ$ and $\sqrt{-3}(Q-cQ)$ are rational, and their $\mathcal O_K$-combinations include $6Q$. Hence in the strict case the separation test is equivalent to nonzero image of this specified line in the usual $\Sha(A/K)[\bar\pi]$. This diagnoses the actual residual class. A nonzero socle at an auxiliary conductor does not by itself determine finiteness of the usual primary at infinitely many study primes.
