# R2229 — Density at the actual study primes and exact local double zeros in an order-one perturbation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-density-at-the-actual-study-primes-and-exact-local-double-zeros-in-an-order-one-perturbation.md)。以下保留全部证明正文。

# Density at the actual study primes and exact local double zeros in an order-one perturbation

Let $C=s_{225}$, $V=a_{5625}/a_{5625}(0)$ in the real degree-$90$ chart on $E_1$. Write $c_n=C^{(n)}(0)$, $v_n=V^{(n)}(0)$. These derivatives are rational, and integral outside fixed primes. For $\varepsilon=1$ let $p$ run through the sufficiently large ordinary study primes; for $\varepsilon=-1$ use the inert study primes. Then the genuine points
$$
                      (p,c_{p-\varepsilon},v_{p-\varepsilon})
$$
are Zariski dense in $\mathbf A^3$ on each fixed admissible arithmetic progression of those primes. A nonzero polynomial gives a nonzero result on a set of positive lower relative prime density in that progression. Likewise, if $P_1,\ldots,P_d$ satisfy the hypotheses of the [polynomial weight theorem](../notes/2026-12-12-the-irreducible-projective-jet-locus-its-affine-cone-and-algebraic-independence-at-polynomial-weights.md), then
$$
                  (p,c_{P_1(p-\varepsilon)},\ldots,
                           c_{P_d(p-\varepsilon)})
$$
has the same property in $\mathbf A^{d+1}$.

We also construct an integer sequence with this density, all the ordinary and inert restricted-power congruences, the actual ordinary center at $19$, and exact integral weight interpolations with a double central zero at every other sufficiently large prime. Its exponential generating function differs from the original $C$ by an entire function of order at most one. This specifies which of the arithmetic and growth conditions can coexist with almost-everywhere vanishing of the first derivative.

## Restriction to $N=p-\varepsilon$

Write the given progression in $N$ as $N\equiv b\bmod M$, with $6\mid b,M$ and $(b+\varepsilon,M)=1$. The two types correspond to $p=N+\varepsilon$. The argument of the polynomial weight theorem uses auxiliary split primes $\ell$ with $(\ell-1,M)=6$; the Hasse scalars $a_\ell$ have unbounded order on every fixed reduced split progression. For a fixed positive six-divisible starting point $n_0$ add the condition
$$
                       (\ell-1,n_0+\varepsilon)=1 .
$$
Its prime factors exceed three, so it suffices to impose $\ell\equiv2$ modulo each of those factors together with the previous conditions. For projective simultaneous avoidance choose such a prime $\ell_j$ at each designated $n_j$, with pairwise $(\ell_j-1,\ell_i-1)=6$. The Chinese remainder class $N\equiv n_j\bmod(\ell_j-1)$, $N\equiv b\bmod M$ gives a reduced class for $N+\varepsilon$: all its prime factors in the modulus have just been checked. Dirichlet's theorem supplies primes there, and the prime number theorem in progressions gives positive relative density. Thus the genuine projective locus in every one of the study-prime progressions has the same closure as on all positive six-divisible weights.

