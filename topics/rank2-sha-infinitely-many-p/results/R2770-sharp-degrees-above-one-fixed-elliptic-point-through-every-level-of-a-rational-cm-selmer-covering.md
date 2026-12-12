# R2770 — Sharp degrees above one fixed elliptic point through every level of a rational CM Selmer covering

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-sharp-degrees-above-one-fixed-elliptic-point-through-every-level-of-a-rational-cm-selmer-covering.md)。以下保留全部证明正文。

# Sharp degrees above one fixed elliptic point through every level of a rational CM Selmer covering

Use the fixed rational CM elliptic curve $E/\mathbf Q$ and the fixed Galois good-reduction field $K$ of R2762. Let $p$ be a sufficiently large prime of either splitting type and $n=p^m$. Let $x_m$ be a specified $n$-Selmer lift of an original rational usual class of exact order $n$. Write $\pi_m:X_m\to E$ for the covering over $K$. We prove an exact tradeoff between the degree of a point on the covering and the degree of its image on the fixed elliptic curve.

**Theorem.** For each $t=p^a$ with $1\le a\le m$ there is $Y_a\in E(\overline K)$ satisfying
$$
[K(Y_a):K]=t,\qquad
0<\hat h(Y_a)\le \tfrac14t\log t+C_{E,K}t. \tag{1}
$$
There is a lift $R_m\in X_m$ of $Y_a$ of degree exactly $n^2/t$. More precisely, one can pick a degree-$t$ point $R_a$ on the reduction of the original covering to level $a$, with image $Y_a$, and **every** inverse image of $R_a$ in $X_m$ has this degree. If the coverings occur in a compatible tower, the very same point $Y_a$ of the very same field works for every $m\ge a$ for which the period is $p^m$. The preimages can be chosen compatibly.

Conversely, let $R\in X_m$ have degree $D$ whose prime-to-$p$ part is less than $p-1$. Put $e=[K(\pi_m(R)):K]$. Then
$$
v_p(D)\ \ge\ v_p(e)+2\max(0,m-v_p(e)). \tag{2}
$$
In particular for $e=t\le n$ a pure $p$-power the least allowed $p$-part of the point degree is $n^2/t$. The points of (1) attain it with no prime-to-$p$ factor. At the endpoint $t=1$ any rational target point $Y\in E(K)$, including a fixed non-torsion rational point if desired, has an irreducible full fiber of degree $n^2$.

## Fiber orbits and the lower bound

Let $B=K(Y)$ for $Y=\pi_m(R)$, and put $F=B(E_{\rm tors})$. The cocycle describing the fiber of $\pi_m$ above $Y$ has the same Weil–Châtelet image as the original torsor restricted to $B$, since it differs from the restricted $x_m$ by a Kummer class. With $u=\max(0,m-v_p([B:K]))$, restriction and corestriction give period at least $p^u$ over $B$. At a split prime one has both separate order bounds, one for each CM idempotent, because the initial rational class has exact period $n$ in both components over $K$ (R2762). The prime-to-$p$ part of $[B:K]$ divides that of $D$.

At an inert prime the residual representation stays irreducible over $B$, and the restriction of $H^1(B,E[n])$ to $F$ is injective, by R2754. The translation image over $F$ has order at least $p^{2u}$ and divisible by this power, by irreducibility on the nonzero top layer. At a split prime R2762 gives the same divisibility using the two individual components and the integral projectors supplied by the distinguishable residual characters. As $F$ contains all translations of the geometric fiber, its orbit on $R$ has size exactly the size of the translation image. Because $F/B$ is normal, this orbit size divides the $B$-degree of $R$. Thus $p^{2u}\mid D/e$, which proves (2).

For a $K$-rational target, $u=m$ and the degree of the entire fiber is $n^2$. Transitivity already holds over $K(E_{\rm tors})$, giving the endpoint statement.

## Pulling back a small point from a lower level

Put $k=p^{m-a}$. Push $x_m$ forward by $[k]:E[n]\to E[t]$. A geometric description uses the quotient by the translation subgroup $E[k]$:
$$
X_m\xrightarrow{f_{m,a}} X_a=X_m/E[k]\xrightarrow{\pi_a} E,
\qquad \pi_m=\pi_a f_{m,a}.
$$
The first arrow is a $k$-covering map of torsors, of degree $k^2$. The Weil–Châtelet image of $X_a$ is $k[X_m]$, of exact period $t$. It is still the restriction of a rational locally soluble class, and its index is $t$.

