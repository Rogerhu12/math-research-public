# The exact tame Fourier blocks of the original Hankel numerator at a pole-free place

Keep the unmodified Hermite ratio of the degree-ninety target and its physical reference,
$$
 R_n=h_n(s_{225})/h_n(a_{5625}/a_{5625}(0)).
$$
Let $90\mid L$. The local exponent of $J_m(L)$ is the least positive part of the valuations of the nonzero admissible determinants with entries $R_{L(x+y)}/(x+y)^2$, $x+y\ge 2m$, on arbitrary increasing lists of nonnegative integers. Fix a good marked coefficient place outside the finite normalization set, put $v(q)=1$, $r=q-\chi_K(q)$, $g=(r,L)$, $e=r/g$, and $a=v(L)$. At this place use the $e$ true angular meromorphic functions $\Phi_{Lj,L}$, $j\bmod e$, of [the original pole test](2026-12-10-a-meromorphic-pole-test-for-the-support-of-the-unmodified-physical-hankel-numerator.md). The first subscript is read modulo $r$. They include the division by the square of the weight variable. At an inert prime they give the actual ratio on the corresponding integers. At a split prime they give the ordinary unit-part ratio with both original Euler factors in its comparison with the full entries.

If any branch has a pole at a point of $\mathbf Z_q$, every local numerator exponent is zero by the pole test. Suppose henceforth that all branches are regular at every point of $\mathbf Z_q$. For each character $\chi$ of $\mathbf Z/e$ define on $\mathbf Z_q$
$$
    H_\chi(s)=\frac1e\sum_{j\bmod e}\chi(-j)\Phi_{Lj,L}(s).
                                                               \tag{1}
$$
Adjoin $\mu_e$ to the local coefficient field if necessary. This is an unramified extension. For a continuous function $H$ on $\mathbf Z_q$ let $D_k(H)$ be the least valuation of a nonzero determinant $(H(s_i+t_j))$ of size $k$ over all $\mathbf Z_q$ nodes. Put $D_0=0$ and $D_k=+\infty$ if the rank is less than $k$. A finite minimum is attained since the entries are bounded and the value group is discrete. Define
$$
 T_m(g,a)=\min_{\substack{m_\chi\ge0\\\sum_\chi m_\chi=m}}
                  \ \sum_\chi D_{m_\chi}(H_\chi).                 \tag{2}
$$
At inert $q$ one has the exact original numerator formula in every size,
$$
                 vJ_m(L)=\max(0,T_m(g,a)).                         \tag{3}
$$
At a split $q$ the right hand side is always an upper bound. For each fixed local state $(q,g,a)$, (3) also holds at split $q$ for every sufficiently large **numerical stride** $L$ in that state and all sufficiently large $m$. In particular the entire local sequence at inert $q$, and the eventual sequence for large representatives of a state at split $q$, are invariant under changing $L$ while retaining $(g,a)$. No simultaneous global choice of a different stride for each place is used to define $J_m(L)$.

## The integer grid and the Fourier summands

Use the saturated grid $G=(\mathbf Z/e)\times\mathbf Z_q$. The analytic matrix has entries $\Phi_{L(u+v),L}(s+t)$ between $(u,s)$ and $(v,t)$. For any finite grid one may duplicate its $\mathbf Z_q$ nodes across all $e$ residue indices, obtaining a larger finite grid of the form $(\mathbf Z/e)\times P$ on the left and $(\mathbf Z/e)\times Q$ on the right. The two finite Fourier changes of basis on these indices are invertible over the local integers. Character orthogonality gives the direct sum of the scalar matrices $H_\chi(s+t)$, after a permutation of indices and multiplication by units. Hence the fractional ideal of all $m$-minors of this rectangle equals the sum of the products of the scalar determinantal ideals with sizes adding to $m$. Clearing one fixed denominator of the entries first is harmless. All valuations change by the same linear term in the size. Taking all rectangles proves (2) for the minimum on $G$. For the reverse inequality one includes the finitely many scalar nodes attaining the minima for a minimizing allocation in one completed rectangle. Fourier coefficients need not belong to the original local coefficient field. The unramified extension preserves the valuations of all the original minors before the basis change.

The ordinary positive integers are dense in $G$. Each node of any finite rectangle can be approximated by arbitrarily large, distinct nonnegative integers in its prescribed class modulo $e$. A sufficiently accurate approximation preserves the valuation of any nonzero analytic minor. The finitely many zeros of the reference in the corresponding sectors may be avoided at all pairwise sums. One can first vary the $\mathbf Z_q$ coordinates in arbitrarily small neighborhoods to avoid the finitely many hyperplanes of forbidden sums, retaining the original nonzero determinant valuation. Then impose the congruences by the Chinese remainder theorem and enlarge the representatives to meet the tail restriction. At inert $q$ the entries coincide with the physical values at every such integer, giving both directions of (3). At split $q$ the actual entries converge to the analytic entries along these approximations with both integer node lists tending to infinity. This gives the upper bound there even at strides too short for the equality below.

