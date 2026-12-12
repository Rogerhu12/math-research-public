# R2472 — Persistent original classes and full-primary local point approximation in one Northcott field with many completely split primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-persistent-original-classes-and-full-primary-local-point-approximation-in-one-northcott-field-with-many-completely-split-primes.md)。以下保留全部证明正文。

# Persistent original classes and full-primary local point approximation in one Northcott field with many completely split primes

Let $E:y^2=x^3+225$ and $E':y^2=x^3+1/225$. The universal totally real multiquadratic point field $\mathcal L$ of [R2468](../notes/2026-12-12-one-arbitrarily-sparsely-ramified-multiquadratic-field-realizes-all-finite-original-reduction-patterns-with-seven-prime-generators.md) can have all the following properties at once.

* Restriction to $\mathcal L$ is injective on the original odd-primary Weil–Châtelet groups, hence on all original usual classes.
* The ramified prime counting function can grow more slowly than any prescribed unbounded nondecreasing function. The field has the Northcott property. Along its successive finite layers one may force every new point of either elliptic curve to have canonical height exceeding any prescribed sequence.
* There is one prime-density-one set $\mathcal A$ of rational primes, independent of the study primes. For every fixed finite set $P$ of odd study primes, at every sufficiently large $\ell\in\mathcal A$ one can use the **entire** $P$-primary reduction groups of both curves, with no fixed cutoff on their local exponents. Every prescribed tuple at a finite collection of such places is the reduction of an actual point pair in $\mathcal L$. There is a choice of one fixed prolongation at each rational prime for which the pair can always come from a single quadratic generator. With arbitrary previously fixed prolongations one can take points in a compositum of at most as many quadratic generators as there are test places.
* The set $\mathcal A$ contains rational primes that split completely in the entire $\mathcal L$ and whose reciprocal sum diverges. At those places the completions are $\mathbf Q_\ell$ itself. The assertion concerns local approximation by global points in an infinite point field where every nongeometric original odd-primary torsor remains nontrivial.

The generating fields can still have pairwise disjoint supports with at most seven ramified primes each. The uniform bound on the ranks of their quadratic twists from R2468 still holds.

## Full local primary groups

