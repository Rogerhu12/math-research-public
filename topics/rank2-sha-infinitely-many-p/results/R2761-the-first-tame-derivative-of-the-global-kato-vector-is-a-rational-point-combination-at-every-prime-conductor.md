# R2761 — The first tame derivative of the global Kato vector is a rational point combination at every prime conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-first-tame-derivative-of-the-global-kato-vector-is-a-rational-point-combination-at-every-prime-conductor.md)。以下保留全部证明正文。

# The first tame derivative of the global Kato vector is a rational point combination at every prime conductor

Take $E=389\mathrm a1$, $P_1=(0,0)$, $P_2=(1,0)$ and write $P=(P_1,P_2)$ as a row. At every sufficiently large $p$ put
$$
    \lambda=\frac{N_p}p
               \begin{pmatrix}\log_{\omega_E}P_1\\\log_{\omega_E}P_2\end{pmatrix}
        \in\mathbf Z_p^2,\qquad N_t=\#E(\mathbf F_t).
$$
This is integral because $[N_p]P_i$ belongs to the formal group, and both entries are nonzero since the points are nontorsion. Use the integral scalar $\gamma_p$ of [R2757](../notes/2026-12-12-the-anomalous-local-determinant-and-the-complete-horizontal-scalar-at-every-sufficiently-large-prime.md). Take any $m=p^a\mid q-1$ with $a\ge1$ and $q$ a good prime. Orient the quotient at $q$ of order $m$ as in [R2745](../notes/2026-12-12-a-four-by-four-frobenius-determinant-for-the-entire-integral-tame-regulator-and-its-exact-square-on-split-division-fields.md), with generator $g$ of index one. Let $H_q$ denote the index matrix modulo $m$ of the toric reductions of $[N_q]U(P_j,P_i)$ used in [R2749](../notes/2026-12-12-the-ternary-gram-matrix-of-all-mixed-symbols-without-a-local-reduction-condition.md).

Use the real Kato vector with the bad factor at $389$ restored, called $y_q$ here. Write $y'_q$ for its linear coefficient on this quotient, as a global class with coefficients $E[m]$. It is defined below without a choice of division by $g-1$ in cohomology.

**Theorem.** There is a fixed convention sign $\epsilon=\pm1$ such that
$$
             y'_q=\operatorname{Kum}_m\!
                   \left(\epsilon\gamma_p\,P\operatorname{adj}(H_q)\lambda\right)
                         \quad\text{in }H^1(\mathbf Q,E[m]).         \tag{1}
$$
In particular there is no additional Selmer direction, even at conductors with residual local invariants. The vector itself is zero at all these conductors if the usual primary is infinite. At a completely split place on $E[m]$ its first derivative is always zero, including when the single quadratic geometric coefficient is a unit. The statements here are about the full real class with the conventions just given; a modified Euler system can change the formula.

## The derivative and the auxiliary parameter

The conductor-one vector is zero. Its global augmented matrix has kernel rank at least two since it contains both rational Kummer classes, and the cofactor identity [R2753](../notes/2026-12-12-a-unit-cofactor-over-every-finite-abelian-p-extension-by-one-cyclotomic-descent.md) applies. Thus $y_q$ has zero augmentation by the Euler relation. Apply $g\mapsto1+X$ in $(\mathbf Z/m)[X]/X^2$. In the exact sequence of the inverse regular twist with submodule $X E[m]$ and quotient $E[m]$, the image of the class therefore comes from $H^1(\mathbf Q,E[m])$ on the submodule. Its preimage is unique by $H^0(\mathbf Q,E[m])=0$. This defines $y'_q$. In a two-term free global complex it is just the linear coefficient of the kernel column, with no contribution from varying representatives since its constant coefficient vanishes.

To calculate it retain also a silent prime $s$ of order $p^b$, where $b\ge a+v_p(i_q)$, and require its point matrix to have unit determinant as in [R2741](../notes/2026-12-12-the-same-rank-two-scalar-at-every-good-prime-conductor-with-the-exact-reduction-index.md). Here $i_q$ is the size of the rational reduction image. Let $f=qs$, use the corresponding group ring $R$, and take full global and local singular models as in R2757. Denote by $w\in S_p^1$ the local cofactor, scaled by a unit so that
$$
             \exp^*(w)=\frac{p-a_p\sigma^{-1}+\sigma^{-2}}{pf}e_f,
                  \qquad e_f=\operatorname{Tr}_{\mathbf Q(\mu_f)/F}\zeta_f.
$$
The existence of $w$ over $R$ is exactly the determinant lattice calculation of R2757. Let $r:P^1\to R$ be **any** functional on the free degree-one global term. Perturb the chain map in degree one by
$$
                   b^1\longmapsto b^1+D w r,\qquad D^2=0 ,