For two strides $L,L'$ with the same $(g,a)$, multiplication by $(L/g)(L'/g)^{-1}$ permutes the $\mathbf Z/e$ indices. Simultaneously multiply every $\mathbf Z_q$ node by the $q$-adic unit $L/L'$. The additive weights in the two evaluations of the original $A_{i,U}/A_{i,V}$ now agree, and the two factors $1/(s+t)^2$ differ only by a fixed unit. The equality extends to removable singularities. Thus the whole collection of scalar determinantal exponents is permuted. This justifies the notation in (2). In particular, at an inert prime the equality holds between the exponents for $L$ and for the possibly much smaller stride $q^a\operatorname{lcm}(90,g)$, for $q>5$.

## Controlling the ordinary inner ball in the original tail

After multiplying all entries by a single $q^C$ with $C\ge0$, the analytic kernel on $G$ is integral. The same integer $C$ works on the whole state, by the preceding unit rescaling. Write $E_m=T_m+Cm$ for its determinantal exponents. These are finite and satisfy
$$
          0\le E_m-E_{m-1}\le K m                              \tag{4}
$$
with a finite constant $K$ depending on the local state. Here are the inputs for this bound. On the residue-zero subgrid one recovers the true native kernel $\mathcal F_q(\exp(\lambda s)-1)/s^2$ up to rescaling nodes and multiplying by a unit, with $v(\lambda)=1+a$. Its ratio is nonzero and bounded in the original measure algebra. Regularity at zero gives order at least two in this branch. At least one primitive cyclotomic value is nonzero by preparation. In [the Smith convexity and cyclotomic comparison](2026-12-10-smith-invariants-and-a-sharp-lower-limit-from-the-first-cyclotomic-layer-of-the-original-hankel-ratio.md), in the section on an integral matrix, the pole-cleared Cauchy determinant bounds the determinantal exponents of the **analytic native subgrid itself** by $O(m^2)$. Explicitly, if the clearing polynomial has $D$ monomials and the polynomial correction has rank $b_0$, expand its Cauchy determinant in size $Dm+b_0$. The $D$ scaled subgrid determinants have total size at least $Dm$. Smith convexity gives the lower bound $D E_m^{\rm native}-O(m)$, while the exact Cauchy valuation is $O(m^2)$. The same construction ensures unbounded analytic rank. Enlarging the grid to all tame classes only decreases the minimum. This proves $E_m=O(m^2)$ and finiteness for all $m$. By including finitely many witnesses in a common finite rectangle the sequence $E_m$ is Smith convex. Thus $m(E_m-E_{m-1})\le E_{2m}-E_m$, proving (4). Both the full sequence and a choice of $K$ are unchanged across the state.

At a split prime write the normalized true entries as the analytic entries plus errors. By the original ordinary Euler formula each error on an admissible positive sum $k$ has valuation at least $Lk-C'$, with $C'$ uniform on a fixed stride. This uses the two physical rows, their bounded pole-free analytic quotient on $G$, and the fact that the ordinary inner correction multipliers approach one at rate $q^{-Lk}$ in norm. For an $m$-row tail determinant a term with $j$ error columns, expanded by the rows supporting those columns, has valuation at least
$$
                  E_{m-j}+j(2Lm-C').
$$
If $2L>K$, then for all sufficiently large $m$ this is at least $E_m$ by (4). The upper bound on the true minimum obtained by approximation now proves equality. Removing the common normalization $q^C$ and taking the positive part recovers (3). There is no numerical bound for the first active layer presumed in (4).

At a fixed split state this gives an additional characterization of the effect of the tail. For $L'=bL$, $(b,q)=1$, the subgrid of step $b$ in the actual $L$-grid gives $vJ_m(L)\le vJ_m(bL)$ in every size. The factor $b^2$ from the entries is a unit. If also $b\equiv1\bmod r$ then the analytic ceiling stays fixed. Every sufficiently large such multiple attains that same ceiling in all sufficiently large sizes. This comparison uses the original finite ordinary Euler corrections before taking the subgrid.

## The contribution of the distinct tame sectors

For example, if the infinite-rank scalar blocks have individual quadratic limits $A_\chi=\lim_{k\to\infty}D_k(H_\chi)/k^2$ (allowing $+\infty$), their combined quadratic limit is exactly
$$
                  \left(\sum_{\chi}A_\chi^{-1}\right)^{-1}.          \tag{5}
$$
Finite-rank blocks may be assigned $A_\chi=+\infty$. The locally analytic estimate on residue disks in the pole test gives positive lower quadratic growth for each infinite-rank block, since (1) is a finite sum of functions regular on the same compact integer locus. Some block has finite lower quadratic growth by (4). To prove (5), pass to a subsequence on which the minimizing fractions $m_\chi/m$ have limits $t_\chi$. A block with $A_\chi=\infty$ and $t_\chi>0$ would contradict (4). The lower bound is the minimum of $\sum_\chi A_\chi t_\chi^2$ with nonnegative $t_\chi$ of sum one; the minimum is the right side of (5). For the opposite bound allocate integer sizes in the proportions $A_\chi^{-1}$, with zero sizes at the infinite limits. Analogous bounds use individual lower or upper limits when the limits are unavailable. Formula (2) itself requires no such scalar limits.

In particular a gain from several independent tame contributions must be proved for the actual Fourier sums (1). The native case $e=1$ retains the one original analytic block. The decomposition provides the exact local allocations and the comparison across strides; it leaves open the uniform global bound on the original numerator ideals and the infinitude of primes of usual-primary finiteness.
