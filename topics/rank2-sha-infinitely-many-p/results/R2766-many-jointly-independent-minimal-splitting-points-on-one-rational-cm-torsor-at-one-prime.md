# R2766 — Many jointly independent minimal splitting points on one rational CM torsor at one prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-many-jointly-independent-minimal-splitting-points-on-one-rational-cm-torsor-at-one-prime.md)。以下保留全部证明正文。

# Many jointly independent minimal splitting points on one rational CM torsor at one prime

Fix a CM elliptic curve $E/\mathbf Q$ of rational rank at least two. Use a fixed finite Galois extension $K/\mathbf Q$ containing its CM field $k_0$, with all endomorphisms defined and everywhere good reduction. Let $K^{\rm sol}$ be the maximal solvable extension of $K$. Outside the zero-density set of projective primes and the finite exceptions in R2762, let $\alpha\in\Sha(E/\mathbf Q)$ be any given class of exact period $p$. Write $\pi:X\to E$ for any given $p$-covering representing its lift, after restriction to $K$.

**Theorem.** For each $\eta>0$ and every sufficiently large such $p$, this one covering has $\gg_{E,K,\eta}p^{3/2-\eta}$ closed points $R_A$ of degree exactly $p$ over $K$ whose normal closures over $K^{\rm sol}$ are jointly linearly disjoint, with groups $A_p$. Every point is obtained by applying the small-section construction in a specified translate of the covering line bundle. Its displacement from its specified Mordell–Weil label has absolute height $O_{E,K}(p\log p)$. If one requires the image $\pi(R_A)$ itself to have absolute height $O_{E,K}(p\log p)$, one can still take $\gg_{E,K}p\log p$ such jointly independent fields.

For each fixed integer $r\ge2$ there is a fixed multiquadratic extension $K_r/K$ over which the same construction gives $\gg_r p^{r-1}$ jointly independent $A_p$ normal closures over the **same** $K^{\rm sol}$, with $[K(R_A):K]\le[K_r:K]p$ and $\hat h(\pi(R_A))=O_r(p\log p)$. The constants are uniform in the original rational class. We use $r$ in subscripts here with the fixed curve and initial field understood.

## Varying the actual line bundle

Let $L\in\operatorname{Pic}^p(X)$ be the line bundle attached to $\pi$, so $\pi(R)=[pR-L]$. For $A\in E(K)$ the line bundle $L+A$ gives the covering $\pi-A$. R2750 applied to this system supplies a degree-$p$ point $R_A$, with
$$
D_A=\sum_{\sigma}(\sigma R_A)\sim L+A,\qquad
\hat h(\pi(R_A)-A)\le\tfrac14 p\log p+C_{E,K}p. \tag{1}
$$
Both conclusions are uniform in the label. In particular each such orbit has the R2750 pair-height bound, which is independent of the covering translation. R2762 gives $G_A=\operatorname{Gal}(M_A/K)\in\{A_p,S_p\}$, where $M_A$ is the normal closure of $K(R_A)$.

Two independent points $P_1,P_2\in E(\mathbf Q)$ are linearly independent over $k_0$ modulo torsion. Indeed a $k_0$-linear relation and its complex conjugate give a rational relation among $P_1,P_2$ for the real coefficients and another for the imaginary coefficients. Fix an integral basis of the CM order $\mathcal O$. Take as labels the points in $\mathcal OP_1+\mathcal OP_2$ whose four integer coefficients lie in $[-T,T]$. All these labels are distinct, and the heights of their pairwise differences are $O_{E,K}(T^2)$.

### A common normal closure forces the labels to lie on one line

For $p\ge7$ all degree-$p$ point stabilizers in each of $A_p,S_p$ are conjugate. For example their coset representations give automorphisms of the natural group, which for these degrees are induced by conjugation in $S_p$. The two images of an $A_p$ point stabilizer under conjugation in $S_p$ are still conjugate in $A_p$, since $A_p$ is transitive on its natural points. Thus when several of the $M_A$ agree we can choose representatives of their orbits lying in the same degree-$p$ subfield $L_0/K$.

For two such labels define $Q_{AB}=R_A-R_B\in E(L_0)$. The divisor classes in (1) give the exact trace
$$
\operatorname{Tr}_{L_0/K}(Q_{AB})=A-B. \tag{2}
$$
The field trace here is the sum in the group law on $E$ and is independent of the matching choices allowed above. Since $pQ_{AB}=\pi(R_A)-\pi(R_B)$, the norm $\sqrt{\hat h}$ and (1) give
$$
\hat h(Q_{AB})\ll_{E,K}\frac{\log p}{p}+\frac{T^2}{p^2}. \tag{3}
$$

If $A,B,C$ have independent differences $B-A,C-A$ over $k_0$, (2) shows that $Q_{BA},Q_{CA}$ are $k_0$-independent modulo torsion. The pair is defined over $L_0$, of degree $p$ itself. Carrizosa's theorem on $E^2$ therefore bounds the sum of their heights below by $c_{E,K,\delta}p^{-1/2-\delta}$ for every fixed $\delta>0$, as in R2758. For $T\le p^{3/4-\epsilon}$ with fixed $\epsilon>0$, (3) is smaller than that lower bound at all sufficiently large $p$, by choosing $0<\delta<\min(2\epsilon,1/2)$. Hence all labels giving a fixed $M_A$ are contained in a single affine $k_0$-line.

