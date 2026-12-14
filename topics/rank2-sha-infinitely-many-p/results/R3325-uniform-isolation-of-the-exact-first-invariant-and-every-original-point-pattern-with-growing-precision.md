# R3325 — Uniform isolation of the exact first invariant and every original point pattern with growing precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-uniform-isolation-of-the-exact-first-invariant-and-every-original-point-pattern-with-growing-precision.md)。以下保留全部证明正文。

# Uniform isolation of the exact first invariant and every original point pattern with growing precision

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and the [two integral rational points and symbol $H_q(g)$](../notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md). As in the [first invariant law](../notes/2026-12-13-the-full-distribution-of-one-prime-symbol-integers-and-a-density-series-with-unit-residues-at-exactly-the-finite-usual-primary-squares.md), remove a fixed finite initial set of study primes once and for all. Put
$$
 f(h)=|(\mathcal O_K/h)^\times|,\qquad
 C(n)=\prod_{p\mid n}(1-p^{-2})\prod_{p\nmid n}(1-f(p)^{-1}),
$$
with products over retained primes. Write $m_q$ for the retained part of the smaller invariant factor of $E(\mathbf F_q)$.

Here is a uniform statement about *exact* $m_q$, with no extraneous retained factor of any size. Let $b\mid n$ be supported on retained primes (as is $n$). For $b\mid m_q$ write $V_b(q)$ for the two columns of Frobenius translations of $b$-division points of the given points. Let $\mathcal A\subset E[b]^2$ be any nonempty subset stable under the linear Galois group over $\mathbf Q$. Fix $D>0$ and require $\operatorname{rad}(n)\le (\log X)^D$. For every $A>0$, uniformly in
$$
           b^2\log(2n)(\log\log X)^2\le \log X,                         \tag{1}
$$
the number of good split rational primes $q\le X$ satisfying
$$
                 m_q=n,\qquad V_b(q)\in\mathcal A
$$
is
$$
         \frac{\operatorname{Li}(X)}{2 f(n)} C(n)
              \frac{|\mathcal A|}{b^4}
                 \left(1+O_{A,D}((\log X)^{-A})\right).                  \tag{2}
$$
The constants can be ineffective. No conjecture on zeros is used. In particular take $b=\operatorname{rad}(n)$ and impose invertibility of the point matrix at every prime of $n$. Then the last fraction is $\prod_{p\mid n}(1-p^{-1})(1-p^{-2})$. At **every** such conductor the entire unmodified integer ratio
$$
     \frac{m_q}{\gcd(m_q,H_q(g))}
        =\prod_{p^a\parallel n}p^{(a-t_p)_+},
       \qquad t_p=\ell\Sha(E/\mathbf Q)[p^\infty],                    \tag{3}
$$
has no other factors. This includes simultaneous study at high powers of different primes of either type. At $b=n$ we may instead select any invariant pattern at the full depth. Taking invertibility, one can then choose $g$ to have Weil logarithm of the two columns equal to $1$ modulo $n$, so $H_q(g)$ is precisely the simultaneous residue of the original $c_p$ of the [common scalar formula](../notes/2026-12-13-one-common-integral-scalar-for-the-actual-prime-conductor-second-symbols-and-the-squared-weil-pairings-at-all-identity-frobenius-primes.md). Indeed the pairing is then a primitive $n$-th root and the map of primitive roots of order $q-1$ to those of order $n$ is onto. In fact this normalization is possible already with just residual invertibility.

## Relative prime count before isolation

Let $d$ be squarefree on the retained primes, $d\le(\log X)^B$ for a fixed $B$, allowing overlap with $n$. Write $h=nd$. Take
$$
             L=K(E[h],b^{-1}P_1,b^{-1}P_2),\qquad F=K(E[b]).
$$
In $\operatorname{Gal}(L/K)$ the subgroup fixing $F$ is abelian. Indeed its maps to the linear group over $K$ and to the two translations modulo $b$ are homomorphisms and jointly injective. By the [joint translation argument](../notes/2026-12-13-the-full-distribution-of-one-prime-symbol-integers-and-a-density-series-with-unit-residues-at-exactly-the-finite-usual-primary-squares.md) the subgroup over $K(E[h])$ is the full $E[b]^2$. In particular the relevant classes, those with linear identity modulo $h$, all lie in the abelian subgroup and have odd order.

