# R3081 — The original integer point formula and the full global orbit square for every sufficiently large split prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-original-integer-point-formula-and-the-full-global-orbit-square-for-every-sufficiently-large-split-prime.md)。以下保留全部证明正文。

# The original integer point formula and the full global orbit square for every sufficiently large split prime

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be **any sufficiently large split prime**. Use the chosen connected prime $\pi=\psi_A(\mathfrak p)$ and the fixed direct graph of the [ray-free local calculation](../notes/2026-12-13-the-direct-ordinary-heegner-logarithm-generates-the-half-katz-ideal-on-every-sufficiently-large-split-prime-without-an-old-ray.md), with the same fixed old trace. Write $X_b$ for its point over $L_b=K((\psi_A/\bar\psi_A)\bmod\pi^b)$, $\theta$ for the tame ratio, $s=\sigma_\gamma$, $\gamma=1+p$, and $y_b$ for the stabilized $\theta$ point of that calculation. For a fixed pair of independent rational points $P_1,P_2$ put
$$
         e_p=\min_i v_p\log_A(P_i)-1,\qquad
         k_p=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty]
$$
using a Néron differential, excluding the fixed basis index and allowing infinite length.

Write $M_b$ for the full $\theta$ Mordell–Weil lattice in $A(L_b)\otimes\mathbf Z_p$ and $H_b$ for the entire usual primary in the connected coefficient with this tame projector. Put $R_b=\mathbf Z_p[s]/(s^{p^{b-1}}-1)$. Then for every $b\ge1$,
$$
 \begin{split}
    |H_b|&=[M_b:R_b y_b]^2,\\
  \operatorname{ord}\left(\sum_{a\in(\mathbf Z/p^b)^\times}
                [a]\sigma_{a^{-1}}X_b\bmod [p^b]A(L_b)\right)
     &=p^{(b-k_p)_+}.                                                    \tag{1}
 \end{split}
$$
The ordinary integer numerator keeps this exact order in $A(K^{\rm ab})/p^b$. In particular both the point and its test need no splitting at an old auxiliary field. These assertions extend the [strong-ray global index square](../notes/2026-12-13-the-square-of-the-full-global-heegner-orbit-index-equals-the-entire-usual-coefficient-primary-order-in-every-layer.md) and [ordinary point theorem](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md). We give the descent details since a rational main conjecture or an unaccounted finite kernel would not suffice for (1).

## The two Selmer conditions without the ray

Put $\Phi=\psi_A\theta^{-1}=\bar\psi_A\rho$ in the connected embedding, with $\rho$ the principal ratio. Use the wild anticyclotomic layer of degree $p^{b-1}$ over $K$. This interpretation of $M_b,H_b$ for $\Phi$ follows by the prime-to-$p$ tame projector. The [all-split direct rank result](../notes/2026-12-13-free-integral-orbits-of-direct-heegner-points-and-exact-descent-of-usual-sha-at-half-the-faithful-coefficient-primes-through-every-wild-layer.md) at the specified first exponent gives rational regular point representation, finite $H_b$, and zero point rank on the other CM coefficient. These rank and finiteness assertions there are for every faithful exponent of the specified orientation, independently of the subsequent half-set bound on **integral generation**. The diagonal scalar on torsion excludes any point torsion at $p$. Thus no other slot occurs in $M_b$.

Let $S_b^+$ be the discrete usual Selmer group for $\Phi$, full at $\pi$ and zero at $\bar\pi$; let $S_b^-$ reverse the two conditions, and let $S_b^0$ impose zero at both. Away from $p$ use the unramified conditions. Indeed the residual character is $\bar\psi_A\bmod p$, with nontrivial étale character at $\pi$ and nontrivial connected inertia at $\bar\pi$, and the dual has the complementary behavior. This follows from nonanomalous reduction in the local calculation. These nontrivialities persist in the totally ramified wild layers. The holomorphic CM type specifies the full and zero places by tangent dimension; the integral and discrete conditions propagate by absence of local invariants for both residual lines. At the old bad primes the finite inertia character is the inverse of the original nontrivial one, still of prime-to-$p$ order. Its local cohomology is zero, by passing to the good reduction extension of bounded degree and taking inertia characters (the coefficient after that passage is unramified and the prime-to-residue-characteristic tame pro-$p$ inertia quotient has trivial action by inertia). Equivalently one can use zero invariants for the character and its dual and the local Euler characteristic. This leaves exact restriction control for all three Selmer groups: global and local inflation-restriction at $p$ and unchanged inertia elsewhere apply as in the [infinite-layer proof](../notes/2026-12-13-the-entire-infinite-layer-usual-sha-at-inverse-weight-has-the-original-excess-corank-and-bounded-capitulation.md).

