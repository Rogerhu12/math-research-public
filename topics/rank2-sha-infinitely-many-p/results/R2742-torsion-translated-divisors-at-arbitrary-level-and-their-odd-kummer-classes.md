# R2742 — Torsion-translated divisors at arbitrary level and their odd Kummer classes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-torsion-translated-divisors-at-arbitrary-level-and-their-odd-kummer-classes.md)。以下保留全部证明正文。

# Torsion-translated divisors at arbitrary level and their odd Kummer classes

For $389.\mathrm a1$ every rational function on any power of the curve whose divisor consists of torsion translates of abelian subvarieties has zero odd part on torsion-point evaluation modulo odd prime powers. This holds even for functions with coefficients in the full abelian closure of $\mathbb Q$. For arbitrary non-CM $E/\mathbb Q$ we give a finite-level generation theorem for such odd functions over $\mathbb Q$. For the rank-three curve with rational six-torsion in R2738, all rational torsion marks together admit a stronger residue and disjointness theorem on $p\equiv5\bmod6$.

## The rank-two curve of conductor 389 over the entire abelian closure

The adelic image $H$ for $389.\mathrm a1$ has index two and level $778$, as recorded in the LMFDB curve's Galois representation data. Its discriminant is $389$. The mod-two permutation sign of the three nonzero two-torsion points cuts out $\mathbb Q(\sqrt{389})$. The same quadratic character is $(\det/389)$ by the Weil pairing and the quadratic subfield of the 389th cyclotomic field. Hence $H$ is exactly the index-two group
$$
 H=\{h:\operatorname{sgn}(h\bmod2)=(\det h/389)\}.
$$
Here the right member of the defining condition denotes the Legendre symbol. Choose an adelic unit $u$ which is a nonsquare modulo 389. Both matrices
$$
 A=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
 \qquad B=\begin{pmatrix}0&1\\-u&0\end{pmatrix}
$$
belong to $H$: $389\equiv1\bmod4$, and the second matrix is a transposition modulo two of determinant $u$. As $AB=-BA$, their commutator is $-I$. Lifting $A,B$ to absolute Galois elements and taking their commutator therefore produces one $\sigma\in G_{\mathbb Q^{\rm ab}}$ acting by inversion on every torsion point of $E$ at once.

Let $f$ be a nonzero rational function on $E^a$ over $\mathbb Q^{\rm ab}$ with all irreducible geometric components of its divisor torsion translates of abelian subvarieties. Every abelian subvariety of $E^a$ is defined over $\mathbb Q$: by complete reducibility it is the image of some $E^b$ and the coordinates of a homomorphism from $E^b$ to $E^a$ are integral linear forms since $\operatorname{End}_{\overline{\mathbb Q}}E=\mathbb Z$. Thus on each such translated divisor $\sigma$ acts by simultaneous inversion. Since $\sigma$ fixes $f$, the divisor of $f(-X)/f(X)$ vanishes. This ratio is constant on the proper variety $E^a$, and applying inversion twice shows that the constant is $\pm1$. At every torsion tuple where evaluation is defined and nonzero,
$$
 f(-v)=\pm f(v).
$$
The sign is an odd prime power in $\mathbb Q^\times$ for every odd prime power. Consequently $\sigma$ acts trivially on every resulting multiplicative Kummer class modulo $p^m$; it also fixes $\mu_{p^m}$. No Galois-equivariant quotient of the corresponding Kummer Galois group can carry the action of $\sigma$ as $-I$ on $E[p^m]$ (or on a nonzero odd-order subquotient of that representation). In particular allowing arbitrary old cyclotomic coefficients, arbitrary powers $E^a$, or torsion levels containing the study prime gives the same exclusion. This statement concerns rational functions with the specified divisor support.

## Finite-level generation over $\mathbb Q$ for an arbitrary non-CM curve

