# R2774 — A short rational basis of CM covering sections and small symmetric splitting fields with prescribed Frobenius

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-short-rational-basis-of-cm-covering-sections-and-small-symmetric-splitting-fields-with-prescribed-frobenius.md)。以下保留全部证明正文。

# A short rational basis of CM covering sections and small symmetric splitting fields with prescribed Frobenius

Fix $E/\mathbf Q$ with complex multiplication and a finite Galois extension $K/\mathbf Q$ containing the CM field, over which all endomorphisms are defined and $E$ has everywhere good reduction. Let $p$ be a sufficiently large split prime and $n=p^m$, $m\ge1$. Let $\pi:X\to E$ be a rational $n$-Selmer covering with locally soluble underlying torsor of period $n$. Use the rational degree-$n$ line bundle $L$ associated with the covering.

For every sufficiently large $n$ one can choose an actual degree-$n$ closed point $R$ **over $\mathbf Q$** on $X$, with
$$
\operatorname{Tr}_{\mathbf Q(R)/\mathbf Q}\pi(R)=0,\qquad
\hat h(\pi(R))\ll_{E,K}n\log(2n),
$$
such that the normal closure of $\mathbf Q(R)$ has group $S_n$. The assertion includes every sufficiently large ordinary prime $p$ and every sufficiently deep level at such a fixed $p$. The Frobenius cycle types at any further fixed set of good split-in-$K$ primes can be prescribed whenever they are represented by reduced divisors in the reduced linear systems. More generally the construction lifts an arbitrary specified integral section modulo an integer $h$ at these places, with the upper bound $O_{E,K}(n\log(2nh))$. Fixed auxiliary primes used to force $S_n$ may be included in $h$. This is a height estimate on the specified local residue class.

## Descent of the unrestricted Hriljac point

A simpler argument applies to either splitting type of $p$ and keeps the leading coefficient in R2750. Choose a rational effective divisor representing $L$ by Riemann–Roch. Let $D$ be its horizontal closure on the good minimal model $\mathcal X/\mathcal O_K$. This smooth model exists by local solubility; the Galois action on $X_K$ extends by uniqueness of the minimal regular model. Both $D$ and its normalized Arakelov metrics are Galois invariant.

The small section $f$ over $K$ used in R2750 lies in the indicated dilate of the weighted sum-of-$L^2$-norms body. For an element $b$ in a fixed integral $\mathbf Q$-basis of $K$, the trace of $bf$ lies in the invariant integral section lattice; for some $b$ it is nonzero by nondegeneracy of trace. All conjugate norms enter the original weighted sum, so the scale of its archimedean body increases by at most a constant depending on $K$. This adds only $O_K(n)$ to the self-intersection inequality (4) in R2750. The descended generic zero divisor has degree $n$ over $\mathbf Q$ and is irreducible since the rational index is $n$. For $p\nmid[K:\mathbf Q]$ it stays irreducible over $K$. Thus its genuine image on $E$ still satisfies $\hat h(\pi(R))\le(n/4)\log n+O_{E,K}(n)$ over an original degree-$n$ field. For the local constraints we need control of a whole basis instead.

## Integers of controlled size spanning a number field

For a number field $F$ put $\operatorname{rd}(F)=|\Delta_F|^{1/[F:\mathbf Q]}$. There is a $\mathbf Q$-basis $b_j$ of $F$ in $\mathcal O_F$ with
$$
\max_{\tau,j}|\tau b_j|\le C\operatorname{rd}(F) \tag{1}
$$
for an absolute constant $C$. Use the full archimedean supremum norm and let $\lambda_i$ be the successive minima of $\mathcal O_F$. If $u=[F:\mathbf Q]$, products of spaces of dimensions $i,u+1-i$ span $F$ over $\mathbf Q$. Otherwise a nonzero functional would vanish on these products, contradicting the nondegeneracy of $(x,y)\mapsto\operatorname{Tr}(axy)$ for its associated $a\ne0$. Thus $\lambda_u\le\lambda_i\lambda_{u+1-i}$. Minkowski's second theorem for the product of real intervals and complex disks, of volume $2^{r_1}\pi^{r_2}$, gives $\prod_i\lambda_i\le C^{u/2}\sqrt{|\Delta_F|}$. Multiplication over $i$ proves (1). Only a basis of the rational vector space is required.

## The elliptic sections before descent

