# R1784 — Two weights on one pair of conductors extract the same multiple of every supersingular vertex

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-two-weights-on-one-pair-of-conductors-extract-the-same-multiple-of-every-supersingular-vertex.md)。以下保留全部证明正文。

# Two weights on one pair of conductors extract the same multiple of every supersingular vertex

Keep $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $K=\mathbf Q(\sqrt{-3})$ and the [rank-two graph quotient](../notes/2026-12-10-one-rank-two-supersingular-graph-quotient-and-one-conductor-at-all-prescribed-prime-powers.md) $Q_{\ell,M}$. Put
$$
   M=\prod_{p\in\mathcal P}p^{a_p},\qquad
   R=\mathbf Z/M,\qquad c_M=\prod_{p\mid M}p^{\min(g_p,a_p)},\qquad
   g_p=v_p(\gamma_p).
$$
The set $\mathcal P$ is any finite nonempty set of sufficiently large primes, and the exponents are arbitrary positive integers. These are the original scalars, with infinite valuation allowed. No restriction on splitting of the study primes is needed.

Fix $\ell$ inert in both $F,K$ with $\ell\equiv-1\bmod M$. Assume a fixed nontorsion rational point $P$ and a fixed old negative generator $T_-$ are primitive modulo each $p\mid M$ upon reduction over $\mathbf F_{\ell^2}$. Among such inert primes in the progression the simultaneous primitivity has relative natural density
$$
                              \prod_{p\mid M}(1-1/p)^2 .               \tag{1}
$$
There are also infinitely many pairs with $M=p>\ell^{.67}$ satisfying these conditions.

One can take **two** distinct good primes $q_1,q_2$ split in $F$, inert in $K$, with $q_i\equiv1\bmod M$, avoiding any prescribed finite set. Label downward lines at the two primes by $u\bmod q_1-1$ and $v\bmod q_2-1$ in suitable cyclic coordinates. Use the marked supersingular vertices $y_{u,v}$ obtained by the two simultaneous quotients at $\ell$. In $Q_{\ell,M}$ form
$$
                   W_1=\sum_{u,v}u [y_{u,v}],\qquad
                   W_2=\sum_{u,v}\binom{u-v}{2}[y_{u,v}] .
$$
Then
$$
              \boxed{\qquad R W_1=c_M Q_{\ell,M}^{+},\qquad
                             R W_2=c_M Q_{\ell,M}^{-} .\qquad}        \tag{2}
$$
In particular the module of **all** split product moments through degree two is exactly $c_M Q_{\ell,M}$, and these two weights on one product already generate it.

Equivalently $c_M$ is the least positive integer $b$ such that $b[y]$ for **every** supersingular vertex $y$ can be expressed modulo the full graph relations by the two weights on some one pair of conductors. Indeed the vertices generate the graph and every moment lies in $c_M Q_{\ell,M}$ by the graph quotient theorem. For a prime modulus in the above family, some nonzero multiple of a vertex with nonzero image can be extracted precisely when $\gamma_p$ is a unit. We have no unconditional nonvanishing for infinitely many distinct study primes from this extraction.

## A shared pair with equal rows and a primitive quadratic difference

Fix an integral basis $P_1,P_2$ of the rational free part. For each $p\mid M$ prescribe a primitive row $\lambda_p$ on its reduction modulo $p^{a_p}$. We first find two primes with oriented split characters $\chi_1,\chi_2$ satisfying, simultaneously,
$$
      l_{\chi_1}|_{\rm points}=l_{\chi_2}|_{\rm points}=\lambda_p
                   \pmod{p^{a_p}},\qquad
       C_{\chi_1-\chi_2}(P_1,P_2)\ne0\pmod p .                        \tag{3}
$$
Here $l$ is the mixed first obstruction against $T_-$ and $C$ is the [intrinsic quadratic obstruction](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md). Its evaluation is defined since the difference row vanishes on the point plane. We may require $p^{a_p}\Vert q_i-1$ for every $p\mid M$.