We use J. Thorner and A. Zaman, [*A unified and improved Chebotarev density theorem*](https://arxiv.org/abs/1803.02823), Algebra & Number Theory 13 (2019), Theorem 1.4. Write $\mathcal Q$ for the largest absolute conductor norm of a character of $L/F$, $D_F$ for the absolute discriminant and $N_F=[F:\mathbf Q]$. We have
$$
       N_F\le 2 b^2,\qquad
       \log(D_F\mathcal Q N_F^{N_F})\ll b^2\log(2h).                    \tag{4}
$$
For details, $L/\mathbf Q$ is Galois, of degree $2f(h)b^4$, unramified away from the fixed bad set and $h$ by good reduction and étaleness of division. At a ramified rational prime $\ell$ the different exponent divided by ramification index in a Galois completion is at most $1+v_\ell([L:\mathbf Q])$ by the local different bound (different of an Eisenstein polynomial over the maximal unramified subfield). Thus $\log D_L/[L:\mathbf Q]\ll\log(2h)$, which also bounds the logarithmic root discriminant of $F$. For each ramified prime of $F$ and each nontrivial ramification group at lower index $i\ge0$, at least half the characters of $L/F$ are nontrivial on that group by finite duality. The local Artin conductor sum with weights $|G_i|/|G_0|$ therefore bounds each conductor exponent by twice its average. The conductor-discriminant formula now gives $\log\mathcal Q\le 2\log D_L/[L:F]$. This proves (4).

The relative error in Theorem 1.4, retaining its secondary term, is
$$
 \ll \exp(-c\log X/(b^2\log(2h)))+
             \exp(-c\sqrt{\log X}/b)\ll_{A,B}(\log X)^{-A}.
$$
For the last inequality use (1), $b\le n$ and $\log(2h)\le\log(2n)+B\log\log X$. In particular when $b>(\log X)^{1/4}$ we have $\log(2n)\gg\log\log X$, and otherwise both error estimates follow directly from (1). The range in the cited theorem holds for sufficiently large $X$. Any real exceptional character of this abelian subgroup is $1$ on **all** the relevant classes by odd order. Consequently the complete main term, secondary term included, cancels in the ratio of the count with pattern to the count without pattern. Over $K$ this ratio is $|\mathcal A|/b^4$ up to relative error $O_{A,B,D}((\log X)^{-A})$.

The count without pattern has main term $\operatorname{Li}(X)/f(h)$ to the same relative accuracy. Apply the same theorem to the abelian extension $K(E[h])/K$ with fixed base $K$ and $\log\mathcal Q\ll\log(2h)$ as above. Here any real character factors through the linear image at $\operatorname{rad}(h)$ since the deeper kernels have odd order. 

For $\operatorname{rad}(n)\le (\log X)^D$ with any fixed $D$, the real conductors have norm at most $(\log X)^{O_{B,D}(1)}$. To see directly that Siegel's theorem suffices, uniqueness of a possible exceptional character in the cited theorem makes it invariant under conjugation over $\mathbf Q$. Its quadratic extension of $K$ is Galois of degree four over $\mathbf Q$ and biquadratic, since complex conjugation lifts the involution of $K$ with order two. Its Hecke $L$-function is the product of the Dirichlet $L$-functions of the other two quadratic subfields, by Artin formalism. Their discriminants are at most a fixed multiple of the conductor norm by the discriminant formula. The classical Siegel bound on a real zero, $1-\beta\gg_\epsilon |D'|^{-\epsilon}$ for quadratic discriminant $D'$, with sufficiently small fixed $\epsilon$, makes the secondary term negligible to every logarithmic order. Real zeros from the base field are fixed. This proves the asserted count in that range.

In particular the radical bound with $D=1$ costs no additional restriction in either of the two applications $b=\operatorname{rad}(n)$ or $b=n$. The ratio assertion before isolation holds without this extra restriction.

Removing degree-two primes and the finitely many primes dividing the bad set or $h$ costs $O(\sqrt X+\log(2h))$. This is negligible even relative to the smallest pattern since $n=X^{o(1)}$ and $b^4\le(\log X)^2$. Dividing by two gives the rational split prime count for $h\mid m_q$ with the indicated pattern.

## Exact removal of all other factors

By Möbius inversion over all retained $d$, sum these counts with weights $\mu(d)$. For the tail let $\pi$ be the CM Frobenius of norm $q$. The condition $nd\mid m_q$ implies $\pi\equiv1\bmod nd\,\mathcal O_K$. There are no such primes for $nd>\sqrt X+1$, since $\pi-1\ne0$. Otherwise the number of lattice points in the translated lattice in the disk is $\ll X/(nd)^2$. Thus the entire tail with $d>(\log X)^B$ costs $\ll X/(n^2(\log X)^B)$, without any need to control the point pattern there. Relative to the right side of (2) this is $O((\log X)^{3-B})$, since $C(n)$ is bounded below by a positive constant. The infinite density sum is
$$
           \sum_d\frac{\mu(d)}{f(nd)}
                        =\frac{C(n)}{f(n)} .
$$
Its absolute sum is $\ll1/f(n)$, and its tail beyond $Y$ is $\ll Y^{-1/2}/f(n)$ by the convergent product with weights $\sqrt d$. Take $B>2A+6$. This gives (2), and the [exact index formula](../notes/2026-12-13-one-integer-at-each-split-prime-reads-all-usual-primary-lengths-to-the-full-first-invariant-factor-of-the-reduction.md) gives (3). These uniform counts isolate the true lengths without proving that infinitely many are finite.
