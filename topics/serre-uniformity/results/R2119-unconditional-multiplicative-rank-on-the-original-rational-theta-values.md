# Unconditional multiplicative rank on the original rational theta values

**Proved.** Let $0<\epsilon<1/2$ and $c>0$ be fixed. For every actual sufficiently large exceptional prime $p$, choose one adjacent graph slope in each of at least $cp$ different original fourfold classes. For a fixed base slope $\alpha_0$ in the selection consider the two sets of rational numbers
$$
     \frac{F_\alpha}{F_{\alpha_0}},\qquad
     \frac{T_\alpha}{T_{\alpha_0}}
$$
at the actual point, with the products of the [separate height identities](R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces.md). **From each set one can take $\lceil p^{1/2-\epsilon}\rceil$ numbers, with their union multiplicatively independent.** The numerator labels can all be distinct. Independence holds even modulo the group of rational numbers supported on any given $O(p^{1-\epsilon})$ rational primes, with the selection allowed to depend on that set. There is no hypothesis at infinity or on the denominator.

## 1. The full columns

Use either one of the two products $S_\alpha$, of elliptic weight $w$, and the rational scalar $V_\alpha=S_\alpha^3/\Delta_E^{w/4}$. Retain among the given labels only the slopes satisfying the archimedean bound and the uniform deletions of [the nearly linear matching theorem](R2119-nearly-linear-disjoint-matchings-without-any-height-or-denominator-restriction.md). Specifically, prescribe the primes in the question, all $q\le p^{1-\epsilon}$, and $2,3,p$, and prescribe all primitive norms at most $p^{1-\epsilon}$. Include also the fixed exceptional primes in the vertical orders of the height identities. At least $cp-o(p)$ slopes remain.

Take rows indexed by the potentially good primes outside the forbidden set, omitting identically zero rows. Form the real matrix
$$
                          A_{q,\alpha}=(\log q)\,v_q(V_\alpha).
$$
It is finite, nonnegative and, on these rows, its entries are exactly $24(\log q)t_{\alpha,q}$ for the chosen parity and zero otherwise. Each column has sum $O(H)$, $H=h(J)$. Within each column the entries with primitive norm $m_{\alpha,q}>p^{1-\epsilon}$ still sum to $\gg H$. These follow from the separate height identities and the uniform deletions. Importantly $A$ itself includes the entries of small primitive norm, since deleting individual entries might destroy the linear relations we need to bound.

## 2. A sparse test and a trace inequality

Define $B_{\alpha,q}=1$ if $A_{q,\alpha}>0$ and $m_{\alpha,q}>p^{1-\epsilon}$, and zero otherwise. For each $q$,
$$
                     \sum_\alpha B_{\alpha,q}
                           \ll_\epsilon p^{1/2+3\epsilon/4}.          \tag{1}
$$
In fact the [single-direction estimate](R2119-one-small-quadratic-direction-controls-all-dense-simultaneous-contacts.md) gives $O_\nu(p^{1+\nu}/\sqrt q)$ slopes off one line, which suffices with $\nu=\epsilon/4$. If the line contributes to $B$ then its primitive norm exceeds the threshold, so its slope bound $O_\nu(p^{1+\nu}/\sqrt{m_{\alpha,q}})$ suffices as well.

Now $\operatorname{tr}(BA)\gg_c pH$ by the retained column masses. On the other hand every column sum of the nonnegative square matrix $BA$ is $O_\epsilon(p^{1/2+3\epsilon/4} H)$ by (1) and the full column bounds for $A$. This bounds the moduli of all eigenvalues by the induced one-norm. Since the number of nonzero eigenvalues with algebraic multiplicity is at most the rank,
$$
                        \operatorname{rank} A\ge\operatorname{rank}(BA)
                                      \gg_{c,\epsilon}p^{1/2-3\epsilon/4}.
$$
This argument never drops the small-norm coordinates in the arithmetic matrix.

## 3. Both products at once

Subtracting the same base column from each column costs at most one rank, including when the base was removed from the retained set. The resulting entries are three times the log-weighted valuations of the rational ratios in the statement. Row scaling does not change the rank, and the integer valuation matrix has the same rank over the rationals and the reals. Both separate ranks therefore exceed $4\lceil p^{1/2-\epsilon}\rceil$ for $p$ sufficiently large. Select the required independent columns in the first set. Omit their numerator labels in the second set, and pass to the quotient by the first span. This loses at most twice the number just chosen from the second rank. Select the required independent columns in this quotient. Independence on the allowed prime rows proves the stronger assertion modulo the prescribed support.
