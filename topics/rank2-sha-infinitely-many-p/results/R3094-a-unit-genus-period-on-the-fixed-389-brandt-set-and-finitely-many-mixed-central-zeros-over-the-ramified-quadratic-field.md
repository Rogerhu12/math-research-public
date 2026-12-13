# R3094 — A unit genus period on the fixed 389 Brandt set and finitely many mixed central zeros over the ramified quadratic field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-unit-genus-period-on-the-fixed-389-brandt-set-and-finitely-many-mixed-central-zeros-over-the-ramified-quadratic-field.md)。以下保留全部证明正文。

# A unit genus period on the fixed 389 Brandt set and finitely many mixed central zeros over the ramified quadratic field

Take $A=389{\rm a}1$, $p,q$ in opposite [complementary prime-twist sets](../notes/2026-12-13-two-complementary-prime-twist-classes-for-389a1-with-a-clean-ramified-axis-and-opposite-parities-of-all-local-breaks.md), and $p$ ordinary nonanomalous of large size. Put
$$
              K=\mathbf Q(\sqrt{-p}),\qquad B=A^{-q}.
$$
Assume the two already nonzero rational centers for $B$ and $B^{-p}=A^{pq}$ have normalized $p$-unit values as established in that result and in the [growing simultaneous ranges](../notes/2026-12-13-a-square-root-bound-for-all-large-primary-factors-of-the-complementary-twists-and-growing-families-of-clean-study-prime-axes.md). The only further exclusion on $p$ below is a fixed finite set depending on $A$. In particular the conclusions apply to those growing ranges with no extra bound in $q$.

Let $\psi=\chi_{-q}\circ N_{K/\mathbf Q}$. This is a genus character on the ring class group of conductor $q$. For the **single fixed** primitive integral Brandt eigenfunction $\phi$ of discriminant $389$, its ordinary genus theta element over the $p$-anticyclotomic tower of $K$ is a unit in $\mathbf Z_p[[\mathbf Z_p]]$. In particular all the anticyclotomic central values $L(B/K,\nu,1)$ for finite order $\nu$ on this tower are nonzero, with unit raw primitive toric periods in the fixed $\phi$ normalization at positive conductor.

Let $K_{\mathrm{ab},p}$ be the maximal abelian pro-$p$ extension of $K$ unramified outside $p$. Among **all** finite characters $\xi$ of its group $\mathbf Z_p^2$, only finitely many can have
$$
                              L(B/K,\xi,1)=0.                         \tag{1}
$$
There are no such zeros on either the cyclotomic or anticyclotomic axis, and the finite-exception statement includes all slopes and equal depths. The finite set may depend on the pair $(p,q)$. Moreover for every finite field $M$ in the entire maximal pro-$p$ extension $K_{\{p\}}/K$ unramified outside $p$ one has
$$
             \operatorname{Sel}_{p^\infty}(B/M)=0.
                                                                       \tag{2}
$$
The latter Galois group is free pro-$p$ on two generators and its fields need not be abelian or Galois. The analytic conclusion (1) uses an ordinary Bianchi $p$-adic $L$-function, with no integral comparison of its cohomological period to rational Néron periods.

## The primitive character at the auxiliary conductor

The restriction of $\psi$ to scalar ideles of $\mathbf Q$ is trivial since the norm on them is squaring. At $q$ the quadratic field $K$ is unramified or split. The norm on residue units is onto in the inert case, and is the product map in the split case. The induced quadratic residue character is nontrivial, trivial on scalar residue units, and trivial on principal units there. Thus its exact ring-class conductor is $q$. It is unramified at every other finite place of $K$. At $389$, inert in $K$, the $\psi$-value of a uniformizer is one. At the ramified place over $p$, with uniformizer $\rho=\sqrt{-p}$, the unramified value is $\psi_p(\rho)=\chi_{-q}(p)\in\{1,-1\}$.

In the definite quaternion algebra of discriminant $389$ choose the optimal CM order of conductor $q$ in the maximal level. Let $x_a$ run through its class orbit. The old genus sum
$$
               Y_0=\sum_{a\in\operatorname{Pic}(\mathcal O_q)}
                                        \psi(a)\phi(x_a)\in\mathbf Z
$$
satisfies
$$
   Y_0^2=
      \frac{\langle\phi,\phi\rangle}{8\pi^2(f,f)_{\Gamma_0(389)}}\,
            q\sqrt p\,L(A^{-q},1)L(A^{pq},1).                         \tag{3}
