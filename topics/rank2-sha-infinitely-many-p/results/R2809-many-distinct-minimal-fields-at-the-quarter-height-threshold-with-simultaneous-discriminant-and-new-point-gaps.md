# R2809 — Many distinct minimal fields at the quarter-height threshold with simultaneous discriminant and new-point gaps

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-many-distinct-minimal-fields-at-the-quarter-height-threshold-with-simultaneous-discriminant-and-new-point-gaps.md)。以下保留全部证明正文。

# Many distinct minimal fields at the quarter-height threshold with simultaneous discriminant and new-point gaps

Fix a CM elliptic curve $E/\mathbf Q$ and an exponent bound $a_0$. Put $n=p^a$ with $1\le a\le a_0$ and $p$ sufficiently large. Fix one rational usual class of **exact** order $n$, and any one prescribed $n$-covering $\pi:X\to E$ representing it. For $L\ge0$ put
$$
                  H=\tfrac14 n\log n+n L .
$$
For $C_E\le L\le (\log n)^2$, there are at least
$$
                   \exp\!\left((n-1)L-O_E(n)\right)                    \tag{1}
$$
distinct degree-$n$ fields $D=\mathbf Q(R)$ from points in this one linear system, with all of the following properties:
$$
 \begin{gathered}
 \widehat h(\pi R)\le H,\quad \operatorname{Tr}_{D/\mathbf Q}\pi R=0,
 \qquad \log|\operatorname{disc} D|\le n\log n+2nL+O_E(n),\\
 \widehat h(Q)\gg_{E,a_0,\epsilon} n^{-\epsilon}
             \quad (Q\in E(D)\setminus E(\mathbf Q),\ \epsilon>0).
 \end{gathered}                                                       \tag{2}
$$
The normal closures have group $A_n$ or $S_n$ and are jointly linearly disjoint $A_n$-extensions after the maximal solvable base change. In particular one can take exponentially many fields at $\tfrac14 n\log n+O_E(n)$ and root discriminant $O_E(n)$. At $L=(\log n)^2$ one obtains at least $B^{1/2-o(1)}$ fields of discriminant at most $B=\exp(2n(\log n)^2+n\log n+O_E(n))$, still with the new-point bound. These are uniform assertions conditional only on the specified class at the degree in question. The coefficient $1/4$ here comes from the section volume bound, with no optimality assertion for the least possible height.

The arbitrary-curve result [R2790](../notes/2026-12-12-exponentially-many-independent-minimal-point-fields-at-every-height-budget-on-one-elliptic-covering.md) uses a full short basis, with a cost $O_E(n\log n)$ in the logarithm of the count. Here a determinant alone suffices, as no cycle types need be imposed.

## Counting at the determinant bound and descending the count

Use a fixed finite Galois good-reduction field $K$ containing the CM field, $k=[K:\mathbf Q]$. Omit primes dividing $k$. The restricted period is $n$ and the prescribed linear system is rational by local solubility. Use a rational effective divisor in it with horizontal closure $\mathcal D$ on the good minimal model over $\mathcal O_K$. Retain the integral section lattice $\Lambda$, weighted $L^2$ unit body $T$ and fundamental domain $F$ of [R2750](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md). Write $H_0=\mathcal D^2_{\rm Ar}/(2k)$. The arithmetic Riemann–Roch and volume calculation before (5) there gives
$$
      \log\frac{\operatorname{vol}T}{\operatorname{vol}F}
              \ge kH_0-\tfrac14kn\log n-O_E(n).
$$
For every nonzero integral section of body norm at most $b$, its divisor is a single closed point $S$ of degree $n$ over $K$ by the period. By the self-intersection estimate (4) there, applied to that section, and the exact pair identity, one has
$$
                   0\le\widehat h(\pi S)\le H_0+n\log b .           \tag{3}
$$
Indeed the trace of its image vanishes in this linear system, so the sum of pair heights on the torsor is twice the common image height.

