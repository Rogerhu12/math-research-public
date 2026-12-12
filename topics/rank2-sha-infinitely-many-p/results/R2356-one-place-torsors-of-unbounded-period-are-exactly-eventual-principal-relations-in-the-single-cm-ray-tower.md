# R2356 — One-place torsors of unbounded period are exactly eventual principal relations in the single CM ray tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-place-torsors-of-unbounded-period-are-exactly-eventual-principal-relations-in-the-single-cm-ray-tower.md)。以下保留全部证明正文。

# One-place torsors of unbounded period are exactly eventual principal relations in the single CM ray tower

Use the fixed CM data, the nonanomalous split prime $p=\pi\bar\pi$, $F_e=K(E[\pi^e])$, $\mathfrak P_e\mid\pi$, and $\psi_e:\Delta_e\overset{\sim}{\longrightarrow}(\mathbf Z/p^e)^\times$ of [R2352](../notes/2026-12-12-exact-local-conductors-at-every-cm-division-depth-and-a-single-jump-test-on-ordinary-ideal-class-groups.md). Write $a_e=2p^{e-1}$ for that exact maximal conductor and put
$$
 U_e=\mathrm{Cl}_{\mathfrak P_e^{a_e}}(F_e)/
            (p^e,\delta-\psi_e(\delta):\delta\in\Delta_e)
                     \mathrm{Cl}_{\mathfrak P_e^{a_e}}(F_e).
$$
This is the full ray quotient dual to the usual $\pi^e$-Selmer group over $K$. The strict quotient with no ray is the ordinary class quotient of [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md) and [R2232](../notes/2026-12-12-one-fixed-point-removes-the-old-line-from-the-ordinary-class-group-quotient-at-every-split-study-prime.md). The full ray group matters for the ideal-extension test below.

Let $\lambda$ be a good degree-one prime of $K$ split in $F_e$ with the opposite mod-$p$ character nontrivial there. For the probability results assume also that the $r$ fixed rational Mordell–Weil generators are locally $\pi^e$-divisible at $\lambda$. Choose a prime $w$ of $F_e$ above $\lambda$ and let $\ell$ be the rational prime beneath it. For $c\ge0$ put $m=e+c$. The following are equivalent.

1. There is a genus-one torsor of $E/\mathbf Q$ of global period dividing $p^m$, of local period exactly $p^e$ at $\ell$, locally soluble everywhere else.
2. The actual extended ideal $w\mathcal O_{F_m}$ maps to zero in $U_m$.
3. Choose once an integer $u$ generating $\mathbf Z_p^\times$ topologically and let $\delta_m\in\Delta_m$ have character $u\bmod p^m$. There are fractional ideals $\mathfrak a,\mathfrak b$ of $F_m$ prime to $\mathfrak P_m$ and an element $z\in F_m^\times$ such that
$$
       w\mathcal O_{F_m}
           =(z)\,\mathfrak a^{p^m}\frac{\delta_m\mathfrak b}{\mathfrak b^{\,u}},
                       \qquad z\equiv1\bmod\mathfrak P_m^{\,2p^{m-1}}.
                                                                         \tag{1}
$$
The prime $w$ need not split at higher levels. In particular allowing completely unrestricted global period in part 1 is equivalent to the existence of (1) at some finite stage of this fixed linear CM division tower. Condition (1) is vanishing in the explicitly indicated scalar ray quotient; it does not assert that the extended ideal by itself is principal in the raw class group.

Let $q_{e,c}$ be the relative density of oriented marked primes admitting (1) by stage $e+c$, and let $q_{e,\infty}$ be the relative density admitting it eventually. If the finite nondivisible part of the ordinary $\Sha(E/\mathbf Q)[p^\infty]$ has elementary divisors $p^{f_i}$ and its divisible corank is $s$, then
$$
                 q_{e,c}=p^{-es-\sum_i\min(e,(f_i-c)_+)},
                        \qquad q_{e,\infty}=p^{-es}.                   \tag{2}
$$
Here $x_+=\max(x,0)$. At $e=1$ the multiplicity of the finite divisor $p^j$ is exactly
$$
                       \log_p\big(q_{1,j}/q_{1,j-1}\big),\qquad j\ge1. \tag{3}
$$
Thus the real prime-ideal extension statistics recover every finite elementary divisor in addition to the divisible corank. Among primes admitting eventual (1), the least uniform number of extra levels required is $\max_i f_i$, taken as zero if there are no finite factors. It depends on $p$ and the curve but not on the local thickness. These conclusions concern torsors with no specified multiple in $\Sha$.

## Norm and extension for the precise modulus

For $F_{e+1}/F_e$ the ideal $\mathfrak P_e^{a_e}$ extends to $\mathfrak P_{e+1}^{a_{e+1}}$ because $a_{e+1}=pa_e$ and the ramification index is $p$. Ordinary extension and norm of ideals away from these primes therefore define maps between the two ray class groups at exactly the stated moduli. For the norm, a principal generator congruent to one upstairs has all its conjugates congruent to one modulo the extension of the downstairs modulus; their product is congruent to one downstairs.

Norm descends to
$$
                    N_e:U_{e+1}\longrightarrow U_e
$$
by equivariance and compatibility of the scalar residues. Extension also descends in the other direction:
$$
                    j_e:U_e\longrightarrow U_{e+1}.
$$
Indeed extended ideals are fixed by $\operatorname{Gal}(F_{e+1}/F_e)$ and a generator of this kernel acts as $1+p^e b$ with $b$ a unit modulo $p$. Consequently their images in $U_{e+1}$ are killed by $p^e$. An element of $\Delta_e$ can now be lifted arbitrarily: the upstairs scalar on an extended ideal reduces to the scalar modulo $p^e$, proving the required downstairs relations.