Fix a non-CM curve $E/\mathbb Q$, and choose a positive integer $M$ such that the adelic Galois image contains the kernel of reduction modulo $M$. We may increase $M$ to make it even. There is a finite list of functions $f_j\in\mathbb Q(E)^\times$, normalized at $O$ and supported on $E[M]$ in their divisors, with the following property. For every $a$ and every $F\in\mathbb Q(E^a)^\times$ whose divisor is supported on arbitrary torsion translates of codimension-one abelian subvarieties, one has
$$
 \left(F(X)/F(-X)\right)^M
     =c\prod_i f_{j_i}\bigl(L_i(X)\bigr)^{e_i},
 \qquad c\in\mathbb Q^\times,\quad e_i\in\mathbb Z,
$$
where the $L_i$ are integer linear forms in the elliptic-curve group law. Only the list $f_j$ and the exponent $M$ are fixed. In particular for $p\nmid 2M$ all odd parts of well-defined, nonzero evaluations on $E[p^m]^a$ are generated, modulo constants and $p^m$th powers, by evaluations of these fixed one-variable functions on $E[p^m]$. At these evaluation points the right side is defined: the divisors of all $f_j$ avoid $O$ and all other points of $p$-power order. Possible zeros or poles of $F$ itself are excluded from its evaluation statement.

To prove the assertion, first consider the integral group of $\mathbb Q$-rational divisors supported on torsion points on $E$. It is generated, under pullback by multiplication maps, by the orbit divisors of points of $E[M]$. For clarity, let $P$ have exact order $n$, put $d=(n,M)$, $b=n/d$, and $P_0=bP$. The orbit of $P$ consists precisely of the points of exact order $n$ whose $b$-multiple is in the orbit $\mathcal O$ of $P_0$. For each prime dividing both $d$ and $b$ this follows from transitivity of the matrices congruent to $I$ modulo the corresponding power of the prime in $M$ on all lifts of a fixed primitive vector. Indeed for a vector primitive modulo the prime a congruence matrix can prescribe an arbitrary correction divisible by that power of the prime. For primes dividing $n$ but not $M$ the full local linear group is transitive on the primitive vectors. At the remaining primes the lift is fixed. All these corrections can be made independently within the principal congruence subgroup. Moving first by an element of the global image accounts for the full orbit of $P_0$.

In $[b]^*[\mathcal O]$ exact order is automatic at primes dividing $d$, and must be imposed at the primes dividing $n$ but not $M$. Let $D$ be the squarefree product of the latter primes. Inclusion-exclusion gives the orbit divisor of $P$ as
$$
 \sum_{j\mid D}\mu(j)[b/j]^* [j^{-1}\mathcal O].
$$
Here $j^{-1}$ acts on $E[d]$. Indeed omission of the top layer at every prime dividing $j$ means that $(b/j)X$ is in $E[d]$ and solves $j (b/j)X=bX\in\mathcal O$. This proves the generation statement on $E$ without a uniformity assumption on $n$.

Choose one $f_j$ for every orbit divisor $D_j$ on $E[M]$, with divisor $M(D_j-[-1]^*D_j)$. This is principal, since the divisor is degree zero and its sum lies in $E[M]$. It avoids $O$, and normalization $f_j(O)=1$ gives a rational function over $\mathbb Q$. In $E^a$, every geometric codimension-one abelian subvariety is the kernel of a primitive integer linear form; this follows from the integer description of the homomorphisms, or by extending the primitive normal vector to an integral basis. Group the divisor of $F$ by this primitive normal direction, chosen up to sign. Each group is the pullback of a rational torsion-supported divisor on $E$. Antisymmetrize each group, multiply by $M$, and use the one-variable orbit formula. The divisors of the two sides of the asserted identity agree, proving the constant-factor assertion. In the Kummer application constants fixed by Galois have zero scalar-odd part.

## All rational torsion marks on the rank-three curve

Now take the non-CM Eroshkin curve from R2738, with $E(\mathbb Q)_{\mathrm{tors}}=\langle S\rangle$ of order six. Use the two functions $g_S,g_{2S}$ normalized at $O$ as in that note, and let $U^{\rm joint}$ be the joint span of all their values at $E[p]$ modulo $p$th powers. Write $M_k$ for the weight-$k$ principal series in $\mathbb F_p[E[p]-\{0\}]$.

