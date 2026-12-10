# R1732 — The actual common Heegner trace gives the sharp elementary divisors of the points in every direction of the closed pencil

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-actual-common-heegner-trace-gives-the-sharp-elementary-divisors-of-the-points-in-every-direction-of-the-closed-pencil.md)。以下保留全部证明正文。

# The actual common Heegner trace gives the sharp elementary divisors of the points in every direction of the closed pencil

Use the rational normal pencil of [the common Kummer directions](../notes/2026-12-10-a-rational-normal-curve-of-actual-split-kummer-directions-in-one-bicyclic-field.md) for the coefficient-$225$ curve over $F=\mathbf Q(\sqrt{-11})$. Keep $p$, $k=\mathbf F_p$, $d=\dim_k S$ with $S=\operatorname{Sel}_p(E/\mathbf Q)$, $n=d-2>0$ and $D/F$ as there. Assume zero excess. Thus $h=d-1\le(p-1)/2$, and every intermediate field $B_s$ of degree $p$ in $D$ has its actual split trace of order $h-1=d-2$ on its single new point lattice. Write $G=\operatorname{Gal}(D/F)$ and $K_t=\operatorname{Gal}(D/B_t)$. Completions of finitely generated point groups are at $p$. The study prime has no $p$-torsion on $E(D)$: this remains true of the base residual representation in this $p$-extension.

Fix any one intermediate field $B_t$. Let $\sigma$ generate $K_t$, put $\lambda=\sigma-1$ and $\mathcal O=\mathbf Z_p[\zeta_p]$, with $\lambda$ acting as its uniformizer on
$$
           M=\ker\big(N_{D/B_t}:E(D)^\wedge\longrightarrow E(B_t)^\wedge\big).
$$
For each $s\ne t$, let $\mathcal O Q_s$ be the whole primitive norm-zero point lattice of $B_s/F$, included in $M$; $\sigma$ restricts to a generator on $B_s$. Their direct sum is denoted $U$. The closed pencil gives all rational nontrivial characters of $K_t$ in $E(D)$, so $M$ is a free $\mathcal O$-module of rank $p$ and $U$ has finite index in it. We prove
$$
                M/U\simeq\bigoplus_{j=1}^{p-d}\mathcal O/\lambda^j .
                                                                     \tag{1}
$$
A single specified point and its rotations generate this quotient. The reduction of the full lattice $M$ modulo $\lambda$, as a representation of $G/K_t$, has one Jordan block of size $p-d+1$ and $d-1$ blocks of size one. Its invariant subspace is precisely the restriction of the original **positive** Selmer space $S$ in the diagonal Kummer cohomology.

Write $\bar Y_t$ for the elliptic Weil–Châtelet image of the initial Kummer vector at $t$ and $\nu_t=\dim_k k\bar Y_t$. Then, for every $t$,
$$
 \ker\big(H^1(B_t,E)[p^\infty]\longrightarrow H^1(D,E)[p^\infty]\big)
           =\operatorname{res}_{B_t/F}\Sha(E/F)[p],\qquad
 \dim_k\ker=n-\nu_t .                                                 \tag{2}
$$
In particular this gives the full elliptic capitulation kernel, including finite classes. Put $R_D$ equal to the Heegner trace at the joint conductor down to $D$. The exact relative and absolute point norms are
$$
 \begin{split}
  N_{D/B_t}E(D)^\wedge
    &=pE(B_t)^\wedge+
       \mathbf Z_p[G/K_t]\,N_{D/B_t}R_D+E(\mathbf Q)^\wedge,\\
  N_{D/F}E(D)^\wedge&=p E(\mathbf Q)^\wedge+p^2E(F)^\wedge .
 \end{split}                                                         \tag{3}
$$
Consequently each of the two old rational point generators is an actual completed norm over every relative link. The primitive negative point generator over $F$ is never such a norm.

## The first reduction of the eigenlines

Choose a second rotation $T$ whose image generates $G/K_t$ and use the $p$ eigenvalues $\zeta_p^s$, $s\in k$, of $T$ over $\mathcal O$. Here $\sigma$ acts as $\zeta_p$. Normalizing a character by its value at $\sigma$ identifies these $p$ labels with the projective pencil minus $t$. Making $t$ the point at infinity changes the homogeneous coordinates of the rational normal curve by the invertible symmetric power of a change of basis. Under the Kummer injection for the relative norm kernel, the $p$ vectors $Q_s$ reduced in $M/\lambda M$ therefore have coordinates
$$
                   c_s(1,s,\ldots,s^{d-1})\quad(c_s\in k^\times)      \tag{4}