Under the class field and Kummer identifications of R2352, the dual of norm is the inclusion
$$
                 S^\pi_e\longrightarrow S^\pi_{e+1}
$$
induced by $E[\pi^e]\subset E[\pi^{e+1}]$, after choosing compatible bases and using the corresponding coefficient inclusion for finite duals. One may use a compatible $p$-division basis on the $\pi$-component so this inclusion is exactly multiplication by $p$ in the cyclic coordinates; using a $\pi$-division basis introduces only compatible units. Artin symbols evaluate after restricting a homomorphism on $G_{F_e}$ to $G_{F_{e+1}}$, which is the norm formula. The coefficient inclusion on global cohomology is injective because there is no rational $p$-torsion over $K$ at the study primes, and its image on Selmer is exactly the subgroup killed by $p^e$. One way to see the latter assertion is to use the identification $S^\pi_e=\operatorname{Sel}_{\pi^\infty}(E/K)[p^e]$ by the global Kummer sequence with zero invariant torsion. Locally the ordinary Kummer condition is the inverse image of the infinite Kummer condition, by the compatible Kummer sequences for the Weil–Châtelet group. Thus $N_e$ is onto.

Moreover
$$
                               j_eN_e=p\quad\text{on }U_{e+1}.       \tag{4}
$$
For an ideal upstairs, its norm extended back is the product of all its conjugates by this last cyclic group. The sum of the $p$ corresponding scalars in $\mathbf Z/p^{e+1}$ is $p$, since the linear term in $\sum_{i=0}^{p-1}(1+p^e b)^i$ is divisible by $p^{e+1}$ for $p$ odd, and all the higher terms vanish too. This proves (4) directly on ideals.

In particular let $\mathcal U$ be the Pontryagin dual of the full ordinary $\pi^\infty$-Selmer group. It is a finitely generated $\mathbf Z_p$-module and the norm identification gives $U_e=\mathcal U/p^e\mathcal U$. By (4) and norm surjectivity the actual ideal extension $j_e$ agrees with
$$
      u\bmod p^e\mathcal U\longmapsto p u\bmod p^{e+1}\mathcal U.     \tag{5}
$$
Hence its iterates are dual to the **reductions** $S_m^\pi\to S_e^\pi$, again up to invertible coefficient conventions. This is why extension, as opposed to norm, measures the cost of increasing the allowed global period.

## Frobenius of an extended prime and the local problem

The class of $w$ in $U_e$ evaluates each $y\in S_e^\pi$ at its unramified Frobenius after restriction to $F_e$. At the chosen $\lambda$ the first linear character is trivial modulo $p^e$ and the other line is nontrivial modulo $p$. The rational local singular group of exponent $p^e$ is cyclic, paired with exactly this one-dimensional evaluation. By the local-period mismatch argument of [R2344](../notes/2026-12-12-unbounded-global-period-removes-every-finite-selmer-error-from-the-one-place-torsor-density.md), a generator at $\ell$ is realizable from global exponent $p^m$ if and only if this evaluation vanishes on the image of the usual rational Selmer reduction from level $m$. By the restriction, CM projection and Weil compatibility in [R2348](../notes/2026-12-12-one-sided-cm-division-a-square-ray-modulus-and-the-exact-torsor-test-at-one-moving-prime.md), this is exactly the reduction image of $S_m^\pi\to S_e^\pi$ on the one pure slot. Criterion (5) identifies its annihilator with the kernel of the actual extension from $U_e$ to $U_m$. This proves the equivalence of 1 and 2, including when $w$ has higher residue degree in $F_m/F_e$. Another $w$ above $\lambda$ differs by a scalar unit so it tests the same vanishing. In part 1 one may take index equal to the actual global period by the one-place Brauer obstruction argument.

The finite group $\Delta_m$ is cyclic, and $\delta_m-\psi_m(\delta_m)$ imposes all the scalar relations modulo $p^m$: use the polynomial factorization of $\delta_m^i-u^i$ for its powers. Writing out the equality in the ray class group now gives exactly (1). Different choices of the integer representing $u\bmod p^m$ can be absorbed into the $p^m$-th power ideal. Condition 3 is thus equivalent to condition 2.

## What the waiting times count

Over the marked split field at the chosen one-sided linear level, the unexamined evaluated character at a given $\lambda$ is uniform on the dual of $\Sha(E/\mathbf Q)[p^e]$, subject to the stated opposite-line nontriviality. This is the one-sided conditional Frobenius distribution established in R2348. Restricting that character to the image from higher level means restricting to
$$
                      A_{e,c}=p^c\Sha(E/\mathbf Q)[p^{e+c}].
$$
Every character on this subgroup extends to the whole finite group by the divisibility of $\mathbf Q/\mathbf Z$, with its image still killed by $p^e$. Therefore the fraction annihilating it is $1/|A_{e,c}|$, for a single oriented local direction, exactly as in (5) of R2348. At $c$ at least the largest $f_i$ the reduction image has stabilized on the divisible $p^e$-torsion. This stabilization is uniform for the fixed curve and $p$, hence the eventual set of primes is already a finite-level Chebotarev set. Formula (2) follows term by term. At $e=1$ the finite summand in its exponent is the number of $f_i>c$, proving (3). At any $e\ge1$ and any earlier $c<\max_i f_i$ the eventual density is strictly larger than the density attained by that stage, proving sharpness of the uniform waiting-time assertion.

For a fixed positive-sign rank-two curve, it therefore suffices at a varying split $p$ to find one $e$ for which more than $p^{-2e}$ of the one-sided marked primes satisfy (1) at some level. The powers, modulus, field, generator and ideal operations in (1) are explicit. The proof supplies no independent positive lower bound of that size for infinitely many $p$.