Apply R2750 to the degree-$t$ line bundle for $\pi_a$. This gives $R_a$ of degree $t$ whose image $Y_a$ has trace zero and the upper bound (1). All different $K$-conjugates of $R_a$ have non-torsion differences by R2762. Equality of two images under $\pi_a$ would give a torsion difference. Thus $K(Y_a)=K(R_a)$ and its degree is $t$. Similarly $Y_a$ cannot be torsion: if it were torsion all images would be torsion and all differences of the covering points would be torsion as well. This proves (1).

For an arbitrary $R_m$ in the fiber of $f_{m,a}$ over $R_a$, $K(R_m)$ contains $K(R_a)$ and $[K(R_m):K(R_a)]\le k^2$. To obtain equality directly even without an advance bound on the prime-to-$p$ part of $[K(R_m):K]$, use the lower-bound proof over $B=K(Y_a)$ of degree $t$, whose prime-to-$p$ part is one. That proof forces $k^2$ to divide $[K(R_m):B]$. Hence the degrees are exactly $k^2$ and $tk^2=n^2/t$, as asserted. Over $B(E_{\rm tors})$ the translation image on this $k$-fiber is precisely $E[k]$. In a compatible infinite tower the quotient maps are transitive on the successive fibers and surjective on their geometric points. Their inverse limit can be chosen over the fixed first point; all its images on $E$ equal $Y_a$.

## An upper bound at intermediate degrees without a divisibility assumption

There is also a uniform bound below the square-degree endpoint for every integer $d=kn<n^2$, $k\ge1$, even when $k$ does not divide $n$. There exists $R\in X_m$ of degree at most $d$ for which $Y=\pi_m(R)$ satisfies
$$
\hat h(Y)\le\frac{n^2}{4d}\log d+O_{E,K}(n^2/d). \tag{3}
$$
Furthermore no positive integer multiple of $Y$ is in $E(K)$. For example $d=n(n-1)$ gives a genuine representative of height $O_{E,K}(\log n)$ and degree strictly less than $n^2$.

Indeed let $L$ be the degree-$n$ line bundle for $\pi_m$. Apply the small-section inequality (4)–(5) in R2750 to $L^{\otimes k}$, of degree $d$. Its proof up to the self-intersection estimate uses only the positive degree and smooth proper model: take for initial horizontal divisor $k$ times the closure of any effective divisor representing $L$. On each good genus-one fiber a degree-$d$ line bundle has vanishing first cohomology, so the same integral section lattice and Riemann–Roch calculation apply. The output horizontal zero divisor $D'$ can now be reducible and nonreduced. List its $d$ geometric points $S_i$ with multiplicities. Pullback to a splitting field gives the corresponding sum of sections with those multiplicities; the self-intersection of every individual section is zero. Expanding the square gives exactly as before
$$
\sum_{i,j}\hat h(S_i-S_j)\le\tfrac12 d\log d+O_{E,K}(d).
$$
Repeated diagonals contribute zero. Since $D'\sim kL$ and $\pi_m(S_i)=[nS_i-L]$, the sum of all $\pi_m(S_i)$, including multiplicities, is zero. The variance identity now gives an average
$$
\frac1d\sum_i\hat h(\pi_m(S_i))
=\frac{n^2}{2d^2}\sum_{i,j}\hat h(S_i-S_j),
$$
which proves (3) for at least one constituent. In fact no constituent can have a positive multiple of its image in $E(K)$. Such an image would have torsion differences between all its conjugates, hence the underlying $S_i$ would also have torsion differences. Its closed-point degree would then be divisible by $n^2$ by R2762, whereas the entire divisor has degree $d<n^2$.

These upper bounds keep the underlying Selmer covering fixed. Formula (1) trades the point degree for a target of bounded height at a prescribed lower layer. At the least possible source degree one recovers the degree-$n$ upper bound in R2750.

## Sources

- [R2750, the small-section self-intersection bound and absolute point height](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md).
- [R2754, full translation images at inert primes](../notes/2026-12-12-the-square-degree-of-torsion-difference-orbits-and-relative-lehmer-bounds-for-minimal-splitting-points.md).
- [R2762, the separate full-order CM components at split primes](../notes/2026-12-12-both-cm-components-of-rational-usual-classes-and-almost-quadratic-heights-in-solvable-splitting-fields.md).