$$
in the restriction of $S$. Indeed all of the cyclic norm kernels become the same norm kernel over $B_t$, with the same diagonal $E[p]$. The quotient of two generator differences is a unit and scales the initial class by a nonzero residue. The change from the actual divided point to any chosen generator $Q_s$ has the same effect. Restriction on $H^1(F,E[p])$ is injective since $E[p](B_t)=0$. These observations identify (4) in a single vector space before any passage to elliptic Weil–Châtelet classes.

For $j\ge1$ let $D_j$ be the subspace of $k^p=U/\lambda U$ consisting of residue vectors $a$ such that some lift $\sum_s\tilde a_sQ_s$ belongs to $\lambda^j M$. Let $D_0=k^p$. Thus $D_j$ has dimension the number of invariant factors of $M/U$ of length at least $j$. Applying $(T-1)/\lambda$ to a lift sends $D_j$ into $D_{j-1}$ by coordinatewise multiplication of residues by $s$: on each $s$-coordinate its multiplier is $(\zeta_p^s-1)/(\zeta_p-1)\equiv s\bmod\lambda$. Since $D_j\subset D_{j-1}$, all vectors $(s^b a_s)_s$ for $0\le b<j$ belong to $D_1$. By (4) they satisfy
$$
                \sum_{s\in k} c_s a_s s^i=0,\qquad 0\le i\le d+j-2.
$$
The ordinary finite-field Vandermonde rank gives
$$
                \dim D_j\le\max(p-d-j+1,0).                           \tag{5}
$$
In particular, for $q=p-d$, one has $\lambda^q M\subset U$.

## A witness from the common physical point

Use the actual Heegner point at the product of all primes in the two disjoint conductor supports, traced to $D$. For a nonaxis quotient its further trace is the Heegner point traced to $B_s$ at exactly this conductor. For an axis one omits some conductor primes. For each omitted split prime $\ell=\mathfrak l\bar{\mathfrak l}$, the usual trace relation multiplies the native trace by $a_\ell-\operatorname{Fr}_{\mathfrak l}-\operatorname{Fr}_{\bar{\mathfrak l}}$, with the Frobenii in the remaining class field. The two blocks split in each other, and in any case the augmentation is $a_\ell-2\ne0\bmod p$ by the acyclic choice $\operatorname{Fr}_\ell=-1$ on $E[p]$. Degree factors in the fixed old normalization are $p$-units, and the two blocks are the same fields in this calculation. Thus, in every $B_s$, the projection $N_{D/B_s}R_D$ lies in its trace-zero point line and has order exactly $d-2$ with respect to a generator difference. Its absolute trace to $F$ vanishes by the base trace relation. These are precisely the simultaneous native trace and imprimitive Euler relations used in [the first split moment](../notes/2026-12-10-the-first-nonzero-split-moment-as-a-single-polynomial-on-all-tame-directions.md).

Set $v=(\sigma-1)R_D\in M$. On $M\otimes\mathbf Q_p$, $N_{D/B_s}$ is $p$ times the projector onto its $s$-eigenline. It sends $v$ to $(\sigma-1)N_{D/B_s}R_D$, of exact order $d-1$ at every $s$. Since $\operatorname{ord}_\lambda(p)=p-1$, we have
$$
                    \lambda^q v=\sum_s \tilde a_sQ_s\in U,
                    \qquad a_s=\tilde a_s\bmod\lambda\ne0
                           \quad\text{for all }s .                   \tag{6}
$$
This gives an actual full-support member of $D_q$. Applying the coordinate multipliers above gives $a,sa,\ldots,s^{q-j}a$ in $D_j$. These vectors are independent, because a polynomial of degree below $p$ vanishing on all of $k$ is zero and each $a_s$ is nonzero. Thus (5) is equality in every degree. This proves (1).

