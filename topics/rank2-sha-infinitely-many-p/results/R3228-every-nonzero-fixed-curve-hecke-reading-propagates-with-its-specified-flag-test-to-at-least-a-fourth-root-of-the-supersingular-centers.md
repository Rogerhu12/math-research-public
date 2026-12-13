# R3228 — Every nonzero fixed-curve Hecke reading propagates with its specified flag test to at least a fourth root of the supersingular centers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-nonzero-fixed-curve-hecke-reading-propagates-with-its-specified-flag-test-to-at-least-a-fourth-root-of-the-supersingular-centers.md)。以下保留全部证明正文。

# Every nonzero fixed-curve Hecke reading propagates with its specified flag test to at least a fourth root of the supersingular centers

Use the fixed principal old marking $M$, the maximal-order CM center $x$, the auxiliary inert reduction $q$, and the quaternionic centralizer of discriminant $10q$ in the [six-return calculation](../notes/2026-12-13-six-actual-supersingular-returns-on-the-fixed-quaternionic-curve-give-a-nonzero-original-angular-digit-at-every-depth.md). Fix one good prime $\ell$ split in $K=\mathbf Q(\sqrt{-3})$, with $\ell\equiv1\bmod M$. This is independent of $q$ and of the sufficiently large study prime $p$. Put any projective $p^b$-flags on the centers, for any $b$. An $\ell$-isogeny transports those flags bijectively; its dual transports them back, since the composite is multiplication by $\ell$. The congruence at $M$ makes the same reversal preserve the old frame.

Suppose $F$ is a reading on the flagged supersingular set satisfying the $T_\ell$ eigenrelation with any scalar in any coefficient ring, or with an endomorphism of its abelian coefficient group. In the latter version take the specified flag coefficients to commute with that endomorphism. Constants on each flag set may be removed. Let $L$ be any one linear flag test giving $F(x)(L)\ne0$, with total coefficient zero when working modulo constants. Then at least
$$
                             c_\ell q^{1/4}                              \tag{1}
$$
distinct supersingular **centers** have nonzero reading for that same test transported along the specified paths. All these paths start at $x$, use nonhorizontal first edges, and have length at most $\tfrac12\log_\ell q+O(1)$. The constant in (1) does not depend on the study prime, flag depth, auxiliary prime, or coefficient characteristic. The assertion applies to actual finite-group readings of the fixed map to $E_{225}$: coprime $p^b$- and $\ell$-isogenies commute in the Hecke correspondence, and the fixed elliptic map satisfies the eigenrelation on divisor differences. Any additive constant cancels in a zero-total flag reading. In particular the test can single out a specified angular coefficient. It is transported geometrically, including its change of frame.

Thus retaining a nonzero flag reading at the CM center and making all other centers zero cannot give an eigenreading of the fixed elliptic map. Even support of size $o(q^{1/4})$ cannot do this for a fixed old level. There is a projector onto one center in the space of **all** flag functions. This support theorem shows precisely why it does not in general supply a localization preserving the eigenrelations of the original map. It concerns support on the full supersingular set; a cancellation on just one different weighted Hecke relation is a separate issue.

## A cone with no identifications

Use the split $\ell$-isogeny tree at the old CM center. Its apartment for $K_\ell^\times$ has two of the $\ell+1$ directions at the root. Take all vertices whose first step is outside this apartment, together with the root. Every such vertex has the root as its nearest apartment vertex. Let $R$ be the largest integer with $\ell^{2R}<10q/3$. The projection of this truncated cone to **marked** supersingular centers is injective, as follows.

Write $f_v$ for the cyclic Morita isogeny from the root to a vertex $v$ at depth $r\le R$. Suppose the targets of $f_v$ and $f_w$, $w$ at depth $r'\le R$, are isomorphic as old-marked QM centers, by an isomorphism $i$. Then
$$
                            f_w^\vee i f_v
$$
is an integral QM endomorphism of the unmarked root of reduced norm $\ell^{r+r'}$. The dual is understood in the cyclic Hecke correspondence, with composite $[\ell^{r'}]$. By the integral centralizer formula in the six-return calculation, every endomorphism of reduced norm $<10q/3$ is in $K$. Put $z=\ell^{-r'}f_w^\vee i f_v\in K^\times$. In the local tree the corresponding action of $z$ sends $v$ to $w$: the rational identifications of the source with the two target lattices are the respective isogenies. At $\ell$ a split torus element preserves its apartment and commutes with nearest-vertex projection. Since $v$ and $w$ both project to the root, $z$ fixes the root of that apartment. Its valuations at the two primes of $K$ over $\ell$ are equal. This reasoning includes the root itself if one of the depths is zero.

The integral element $f_w^\vee i f_v$ has no prime divisors away from $\ell$, by its reduced norm. Equal $\ell$-valuations at the two primes therefore make it a rational power of $\ell$ times a unit of $\mathcal O_K$. Since both endpoints are old-marked and $\ell\equiv1\bmod M$, this unit acts trivially on the full old mark. Our fixed full level excludes all units except one. Hence $z$ is a rational scalar and acts identically on the projective tree. This proves $v=w$. In particular each off-apartment vertex at positive depth below $R$ has exactly one inward and $\ell$ distinct outward neighbors, with no further incident edges beyond these in the full $\ell+1$ Hecke sum. At the root there are $\ell-1$ different off-apartment children.

## Propagation with a fixed test

At each vertex in the cone choose $L_v$ by transporting $L$ along its unique tree path. For any two adjacent off-apartment vertices these tests correspond under the edge and its reverse. At every such vertex strictly inside the cone radius the scalar values $y_v=F(v)(L_v)$ consequently satisfy the full Hecke relation
$$
                     \sum_{w\sim v} y_w=a_\ell y_v .
$$
The same formula with a coefficient-group endomorphism in place of $a_\ell$ has the identical consequence at $y_v=0$. Suppose $y_u\ne0$. For every outward child $v$ of $u$, either $y_v\ne0$, or $y_v=0$ and at least one of its outward children has nonzero reading. Otherwise the Hecke sum at $v$ would have its unique nonzero term $y_u$. This requires no division, and works also over rings of nonzero characteristic and with torsion values.

Starting at the root, its $\ell-1$ outward cones each yield one nonzero vertex within the next two levels. Each chosen active vertex in turn yields one in each of its $\ell$ separate forward cones within two further levels. The resulting vertices at every stage form an antichain, hence are distinct even before using the geometric injectivity. After $\lfloor R/2\rfloor$ stages the number is at least $(\ell-1)\ell^{\lfloor R/2\rfloor-1}$, which proves (1), after a harmless adjustment for small $q$. These paths lift from the original characteristic-zero CM center: all the isogenies involved have degree prime to $q$, and their cyclic subgroups lift with the fixed prime-to-$q$ torsion. A path leaving the horizontal apartment first and never backtracking is the standard descending split-CM path of conductor $\ell^r$ at depth $r$.

Already at the first neighbor, choose one off-apartment edge from $x$ to $v$. For large $q$ it is the only edge from $v$ back to $x$. If one sets all the other centers of $F$ to zero while preserving its flag vector at $x$, the Hecke sum at $v$ on its transported test is $y_x\ne0$ and its purported eigenvalue multiple is zero. The quantitative assertion allows changes on many other centers, and still forces (1). It does not identify those nonzero centers with the nonreturning endpoints of the variable-norm Hecke correspondence used in the six-return calculation.
