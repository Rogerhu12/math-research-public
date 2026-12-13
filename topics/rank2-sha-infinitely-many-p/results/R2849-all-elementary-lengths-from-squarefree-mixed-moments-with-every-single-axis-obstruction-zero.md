# R2849 — All elementary lengths from squarefree mixed moments with every single-axis obstruction zero

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-elementary-lengths-from-squarefree-mixed-moments-with-every-single-axis-obstruction-zero.md)。以下保留全部证明正文。

# All elementary lengths from squarefree mixed moments with every single-axis obstruction zero

Fix $A:y^2=x^3+225$, a sufficiently large prime $p$ of either CM type, and $a\ge1$. Take only split letters satisfying [the class-two involution condition](../notes/2026-12-13-a-class-two-frobenius-condition-kills-every-first-obstruction-and-a-single-new-prime-prescribes-all-mixed-pairings-at-full-depth.md) at depth $a$. On an ordered list $q_1,\ldots,q_{2m}$ use the unaveraged period of [the fixed cubic table](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md) with angular quotients of order $p^a$. Write
$$
                M_{2m}=[X_1\cdots X_{2m}]T_{\{q_1,\ldots,q_{2m}\}}
                                           \pmod{p^a}.
$$
These are ordinary mixed logarithm sums, with no higher binomial weights and no adjustment of the starting vertices.

Write $\dim\operatorname{Sel}_p(A/\mathbf Q)=2k$. Form an increasing list $e_1,\ldots,e_k$ consisting of the elementary lengths of the finite reduced part of the usual $D_p=\Sha(A/\mathbf Q)[p^\infty]$, counted once per alternating pair, followed by $1+\frac12\operatorname{corank}D_p$ copies of $\infty$. Put $E_j=\sum_{i\le j}e_i$, $E_0=0$. Use the truncated valuation $\nu_a$ with $\nu_a(0)=a$.

**Theorem.** For $1\le m\le k$,
$$
                  \min_{q_1,\ldots,q_{2m}}\nu_a M_{2m}
                                      =\min(a,E_{k-m}).                  \tag{1}
$$
A single list of $2k$ distinct letters attains these minima on every even prefix, with arbitrary origins. The letters can be required to split mutually in their angular fields. With successive conditional Chebotarev sampling imposing this splitting, each given prefix with $E_{k-m}<a$ attains its minimum with probability at least $1-m/p$. The simultaneous lower bound $1-k(k+1)/(2p)$ is useful for small $k$, while simultaneous existence has no size restriction. These probability statements refer to successive natural densities with the previous letters fixed.

Thus as $a$ varies the minimum contents at the even lengths read the entire list by successive differences up to its first infinite term. The first length admitting a unit is $2k$; the first even length admitting any nonzero reading at some depth is $2+\operatorname{corank}D_p$. This doubles the degrees used for an unrestricted linear pencil. Its distinguishing feature is that every single-axis first obstruction on the whole truncated group is forced to vanish independently of $k$.

## Clearing every linear matrix, including the finite planes

Use the integral alternating complex and the notation of [the two-letter theorem](../notes/2026-12-13-one-mixed-brandt-entry-on-two-axes-with-zero-first-terms-detects-the-whole-usual-primary-and-has-an-exact-density-law.md). At augmentation the matrix $N_0$ has alternating planes of lengths $e_i$, where infinity means a zero plane. Work over
$$
          (O/p^a)[X_1,\ldots,X_h]/(X_1^2,\ldots,X_h^2)
$$
in either marked unramified coefficient ring. For every $j\le a$ the same letters satisfy the involution condition at depth $j$. Indeed the extension defining that condition at $j$, composed with $K(A[p^a])$, has class at most two and exponent dividing $p^j$ over the latter field and the allowed ramification. Frobenius still acts as $-1$ on the smaller torsion.

Let $N_i$ be a linear coefficient of the matrix. Between two plane indices $u,v$, the block $(N_i)_{uv}$ is divisible by $p^{\min(e_u,e_v,a)}$. To see this take that minimum as $j$. Both planes are zero at augmentation modulo $p^j$, so all their constant columns are in the kernel and all their rows survive the projection to the corresponding free cokernel coordinates at that precision. The first connecting map vanishes on the **whole** degree-one group there by R2841. This gives the asserted divisibility.

Consequently an integral congruence change with constant part the identity kills every $N_i$ modulo $p^a$. Indeed between distinct planes use the one of smaller exponent to solve
$$
                     N_i+N_0 P_i+P_i^t N_0=0.
$$
An off-diagonal block of $P_i$ suffices and its transpose equation follows by alternation. On one plane use a scalar correction with the factor $1/2$. Blocks at exponent at least $a$ on both sides are already zero. Use $1+\sum_i X_iP_i$ for all corrections together. This argument needs vanishing at the lower depths as well; the top-depth assertion alone would not justify clearing all the torsion entries.

