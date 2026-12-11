# R1846 — One fixed lattice map for the full neighbor trace and its exact overlap at every index

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md)。以下保留全部证明正文。

# One fixed lattice map for the full neighbor trace and its exact overlap at every index

Take $a=120$, $N=24300$, $p,q$ sufficiently large distinct primes with
$$
              p\equiv q\equiv11\bmod120,\qquad q\equiv-1\bmod p .
$$
Both $(a/p)$ and $(a/q)$ equal $-1$ since $(2/11)=-1$, $(3/11)=(5/11)=1$. Use the weight-three sum with one logarithm, $G=\sum_{j\ge1}G_j X^j$ over $k=\overline{\mathbf F}_p$, with the same linear $J$, logarithm and odd character $\eta$ as in [the circle calculation](../notes/2026-12-11-circle-sums-separate-the-true-logarithms-after-summing-every-prime-vector-of-a-fixed-lattice.md). In this note we specify the weight in full below. The new feature of $a=120$ is that **one old marking functional per lattice** suffices at all the prime vectors. We get an exact transfer
$$
          G_{qu}+q\eta(q)G_{u/q}=\mathcal T(\mathcal B_q)_u
                              \qquad(u\ge1),                      \tag{1}
$$
taking a nonintegral index as zero. The matrix of $\mathcal T$ is independent of $p,q$. Its input consists of just one covector per fixed quaternary lattice. This keeps the entire original weighted sum, including all imprimitive vectors.

## 1. The fixed genus with the old primes in a

Retain $M_x,Q_M,B,e_x$ from (1) of [the prime shell calculation](../notes/2026-12-11-all-supersingular-markings-and-their-hecke-graph-as-prime-shells-of-one-fixed-quaternary-genus.md) with $a=120$. The determinant and fixed genus argument are unchanged. The old local form including at $2$ is
$$
                   pQ_M=-u^2-4Nvw+a n^2 ,
$$
where $u$ is the diagonal of the trace-zero matrix on the marked factor. At odd primes the factor $4$ is harmless. Use the shell $Q_M(e)=ap$ with $B(e,M)\subset2a\mathbf Z$ and at $2$ the following additional intrinsic condition. Put $D=\{b\in M_2:B(b,M_2)\subset16\mathbf Z_2\}$ and require
$$
              B(e,b)/16\equiv Q_M(b)/8\bmod2\qquad(b\in D).         \tag{2}
$$
In coordinates $D$ imposes $8\mid u$. For a shell vector $e$ its $n$ is odd by the norm equation modulo $16$. Since $4N/16$ is odd, (2) imposes exactly that $v,w$ be even.

Here is the local check of the inverse construction. At $3,5$, $u$ is divisible by the local prime $t$ and the norm equation gives $n^2\equiv p^2\bmod t$ since $t^2\mid N$ and $v_t(a)=1$. Choose the sum or difference with $e_x$ having norm of valuation one. Its polar functional is divisible by $t$ so reflection works. At $2$ first remove $u$ by an integral rotation of $-u^2+a n^2$. Write $s=u/(a n)\in\mathbf Z_2$, $c=(1-a s^2)^{-1/2}\in\mathbf Z_2^\times$. The map
$$
                   (u,n)\longmapsto c(u-a s n,n-su)