The issue is that the pure quadratic value of a newly chosen prime need not be determined by a fixed Frobenius condition. We instead prescribe the differences of many comparisons with that prime. Take a finite list of distinct anchor primes $r_i$ indexed by
$$
                                  i\in\prod_{p\mid M}\mathbf F_p .
$$
Give them all the prescribed rows on the rational plane and exact depths, possible by the simultaneous oriented row prescription of [the joint denominator law](../notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md). Denote their characters by $\psi_i$, with $\psi_0$ the zero-index anchor. We suppress $p$ on the characters. Let $\chi$ come from one fresh prime $q$ with the same prescribed rows and depths. For fixed $p$, in residual coordinates write
$$
       D_i(q)=C_{\psi_i-\chi}(P_1,P_2),\quad
       \delta_i=\psi_i-\psi_0,\quad
       \xi=\psi_0-\chi .
$$
All these differences of directions have row zero on the point plane. On the linear subspace of such directions the value of $C$ on $P_1,P_2$ is a homogeneous quadratic polynomial by the quadratic obstruction theorem. Consequently
$$
       D_i(q)-D_0(q)=C_{\delta_i}(P_1,P_2)
                             +(dC)_{\delta_i}(\xi)(P_1,P_2).          \tag{4}
$$
For $i\ne0$ we can vary the right sides arbitrarily and independently over all $i,p$, with the first rows and fixed-place data preserved. We justify this assertion next.

## Independent shifts of the relative quadratic values

Use the finite Frobenius data of the joint denominator law, including the old point cocycles through $p^{a_p}$ and their cup primitives against $T_-$, at all the indicated primes. Also include the residual first row data on the whole positive Selmer group. For each $i\ne0$ choose first lifts of $P_1,P_2$ for $\delta_i$ to $E[p]\otimes k[t]/t^2$ with action twisted by $1+t\delta_i$, where $k=\mathbf F_p$. Include these cocycles and their corrected cup primitives with the symmetric pairing
$$
                         [a,b]_2=[t]\,e_p(a(t),b(-t)).
$$
Take a finite normal closure including the anchor fields, the division fields through $p^{a_p+1}$ and all radicals recording the unramified character values at the fixed places, including the anchors. Such data are finite by continuity. Begin with a Frobenius giving the prescribed rational rows at the fresh prime.

For two choices preserving the full residual first rows and all fixed-place character values the difference of their fresh directions has zero row and is locally trivial at the fixed places. Thus the change in the last term of (4) is computed by the mixed coefficient formula (3) of the quadratic obstruction theorem, with the two lifts at $\delta_i$. The evaluation uses the difference of the two corrected primitive values. This computation works at the present primes inert in $K$. Indeed at either new prime the elliptic Frobenius has trace zero and determinant one modulo $p$, so Frobenius minus one is invertible, also on the twice extended coefficient by reduction modulo $t$. This permits exactly the local coboundary corrections used in [the two-prime differential count](../notes/2026-12-10-a-two-prime-density-gap-using-four-ordinary-point-norms.md). The conjugate places contribute with the same sign. We normalize the oriented tame character by the power residue symbol, as for the first row. Thus shifts of the primitive leaving the cocycle values fixed give the same shifts of the comparison up to a fixed nonzero factor.

Here are the independent shifts. Work over the compositum of $FK$, the division fields and all the anchor fields. It is abelian over $FK$. The residual translations of the two rational point classes at a chosen $p$ can be prescribed freely there, independently of those at the other primes, by the scalar $-1$ and coprime-order argument in the joint denominator law. Choose $a,b$ fixing this compositum, with the two translations at $p$ respectively $(e_1,0)$ and $(0,e_2)$ where $e_p(e_1,e_2)=1$. They can have zero translations at all other study primes. For a chosen nonzero index $i$ take $h$ in tame inertia at the chosen place of $r_i$, of normalized residual value one in the chosen $p$-direction. Then
$$
                              \delta_j(h)=\mathbf1_{j=i}.