In degree $d$ a Pfaffian term now uses at most $\lfloor d/2\rfloor$ nonconstant factors. Its content for $d\le2k$ is at least $E_{k-\lfloor d/2\rfloor}$, by expansion in the elementary basis. Unit multipliers preserve these bounds. At degree $2m$ with $E_{k-m}<a$ every lower degree has strictly greater content. Therefore a unit multiplier, including a translation of origins, changes the leading residue after dividing by $p^{E_{k-m}}$ only by its constant unit. Only $m$ quadratic factors and $k-m$ constant planes can contribute at that precision. This proves the lower bound and explains why unknown higher obstructions are irrelevant to (1).

## The common leading polynomial

Let $S=\operatorname{Sel}_p(A/\mathbf Q)$. The residual quadratic matrix for a pair of distinct indices is the mixed obstruction form on $S$ in R2841, in the CM marking and up to the same invertible duality factor. This follows also directly by reducing the preceding cleared matrix modulo $p$: the constant and all linear entries are zero and the first remaining differential is the obstruction to a lift over the two square-zero variables. The rational convention uses $J$ in each variable, contributing a fixed unit in the CM slot, with the separate generator scalings understood.

We explain why the constant alternating matrix and this residual identification may be fixed before choosing the letters. Fix the minimal augmentation complex with a basis lifting a rational residual basis. Use the same compact duality at augmentation for each product. By derived projection and minimality one can identify the constant complex with the fixed one by an actual chain isomorphism, lifting its two basis changes to the product. In [the alternating construction](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md) write the original differential as $M$ and the new one as $(F_2-F_1^t)M$. At the residual point the row multiplier is $2\bar F_2$ by the auxiliary invertible tangent argument there. Duality maps at augmentation inducing the same derived duality differ by a homotopy, hence agree at the residual point. One can in fact use the fixed representative at augmentation: lift a homotopy between their constant maps as matrices to the product and adjust the chain map by that homotopy differential. This leaves the residual isomorphism intact. Thus the constant alternating matrix is fixed and the residual quadratic terms in the chosen basis are the paired obstructions up to the fixed scalar. Clearing linear terms does not affect this residual identification.

The leading residue of the full squarefree coefficient, up to a unit, is a polynomial in the independently available alternating forms $B_{ij}$ for $i<j$. It is computed by retaining $m$ terms $X_iX_j B_{ij}$ in the Pfaffian and the other $k-m$ planes from $N_0$, taking the indicated coefficient, dividing by $p^{E_{k-m}}$ and reducing. This prescription is independent of integral lifts of the $B_{ij}$ by the Pfaffian minor bound for $N_0$. The polynomial has degree $m$ and is linear in each separate edge form.

## One list for all the contents

In the chosen lift of a rational residual basis, permute the basis so that the first $2j$ principal Pfaffian of $N_0$ has valuation $E_j$ whenever finite. Here no rationality of a diagonalizing congruence over $O$ is assumed. Choose a pair of original indices with an entry of minimum valuation. Orthogonalize the remaining vectors against that pair over $O$, retaining their original index labels. Repeat on the resulting matrix. Each minimum pivot divides every entry of the remaining matrix, so the successive exponents are the elementary exponents. On the selected prefix the orthogonalizations are unit triangular, and its original principal Pfaffian has the same valuation. Finish by ordering the zero block arbitrarily. This gives a permutation of the original rational labels, even at inert $p$.

For the pair of letters numbered $2j-1,2j$ prescribe the residual alternating form supported on the two **original** basis indices $2(k-j)+1,2(k-j)+2$, with entry one. Set all other off-diagonal letter pairings to zero. At an even prefix of length $2m$ the leading term is then up to a unit the principal Pfaffian on the first $2(k-m)$ basis indices divided by $p^{E_{k-m}}$. It is nonzero whenever required.

These prescriptions on all of $S$ are available even with the depth-$a$ involution condition. In the triple commutator proof of R2841 use the residual classes and the first lifts over the residual dual numbers, but take commutator inputs over $K(A[p^a])$. The old degree-$p^a$ angle maps remain independent there by their distinct ramification. The residual evaluation module is still full, by the same central scalar argument on the combined field. Triple commutators fix the depth-$a$ class-two field and all the splitting radicals. The finite extension containing that field and the residual primitives admits the order-two baseline as before. Thus a single fresh prime gives arbitrary mixed forms with all earlier ones. Iterating realizes the prescribed list.

The same translations in the finite governing quotient as in the density argument of R2845 give independent uniform residual forms at each step, in oriented inertia coordinates. For a fixed prefix the resulting leading polynomial is nonzero by the preceding construction and has total degree $m$. The polynomial zero bound over $\mathbf F_p$ gives failure probability at most $m/p$, also for coefficients in the unramified residue extension. Changing angular generators merely scales the full squarefree coefficient by units. Successive conditional counting and the union bound prove the density statements.

In particular (1) cannot by itself give an upper bound on the first successful length at varying $p$. The required length for finiteness of the original primary is two, regardless of the size of the finite reduced part.