$$
is an integral isometry taking the first entry to zero. Denote the resulting odd entry by $n'$. Choose the sign with $v_2(p\pm n')=1$. The sum or difference with $e_x$ now has norm $2a(p\pm n')$ of valuation five and polar functional divisible by $32$, using the even $v,w$. This gives integral reflection. The argument at $p$ and all other primes is unchanged. The shell vectors are primitive by these local identifications. Thus the orientations and mass formula in the prime shell calculation apply with precisely (2) added. Denote this shell by $R_M(p)$.

Choose once per lattice a linear $\nu_M:M\to\mathbf Z/60$ with
$$
                        pQ_M(z)\equiv-\nu_M(z)^2\bmod120.           \tag{3}
$$
The square is well defined. Existence follows from the old local form, and the choices differ only by independent signs at $2,3,5$. At odd primes this is uniqueness up to sign for a nonzero linear form with given square. At $2$ the kernel modulo four consists exactly of vectors with square zero modulo eight, so two such surjections differ by a unit modulo four. The choice is fixed since $p\bmod120$ is fixed. At every shell vector the actual marking scalar on $P_e z$ satisfies (3), by the same formula in the model (1) at $x$. Choose the endpoints for that vector so this scalar equals $\nu_M$. All endpoint changes have their character factors canceled by their local Atkin–Lehner signs.

## 2. The finite row on neighbor directions

Let $X_M$ be the isotropic lines of $M/qM$. For each pair $\{\pm e\}$ choose a representative and one ternary orientation with the normalized endpoints. For $U\in C_e=\{P\in X_M:B(e,P)=0\}$ let $J_{e,U}(z)$ be the linear polynomial of the quotient at the line $U$, evaluated on the transported $P_e z$. Denote its coefficientwise $p$-th power on $M/pM$ by $J_{e,U}^{(p)}$. Define a covector at $P\in X_M$ by
$$
 \mathcal A_M(P)
  =16\sum_{\{\pm e\}}\sum_{U\in C_e}
           W_e(P,U)\big(J_{e,U}-J_{e,U}^{(p)}\big)
                           \quad\in(M/pM)^\vee\otimes k.             \tag{4}
$$
Here $W_e$ is (2) of the circle calculation using $n\sqrt a$ for the matrix root, zero on $C_e$. Extend by zero at the zero vector. The factor and signs are exactly (6) of that calculation. In particular choices of representatives and orientations do not matter. The row sums to zero over $P$ since the sum of $\ell(P-U)$ over the finite nonreal $P$ is zero for each finite $U$.

For clarity the sum under consideration is
$$
  G_j=\sum_{[M]}\frac1{|\mathrm O(M)|}
       \sum_{\substack{z\in M\\Q_M(z)=qj}}
                     \eta(\nu_M(z))\,\mathcal A_M([z])(z),          \tag{5}
$$
with $[z]$ its projective reduction or zero. Unfolding gives precisely the sum at all marked supersingular vertices with exponent $(\operatorname{Nrd}(w)+a n^2)/(pq)$, the support $a_w=\kappa n\bmod p$, the original marking character, and the full line logarithm at $q$. Under $\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge3$ this vanishes. Indeed fix $n$, $B_0=\operatorname{Nrd}(w)$ and the old root. For $p\nmid B_0$ the congruence fixes one unramified type. The linear reading is the same $2\lambda\log_E(\phi)/p$ throughout each orbit. The intrinsic relative logarithm vanishes by [the full orbit argument](../notes/2026-12-11-an-intrinsic-inert-logarithm-and-the-whole-harmonic-theta-series-for-the-original-primary.md) with [the inert extension](../notes/2026-12-11-the-companion-inert-lattice-and-the-integral-of-the-whole-weighted-theta-series.md). For $p\mid B_0$ one has $p\mid n$ and the terms cancel by $n\mapsto-n$, with zero weight at $n=0$. No assertion about Selmer rank is used in proving the transfer (1).

The circle separation argument now applies to this genus by Section 1. For each $M$ with a shell vector and every sufficiently large $q$ depending on $p$, (4) is nonzero at $\gg_p q$ points outside all $C_e$, by testing at an old residue with $\nu_M$ a unit and one $n$ nonzero modulo $p$. It need not survive the next summation.

## 3. Reversing a neighbor with the old functional unchanged

For every $P\in X_M$ use the neighbor $M_P$ of (6) of the prime shell calculation, without imposing perpendicularity to any $e$. Use a lift of the line with norm divisible by $q^2$. This is again in the genus, by local unimodularity and determinant, and has reverse line $P^*$ given by $qM\bmod qM_P$. In particular $M_P\cap M$ consists exactly of the vectors of $M$ perpendicular to $P\bmod q$. Transport the marking functional unchanged on the old completions and evaluate the row of $M_P$ using that choice of functional. The $p$-adic lattices are identical. Set
$$
          \mathcal B_q(M)=q\eta(q)\sum_{P\in X_M}
                              \mathcal A_{M_P}(P^*),\qquad
          \mathcal T(B)_u=
             \sum_{[M]}\frac1{|\mathrm O(M)|}
                  \sum_{Q_M(b)=u}\eta(\nu_M(b)) B(M)(b).           \tag{6}
$$
These formulas use all neighbors before quotienting by isometries. When using a fixed representative for a neighbor, the change of functional in (3) must be included. Multiplying $\eta(\nu)$ by a sign multiplies its normalized row by the inverse sign. Thus the products in (6) are intrinsic.

Expand (6) and reverse the directed neighbors. The mass factor reverses correctly, since a directed edge orbit contributes with denominator the size of the stabilizer of the ordered pair of lattices, the same for the reversed pair. Consequently the right hand side of (1) becomes
$$
 q\eta(q)\sum_{[M]}\frac1{|\mathrm O(M)|}
    \sum_{P\in X_M}\ \sum_{\substack{b\in M_P\\Q_M(b)=u}}
                          \eta(\nu_M(b))\mathcal A_M(P)(b).          \tag{7}
$$
Here the evaluation at a rational vector uses the unchanged completions at $60p$. If $b\notin M$, put $z=qb$. The vector $z$ is in $M$ of norm $q^2u$ and its nonzero reduction spans $P$. Conversely such a $z$ gives $b\in M_P$ for exactly this $P$. Indeed in the neighbor construction one can use $z$ itself as the primitive local lift. These are precisely the terms of $G_{qu}$, since $z\in qM$ has weight zero and the factor $q\eta(q)$ converts the evaluations at $b$ to those at $z$.

If $b\in M$ the extra directions form the set of isotropic lines perpendicular to $b\bmod q$. For $b\equiv0$ the entire row sums to zero. For an isotropic nonzero $b\bmod q$ there is just one such direction, $[b]$, because the quadric has Witt index one. This gives $q\eta(q)G_{u/q}$ when $q\mid u$. It remains to check the anisotropic case.

## 4. The whole circle overlap

For $q\nmid u$ the perpendicular section $D_b$ is a circle. The contribution of $b$ to the overlap uses $\sum_{P\in D_b}\mathcal A_M(P)(b)$. Return to the expanded marked sum over $x,w,n$ with $b=(w,n)$, $\operatorname{Nrd}(w)+a n^2=pu$. Fix $n$, the norm of $w$ and the marking root. Relative to a summand indexed by $e$ there are four cases.

* If $D_b=C_e$, the support makes the sum zero. For disjoint circles it is zero by the first part of (3) of the circle calculation.
* For tangency move the intersection to infinity in the chart of $C_e$. The other points of $D_b$ are $h+\mathbf F_q$ with $h\notin\mathbf F_q$. The product of $P-U$ for these $P$ is $h^q-h$ for every finite $U$ and has logarithm zero. The weight for infinity is already zero.
* For two intersections formula (3) gives the difference of the two corresponding transported polynomials times a scalar. At a line of $C_e$ the condition of being in $D_b$ is $\operatorname{tr}(w E)=0$ for the nilpotent $E$ of that line, exactly preservation of its kernel by $w$. Thus the two lines are the eigenlines of $w$ with distinct rational eigenvalues modulo $q$. Order them by a prescribed eigenvalue. The scalar is constant for these fixed data. Indeed all such trace-zero matrices are conjugate with their ordered eigenlines and the integer $n$ is fixed. Conjugation transports the two projective charts by a rational projective transformation preserving the logarithm differences. In the normalized chart the remaining change multiplies the direction $d$ by a rational nonzero scalar.

In the last case the two lines are the horizontal neighbors for the two primes over $q$ in the quadratic order. The discriminant is prime to $q$. At $p\nmid\operatorname{Nrd}(w)$ the linear reading on the unique type chosen by the congruence is a fixed multiple of $\log_E(\phi)/p$. At valuation one it is a fixed multiple of the odd logarithm divided by the eigenvalue, with one chosen ramified type. At higher valuation the polynomial vanishes as $w\in pL_0$. These are the two readings of the linear harmonic calculation. At each preceding order, including every conductor allowed by the square part, both horizontal neighbors permute the entire orbit. Thus the difference sums to zero by reindexing. This is also the split-shell cancellation of [the finite Weil calculation](../notes/2026-12-11-the-nonsplit-quotient-of-the-finite-weil-weights-and-the-identically-zero-split-summand.md), here with the complete direction factor and the linear polynomial. This finishes the anisotropic overlap and proves (1).

## 5. A fixed finite quotient

Choose integral bases on the finitely many $M$, and use (6) over a number field containing the values of $\eta$. The row indexed by $u$ of $\mathcal T$ is the tuple
$$
       \left(|\mathrm O(M)|^{-1}
           \sum_{Q_M(b)=u}\eta(\nu_M(b))\, b\right)_{[M]} .
$$
All rows lie in a single finitely generated module over the ring of integers with finitely many denominators inverted. Their span is generated by finitely many actual rows, by Noetherianity. Thus the kernel used to test (1) is the reduction of one fixed linear subspace outside a finite set of primes, by taking a nonzero maximal minor. There are no primes of varying level in this matrix. The input $\mathcal B_q$ still uses the original horizontal polynomials and the complete neighbor trace. A nonzero image at infinitely many study primes would suffice for the desired usual-primary assertion. Nonvanishing of (4) alone does not give this conclusion.