There are $\gg T^4$ labels. Each affine $k_0$-line meets the box in $O(T^2)$ labels: projection to either of its two nonconstant CM coordinates is injective and each coordinate takes $O(T^2)$ possible values. At least $\gg T^2$ normal fields are therefore distinct. Taking $T$ of order $p^{3/4-\epsilon}$ proves the first count with $\epsilon$ sufficiently small in terms of $\eta$. Taking $T$ of order $\sqrt{p\log p}$ instead makes $\hat h(A)=O(p\log p)$, so (1) gives the same bound for $\hat h(\pi(R_A))$ and yields $\gg p\log p$ fields.

### Independence after all solvable extensions

For each field $M_A$, base change to $K^{\rm sol}$ leaves Galois group $A_p$ (the perfect part of $S_p$ or $A_p$). We verify that distinct $M_A$ in the count give distinct simple extensions even after this base change. For distinct $M_1,M_2$ the intersection is a common Galois quotient field, hence is trivial or quadratic. Indeed all proper nontrivial quotients of $A_p,S_p$ are solvable and $S_p$ has no $A_p$ quotient. Goursat's description, or the Galois correspondence for a compositum, now shows that $\operatorname{Gal}(M_1M_2/K)$ contains $A_p\times A_p$: it is the fiber product over the common quotient. The maximal solvable quotient kills both perfect factors and the remaining quotient is solvable. Thus the two $A_p$ extensions are linearly disjoint over $K^{\rm sol}$.

For any finite list pairwise independence implies joint independence here. Inductively a surjection from a product of nonabelian simple groups to another copy of $A_p$ factors through one coordinate, because the coordinate images commute and are normal. Any nontrivial common quotient with the next field would thus contradict pairwise independence. In particular every selected point still has degree $p$ over $K^{\rm sol}$.

## Arbitrary fixed powers from fixed quadratic points

For each fixed $r$ we can arrange $r$ independent CM directions on $E$ over a fixed multiquadratic extension $K_r/K$ which is also Galois over $\mathbf Q$. On a rational model $y^2=f(x)$ choose successive integers $a_i$ such that $f(a_i)$ has valuation one at a new odd prime of good reduction unramified in the compositum of $K$ and the quadratic fields already chosen. There are infinitely many possible new primes with a simple root of $f$ modulo the prime, for example by Chebotarev in its splitting field. A lift of that residue class modulo the square of the prime gives valuation exactly one. We may take $a_i$ arbitrarily large in this progression; the points $(a_i,\sqrt{f(a_i)})$ are then non-torsion since their $x$ heights are unbounded and torsion $x$ heights on the fixed curve are bounded. The resulting quadratic characters are independent over $K$. Their independent sign changes, which fix all endomorphisms, show that the selected points are linearly independent over $k_0$ modulo torsion. All these choices precede the choice of the study prime.

Apply (1)–(3) over $K_r$, omitting primes dividing the fixed extension degree. The original class comes from $\mathbf Q$, so R2762 still applies to both splitting types. Use a box of $2r$ integer coefficients of size $T=\lfloor\sqrt p\rfloor$. Every label and every resulting genuine image $\pi(R_A)$ has height $O_r(p\log p)$. A single affine CM line meets the box in $O(T^2)$ points by projection to any nonconstant coordinate. The number of jointly independent normal closures is therefore $\gg_r T^{2r-2}\gg_r p^{r-1}$. Because $K_r/K$ is solvable Galois, $K_r^{\rm sol}=K^{\rm sol}$. Indeed the compositum of the finitely many $K$-conjugates of any solvable Galois extension of $K_r$ has solvable Galois group over $K$. Finally a degree-$p$ point over $K_r$ has degree at most $p[K_r:K]$ over $K$.

One can state the fixed-power consequence without choosing a power in advance. As $p$ tends to infinity outside the same zero-density set through primes admitting the original class, there are families of independent $A_p$ normal closures over $K^{\rm sol}$ whose cardinalities exceed every fixed power of $p$, coming from genuine points of degree at most $p^{1+o(1)}$ over $K$ and image height at most $p^{1+o(1)}$. To see this, let $r$ increase in sufficiently slow integer steps. For each fixed $r$ choose a threshold at which the constants in the degree, height and cardinality estimates are absorbed respectively in $p^{1/r},p^{1/r},p$, as well as satisfying all prior thresholds. No bound uniform in the dimension of a varying CM abelian variety is required; the only relative Lehmer application here has dimension two.

This constructs many different small point orbits on one covering with an independence assertion between them. Their existence by itself does not bound the number of primes admitting a nonzero usual class.

## Sources

- [R2750, small minimum-degree points in each prescribed linear system](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md).
- [R2758, relative Lehmer on fixed powers and the prime-degree normal closure groups](../notes/2026-12-12-superpolynomial-normal-degrees-and-alternating-groups-for-small-splitting-points-of-cm-torsors.md).
- [R2762, the ordinary and supersingular cases for original rational classes](../notes/2026-12-12-both-cm-components-of-rational-usual-classes-and-almost-quadratic-heights-in-solvable-splitting-fields.md).
- M. Carrizosa, [*Petits points et multiplication complexe*](https://doi.org/10.1093/imrn/rnp042), IMRN **2009**, 3016–3097.
