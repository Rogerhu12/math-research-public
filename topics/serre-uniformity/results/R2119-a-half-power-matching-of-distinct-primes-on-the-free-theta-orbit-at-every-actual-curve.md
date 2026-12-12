# A half-power matching on the free theta orbit at every actual exceptional pair

Let $E/\mathbf Q$ be non-CM, $p$ an actual sufficiently large exceptional prime, $F=K\mathbf Q(E[2])$ the original bitangent field, $J=j(E)$ and $H=h(J)$. Use the [swapped even ratios](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md) and the same retained profiles of the [exact graph](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md). For each polarization fix a dot-product multiplicity basis with the standard last-two swap. Choose any two different nonzero $a,b\in E[2]$, the same two across the family, and use the ratio
$$
                      R_\lambda=R_{\lambda,(a,a,b)}\in F^\times .
$$
Inverting any of them is harmless. There is no hypothesis on the denominator of $J$, the class number of $K$, or the number of true poles.

**Theorem (proved).** For every fixed $\nu>0$ and every subfamily of $M\ge p^\nu$ retained polarizations, the ratios have multiplicative rank at least $M p^{-o(1)}$ modulo roots of unity. There is a matching of at least $M p^{-o(1)}$ **distinct rational primes** $q\nmid2p$ to as many distinct polarizations in the subfamily, such that the matched ratio has nonzero valuation at some place above $q$. In particular one obtains a matching of size at least $p^{1/2-o(1)}$ on the whole family.

Every matched prime is of potential good reduction for $E$. For its matched polarized threefold one of the following holds after geometric good reduction.

* It is a polarized product.
* It is a smooth hyperelliptic Jacobian and $q$ splits completely in $F$.

In fact in either case the two marked even evaluations have different valuations in a common primitive Hodge basis. If the pure swap belongs to $\operatorname{Gal}(F/\mathbf Q)$ it does not lie in the decomposition group at any matched prime. The argument uses the free orbit on the threefolds. It does not identify these primes with the splitting divisors of the [two-dimensional graph surfaces](R2119-unconditional-multiplicative-rank-on-the-original-rational-theta-values.md).

## 1. Heights and distinct depths

Uniformly over the family
$$
                              h(R_\lambda)\ll H.                  \tag{1}
$$
Indeed a ratio of the two fixed weight-eight sections is a rational function, regular at the given point of the fixed-level moduli space, with only finitely many choices of the two labels. Its height is bounded by $O(1+\max(0,h_F(A)))$ by the theta height comparison and fixed affine chart argument in [the uniform contact height proof](R2119-nonzero-graph-isogeny-boundaries-at-the-actual-contacts-and-two-matched-rational-points.md). The polarized threefold is isogenous to the original product by an isogeny of degree $(2p)^2$. The stable isogeny inequality and the elliptic height comparison there bound this by $O(1+H+\log p)=O(H)$ using $H\gg p$. This works also with nonintegral $J$.

The depth in the swapped ratio theorem is $A_\lambda=(n+1+l_1)/2$. Set $X=2n+1$, $Y=2l_1$, $Z=2l_2$. Then $XY+XZ+YZ=2p$. A prescribed depth fixes $W=X+Y=4A_\lambda-1$, an odd positive integer $<p$ since $WZ<2p$ and $Z>2$. Now
$$
                       X^2\equiv-2p\bmod W,\qquad 0<X<W.
$$
Since $(W,2p)=1$ there are at most $2^{\omega(W)}=p^{o(1)}$ possibilities for $X$ by the elementary square-root count, and each gives at most one $Y,Z$. These are the entries of the reduced binary superbase up to permutation, determining the form up to bounded multiplicity. Keep one ratio per distinct depth. Put $G=\lceil(\log p)^2\rceil$ and retain a most frequent residue of $4A_\lambda$ modulo $4G$. This leaves $m\ge M p^{-o(1)}$ ratios with consecutive depths separated by at least $G$. Their depths exceed $G/2$ for large $p$. The full spectrum has size $p^{1/2+o(1)}$ by its exact count and Siegel, with $p^{o(1)}$ discarded at the initial restrictions.