For every finite set $P$ of odd primes and good $\ell\notin P$ put
$$
     B_{\ell,P}=\prod_{p\in P}
           p^{v_p(\#E(\mathbf F_\ell)\,\#E'(\mathbf F_\ell))}.
$$
This suffices to read the full $P$-primary reduction groups on both curves. At one fixed $p$ and on either curve, the densities of the conditions $p^k\mid\#E(\mathbf F_\ell)$ tend to zero as $k\to\infty$. Here is a direct check. On the compact $p$-adic image, $\det(1-g)=0$ has Haar measure zero. On the Cartan over the CM field its zero set is the vanishing of one of the coordinate differences from one, or in the nonsplit Cartan the identity unit. On the conjugate-linear coset it is an equation on the norm of the Cartan unit, with infinite open norm image. CM gives an open Cartan subgroup for each fixed good study prime; the inverse curve is another twist of the same CM curve, so has this property as well. Translation to any of the finitely many Cartan cosets leaves the same zero-set calculation. Chebotarev in finite division fields gives the densities at each fixed level, and continuity from above of Haar measure gives the limit. Equivalently only arbitrarily large fixed depths need be used before passing to densities.

It follows that for every fixed $P$ the set with $B_{\ell,P}>\ell^{1/9}$ has density zero. For any fixed $k$, beyond a finite threshold on $\ell$ such a failure implies at least one of the individual valuations is at least $k$. Take the upper density, then let $k$ tend to infinity. Enumerate the odd study primes and let $P_j$ be their first $j$. Choose increasing thresholds $U_j$ so the density proportion up to $X$ of the bad set for $P_j$ is at most $1/j$ for all $X\ge U_j$. In the interval $[U_j,U_{j+1})$ discard that bad set. The union of all discards has density zero: up to an $X$ in this interval all earlier discarded primes belong to the bad set for the same $P_j$, since these sets are increasing. This defines the common $\mathcal A$ after omitting the fixed bad primes. For every fixed $P$, eventually on $\mathcal A$ one has $\ell>C B_{\ell,P}^8$.

In R2464 and R2468 the local construction takes place at each test prime separately. We can therefore prescribe an individual odd modulus $M_\ell$ at that prime whenever $\ell>C M_\ell^8$, then do the same CRT and irreducible-polynomial sieve. All such finite varying-modulus data are countable. Enumerate them with infinite repetition when constructing $\mathcal L$. For $\ell$ as above take $M_\ell=B_{\ell,P}$, permitting $M_\ell=1$ if both groups have zero $P$-part. The quotient by this integer is precisely the entire local $P$-part. This proves that the construction can address any indicated full-primary local tuple.

## Fixing prolongations and keeping split primes

At each finite stage, after adjoining a new quadratic generator with the prescribed data and all required avoidance conditions, choose a finite fresh block of rational primes in $\mathcal A$ splitting completely in the current finite compositum, with reciprocal sum at least one. This can be done since a positive-density Chebotarev set intersected with a density-one set still has positive density and divergent reciprocal sum. The blocks can be disjoint and beyond all previous choices. Require every future generator to split at all previously chosen block primes. For a block prime that occurs in the future local prescription this is already true from its nonzero square ordinate. At every other block prime impose $u\equiv0$, giving $u^6+225\equiv15^2$ and splitting. Omit $2,3,5$ from the blocks. These are finitely many compatible CRT constraints at each stage and preserve the seven-prime sieve. Every block prime splits completely in $\mathcal L$, giving the infinite harmonic sum. Complete splitting in this infinite extension has natural density zero, since it requires splitting in each arbitrarily large finite subextension.

For a single fixed prolongation system, specify for every $\ell$ the local embedding of each quadratic generator that bears a prescription at $\ell$, using the sign in the finite-field construction. All such local choices can be extended simultaneously to an embedding of $\mathcal L$ into $\overline{\mathbf Q}_\ell$: the generating quadratic fields are independent, so arbitrary changes of signs extend to the whole product Galois group. The embedding may then be extended to the algebraic closure. Do this once for each $\ell$. It gives precisely the claimed single-generator formulation, independent of future local data because all data have already been included in the enumeration.

For arbitrary prescribed prolongations, given $s$ test places choose $s$ distinct generators whose prescriptions respectively give the desired pair at one place and zero pairs at the others. The actual sign at the active place changes both points together. Negate the pair there if necessary; a zero class stays zero after either sign at every other place. Summing the $s$ pairs gives one point pair over the compositum as asserted. All the selected generators split at the test primes. Even when the whole $\mathcal L$ has a nontrivial local residue extension there, these points reduce to the indicated points over $\mathbf F_\ell$. Odd-primary reduction classes inject after the local residue-field extension, since its degree is a power of two and the norm composed with restriction multiplies by that degree.

## The global height and the surviving torsors

Write $L_j$ for the compositum of the first $j$ generators. Pick a new odd ramified prime $q_j$ in the $j$th quadratic, unramified in $L_{j-1}$. In $L_j/\mathbf Q$ its ramification index is two, and the nontrivial member $\sigma$ of $\operatorname{Gal}(L_j/L_{j-1})$ is inertia at every place above it, since the extension is abelian. For $\alpha\in L_j\setminus L_{j-1}$ the normalized projective distance between $\alpha$ and $\sigma\alpha$ at each such place is at most $q_j^{-1/2}$. For integral $\alpha$ this follows by reduction; for a pole apply the same calculation to the reciprocal. At all other nonarchimedean places the distance is at most one, and at archimedean places it is at most two. Using
$$
      \delta_w(\alpha,\beta)=
        \frac{|\alpha-\beta|_w}{\max(1,|\alpha|_w)\max(1,|\beta|_w)}
$$
and the product formula for $\alpha-\sigma\alpha$, with the usual normalized place weights, gives
$$
                      h(\alpha)\ge \tfrac14\log q_j-\tfrac12\log2.
$$
For a new elliptic point either its abscissa or ordinate is outside $L_{j-1}$. On a fixed curve here $h(y)=3h(x)/2+O_E(1)$ and $\hat h=h(x)/2+O_E(1)$. Thus every new point has $\hat h\ge(\log q_j)/12-O_E(1)$. The thresholds on all newly ramified primes in R2468 may be made as large as required. These estimates and Northcott in each earlier finite field give Northcott for the whole tower and the asserted prescribed height growth.

Finally each finite subextension of $\mathcal L/\mathbf Q$ has power-of-two degree. An odd-primary original torsor with a point over $\mathcal L$ would have a point over some finite such subextension, contradicting restriction-corestriction unless already trivial over $\mathbf Q$. Original local triviality is preserved by extension. This explains why persistence of the actual global obstruction is compatible here with full local approximation at the indicated places. Neither persistence nor approximation determines whether that obstruction occurs for infinitely many study primes.