Let $F$ contain $K$, $E[n]$, and the geometric zero fiber of $\pi$, taking just their compositum. It is Galois over $\mathbf Q$ and $[F:K]\le n^2|\mathrm{GL}_2(\mathbf Z/n)|\le n^6$. It is unramified over $K$ away from $p$. Indeed at each other finite prime $E$ has good reduction, the locally soluble covering is a local Kummer class, and the $n$-division fiber of a point extends to a finite étale scheme over the valuation ring. The torsion is unramified there as well. The standard local different bound $d_{F_w/K_v}\le e-1+e\,v_v(e)$, with $e=e(w/v)$ and $v_v$ normalized by a uniformizer, gives
$$
\log\operatorname{rd}(F)\ll_K\log(2n). \tag{2}
$$
The bound follows by summing over $v\mid p$, since each $e$ divides $[F:K]$.

Choose $Z\in\pi^{-1}(0)$, identifying $X_F$ with $E_F$ and $L_F$ with $\mathcal O(nZ)$. Choose the order-$n$ cyclic CM subgroup $C=E[\mathfrak p^m]$ from one split prime above $p$. For representatives $U$ of $E[n]/C$ take the $n$ effective divisors
$$
D_U=\sum_{c\in C}(Z+U+c).
$$
They are linearly equivalent to $nZ$, because $nU=0$ and $\sum_{c\in C}c=0$ for odd $n$. Their lines of sections span $H^0(X_F,L_F)$. Indeed translations by $C$ preserve each zero divisor and act by eigencharacters after choosing lifts of the cyclic subgroup in the theta group over the algebraic closure. Translating by $U$ changes the eigencharacter by pairing with $U$ under the Weil pairing. The resulting $n$ characters are distinct because $C=C^\perp$; the $n$ lines are thus independent. Each line has a generator $s_U$ over $F$ by its rational divisor.

On the smooth model over $\mathcal O_F$ the horizontal closure of each $D_U$ has Arakelov self-intersection zero. This follows by summing the section intersections in R2750, since all point differences are torsion. At every complex embedding the oscillation quantity
$$
\log\|s_U\|_{\sup,\tau}-\int\log\|s_U\|_{\tau}\,d\mu_\tau
$$
is bounded above by a constant depending only on $E$. Indeed the difference of the pointwise logarithm from its mean is the sum of the mean-zero logarithmic Green functions for the points of $D_U$. This sum is the normalized logarithmic Green function for one point on $E/C$, pulled back under the isogeny. The identity follows by the local singularities and the invariant probability measures, or by de Jong's projection formula. The complex curves $E/C$ range over finitely many isomorphism types: for a proper invertible CM lattice ideal the quotient by $\mathfrak p^m$-torsion replaces its lattice ideal by $\mathfrak p^{-m}$ times that ideal. The class group of the fixed order is finite. The other embeddings use the same finite collection, including the conjugate prime.

## Scaling, tracing, and the resulting integral lattice

Write $k=[K:\mathbf Q]$, $u=[F:\mathbf Q]$, and use $(D,D)_{\rm Ar}$ on the good $K$-model. For a section $s_U$ as above write the finite zero divisor as its horizontal closure plus $\sum_w v_w\mathcal X_w$, allowing signed integers $v_w$. These are full fibers at good reduction. Put $\ell_\tau=\int\log\|s_U\|_\tau\,d\mu_\tau$. The change-of-section self-intersection identity used in R2750, with the square of the horizontal closure zero, gives
$$
\sum_\tau \epsilon_\tau\ell_\tau-\sum_w v_w\log\#k_w
=-\frac{[F:K](D,D)_{\rm Ar}}{2n}.
$$
Here $\epsilon_\tau$ is one or two and the sum at infinity uses one representative per archimedean place.

To make $c s_U$ integral choose $c$ in the fractional ideal $\prod_w\mathfrak p_w^{-v_w}$. Apply Minkowski's first theorem in this ideal, with archimedean radii inversely proportional to $\|s_U\|_{\sup,\tau}$. Its covolume is $2^{-r_2}\sqrt{|\Delta_F|}\prod_w(\#k_w)^{-v_w}$. Using the displayed identity and the bounded difference of supremum and integral, there is $c\ne0$ with
$$
\max_\tau\|c s_U\|_{\sup,\tau}
\le C_E\sqrt{\operatorname{rd}(F)}\,
\exp\!\left(-\frac{(D,D)_{\rm Ar}}{2nk}\right). \tag{3}
$$
Apply this separately to all $n$ section lines. For each scaled section $s$ take the traces $\operatorname{Tr}_{F/\mathbf Q}(b_j s)$ using the elements from (1). They belong to the invariant integral lattice $\Lambda=H^0(\mathcal X,\mathcal O(D))^{\operatorname{Gal}(K/\mathbf Q)}$: integrality descends from the flat normal base change because the finite valuations of an invariant section are nonnegative below as well. They span $H^0(X,L)$ over $\mathbf Q$. In fact any rational linear functional killing all these traces has scalar extension that annihilates each $s$ by the nondegenerate field trace pairing, and the $s$ form a basis over $F$. Choose $n$ independent resulting sections. By (1)–(3) and the triangle inequality at each embedding, their common sup bound is
$$
\exp\!\left(-\frac{(D,D)_{\rm Ar}}{2nk}+O_{E,K}(\log(2n))\right). \tag{4}
$$
The factor $u$ from the unnormalized trace is polynomial in $n$.

