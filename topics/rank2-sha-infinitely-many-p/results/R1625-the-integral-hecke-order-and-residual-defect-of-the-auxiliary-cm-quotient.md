# R1625 — The integral Hecke order and residual defect of the auxiliary CM quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md)。以下保留全部证明正文。

# The full local Hecke order and the exact Selmer defect of the auxiliary CM quotient

**Proved.** Let $E=E_{225}$ over $\mathbf Q$, $K=\mathbf Q(\sqrt{-3})$, $\ell$ inert in $K$, and $p$ sufficiently large with $p\mid\ell+1$. Take a ring class character $\chi$ over $K$ of conductor $\ell$ and exact order $p$. Use the actual optimal quotient $A=A_\chi$ and the degree-$p^2$ isogeny $\varphi:B_\chi\to A$ of the [Cartan factorization](../notes/2026-12-10-the-cartan-residue-factors-through-the-primitive-cm-quotients-of-auxiliary-conductor.md). The form is $f=\theta(\psi_E\chi)$. Write
$$
 \epsilon_\ell=\dim_{\mathbf F_p}\operatorname{im}
       \big(\operatorname{Sel}_p(E/\mathbf Q)\longrightarrow
                                     E(\mathbf Q_\ell)/p\big).
$$
It is zero or one. In particular it is one whenever one of the two independent rational generators has nonzero reduction modulo $pE(\mathbf F_\ell)$.

The Hecke field is $H=K(\zeta_p)^+$, with a unique place $\lambda$ over $p$, totally ramified of degree $p-1$. The Hecke order acting on this quotient is maximal at $\lambda$. Under the given identification of the isogeny kernel with $E[p]$, the isogeny tests exactly one uniformizer in the full local order. In particular
$$
 \varphi B_\chi(\mathbf Q)\otimes\mathbf Z_p
                 =\lambda\,(A(\mathbf Q)\otimes\mathbf Z_p).
$$

Suppose $L'(f,1)\ne0$ in the sign-minus case. Then, for the **actual new quotient**,
$$
 \boxed{\quad
   \dim_{\mathbf F_p}\Sha(A/\mathbf Q)[\lambda]
      =\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]+2(1-\epsilon_\ell).
       \quad}                                                     \tag{1}
$$
The left side belongs to a finite group. In particular if $\epsilon_\ell=1$, the two residual dimensions agree exactly. If $\epsilon_\ell=0$, even a trivial original primary group requires at least two residual dimensions on the auxiliary quotient.

### The local coefficient ring and the genuine isogeny

All coefficients lie in $H$: at split primes the two terms are conjugate, the good inert prime traces vanish, and one may use good primes to generate the field by multiplicity one. The field $K(\zeta_p)$ has degree $2(p-1)$ and inertia of order $p-1$ at $p$. If $p$ splits in $K$, complex conjugation exchanges the two places; if inert, it is nontrivial on the residue field. In either case the stated degree and ramification hold for $H$.

There exists a split prime $r=\mathfrak r\bar{\mathfrak r}$ away from the level and $p$ such that $\chi(\mathfrak r)=\zeta_p$ and $\psi_E(\mathfrak r)-\overline{\psi_E(\mathfrak r)}$ is a unit above $p$. Indeed prescribe a generator of $\mathfrak r$ congruent to one modulo the CM conductor, prescribe its class modulo $\ell$ in the projective torus, and prescribe a unit modulo $p$ distinct from its conjugate at each factor. The moduli are coprime, the ring character is trivial on the global units and extends from the projective residual torus with the stated order. Degree-one primes in the prescribed ray class exist by Chebotarev.

Thus
$$
          \pi=a_r(f)-a_r(E)
            \equiv(\psi_E(\mathfrak r)-\overline{\psi_E(\mathfrak r)})
                           (\zeta_p-1)\pmod{(\zeta_p-1)^2}.
$$
This element has $p$-valuation $1/(p-1)$. It already generates a local field of degree at least $p-1$, proving the coefficient field assertion. It is a uniformizer, so $\mathbf Z_p[\pi]=O_{H_\lambda}=O$ by total ramification. The Hecke action on the optimal quotient therefore contains this whole ring after completion.