$$
Here $f$ is the normalized weight-two eigenform of $A$, and the Brandt norm uses the weights in [Cai–Shu–Tian, Theorem 1.2](https://arxiv.org/abs/1408.1733). The hypotheses there hold since $(389,pq)=1$, the inert-prime set is the singleton $389$ with odd exponent, the conductor of the primitive ring class character is $q$, and the units of the imaginary quadratic order are $\{\pm1\}$. The discriminant of $K$ is $-p$. Artin formalism gives the product in (3) by restricting the rational quadratic twist to $K$. The maximal orders used for different embeddings give the same norm and eigenfunction under adelic translation.

The factor $\Omega_A^+|\Omega_A^-|\langle\phi,\phi\rangle/(8\pi^2(f,f))$ is a fixed nonzero rational number. Indeed the norm of the integral Brandt function is rational, and the Petersson area of $2\pi i f(z)dz$ has rational ratio to the area of $A(\mathbf C)$ by the degree of the modular parametrization and its rational differential multiplier. Real and imaginary period generators compute that area up to a power of two. On removing a fixed finite set its valuation at $p$ is zero. The remaining product in (3), divided by $\Omega_A^+|\Omega_A^-|$, has the same valuation as
$$
     \frac{L(A^{-q},1)}{\Omega^+_{A^{-q}}}\,
     \frac{L(A^{pq},1)}{\Omega^+_{A^{pq}}}.
$$
Indeed the two square-root period factors multiply to $\sqrt q\sqrt{pq}=q\sqrt p$, with only $p$-units in the minimal-model comparisons. Both factors are units by hypothesis. Consequently $Y_0\in\mathbf Z_p^\times$. Equation (3) gives a uniform assertion even when the order class group at $q$ has order divisible by $p$.

## Projection onto the angular tower

Write $G_n$ for the degree-$p^n$ anticyclotomic quotient of $K$. Its order conductor is $p^n$: $h(K)\ll\sqrt p\log p<p$ and the odd local logarithm at the ramified prime identifies the successive ring-order unit quotients. At conductor $qp^n$ evaluate the same $\phi$ along a compatible outward ray at $p$ and keep the conductor-$q$ embedding at $q$. Sum with the weight $\psi(a)$ and the group element given by the natural projection of the ideal class to $G_n$. Denote the resulting integral group-ring sum by $Y_n$. This direct projection uses **every** class at the old conductor, so it is also defined if $p\mid q-(K/q)$; it involves no choice of a splitting or division by a class number. The old character is the fixed character on ideles at all levels.

Let $\alpha$ be the ordinary root for $A$. For $n\ge1$ the stabilized element is $\alpha^{-n}(Y_n-\alpha^{-1}\operatorname{Ver}Y_{n-1})$, where $\operatorname{Ver}$ sums the lifts of each element. Its level-zero value is
$$
                       (1-\alpha^{-1}\psi_p(\rho))Y_0.                \tag{4}
$$
For clarity, every positive step has $p$ successors on the ramified tree and one predecessor. The old $q$-level remains fixed. The natural class-group kernel in each step is the local quotient of index $p$ and maps bijectively to the last $p$-step on $G_n$. The unramified character $\psi_p$ is trivial on this kernel. At the ramified base edge the other endpoint is obtained by the uniformizer $\rho$. It permutes the whole old orbit with multiplier $\psi_p(\rho)$, up to inversion, which agrees for this quadratic character. Thus $\operatorname{pr}Y_1=(a_p-\psi_p(\rho))Y_0$, and $\alpha+p/\alpha=a_p$ gives (4) and compatibility at every positive depth. This is the ordinary edge recurrence of the [short coefficient theorem](../notes/2026-12-13-the-zero-layers-form-an-initial-interval-in-ramified-prime-conductor-toric-towers-and-the-clean-companion-has-no-zero-layer.md) with the old genus weight retained.

The factor in (4) is a unit because $\alpha\bmod p$ is neither $1$ nor $-1$. A one-variable integral Iwasawa element with unit augmentation is a unit. At primitive order $p^n$ the transfer term vanishes, so $\nu(Y_n)$ is a unit for every such character. The primitive character $\psi\nu$ has conductor $qp^n$, and the same definite period formula delivers $L(A/K,\psi\nu,1)=L(B/K,\nu,1)\ne0$. This argument takes the toric test vector on the fixed curve $A$ even when the conductor $389q^2$ of $B$ varies.

## No positive-dimensional flat of mixed zeros

The two rational $p$-adic cyclotomic components of $B$, for $1$ and $\epsilon=\chi_{-p}$, are both units by [the Hida unit theorem](../notes/2026-12-13-the-quadratic-teichmuller-component-is-a-unit-on-the-original-389a1-hida-family-and-gives-every-odd-step-classical-center.md). For each cyclotomic character $\nu$, the factors $L(B,\nu,1)$ and $L(B^{-p},\nu,1)$ are therefore nonzero. Their product is $L(B/K,\nu\circ N,1)$. Together with the preceding section this proves every complex center on the two axes is nonzero.

Class field theory identifies $\operatorname{Gal}(K_{\mathrm{ab},p}/K)$ with $\mathbf Z_p^2$. Indeed $p\nmid h(K)$, the global units have order prime to $p$ and the local principal units at $p$ have logarithm $\rho\mathcal O_{K,p}$, free of rank two over $\mathbf Z_p$. Complex conjugation splits it into its even and odd lines (the cyclotomic and anticyclotomic coordinates); $2$ is a unit, so this is integral. In particular every nontrivial finite character of this entire pro-$p$ group is ramified at its unique study-prime place.

Use the ordinary base change of the modular form of $B$ to $K$. It is cuspidal since $B$ is non-CM. At the ramified prime the ordinary root is $\alpha_B$, a unit, so the ordinary slope is strictly below the small-slope bound for weight two. [Williams's Bianchi modular-symbol interpolation](https://doi.org/10.1112/plms.12020), or [Barrera Salazar–Williams, §§2 and 7](https://doi.org/10.1007/s00029-021-00693-8), gives a bounded two-variable measure whose values at finite characters in the trivial old component interpolate the centers in (1). For ramified characters the local interpolation factors are nonzero Gauss and eigenvalue factors. At the trivial character the ordinary unramified Euler factor is nonzero since $\alpha_B\bmod p\notin\{1,-1\}$. Rescale the bounded measure into $\mathcal O[[\mathbf Z_p^2]]$ for a finite extension of coefficients. The nonzero scalar and the Bianchi period do not affect its zero set.

By [Monsky, Theorem 2.6](https://scholarworks.brandeis.edu/esploro/outputs/journalArticle/On-p-adic-power-series/9924117679801921), the zeros on finite characters form a finite union of $\mathbf Z_p$-flats. One can use the integral norm to reduce finite coefficients to $\mathbf Z_p$: any flat in a finite union of conjugate zero loci with a fixed axis property is excluded by the same argument. More directly the conjugate series are nonzero at every torsion point of the two axes, since coefficient conjugations preserve each complete torsion axis. The norm therefore has the same zero-free axis property. In dimension two any one-dimensional flat is given by $x^a y^b=\zeta$ on $\mu_{p^\infty}^2$, with $(a,b)$ primitive. If $a\ne0$, setting $y=1$ and solving $x^a=\zeta$ gives a torsion point on the first axis. If $a=0$, one obtains a point on the other axis. The full two-dimensional flat is likewise impossible. Only finitely many points remain. This proves (1) without a unit claim for the whole Bianchi measure.

## Usual Selmer in all finite nonabelian layers

Initially $\operatorname{Sel}_{p^\infty}(B/K)=0$ by quadratic descent from $B$ and $B^{-p}$ over $\mathbf Q$. Also $B[p](K)=0$, since restriction of the large original residual representation to the index-two subgroup remains irreducible, and a scalar quadratic twist preserves irreducibility. It follows that the residual usual Selmer group vanishes over $K$. The same vanishing of $p$-torsion holds over a Galois $p$-extension $M/K$: any nonzero invariant space over $M$ would have a nonzero invariant under the $p$-group, giving a point over $K$.

We check that restriction identifies the base residual Selmer group with the invariant part of the upstairs group. Global $H^1$ has this property by inflation-restriction and the vanishing of $B[p](M)$. At good primes away from $p$ the extensions are unramified, the inertia group is unchanged, and the local Kummer condition is the unramified one. At $q$ the original twist has scalar inertia $-1$ on its $p$-torsion. This persists in an unramified extension, so the local invariant and, by self-duality and the local Euler characteristic, the entire $H^1$ are zero. At $389$ the twist is multiplicative with discriminant valuation one, and the local residue degree divides twice a power of $p$. For $p>389^2$ the residue multiplicative group contains no $p$-torsion at any of these degrees. The component number dividing one and the prime-to-$p$ formal kernel then give the same local vanishing there.

At $p$ the residual ordinary quotient $V^-$ is unramified with eigenvalue $\alpha_B$, and has no fixed vector over any of the local $p$-extensions. The ordinary finite condition is the kernel of the map to $H^1(V^-)$ in each field. To see it, the reduction has no $p$-torsion and the Kummer classes therefore come from the formal group. The formal line has nontrivial tame inertia, since the local absolute ramification index divides $2p^j$; its $H^1$ has dimension equal to the local field degree, by local duality and $H^0(V^-)=0$. This gives equality with the Kummer subspace by dimensions. Restriction on $H^1(V^-)$ is injective by inflation-restriction. This proves exact descent of the usual local condition at $p$. Thus the upstairs residual Selmer group has no fixed vectors, and is zero by the fixed-vector property of finite $p$-groups in characteristic $p$. Its $p^\infty$-Selmer group vanishes. A nonnormal finite subfield is covered by descent from its finite Galois closure in $K_{\{p\}}$, using injection on global $H^1$ with zero upstairs torsion. Finally $p\ge5$ and $p\nmid h(K)$ give the asserted free pro-$p$ group by [Mazur–Rubin, Theorem 2.13(i)](https://arxiv.org/abs/math/0703363).

All these vanishings over $K_{\{p\}}$ concern $B=A^{-q}$. The genus character has order two and is nontrivial. The calculation of its unit period gives no unit claim for the trivial genus component of $A$.