$$
holding the map in degree two fixed. This is a chain map since $w$ is closed. Its normalized evaluation on the global Kato vector in the local cofactor coordinate becomes
$$
                        Z_f+D r(y_f).                               \tag{2}
$$
It is also the perturbed square determinant times the **same unit** as before perturbation. Indeed the global cofactor comparison has not changed, the last surjection of the fiber complex and its splitting have not changed, and the cofactor comparison on the local differential has not changed. The expansion in the last row proving R2757 (5) thus gives (2) over the dual numbers, first rationally and hence integrally. The argument does not claim that the new chain map comes from a Galois deformation.

## The strict row and cancellation

If the usual primary is infinite the augmented square kernel has rank at least three. Its determinant gives no $XD$ term for any $r$, whence the projected linear column vanishes, and removing $s$ costs only a unit. This proves (1) in this case.

In the finite case write $W$ for the two columns of the oriented basis of the strict reduction lattice at $q$ in the $P$ basis. The free cokernel rows of the augmented square model are dual to $PW$, by R2741. In the two zero rows and columns, the $X$ differential is, up to sign, the matrix $B_q$ with strict rows and ordinary columns in R2741 (5). The $D$ differential is, up to sign,
$$
                          (qs)^{-1}W^t\lambda\,r(P).                 \tag{3}
$$
Here $r(P)$ is the row of the two augmented functional values. In fact the image of the local singular class in the augmented cokernel pairs with a dual strict point by local duality against its localization at $p$. The augmentation of $w$ has dual exponential $N_p/(pqs)$, as trace of $e_{qs}$ is $+1$. This gives (3) by adjointness. The possible signs arise from the fiber differential and the fixed reciprocity convention, the same for every pair $q,s$.

The coefficient multiplying the determinant on these two rows and columns, modulo $m$, is
$$
                       A=(N_q/i_q)N_s\gamma_p
$$
by R2741 (4)–(7) and R2757. This computation on the silent axis is unaffected by setting $D=0$. Polarizing with (3) and using $qs\equiv1\bmod m$ gives
$$
          [X]\,r(y_f)\big|_{s=1}
                =\epsilon (N_q/i_q)N_s\gamma_p\,
                         r(P)\operatorname{adj}(B_q)W^t\lambda
                                                      \pmod m .      \tag{4}
$$
No derivative of $r$ contributes since the augmented column is zero. Here setting $s=1$ denotes projection away from the silent group. The projection of $y_f$ is $y_q$ times the Euler factor with augmentation $N_s/s$, so we may cancel the unit $N_s$. Inflation across $s$ identifies the projected global complex with the one for $q$ since the silent singular complex is acyclic.

Finally in the compatible integral lifts of R2749 one has $N_q\widetilde B_q=W^t\widetilde H_q^t$ with the strict-row convention. Over $\mathbf Q_p$ taking adjugates gives
$$
             (N_q/i_q)\operatorname{adj}(\widetilde B_q)W^t
                            =\operatorname{adj}(\widetilde H_q^t).
$$
Both sides are integral before reduction. Symmetry of $H_q$ modulo $m$ now removes the transpose. Since $r$ can run over the coordinate rows of the entire global source, (4) gives the column identity and hence (1).

## Exact range of the original classes

Put $e_p=\min_i v_p\lambda_i$. At fixed $p,a$ the set of oriented first derivatives as $q$ varies is precisely
$$
          p^{h_p+e_p}\operatorname{Kum}_m(E(\mathbf Q)/m)
            \quad\text{with }h_p=v_p\gamma_p,                       \tag{5}
$$
where an infinite exponent means zero. Moreover among oriented silent places the values are uniform on this subgroup. Indeed the three coordinates of $H_q$ are uniform there. In the geometric prescription of R2694 one may fix the residual Frobenius matrix at level $m$ with $F-I$ invertible and prescribe all three entries by commutators; conditional on $F$, multiplying by $N_q$ is scaling by the fixed unit $\det(F-I)$. Adjugation in size two is a linear automorphism of the symmetric space. Symmetric matrices send a fixed primitive vector onto the whole column space, as seen by completing the vector to a basis and using congruence of symmetric matrices. Apply this after removing $p^{e_p}$ from $\lambda$. The Kummer map is injective and the two points form an integral basis. This proves (5), including that no nonsilent place supplies a class outside this subgroup.

In particular the original usual primary is finite if and only if some **first** tame derivative of the actual global vector is nonzero at some precision. For a fixed prime with finite primary the first possible depth is exactly $1+h_p+e_p$. Its localization at $p$ can cost additional precision; (5) is a statement before any such localization. No argument here excludes universal zero for all sufficiently large study primes.