The multiplicity of the newform on the Cartan curve is one: at the auxiliary place the invariant line has dimension one by the finite cuspidal calculation, and at the old level one takes the new line. Thus $T=T_p A$ is free of rank two over $O$ by torsion-freeness and the dimension. In its rational representation the good Frobenius at $r$ has trace $a_r(f)$ and determinant $r$ over $H_\lambda$ by the weight-two newform description. In particular
$$
             \pi=\operatorname{Fr}_r+r\operatorname{Fr}_r^{-1}
                                                     -a_r(E)
$$
as an endomorphism of $T$. The same operator kills $E[p]$. Hence the actual Galois surjection $u_\chi:A[p]\to E[p]$ kills $\pi A[p]$, and its kernel equals that submodule by dimension. This argument needs no choice of Hecke coordinates for the residual row.

Identifying the rational Tate spaces by the quotient $A\to B_\chi$, the lattice for $B_\chi$ is $(\pi/p)T$ and $\varphi$ is given by $p$. Its integral image is $\pi T$. Equivalently on the $p$-divisible groups this is the uniformizer isogeny under the identification by $p/\pi$ on the enlarged lattice.

For clarity, multiply the integral endomorphism $\pi$ by its complementary factor $p/\pi$ in the completed Hecke order. On $A[p]$ the latter identifies the quotient $A[p]/\pi A[p]$ with the kernel of $\pi$. Under this identification the pushforward of the $p$-Kummer map is exactly the $\pi$-Kummer map: apply $p/\pi$ to a $p$-division lift, or take its continuous action on the Kummer cocycle of the full Tate module. In particular its kernel on the completed point group is $\pi$ times that group. One can equally use the actual isogeny $\pi$ given by the Hecke difference, taking only the $p$-part of its kernel; its prime-to-$p$ factor is invertible on completions. Naturality for $\varphi$ gives the same pushed-forward Kummer map. This proves the asserted equality of point images, globally and locally.

### Changing precisely the condition at the new conductor prime