$$
The other prime coordinates of this inertia element can be taken zero. It acts trivially on the division fields and on ordinary elliptic cocycles since $r_i$ is good away from the study primes. All these elements fix the roots of unity used to record the fixed-place character values.

As in the triple commutator calculation of the quadratic obstruction theorem, on $[h,a]$ the first lifted pair at $\delta_j$ has values $(t\,\mathbf1_{j=i} e_1,0)$ up to a common sign. On $[[h,a],b]$ both lifted values vanish, and the cup primitive changes by $\pm\mathbf1_{j=i}$ by the displayed pairing. This follows immediately by expanding the cocycle equation on the first commutator and the primitive differential on the second. At the other prime coordinates the changes are zero. The triple commutator fixes the anchor fields and the radicals, since the latter are abelian over the field containing the roots of unity. It preserves the first row primitives even at the full precision $p^{a_p}$, because $[h,a]$ already has zero ordinary vector translations there. It also fixes all residual first row data. Therefore left multiplication by it on the initial Frobenius makes exactly the desired change without altering any local cocycle corrections. The changes add under multiplication. Chebotarev realizes the resulting finite data with the chosen orientations, away from the excluded primes.

We can now require $D_i(q)-D_0(q)=i_p$ for every $i,p$, where $i_p$ denotes the $p$-coordinate of $i$. Whatever the pure values $D_0(q)$ turn out to be, choose the single index $i$ with $i_p=1-D_0(q)$ at all primes. Then $D_i(q)=1$ at all primes. This proves (3) with $q_1=r_i$ and $q_2=q$. Only this pair occurs in (2). The anchors served to control the relative values without any distribution assertion about the pure quadratic value of a prime.

## The two signs in the graph

Choose $\lambda_p$ in (3) so its alternating rotation has primitive reduction at $\ell$, possible by the hypothesis on $P$. The character choices at each of the two primes can be made by one cyclic labeling simultaneously for every $p\mid M$, since unit changes in the separate prime-power quotients lift to a unit modulo $q_i-1$. On the product, $W_1$ is the first moment of the direction $(1,0)$. Its evaluation generates $p^{\min(g_p,a_p)}$ times the positive line at each $p$, by the simultaneous split scalar formula. The omitted coordinate on the actual conductor contributes the unit $a_{q_2}(E)-2=-2$.

For $W_2$ take the direction $(1,-1)$. Its first row vanishes on the point plane at full precision and its quadratic entry on that plane is a unit by (3). The [third matrix equation](../notes/2026-12-10-the-third-matrix-equation-and-both-inverse-difference-denominators-at-every-large-prime.md) therefore gives the actual second moment as the restriction of a negative point class generating $p^{\min(g_p,a_p)}$ times the old negative line modulo $p^{a_p}$. This is ordinary restriction of points at that precision. The prime over $\ell$ splits in the product ring class field, so reduction gives exactly the claimed multiple of the negative line over $\mathbf F_{\ell^2}$ by the hypothesis on $T_-$. Starting-label changes have no effect since the first moment in this direction and the total trace vanish. The graph isomorphism and the Chinese remainder theorem give (2).

Finally, (1) follows by the Frobenius-square calculation used in the graph quotient theorem. The points $P,T_-$ are independent over $F$ by opposite signs. Their simultaneous residual translations over the compositum of the division fields with $FK$ are full at all sufficiently large $p$, by the matrix-unit argument and scalar separation. At a Frobenius in the specified progression its square on the Kummer classes is uniform on the product of the two invariant lines, one for each point at each prime. Thus the two reductions are independently primitive with the stated probability. For the large-prime pairs use the shifted-prime and denominator-height argument of the graph quotient theorem on just these two fixed nontorsion points. This proves both assertions about the available reduction primes.