Localization of the rational point space in the connected lattice is injective even before identifying the index of $y_b$. In each wild character the point line and its projector are defined over algebraic numbers after splitting coefficients. A nonzero such line cannot have zero elliptic logarithm. To see this choose algebraic points forming a basis over $K$ modulo torsion and multiply into the logarithm disk at our embedding. Their logarithms are independent over $K$ since a relation would give a torsion combination, and hence independent over $\overline{\mathbf Q}$ by [Fuchs–Pham, Theorem 2.1](https://arxiv.org/pdf/1412.1248). The character lines here are one-dimensional, so scalar extension to the completed coefficient field preserves injectivity on each. The local and global dimensions agree. This gives a full lattice $I_b\subset R_b$ in the compatible local bases of the local calculation.

In particular $S_b^0$ is finite, since it is an extension of $H_b$ by the finite kernel on divisible points. The image of $S_b^-$ at its full place has dual $R_b/I_b$ by Poitou–Tate: the annihilator of the compact usual localization is first the projection from the relaxed group at both places; one removes the unwanted other coordinate by subtracting divisible usual points since their localization is surjective. This is the finite-level argument of the [opposite filtration](../notes/2026-12-13-a-purely-global-heegner-divisibility-criterion-and-the-two-localization-factors-in-the-original-selmer-module.md). Consequently $S_b^-$ is finite, and
$$
                   |S_b^-|=[R_b:I_b]^2 |H_b|.                          \tag{2}
$$

## The integral opposite module

Use the precomposition convention on duals. Write $\Lambda=\mathbf Z_p[[s-1]]$, $T=s/\gamma-1$, $w_b=s^{p^{b-1}}-1$, $X'=(\varinjlim S_b^-)^\vee$. On the infinite layer the twist $\rho$ identifies the opposite group with the original usual $\bar\pi$-Selmer group with action multiplied by $\gamma$; at finite precision the twist already disappears over all sufficiently deep layers. By [Agboola–Howard, Theorem 2.4.17(1)](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf#page=35) the original dual has characteristic ideal the Katz ideal, integrally since $p$ is prime to the fixed ray degree and the sign is positive. The orientation check in the strong-ray index square uses only conjugation of the two CM characters, inversion on the anticyclotomic group and the convention on duals. Before twisting it yields the Katz branch for $\psi_A$ with arithmetic generator of ratio $\gamma$; afterward the variable is $T$. No auxiliary curve comparison is necessary by the ray-free local calculation. Thus
$$
               \operatorname{char}_\Lambda X'=(V_0^2),\qquad
               X'/w_bX'=(S_b^-)^\vee .
$$
Here $V_0$ is the coordinate of the direct system in the chosen local bases. It has $\mu=0$, so $X'$ is finitely generated over $\mathbf Z_p$. Finiteness in (2) implies $V_{0,b}$ is a non-zero-divisor in $R_b$, since the support at every height-one factor of $w_b$ is empty.

We include a direct freeness argument. For $a\ge b$ corestriction $S_a^-\to S_b^-$ is surjective. Indeed there is a perfect pairing of each finite group with the group for the dual coefficient and orthogonal conditions, identified by complex conjugation, making corestriction adjoint to restriction. To spell this out, take $p^j$ killing both finite groups at both levels. For the finite coefficient $T_\Phi/p^j$ take the cone, shifted by $-1$, of global cochains unramified outside the bad primes and $p$ mapping to the local cochains at the zero-condition place. Old bad local complexes are acyclic as above. Its degree-one group is the ordinary constrained first cohomology for these conditions because the local invariants vanish. Its degree-two group is dual to degree one for the Cartier dual with the other place strict, by finite Poitou–Tate duality (equivalently insert the local complexes into the compact-support duality triangle). The coefficient sequence with middle term $T_\Phi/p^{2j}$ gives an injection from degree one to degree two: the preceding reduction on degree one is multiplication by $p^j$ on the corresponding discrete Selmer torsion, hence zero. The two groups have equal size by conjugation, so this connecting map is an isomorphism. It commutes with corestriction, and the cohomology pairings satisfy the projection formula. Restriction of the dual groups is injective by exact control, proving surjectivity.

Dualizing, the norm transition $X'/w_b X'\to X'/w_a X'$ by $w_a/w_b$ is injective, since dual restriction is the projection and restriction followed on the larger group by the norm identity gives that multiplier. Any finite $\Lambda$-submodule of $X'$ is killed by this norm for $a$ large at each fixed $b$, as $s$ has finite $p$-power order on it. Hence it maps to zero at every level, so is zero. Thus $X'$ is free over $\mathbf Z_p$. The determinant of $w_b$ now gives
$$
                       |S_b^-|=|R_b/V_{0,b}R_b|^2 .
$$
Comparing with (2) proves the first equality of (1).

## Specialization with both finite corrections

The remaining integral comparison uses only the lattices, exact control and the two local conditions just checked. We detail the transfer to the present $y_b$. Write $W$ for the ideal of evaluations of all compatible integral point functionals on this system. By the [evaluation-ideal argument](../notes/2026-12-13-exact-separation-of-the-global-heegner-index-and-localization-including-the-entire-finite-capitulation-correction.md), write
$$
           W=hJ,\qquad V_0=g h,\qquad g\in J,\qquad C_*=\Lambda/J
                    \ \text{finite}.
$$
Indeed on the finite local lattices the evaluation ideals are $V_{0,b}I_b^\#$, where $\#$ uses the coefficient-of-identity multiplication pairing on $R_b$. The integral functionals restrict surjectively by point saturation (there is no $p$-torsion upstairs), hence these are precisely the projections of $W$. Factoring its greatest common divisor gives the displayed data and $I_b=g_b J_b^\#$ by taking the second dual. Let $Z=(\varinjlim H_b)^\vee$ and $Y=(\varinjlim S_b^0)^\vee$. The same opposite filtration gives
$$
       0\to\Lambda/g\to X'\to Y\to0,\qquad
       0\to Z\to Y\to J/g\Lambda\to0.
$$
In the first row the kernel is the limit of the opposite localization duals $R_b/I_b$; the intersection condition $x_b\in I_b$ for all $b$ is $xJ\subset g\Lambda$, equivalent to $g\mid x$. In the second row the last module is the quotient of the point dual $hJ$ by the local dual image $V_0\Lambda$. Thus $\operatorname{char} Z=(h^2)$.

In particular $Z$ is finitely generated over $\mathbf Z_p$. Its finite torsion $D$ is $C_*^\vee$: taking $w_b$-kernels gives $Z[w_b]=Y[w_b]\simeq I_b/g_bR_b=(C_*/w_b C_*)^\vee$, using that $X'$ is free over the integers and that all the relevant specializations of $V_0$ are rationally invertible. Passing to large $b$ gives the assertion, as in the [capitulation calculation](../notes/2026-12-13-the-entire-capitulation-group-is-isotropic-and-the-bottom-global-point-detects-simultaneous-vanishing-throughout-the-tower.md). The kernel of $H_b\to H_\infty$ has dual $C_*[w_b]$: by exact control take the kernel of the map of point duals $J/w_bJ\to J_b$. No identification of the full coefficient lattice with its maximal-order extension has been used.

Write $j_0=\ell(C_*/TC_*)$. If $h(0)\ne0$ in the $T$ variable, $Z/TZ$ has length $2v_p h(0)+j_0$, by first computing on $Z/D$ and then on $D$. In the finite correction use $\ell C_*[T]=\ell C_*/TC_*$. The finite group $H_\infty[T]$ is exhausted by the images of $H_b[T]$, and for large $b$ the kernel on these groups has length $j_0$ again since $w_b C_*=0$. Thus eventually
$$
                     \ell H_b[T]=2v_p h(0)+2j_0 .                      \tag{3}
$$
If $h(0)=0$, then $Z/TZ$ has positive rank, whence these lengths are unbounded.

On the other hand the [entire inverse-weight kernel](../notes/2026-12-13-the-entire-inverse-weight-kernel-in-usual-sha-and-a-linear-local-divisibility-law-for-every-global-point.md) gives
$$
                 \ell H_b[T]=\ell\operatorname{Sel}_{p^b}(A/\mathbf Q)
                                                +2b_b-2b ,
$$
where $b_b$ is the exponent of the base usual localization index at precision $b$. Its proof applies unchanged: $\rho$ is trivial modulo $p^b$ on the layer, the two local conditions interchange, the relaxed localization image on the two base axes is self-annihilating for the split symmetric form, and the point kernel has order $p^b$ by the determinant of $s-\gamma$ on the regular representation. These are precisely the hypotheses of the [finite-level argument](../notes/2026-12-13-the-exact-size-of-the-liftable-inverse-weight-subgroup-of-usual-sha-in-every-anticyclotomic-layer.md). In particular this length is unbounded on the infinite side. On the finite side $b_b$ stabilizes at $e_p$, because the compact usual Selmer group is the point lattice and the integral connected logarithm has image $p\mathbf Z_p$ by nonanomalous reduction. Hence in both cases
$$
                         v_p h(0)+j_0=k_p .
$$

Finally evaluating $W$ at $s=\gamma\bmod p^b$ gives the ordinary functional content of
$\sum_{j=0}^{p^{b-1}-1}\gamma^{-j}s^j y_b$ modulo $p^b$, as in the [strict content computation](../notes/2026-12-13-the-original-strict-heegner-class-has-exact-content-equal-to-the-usual-half-length-plus-the-rational-localization-index.md). Thus this sum has order $p^{(b-k_p)_+}$. The numerator equals $(p-1)$ times this sum times $\alpha^b$, plus $p\alpha^{-1}$ times the preceding numerator modulo $p^b$, by the old parent calculation. The correction has strictly smaller order whenever the first term is nonzero, and is zero otherwise by induction. This proves (1). The diagonal scalar $-1$ proves saturation over $K^{\rm ab}$ as in the ordinary point theorem. The remaining infinitude assertion requires actual nonzero numerators at infinitely many distinct study primes; removing the old ray restriction alone does not imply it.