Choose a fixed integral $\mathbf Q$-basis $\beta_1,\ldots,\beta_k$ of $K$ (integral elements spanning $K$ suffice). The map on $\Lambda$ taking the $k$ traces of $\beta_i s$ is injective by nondegeneracy of the field trace. As in [R2774](../notes/2026-12-12-a-short-rational-basis-of-cm-covering-sections-and-small-symmetric-splitting-fields-with-prescribed-frobenius.md), each output lies in the invariant integral lattice, with norm at most $C$ times the input norm: $\mathcal D$ and the metrics are invariant, and the weighted norm sums all conjugate norms. Here $C\ge1$ is fixed. Take
$$
                    b=C^{-1}\exp((H-H_0)/n).
$$
By averaging translates of $\tfrac12 bT$ modulo $\Lambda$ and subtracting one point from all the points on a translate, the number of lattice points of $bT$ is at least
$$
      (b/2)^{kn}\frac{\operatorname{vol}T}{\operatorname{vol}F}
                  \ge \exp(k n L-O_E(n)).
$$
Injectivity into the product of the $k$ trace ranges therefore gives at least $\exp(nL-O_E(n))$ rational integral sections in $CbT$, including zero. The constant lower threshold on $L$ allows removal of zero. Every nonzero one satisfies (3) with $Cb$ in place of $b$, giving the claimed bound $H$. Every rational line of sections contributes at most $2\exp(H/n)$ nonzero lattice points in this body: a primitive element on the line has norm at least $\exp(-H_0/n)$ by (3). Dividing by this bound proves (1) for distinct divisors.

## Distinct fields and the gap

Each rational divisor is an orbit of exact degree $n$, also over $K$. Its centered height on the torsor is at most $H/n^2=n^{-1+o(1)}$. The two-slot result R2762 gives distinctness modulo torsion. Now [R2801](../notes/2026-12-13-independent-alternating-groups-on-almost-full-blocks-of-every-small-prime-power-cm-splitting-orbit.md) gives the full alternating subgroup over $K$ since $a$ is bounded. It follows over $\mathbf Q$ as well. The uniqueness assertion of [R2805](../notes/2026-12-13-a-height-gap-for-the-ordinary-points-of-every-small-alternating-splitting-field-and-rigidity-of-its-torsor.md) gives distinct normal closures for all the divisors, as $E(\mathbf Q)[n]=0$. Its height product gives the last bound of (2), by absorbing the logarithms in the exponent. For the disjointness, any pair of distinct normal closures has common quotient at most quadratic by simplicity and the normal subgroups of $S_n$. Hence after solvable base change their groups are still a product of two $A_n$'s. Joint independence follows by induction since a surjection of a product of nonabelian simple groups onto a simple factor factors through one coordinate.

## Discriminant and the same height

Here is the comparison for every orbit used above. Put $F'=KD$. Then $[F':K]=n$ and $[F':D]=k$. At a finite place of $K$ choose a local point of the torsor to identify it with the good elliptic model. After unramified local extension separating the residue embeddings, each field factor is totally ramified. For each factor all conjugates have the same reduction. Choose a lift of that reduction over the unramified base and a formal parameter at it after translation. The parameter of the given point generates the factor, since the convergent inverse of the formal parametrization recovers the point. The discriminant of the full ring of integers divides the discriminant of this integral element. The latter has valuation the ordered sum of valuations of the differences of its distinct conjugates. By the formal group law these are precisely the intersection valuations of the pairs, since formal subtraction is their parameter difference times a unit. Summing over factors only drops nonnegative cross terms. Discriminants commute with unramified base change on the local integer rings, so in the absolute normalization the finite pair energies dominate $k^{-1}\log N_{K/\mathbf Q}\mathfrak d_{F'/K}$.

At infinity the normalized archimedean pair energy is at least $-\tfrac12n\log n-O_E(n)$ by the Elkies bound used in [R2782](../notes/2026-12-12-quadratic-height-upper-and-lower-bounds-in-the-same-totally-split-minimal-point-fields.md). Since the global pair sum is $2\widehat h(\pi R)$, we obtain
$$
 \log|\operatorname{disc} D|
 \le k^{-1}\log|\operatorname{disc} F'|
 \le 2\widehat h(\pi R)+\tfrac12 n\log n+O_E(n).
$$
The first inequality and the fixed contribution of $K$ in the second are the two discriminant tower identities. Substitution gives (2).

These fields distinguish the existence of small representatives of the prescribed nonzero class from that of very small ordinary elliptic points in the same fields. The count alone gives no uniform upper bound on the periods occurring on the fixed curve.