For the affine argument take $N=n_0+k(\ell-1)$ and $N\equiv m\bmod\ell$, where $m$ is any fixed integer except $-\varepsilon$, and choose $\ell\nmid m+\varepsilon$. The conditions from $M$ and $\ell$ allow a coset of at least $\operatorname{ord}(a_\ell)/(M/6)$ distinct $a_\ell^k$. Every permissible choice now gives a reduced prime progression for $N+\varepsilon$. In fact fixing $k$ modulo the least common multiple of $M/6$, $\ell$ and $\operatorname{ord}(a_\ell)$ adds only prime factors already in $M$, $\ell$ or $\ell-1$ to its modulus in $N$, and the residue is a unit after adding $\varepsilon$ at all of them. At a good prime in that progression the congruences of the affine cone proof and its polynomial-index extension apply verbatim, including
$$
 h_{P_i(N)}\equiv(a_\ell^k)^{P'_i(n_0)}h_{P_i(n_0)}\pmod\ell .
$$
Varying all fixed $m\ne-\varepsilon$ suffices to recover the polynomial in the weight. If a polynomial fails to vanish identically on the claimed closure, some one of these compatible residue tests detects it: otherwise the same interpolation proof would make it zero on the whole closure. On the corresponding prime progression that test is nonzero everywhere. This proves the stated positive-density conclusion. The argument also retains the general affine cone of an arbitrary fixed list of sections in the common line.

## Exact interpolation with a prescribed central zero

For each sufficiently large good prime put $e_p=p-1$ at an ordinary prime and $e_p=p+1$ at an inert prime. For positive multiples of $e_p$ the reference $v_n$ is nonzero. At ordinary primes it is a unit: its unit-ball mass is a unit by the rank-zero comparison, the residue of every unit raised to $n$ is one, and the physical period is a unit. At inert primes the reference Newton formula in the [absolute primitive square](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md), which changes only by units on scaling $z\mapsto2z$, gives for $n=(p+1)k$
$$
      0\le v_p(v_n)=v_p(k!)+v_p\binom{(p+1)k}{k}
              \le \frac{n}{p^2-1}+O(1+\log_p(n+1)).                \tag{1}
$$
The binomial valuation is bounded by its number of base-$p$ digits. We include the established ordinary witness $19$ separately.

Take $\delta^2=-3$ and for each retained $p$ set
$$
       g_p=\frac{1+p\delta}{1-p\delta},\qquad
       t_{p,n}=\delta(g_p^n-g_p^{-n})\in\mathbf Q .
$$
The local logarithm of $g_p$ has valuation one. In the embedded copy of $K$ (or $K_p$ at an inert prime) the elementary factorization
$$
 g_p^n-g_p^{-n}-g_p^m+g_p^{-m}
                     =(g_p^n-g_p^m)(1+g_p^{-n-m})
$$
gives
$$
      v_p(t_{p,n})=1+v_p(n),\qquad
      v_p(t_{p,n}-t_{p,m})=1+v_p(n-m)\quad(n\ne m).                \tag{2}
$$
These are the real local coordinates for native ratios used in the [fixed-reference calculation](../notes/2026-12-12-the-full-local-balls-of-actual-reference-changes-with-the-target-fixed-and-their-global-rational-realization.md).

We construct nonzero integers $d_n$ for $6\mid n$, $n>0$. Set $d_0=0$ and all non-six-divisible entries zero. At $19$ require $d_n\equiv c_n\bmod19^n$ for every $n>0$. These are admissible integral residues by the physical $19$ model. In particular the whole ordinary zero-tame weight-limit germ, with its nonzero derivative, is the same as for $C$: on that progression the genuine $v_n$ are units, and the correction tends to zero as positive integer weights tend to infinity. The full original unit moments and the errors on removing the nonunit ball give the same limit by the [ordinary moment computation](../notes/2026-12-12-one-projective-slope-for-both-reduction-types-and-simultaneous-linear-precision-at-a-fixed-step.md).

For every other retained prime require the following on its *whole* zero-tame progression:
$$
        \frac{d_{e_pk}}{v_{e_pk}}
                =t_{p,e_pk}^{\,2}U_p(t_{p,e_pk})
            \quad(k\ge1),\qquad U_p\in\mathbf Z_p[[T]]^\times .     \tag{3}
$$
These are characteristic-zero equalities. At each stage $n$ impose also the actual step congruence at all retained primes for which the preceding index is available. For an ordinary $p$ this is $d_n\equiv a_p d_{n-(p-1)}\bmod p$ if $n-(p-1)\ge1$. For an inert $p$ and $m=n-(p+1)\ge0$ it is
$$
                         d_n\equiv(m+1)\gamma_p d_m\bmod p,
$$
with the physical degree-$90$ scalar $\gamma_p$ of the [two restricted-power recurrences](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). At $19$ these follow from the prescribed lifts of the original sequence.

Here is the induction at a single $p\ne19$ when $n=e_pk$. Write $x_j=t_{p,e_pj}$. At $k=1$ prescribe $d_n/(v_nx_1^2)\equiv1\bmod p$ as an integral unit. For $k\ge2$, let $I_{k-2}$ be the Newton polynomial already interpolating $d_{e_pj}/(v_{e_pj}x_j^2)$ at $j<k$. Its coefficients are in $\mathbf Z_p$. Impose
$$
    d_n \in v_nx_k^2
          \left(I_{k-2}(x_k)+\prod_{j<k}(x_k-x_j)\mathbf Z_p\right).
                                                                    \tag{4}
$$
This is one nonempty ordinary integer residue class modulo $p$ to exponent
$$
        v_p(v_n)+2(1+v_p n)+(k-1)+v_p((k-1)!)                     \tag{5}
$$
by (2); at $k=1$ add one. The added divided difference is then integral. The infinite Newton series converges in the $(p,T)$-adic topology of $\mathbf Z_p[[T]]$, since every node belongs to $p\mathbf Z_p$. It has exactly these values at all nodes. Its constant is congruent to its first coefficient modulo $p$, hence is a unit. This is the $U_p$ in (3). Consequently each bounded germ in (3) has unit content, Weierstrass degree two, a double central zero and no other zero in the open unit disk. At a zero-tame index these conditions automatically imply the step congruence: the present and preceding zero-tame values are zero modulo $p$, including $d_0$ at inert primes. On all other tame classes when a preceding index exists, impose just the single step residue. Distinct primes give independent simultaneous requirements. At any stage there are only finitely many, all with $p\le n+1$ apart from the fixed witness. Thus the integer CRT completes the induction.

One may also preserve any specified finite jet of a zero-mass native germ at each of finitely many further witness places with unit reference in the native coordinate. In the normalized ratio use $J_p(x_k)+x_k^s U_p(x_k)$ for its prescribed integral Taylor polynomial $J_p$ of degree $<s$, $J_p(0)=0$. Subtract $v_n J_p(x_k)$ in (4) and replace $x_k^2$ there by $x_k^s$. The first $s$ coefficients are then exactly the prescribed ones, including any known simple central derivative at an inert witness. For finitely many ordinary witnesses one can alternatively impose congruence to the true $c_n$ modulo $p^n$ as at $19$ and retain their entire actual unit-moment limit germs.

## Size of the perturbation

The joint modulus $L_n$ in this construction satisfies
$$
                         \log L_n=o(n\log n).                        \tag{6}
$$
Indeed the simple step residues cost $O(n)$ by the Chebyshev bound. The $19$ conditions cost $O(n)$ as well. In (5), the sum of $v_p(v_n)\log p$ over the retained $p$ with $e_p\mid n$ is $O(n)$ by (1), $\sum_p\log p/(p^2-1)<\infty$ and $\pi(n+1)\log(n+1)=O(n)$. The terms $2v_p(n)$ cost at most $2\log n$. The remaining Newton cost is bounded by a constant times
$$
                  n \sum_{p:\,e_p\mid n}
                         \frac{\log p}{p}.
$$
For any fixed $\eta>0$ the part $p\le n^\eta$ is $O(\eta\log n+1)$ inside the sum. In the larger part there are at most $2\tau(n)=n^{o(1)}$ primes since $e_p$ is a divisor, and each summand is $O(n^{-\eta}\log n)$. Letting $\eta$ tend to zero gives (6). Finite additional jets have the same bound.

Choose a representative of the CRT class within $3L_n$ of the actual real number $c_n$, excluding both $0$ and $c_n$. This leaves every step above valid. With
$$
       \widetilde C(z)=\sum_{n\ge0}d_nz^n/n!,\qquad
       G(z)=\widetilde C(z)-C(z),
$$
the estimate (6) and Stirling's formula prove $G$ entire of order at most one. Explicitly for every $\eta>0$ its coefficients at all sufficiently large degrees are bounded by $1/(n!)^{1-\eta}$. The exclusion in the representative choice makes $G$ nonzero. The actual positive-degree theta section has order two: its reduced metric is bounded on the period torus, and its translates along a fixed period at a nonzero value have Gaussian quadratic growth. Thus $\widetilde C$ has order two and cannot be a section of the same theta line, since then the nonzero difference $G$ would also have order two. In fact the directional quadratic indicator is unchanged in every direction. Along a real straight-line orbit in the period torus there is a nonzero value of the section, since its zeros there are finite. Recurrence of the compact orbit returns to a neighborhood of such a value infinitely often. This gives the original maximal quadratic indicator along that ray; an order-at-most-one perturbation preserves it.

The artificial pair $(d_n,v_n)$ still has the full prime-indexed affine closure and the polynomial-index independence asserted above. The congruence (2) of the projective jet theorem holds by construction, and every positive $d_{6k}$ is nonzero. A constant projective point would make $d_n$ proportional to $v_n$ at all positive weights (the case $v_n$ identically zero is excluded by the reference). It would imply that $C$ minus a multiple of the independent theta section $V$ differs from $-G$ by a constant, impossible by the two growth orders. The projective irreducibility and prime-progression arguments therefore apply also to this pair.

For the true arithmetic target the center must still be read from one exact theta section at every place. Equations (3) preserve the native zero-tame interpolation format, its unit content, the original congruences and a genuine ordinary witness. The construction does not assert the native nontrivial-tame comparisons or theta transformation law for the artificial sequence. The prime-index independence and the stated local conditions alone cannot force infinitely many simple centers.