More explicitly the same residues show by successive lifting in the filtration that $M=U+\mathcal O[T]v$. In detail, for an element $x$ with $\lambda^j x\in U$, the residue of $\lambda^j x$ is a combination of $a,sa,\ldots,s^{q-j}a$. These residues are realized by the elements $\lambda^{q-j-b}(T-1)^b v$, $0\le b\le q-j$, after multiplying them by $\lambda^j$. Subtracting them leaves an element with denominator at most $\lambda^{j-1}$ in $U$. Descent on $j$ proves the generation assertion.

The moments in (5) for $D_q$ hold through degree $p-2$, so the $p$ entries $c_s a_s$ are all one common nonzero scalar. This follows either from Vandermonde rank or from $\sum_{s\in k}s^i=0$ for $0\le i<p-1$. In $M/\lambda M$, the value of $(T-1)^q v$ is the image of $(s^q a_s)_s$ under (4). Its last component is nonzero since $q+d-1=p-1$, and all its earlier components vanish. It is therefore the line $kY_t$ corresponding to the missing point at infinity. The next power vanishes, since $U$ maps to a fixed space. The single cyclic module on $v$ has length $q+1$ and meets the $d$-dimensional span of $U$ in precisely this last line. The generation assertion now gives the stated Jordan structure and identifies its full socle with $S$.

## From the lattice to the usual group and the norm

Cyclic inflation-restriction identifies the full elliptic kernel in (2) with $M/(\sigma-1)E(D)^\wedge$. The whole long cyclic span on $v$ dies in this quotient by its definition from $R_D$. The remaining generators come from the positive space $S$ in (4). The class in elliptic cohomology of the cyclic cocycle of a generator $Q_s$ is the image of the corresponding diagonal Kummer class. To see the identification, lift $Q_s$ by the generator difference in the split norm-kernel torus lattice on $E^p$ over $D$; the differences of coordinate primitives differ by $Q_s$ and the cocycle on a generator is $\pm Q_s$ modulo $(\sigma-1)E(D)^\wedge$. Equivalently both maps occur in the exact norm sequence and the Kummer square for its generator difference. Thus after restriction to $B_t$ these classes project exactly to the elliptic image of $\operatorname{res}_{B_t/F}S$. This image is $\operatorname{res}_{B_t/F}\Sha(E/F)[p]$, since the negative primary is zero and the old positive Kummer quotient has dimension $d-2$. The known single cyclic kernel over $F$ is $k\bar Y_t$, giving (2).

For precision on point norms, the subgroup $(\sigma-1)E(D)^\wedge/(\sigma-1)M$ is identified with $N_{D/B_t}E(D)^\wedge/pE(B_t)^\wedge$. Indeed both are $E(D)^\wedge/(M+E(B_t)^\wedge)$. Under the relative Kummer injection, the image of $(\sigma-1)Q$ agrees up to the fixed sign with the elliptic Kummer of $N_{D/B_t}Q$. One direct check uses a $p$-division point $A$ of $NQ$: the element $Q-\operatorname{diag}A$ in the split norm kernel has generator difference $(\sigma-1)Q$, and its Kummer cocycle is minus the diagonal Kummer of $NQ$. This also gives the compatibility used in (2). The intersection of the norm subspace with $S$ is the old positive rational point space together with the line $kY_t$, because the only old elliptic classes killed over $B_t$ form $k\bar Y_t$. The latter line is already the top of the cyclic span on $v$. Hence the norm subspace modulo $p$ is generated by the orbit of $N_{D/B_t}R_D$ and the old positive rational points. This proves the first equality in (3).

For the second equality, the cyclic single-field norm $N_{B_t/F}E(B_t)^\wedge$ contains $p E(F)^\wedge$ and its image modulo $p$ is contained in the positive line $kY_t$ when $Y_t$ is a point, and is zero when its elliptic image is nonzero. Indeed the cyclic norm image modulo $p$ identifies by the same Kummer square with the point portion of the single rank-one norm-kernel lattice modulo its generator difference. Now trace the first equality of (3) to $F$: the joint point has absolute trace zero, the old positive points acquire the factor $p$, and the remaining term is $p N_{B_t/F}E(B_t)^\wedge$. This gives exactly the asserted group. These formulas determine the relative norms on the full Mordell–Weil lattices. The possibility of a nonzero divisible group over $F$ is compatible with (2) for this one pencil.