For any $s_0\in\Lambda$ there is a representative $s\equiv s_0\bmod h\Lambda$ bounded by $hn$ times the radius (4). Express $s_0$ in our rational basis and round its coefficients modulo integer multiples of $h$. This works even if the basis generates a proper sublattice. If the prescribed reduction is nonzero the representative cannot be zero. For its horizontal zero divisor $D'$ the integrated logarithmic norm bound and the nonnegative vertical correction on the good model therefore give
$$
(D',D')_{\rm Ar}/k\ll_{E,K} n\log(2nh).
$$
The cancellation of the initial $(D,D)_{\rm Ar}$ in this estimate is the reason for keeping the factor in (4).

## Specifying the reductions and the normal closure over the original field

At a fixed good rational prime splitting completely in $K$ the completion of $\Lambda$ is the full lattice for the smooth local model and the indicated line bundle. This follows by splitting the base into its conjugate copies and taking invariants. Integral sections surject onto sections on the special fiber, by degree positivity and vanishing of $H^1$ on the genus-one fiber. Chinese remaindering in $\Lambda$ consequently realizes the chosen reductions simultaneously.

Choose three distinct such primes of residue size at least five. At the first prescribe an irreducible degree-$n$ divisor, at the second one of type $(1,n-1)$ and at the third one of type $(2,n-2)$. These types occur in the prescribed linear equivalence class for all sufficiently large $n$. Indeed fix a special-fiber origin, possible by local solubility. For every finite field $\mathbf F_q$ in question and each $B\in E(\mathbf F_q)$, the trace fiber on $E(\mathbf F_{q^d})$ has size $\#E(\mathbf F_{q^d})/\#E(\mathbf F_q)$: the norm endomorphism $1+\mathrm{Fr}+\cdots+\mathrm{Fr}^{d-1}$ is a surjective isogeny, and any geometric preimage of $B$ is fixed by $\mathrm{Fr}^d$. Points from proper subextensions number $O_q(dq^{d/2})$, so the fiber contains degree-exactly-$d$ points for $d$ large. A single fixed point of degree one or two can first be removed from the desired sum where needed; a degree-two point exists for these residue sizes, or the auxiliary places can be chosen larger. The resulting divisors are reduced.

The zero locus at the selected places is finite étale with the chosen Frobenius cycles, by the simple reductions and properness. The $n$-cycle gives transitivity; the $(n-1)$-cycle gives two-transitivity. The power $n-2$ of a permutation of type $(2,n-2)$ is a transposition because $n$ is odd. A doubly transitive group containing a transposition contains all transpositions, hence is $S_n$. In particular the generic zero divisor is one separable closed point over $\mathbf Q$. Since its linear equivalence class is $L$, its image under $\pi$ has trace zero. The self-intersection height identity of R2750 gives the asserted point bound, using $p\nmid[K:\mathbf Q]$ for preservation of its degree after base change.

This gives a controllable non-solvable point field in the original ground field and a genuine height upper bound for every displayed splitting pattern. It does not give a solvable-normal-closure minimum-degree point.

## Sources

- [R2750, the self-intersection and orbit-height normalizations](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md).
- D. Mumford, *On the equations defining abelian varieties I*, Inventiones Mathematicae **1** (1966), 287–354, for theta groups and their commutator; R. de Jong, [*Explicit Arakelov geometry*, Chapter 5](https://pub.math.leidenuniv.nl/~jongrsde/publications/thesis.pdf), for the Green function projection under an elliptic isogeny.
- S. van der Lugt, [*Arakelov intersection theory applied to torsors of semi-stable elliptic curves*](https://www.universiteitleiden.nl/binaries/content/assets/science/mi/scripties/vanderlugtmaster.pdf), §§4.5 and 4.7.
