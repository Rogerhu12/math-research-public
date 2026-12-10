# R1793 — Nonzero lines over every source and exact horizontal sums in the rational wild test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-nonzero-lines-over-every-source-and-exact-horizontal-sums-in-the-rational-wild-test.md)。以下保留全部证明正文。

# Nonzero lines over every source and exact horizontal sums in the rational wild test

Use the [rational supersingular fiber](../notes/2026-12-10-a-rational-supersingular-fiber-and-the-exact-class-logarithm-of-every-descending-line-in-the-wild-test.md), its actual modular differential $f$, its normalized tangents and its class logarithms for $p\equiv71\bmod120$ sufficiently large. We prove uniform support estimates and identify which projection they leave open.

For any single allowed $q$, **at every** $V\in\mathcal S$ all but
$$
                       O_N\big(q/p+\sqrt q\big)
$$
of the $q-1$ descending lines have $g_q(V,C)\ne0$. In particular the proportion tends to one uniformly in the auxiliary prime. At least $p-O_N(1+p/\sqrt q)$ of the $p$ possible logarithm labels at that source carry a nonzero entry. The latter count is before adding entries with the same label. Both assertions persist if other allowed lines are fixed and it is only the $q$-line which varies.

In addition, identify the quotient by removal of the $q$-line with $\mathcal S_r$ for $q\nmid r$. Let $T$ denote the permutation taking a source with its $r$-lines to its translate by a fixed prime of $F$ above $q$, transporting the $r$-lines as well. On functions use evaluation at the translated object. There is an exact equality over the residue field
$$
               \sum_{C_q}g_{rq}(V,C+C_q)
                    =\big(a_q(E)-T-T^{-1}\big)g_r(V,C).             \tag{1}
$$
When $r=1$ and $q\equiv2\bmod3$, the indicated operator on the right is invertible. Thus in this case the resulting vector of full fiber sums is nonzero, even though the scalar sum over all old classes is zero. Such $q$ exist in positive density at each fixed $p$ by Dirichlet, since we can impose $q\equiv1\bmod p$ simultaneously, and $a_q(E)=0$ by CM.

## Uniformity for every source

The differential on the old compact curve is nonzero modulo every sufficiently large prime, as seen already from a fixed nonzero expansion coefficient. Hence the number of geometric zeros off the cusps is bounded by a fixed constant, by the degree of the canonical divisor. Projecting them to the $j$-line gives a set $\mathcal Z$ of bounded size. The differential of a prime-to-$p$ isogeny branch in the marked deformation space is an isomorphism. The chosen input tangent is nonzero. Thus a zero readout requires that the target of this line have $j$ in $\mathcal Z$.

We include the uniformity in the study prime in the graph estimate. On the geometric supersingular classes let $B$ be the adjacency operator summing over all order-$q$ subgroup schemes, counted separately. Put $m_i=1/|\operatorname{Aut}(V_i)|$ for geometric automorphisms. Dual isogenies give $m_i B_{ij}=m_j B_{ji}$ by counting maps with the target identification, so this is self-adjoint in the weighted norm. The ratios of the weights are bounded absolutely. The total mass is $(p-1)/24$ by the Deuring mass formula, for example [Menares, p. 2](https://arxiv.org/pdf/1303.1320). The bound on the nonconstant spectrum is $2\sqrt q$ by the elliptic Ramanujan theorem, in the subgroup-counting convention of [Jordan–Zaytman, introduction D and Section 7](https://arxiv.org/pdf/2005.09031). Here the big elliptic graph is connected and nonbipartite, so no second trivial eigenvalue occurs. Applied to the characteristic function of one target class and evaluated at one source this gives
$$
     \left|B_{ij}-(q+1)\frac{m_j}{\sum_k m_k}\right|
                              \le 2\sqrt q\,\sqrt{m_j/m_i}.
$$
Summing over the bounded set $\mathcal Z$ proves the estimate, since removing horizontal lines only decreases the count of zeros. With the other lines fixed one first quotients by their sum, which induces an isomorphism on $q$-torsion. The same estimate holds from this new geometric source.

In the split torus each additive label occurs exactly $(q-1)/p$ times on the allowed $q$-lines, including with the transport correction in the class logarithm. Dividing the zero count by this fiber size gives the asserted bound on missing labels. It is uniform because $q>p$.

## The horizontal projection

For a fixed object of $\mathcal S_r$ sum first over **all** $q+1$ lines. On the corresponding quotient by the $r$-lines this is the Hecke operator on differentials: pull back along the quotient branch and sum over the branches of the forgetful map. In weight two there is no extra scalar. Equivalently on expansions the sum gives coefficients $a_{qn}+q a_{n/q}$ for an input with coefficients $a_n$. It therefore gives $a_q(E)$ times the input evaluation. The two omitted lines are precisely the kernels of the two split primes. The old isogenies are defined over $\mathbf F_p$, so the transport of normalized tangents agrees exactly, and the squares with the $r$-quotients commute. The product of the two ideals is rational principal and acts trivially on all the lines. This proves (1).

The class group of fundamental discriminant $-p$ is odd. Indeed an order-two ideal class is represented by a conjugation-stable fractional ideal: for $\bar{\mathfrak a}=(u)\mathfrak a$ the scalar has norm one, so changing generators by Hilbert 90 makes the ideal stable. Such an ideal is rational principal up to ramified prime powers, and the only ramified prime is principal. Thus $T$ on the empty auxiliary fiber has odd order. If $(T+T^{-1})v=0$, then $T^2v=-v$, and raising this relation through its odd order gives $v=0$. The operator is invertible also in characteristic $p$.

Finally $g_1$ is a nonzero vector for every sufficiently large such $p$. The order of the ideal class of one prime over $2$ tends to infinity, since an equality $\mathfrak l^k=(\alpha)$ with $2^k<p/4$ would force $\alpha\in\mathbf Z$ by the imaginary part of any nonrational integer of $F$. A rational generator cannot have just the one prime over $2$. Thus $|\mathcal S|\to\infty$; each geometric class has only boundedly many rational twists (bounded by the order of its geometric automorphism group by descent). Boundedly many old zeros cannot contain every source. Formula (1) now gives the stated nonzero horizontal projection.

The quadratic test uses $\sum u_q u_{q'}g_{rq}$ over the **entire** marked orbit. The displayed invertibility controls a function on old classes and the support bound counts individual lines. Neither excludes cancellation within labels or in this final sum.