## 2. Digit products at a common place or a common set of places

Let $B$ be the positive denominator of $J$. Write
$$
 H=\log B+\log^+|J|_\infty,\qquad
             N=\lfloor\exp(c_0 G H/p)\rfloor
$$
for a sufficiently small fixed absolute $c_0>0$. We show that all $N^m$ products with exponents $0,\ldots,N-1$ are distinct modulo roots of unity. The nonzero toric two-torsion $t$ required for our chosen ratios is $a+b$. At every place we may choose a place of $F$ above it, or a complex embedding at infinity, realizing this $t$: the Galois action on nonzero two-torsion is transitive by absence of a rational two-isogeny. The choice of place then works simultaneously for **all** polarizations. The changes of multiplicity basis act on the multiplicity coordinate alone.

If $\log^+|J|_\infty\ge H/2$, choose such a complex embedding. The small logarithms in (2) of the swapped ratio theorem have first magnitude $<N^{-3}$ and successive magnitudes decrease by factors $<N^{-3}$, since $L\asymp H/p$ and $GL$ dominates $L+\log p$. Thus any nonzero integral combination with coefficients of absolute value $<N$ is nonzero by dominance of the first active term. Its absolute value is $o(1)$, so its exponential cannot be a root of unity, whose possible orders are bounded since $[F:\mathbf Q]\le12$.

Otherwise $\log B>H/2$. At each $q\mid B$ choose a place as above and put $h_q=-v_q(J)$. The initial valuations of $R_\lambda-1$ there are exactly $A_\lambda h_q/p$ by the swapped ratio theorem. They are greater than one. Suppose a nontrivial product is a root of unity with coefficients of absolute value $<N$. It must be one, since every factor is a principal unit and the possible torsion orders are prime to $q\ge2p-1$ for large $p$. Let $D$ be the smallest active depth and $c$ its nonzero coefficient. Then
$$
      v_q(R_\lambda^c-1)=D h_q/p+v_q(c)
$$
for this first term by the binomial expansion in residue characteristic $q$. This holds for the absolute valuation normalized by $v_q(q)=1$, also in the extension, since the input valuation exceeds $1/(q-1)$. The product of the other factors differs from one to valuation at least $(D+G)h_q/p$. Hence $v_q(c)\ge G h_q/p$ for **all** the poles, so $|c|\ge B^{G/p}>N$, a contradiction.

## 3. Packing and matching

The height on the subgroup in $F^\times/\mu(F)$ is half the weighted $\ell^1$ norm of the logarithms at all supporting places. This is a lattice in its real span by the $S$-unit theorem applied to the finite set of places in question. Nonzero lattice vectors have norm bounded below by an absolute constant by Northcott and the degree bound. By (1) all digit products have norm $\ll mNH$. Packing translates of a fixed small ball and writing $k$ for the rank gives
$$
                  N^m\le(1+C mNH)^k,\qquad k\ge(1-o(1))m .
$$
Indeed $\log(mH)=o(GH/p)$ uniformly for $H\gg p$.

Now take the matrix of finite valuations with columns the ratios and rows places of $F$ away from $2,p$. It has rank at least $k-35$, since the unit rank is at most 11 and at most 24 finite places were omitted. Its nonzero rows have finite support as a family. A nonsingular minor gives, by a nonzero term of the determinant, a matching of distinct columns to distinct places with nonzero entries. Retain at most one per rational prime, losing at most a factor 12. This proves the size assertion.

The unit statement of the swapped ratio theorem excludes all true poles. At the remaining primes the ratio is between two sections in the same Hodge line, integral in a primitive local basis after good reduction, with no denominator at $q\nmid 2p$. The unequal valuations force at least one vanishing even characteristic. By the geometric support and [the free stabilizer calculation](R2119-the-inertia-orbits-of-the-thirty-six-even-divisors.md) the only indecomposable possibility is a smooth hyperelliptic Jacobian with trivial decomposition group in $F$. These local facts only require potential good reduction at the specified prime. Finally a pure swap in the decomposition group inverts the ratio while preserving the valuation, impossible at a matched place. This completes the proof.