For all sufficiently large $p\equiv5\bmod6$ the natural map
$$
 M_1\oplus M_1\longrightarrow U^{\rm joint}_1
$$
is an isomorphism. For every sufficiently large $p$ the same holds at $k=p-d$ for every even $2\le d\le(\log p)/(8\log\log p)$.

Indeed, at a split Tate place with $A$ of order $l=3,6$ on component $s/l\in(0,1/2)$, the normalized first-weight projection at a vector of component coordinate one is proportional to
$$
 (l-2s)(p-1)-l\,\#\{j:sp/l<j<(1-s/l)p\}.
$$
The omitted factor is the nonzero Tate index divided by $p-1$. The expression is $-2(l-2s)$ at $p\equiv-1\bmod l$ and zero at $p\equiv1\bmod l$. Replacing $A$ by $-A$ changes its sign. At the two fixed places of R2738 the components of $S$ have orders six and three respectively. Thus at $p\equiv5\bmod6$ the ratios of the two columns $(g_S,g_{2S})$ are $4$ and $-2$. For $k=p-d$ the same ratio calculation instead gives $2(1+2^{-d})$ and $-2$ by the Bernoulli sums of R2738. In each indicated range the valuation matrix is invertible modulo $p$.

If the displayed map in weight $k$ has a nonzero kernel, it contains a simple submodule. By R2730 the unique simple submodule in either summand is $\operatorname{Sym}^{p-1-k}V^*$, absolutely irreducible for $V=E[p]$. The simple submodule in the kernel therefore lies on a diagonal with some fixed nonzero coefficient vector $(b_1,b_2)$. The copy of $M_k$ on that diagonal has image either zero or $\operatorname{Sym}^k V$. The first possibility contradicts the invertible valuation matrix. The second would give a global $W=(\operatorname{Sym}^k V)^*(1)$-class by Kummer duality. At both fixed split Tate places $q$ its localization is zero for large $p$ in the given ranges: as in R2734 the two Frobenius invariants are tested by $q-1$ and $q^k-1$; for the growing range $q^{d-1}-1<p$ eventually since $q$ is fixed. This contradicts the nonzero valuation in at least one row. Hence the two principal series are independent in the actual unit radical module.

On $p\equiv5\bmod6$ it follows that the entire joint Kummer field is linearly disjoint, over $\mathbb Q(E[p])$, from the field cut out by all usual $\operatorname{Sel}_p(E/\mathbb Q)$ classes over the same base. The proof is that of R2738, since $\operatorname{Hom}_G(V,M_1^{\oplus2})=0$. This also holds if one adjoins the evaluations at all $p$-torsion tuples of all rational functions as in the finite-generation theorem **with rational translating points**. Indeed every antisymmetric divisor on the six rational points is an integral combination of $[S]-[-S]$ and $[2S]-[-2S]$. Multiplication by six realizes it as a combination of the divisors of $g_S,g_{2S}$. The factorization by normal directions then puts every odd evaluation in $U^{\rm joint}$. The even eigenspaces cannot supply a natural quotient of the Kummer Galois group either. Arbitrary geometric translating points on this rank-three curve satisfy the separate finite-level theorem above.

These exclusions apply to units with torsion-translated divisor support. They leave open the use of nontorsion divisors and of higher cohomology classes, as well as the original finiteness problem.

## Sources

- LMFDB, $389.\mathrm a1$, adelic level, index and discriminant. <https://www.lmfdb.org/EllipticCurve/Q/389/a/1>
- J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, for adelic openness. <https://doi.org/10.1007/BF01405086>
- A. Dujella, J. C. Peral and P. Tadić, *Elliptic curves with torsion group $\mathbb Z/6\mathbb Z$*, §5, for the fixed rank-three specialization. <https://arxiv.org/abs/1503.03667>
- R2730, R2734, and R2738 give the residual principal series, the one-mark Tate valuation, and the two absolute residue rows.