Identify $T/\pi T$ with $E[p]$ as above. At $p$ the finite condition agrees with that of $E$: both arise from finite flat cohomology of the isogeny kernel over $\mathbf Z_p$ since the abelian varieties have good reduction (the cohomology in degree one of the abelian schemes vanishes by smooth lifting and Lang's theorem). The kernel model killed by $p$ is unique by [Raynaud, Corollaire 3.3.6](https://www.numdam.org/item/10.24033/bsmf.1779/), since $1<p-1$. At primes of simultaneous good reduction away from $p$ the condition is unramified. At the fixed bad primes the entire residual $H^1$ is zero outside fixed exceptions: $E(\mathbf Q_v)[p]=0$ there for large $p$ by the open pro-$v$ subgroup, and use local duality and the local Euler characteristic. The real place is harmless for odd $p$.

At $\ell$, write $I$ for inertia and $F_\ell$ for a choice of arithmetic Frobenius in the decomposition group. In the rational representation induced from $\psi_E\chi$, choose $\tau\in I$ giving a primitive value of $\chi$. Its eigenvalues are $\zeta_p^{\pm1}$, and $\tau$ acts trivially modulo $\pi$ by the residual identification. Hence $(\tau-1)/\pi$ is an integral **invertible** endomorphism of $T$: the determinant is a unit by the displayed eigenvalues. The inertia invariants of $A[p^\infty]$ are exactly $A[\pi]$ on this primary part. Also $F_\ell$ has trace zero and determinant $\ell$ in the induced representation, so $F_\ell^2=-\ell$. Modulo $\pi^2$ this is one since $p\mid\ell+1$ and $v_\pi(p)=p-1$.

The completed local point group of $A$ at $\ell$ is its rational $p$-primary torsion, hence the one-dimensional Frobenius-fixed line of $A[\pi]$. Lift its generator to $A[\pi^2]$ under $\pi$, choosing the lift fixed by $F_\ell$ by averaging the involution. Its Kummer cocycle is zero on $F_\ell$ and nonzero on $\tau$ by invertibility of $(\tau-1)/\pi$. The local condition is therefore exactly the transverse line, whereas that for $E$ is the unramified line.

Both lines are isotropic for the symmetric local cohomology pairing from the Weil pairing of $E[p]$. For the second line in the preceding construction the cocycle has values in the negative Frobenius line on inertia and vanishes on Frobenius; for the unramified line its values are in the positive Frobenius line. Each coefficient line pairs trivially with itself. Local duality gives a hyperbolic plane with precisely these two isotropic lines.

### Dimension and the original two points

By Poitou–Tate duality the image at $\ell$ of the global group with this one condition relaxed is its own annihilator in that plane, since every other local condition is self-dual (see also [Howard, Theorem 1.1.11](https://doi.org/10.1112/S0010437X04000569)). It is a line, the unramified one for $\epsilon_\ell=1$ and the transverse one otherwise. Passing through the common strict kernel gives
$$
               \dim\operatorname{Sel}_{\lambda}(A/\mathbf Q)
                =\dim\operatorname{Sel}_p(E/\mathbf Q)
                                                +1-2\epsilon_\ell . \tag{3}
$$
This equality is independent of the analytic rank. In the first case the new Selmer group is the strict kernel inside the original one, and in the second it contains the original group with codimension one.

For analytic rank one use the characteristic-zero rank theorem in [the exact-order tame comparison](R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md), specifically its argument for the modular quotient of the weight-two CM twist. As in [Burungale–Kobayashi–Ota, proof of Proposition 3.5](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/7330258/7330258.pdf#page=18), the auxiliary imaginary quadratic field for the nonvanishing complementary twist satisfies the Heegner hypothesis at the full level including $\ell$. The auxiliary field used to prove rank need not be the $F$ in the Cartan evaluation. The argument uses Gross–Zagier and Kolyvagin on that auxiliary field, not an assertion that the ring character of conductor $\ell$ is a character of the anticyclotomic $\mathbf Z_p$-extension.

Thus $A(\mathbf Q)$ has rank one over $H$ and finite Tate–Shafarevich group, properties unchanged on passing to the isogenous optimal quotient. Its $p$-completion is free of rank one over $O$, since rational $p$-torsion would supply a rational element killed by $\pi$, impossible by the residual representation. The Kummer subspace therefore has dimension one, as opposed to two on $E$. Subtracting these dimensions from (3) proves (1).

In particular if the reduction row on the rational rank-two group is nonzero, its kernel is a line contained in the new Selmer group. In analytic rank one all nonzero Cartan evaluations coming from permitted auxiliary fields $F$ must lie on that same line. Vanishing of the full original primary group follows if the new finite group has no $\lambda$-torsion. Conversely the mere existence of a primitive point on $A$ produces a new Kummer class but need not realize it by a rational Cartan divisor or prove the new group's $\lambda$-torsion vanishes. These are different requirements.


## 补证：Many distinct large study primes with exact residual comparison

完整补证原稿见 [来源笔记](../notes/2026-12-10-many-rank-one-cartan-quotients-with-distinct-large-study-primes-and-no-short-rational-local-relation.md)。以下保留全部证明正文。

# Many rank-one Cartan quotients with distinct large study primes and no short rational local relation

Use $E:y^2=x^3+225$, a fixed basis $P,Q$ modulo rational torsion and $K=\mathbf Q(\sqrt{-3})$. Fix any integer $d$ divisible by $6$, for instance also divisible by the discriminants of any finite list of auxiliary imaginary quadratic fields in the [rational Cartan evaluation](../notes/2026-12-10-the-cartan-residue-factors-through-the-primitive-cm-quotients-of-auxiliary-conductor.md). We use the average Brun–Titchmarsh bound specified below.

For all large $X$ there are $\gg_d X/\log X$ primes $\ell\le X$, $\ell\equiv-1\bmod d$, with the following simultaneous properties:

1. There is a prime $p>X^{67/100}$ dividing $\ell+1$, with $v_p(\ell+1)=1$. As $\ell$ varies there are $\gg_d X^{67/100}/\log X$ **distinct study primes** $p$.
2. For $0<\max(|a|,|b|)\le X^{1/500}$ the point $aP+bQ$ is nonzero in $E(\mathbf F_\ell)/pE(\mathbf F_\ell)$.
3. The exact order-$p$ CM orbit of conductor $\ell$ gives an optimal Cartan quotient $A$ of dimension $p-1$ with Mordell–Weil rank one over its Hecke field and finite Tate–Shafarevich group. At its unique $\lambda\mid p$,
$$
            \dim_{\mathbf F_p}\Sha(A/\mathbf Q)[\lambda]
                   =\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p].         \tag{1}
$$
In particular, nonzero original residual obstruction forces nonzero finite auxiliary obstruction on this family. If the entire original primary group is infinite, the left side is at least two by parity. For each of the fixed eligible imaginary quadratic fields the rational derivative modulo $p$, if nonzero, has no representative of the above small coordinate size.

## Keeping the fixed progression in the large-prime-factor argument

For precision, the analytic input used here is the **almost-all-moduli** bound of [R. Li, An average Brun–Titchmarsh theorem and shifted primes with a large prime factor, (4), §§2 and 6.10–6.11, (55)–(56)](https://runbolicarey.com/assets/downloads/An_average_Brun__Titchmarsh_theorem_and_shifted_primes_with_a_large_prime_factor.pdf), in the cited preprint version. We use the bound for the fixed residue $-1$, with the general moduli $q$, not the final statement about unrestricted shifted primes alone.
 In the notation there, on dyadic ranges $q\asymp X^\theta$ the upper bound is $(C(\theta)+o(1))X/(\varphi(q)\log X)$ apart from $O_A(X^\theta/\log^A X)$ exceptions, with a bounded piecewise majorant having
$$
                       \int_{1/2}^{0.679} C(t)\,dt<1/2 .
$$
An arbitrarily small fixed slack in the constants is harmless. We spell out the deduction so the analytic dependency and the need for moduli $dp$ are explicit.

The prime number theorem in the fixed progression gives
$$
 \sum_{\substack{\ell\le X\ {\rm prime}\\ \ell\equiv-1\bmod d}}
       \log(\ell+1) \sim X/\varphi(d).
$$
Expand by prime powers. The terms from primes dividing $d$ are $o_d(X)$, and so are those from powers of exponent at least two. Indeed for powers up to $\sqrt X$ use the ordinary Brun–Titchmarsh bound and convergence of the reciprocal prime-power sums with logarithmic weights (for primes dividing $d$ also include their first powers). For larger powers of exponent at least two use the elementary bound $X/p^a+1$ and the $O(\sqrt X\log X)$ count of such powers, with the convergent tail.

For $p\nmid d$ the two divisibilities are the single progression $-1\bmod dp$. The contribution from $p\le\sqrt X$ is
$$
        \sum_{\substack{p\le\sqrt X\\p\nmid d}}\pi(X;dp,-1)\log p
                               \sim X/(2\varphi(d)).
$$
Use Bombieri–Vinogradov up to $dp\le\sqrt X/\log^B X$ with $B$ sufficiently large, then Brun–Titchmarsh over the omitted strip, whose cost is $O_d(X\log\log X/\log X)$. The main sum uses $\varphi(dp)=\varphi(d)(p-1)$ and $\sum_{p\le y}\log p/(p-1)=\log y+O(1)$.

For $\sqrt X<p\le X^{0.67}$ apply the stated average input to $q=dp$. The exceptional moduli contribute $o_d(X)$ even with logarithmic weights: on a dyadic block $q\asymp Q$ use $O(X/Q+1)$ per modulus before the weight, take $A>4$, and sum over $O(\log X)$ blocks. For the others, summation gives an upper bound
$$
          \frac{X}{\varphi(d)}
                    \left(\int_{1/2}^{0.67} C(t)\,dt+o(1)\right)
$$
with the allowed arbitrary slack. Indeed $\log(dp)/\log X$ differs from $\log p/\log X$ by $o(1)$ and the weighted prime sum above gives the Riemann integral, using upper sums on the pieces. The range stays below $0.679$. This leaves a positive multiple of $X$ from $p>X^{0.67}$. Each remaining $\ell+1$ has room for at most one such factor, exactly to exponent one. This proves the count of pairs. Each $p$ occurs for $O(X^{0.33})$ possible $\ell$.

## Simultaneous rational localization

Write $g=(\ell+1)/p\le 2X^{0.33}$, $T=X^{1/500}$. The curve has $a_\ell=0$ by inertness and hence exactly $gp$ points over $\mathbf F_\ell$. If $R=aP+bQ$ lies in $pE(\mathbf F_\ell)$ after reduction then $gR$ reduces to the origin. The nonzero rational multiple $gR$ is not torsion. Thus $\ell$ divides the denominator of its $x$-coordinate. The logarithm of that denominator is at most $O_{E,P,Q}(1+g^2(a^2+b^2))$ by bounded difference of the naive and twice the canonical height and the quadratic form on the rational lattice. The number of exceptional primes, over all $g$ and all indicated nonzero pairs, is at most a constant times
$$
        \sum_{g\le 2X^{0.33}}\ \sum_{0<\max(|a|,|b|)\le T}
                          (1+g^2(a^2+b^2))
                  \ll X^{0.99}T^4=X^{0.998}.
$$
This is $o(X/\log X)$. The result applies to the whole box simultaneously. In particular $\epsilon_\ell=1$ in the [residual defect formula](../notes/2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md).

Finally $6\mid g$ and $g\le2\ell^{0.33}<\ell^{0.331}$ for all sufficiently large $\ell$. Apply the shifted-prime average of [R1582](R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md) with $b=0.331<1/3$. It gives an exact order-$p$ character at this $\ell$ with $L'(1,\psi_E\chi)\ne0$. The rank and finiteness assertions and (1) now follow from the residual defect theorem. For every listed auxiliary field $F$ the congruence on $\ell$ forces $\chi_F(\ell)=\chi_F(-1)=-1$. The rational derivative reduces to zero in $E(\mathbf F_\ell)/p$ by the [prime-power descent](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md), proving the short-representative assertion.

Equality (1) transfers the exact original residual dimension to finite groups for an unbounded set of different $p$. Finiteness of those groups alone does not bound their $\lambda$-ranks below two. The desired infinitude of finite original primary groups remains open.


## 补证：Published average bounds and large families at each retained prime

完整补证原稿见 [来源笔记](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md)。以下保留全部证明正文。

# Published average bounds suffice for the fixed progression, with many conductors per study prime

**Proved.** The [large study-prime comparison](../notes/2026-12-10-many-rank-one-cartan-quotients-with-distinct-large-study-primes-and-no-short-rational-local-relation.md) with its stated exponents holds with classical published inputs alone. No recent preprint estimate on shifted primes is needed. Moreover there is $\eta=\eta(d)>0$ such that we can keep $\gg_d X/\log X$ of those pairs with
$$
          X^{0.67}<p\le X^{1-\eta}
$$
and, for every retained $p$, at least $X^{\eta/2}$ distinct retained conductors $\ell$. We may do this after any further deletion of $o_d(X/\log X)$ pairs. There are still $\gg_d X^{0.67}/\log X$ different $p$.

## The average estimate with room to spare

Use the fixed residue $-1$. We use the published almost-all-**integer**-moduli upper bounds of Fouvry and Baker–Harman as given in G. Harman, *Prime-Detecting Sieves* (2007), Ch. 8, Table 8.1 and Theorem 8.4; see also S. V. Konyagin, C. Pomerance and I. E. Shparlinski, [*On the Distribution of Pseudopowers*, Canad. J. Math. 62 (2010), 582–594, (3.7) and proof of Lemma 3.3](https://doi.org/10.4153/CJM-2010-020-4). In the average inequality for $k\asymp X^t$,
$$
 \pi(X;k,-1)\le (C(t)+\epsilon) X/(\varphi(k)\log X)
$$
with $O_{\epsilon,A}(X^t/\log^A X)$ exceptions, it suffices on the first five successive intervals starting at $1/2$ to take the following slightly rounded **upper** bounds:
$$
\begin{array}{c|ccccc}
 \text{right endpoint}&.515&.530&.540&.550&.560\\ \hline
 \text{bound}&1.23&1.83&2.26&2.67&2.89 .
\end{array}
$$
Use the nondecreasing bounds up to the indicated right endpoint. From $.56$ to $.6$ discard the nonpositive logarithmic correction on the part up to $4/7$, leaving $14/(12-13t)$; from $.6$ to $.67$ use $8/(3-t)$. Both are convex, so their trapezoidal sums are upper bounds. The entire integral is at most
$$
 .015(1.23+1.83)+.01(2.26+2.67+2.89)
 +.02(2.97+3.34)+.035(3.34+3.44)<.49 .
$$
This check uses neither any fine numerical integration nor the final shifted-prime exponent in those works.

Apply these bounds on dyadic blocks to $k=dp$ as in the large study-prime comparison; use fixed arbitrarily short strips around endpoints and the ordinary Brun–Titchmarsh inequality there if necessary. The fixed multiplier $d$ changes the exponent by $O_d(1/\log X)$. In a block $k\asymp Q$ the exceptions contribute $O_{d,A}(X/\log^{A-1}X)$ including the log weight. The nonexceptional bound uses exactly $\varphi(dp)=\varphi(d)(p-1)$ when $p\nmid d$. Hence the large-modulus contribution up to $X^{.67}$ costs strictly less than $.5X/\varphi(d)$. The prime power, small-modulus, height and analytic-rank arguments of that comparison now apply unchanged.

## Many conductors on each remaining fiber

For $p>X^{1-\eta}$ we need $g=(\ell+1)/p\le2X^\eta$. Take $0<\eta<1/10$. For each even $g$ the upper-bound sieve on $n(gn-1)$, $n\le Y=(X+1)/g$, gives
$$
 \#\{n\le Y:n,gn-1\text{ both prime},\ n>X^{1-\eta}\}
       \ll \frac{Y}{\log^2 Y}\frac{g}{\varphi(g)}
$$
uniformly. To recall the uniformity, sieve by primes $r<Y^{1/20}$ with level $Y^{1/2}$, using the dimension-two upper-bound sieve (e.g. H. Halberstam and H.-E. Richert, *Sieve Methods*, 1974, Chs. 2–5). The number of forbidden residues is two off $g$, one on $g$. The product of local densities is $\ll(g/\varphi(g))/\log^2Y$ by Mertens, since $1-2/r\le(1-1/r)^2$. The dimension upper bound is uniform by comparison with the two-residue sieve at odd primes. Squarefree remainder errors are at most $2^{\omega(m)}$ per modulus, so even fixed divisor-function weights cost $Y^{1/2+o(1)}$. Odd $g$ contributes nothing here.

Here $\sum_{g\le Z}1/\varphi(g)\ll\log(2Z)$ by inserting $g/\varphi(g)=\sum_{a\mid g}\mu^2(a)/\varphi(a)$ and using the convergent Euler product $\sum_a\mu^2(a)/(a\varphi(a))$. Summing the sieve bounds therefore costs $O((\eta+1/\log X)X/\log X)$ with an absolute constant. Choose $\eta$ small enough in terms of the positive starting constant. Among $p\le X^{1-\eta}$, fibers smaller than $X^{\eta/2}$ together cost at most $X^{1-\eta/2}$. This proves both counts by the previous bound on each fiber. The argument works after the claimed deletions.

At a single retained $p$ the different cyclic degree-$p$ fields over $K$ cut out by these characters are jointly linearly disjoint: inertia at each $\ell$ maps onto its cyclic quotient and trivially to all the others. This gives many independent fields witnessing the same residual comparison. It does not imply independence of the images of their relative Tate–Shafarevich groups.
