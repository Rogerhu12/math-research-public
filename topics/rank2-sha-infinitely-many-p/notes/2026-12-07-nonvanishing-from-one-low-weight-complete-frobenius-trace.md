# Detecting infinitely many nonzero reductions of a complete Frobenius trace of weight at most two

This lemma describes one sufficient comparison for a complete coefficient in [R1229](../results/R1229-four-native-coefficients-for-the-inert-plus-quadratic-term.md) or [R1231–R1232](../results/R1232-three-complete-low-index-terms-for-the-native-inert-coefficient.md). The comparison is an additional hypothesis.

Fix a finite Galois extension $L/\mathbb Q$ and a conjugacy-stable set $\mathcal C\subseteq\operatorname{Gal}(L/\mathbb Q)$ of allowed Frobenius elements. A class of good primes inert in the specified CM field is of this form. Fix a prime $\ell$ and a continuous finite-dimensional $\ell$-adic representation of $G_{\mathbb Q}$ unramified outside finitely many primes. Write $a_p$ for its trace at an unramified $p\ne\ell$. Assume that for allowed primes outside a finite set,
$$
 a_p\in\mathbb Z,\qquad |a_p|\le C p
$$
with one constant $C$. For instance, a rational integral Frobenius trace whose eigenvalues have weights at most two satisfies this bound by summing their absolute values. A fixed finite integral linear combination of such traces is also allowed.

Let $H(p)$ be a scalar or vector of **complete** native coefficients, such that
$$
 H(p)=0\quad\Longrightarrow\quad p\mid a_p
 \tag{1}
$$
outside finitely many allowed primes. Suppose that at one good allowed $p_0\ne\ell$ the trace satisfies $a_{p_0}/p_0\notin S$, where $S=\mathbb Z\cap[-C,C]$. In particular it suffices that $a_{p_0}\in\mathbb Z$ and $p_0\nmid a_{p_0}$.

**Conclusion.** A positive-density Chebotarev set of the allowed primes has $H(p)\ne0$.

Choose the Frobenius convention and cyclotomic factor $\chi_\ell$ consistently so that $\chi_\ell(\operatorname{Frob}_p)=p$. The continuous class function
$$
 t(g)=\chi_\ell(g)^{-1}\operatorname{Tr}(\rho_\ell(g))
$$
satisfies $t(\operatorname{Frob}_p)=a_p/p$. If the opposite Frobenius convention is used for $\rho_\ell$, use the corresponding inverse cyclotomic factor. The same construction is linear in traces. The finite set $S$ is closed in the coefficient field. Thus the inverse image of its complement contains an open neighborhood of an element $g_0$ representing $\operatorname{Frob}_{p_0}$. Choose an open normal subgroup $U\subset G_{\mathbb Q}$ such that $g_0U$ is contained in that neighborhood and $U$ fixes $L$. All conjugates of $g_0U$ still avoid $S$ under $t$ and project to $\mathcal C$. By Chebotarev, primes in the conjugacy class of $g_0$ in $G_{\mathbb Q}/U$ have positive density. After the finitely many exclusions, $p\mid a_p$ would imply $a_p/p\in S$. Therefore $p\nmid a_p$ throughout the resulting set, and (1) proves the conclusion.

If a fixed higher-weight trace is expected, the identical argument works with any fixed integer $r\ge1$ such that $|a_p|\le C p^r$ and joint vanishing implies $p^r\mid a_p$. The continuous function is then $\chi_\ell^{-r}\operatorname{Tr}\rho_\ell$, and the witness is $a_{p_0}/p_0^r\notin S$. Thus a geometrically justified division by a fixed power $p^{r-1}$ before reading the final residue is allowed. The required divisibility concerns the entire integral trace.

The same proof applies with $a_p$ integral in a fixed number field $F$ when every archimedean conjugate satisfies the indicated bound and (1) gives $a_p\in p\mathcal O_F$. The possible quotients then belong to a finite subset of the Minkowski lattice of $\mathcal O_F$. Divisibility at only one prime over a split $p$ requires additional input before this version applies.

For the fixed family $E_{37},E_{37^3}$ one can take $H(p)=(h_{3,1}(p),h_{3,3}(p))$. Its nonzero values on the Chebotarev set would imply that one fixed member has finite entire usual primary group for infinitely many distinct $p$. A residue computation at $p_0$ can supply the witness when a comparison at that prime identifies it with a unit multiple of the reduction of the full trace. An implication in the direction (1) alone does not deduce $p_0\nmid a_{p_0}$ from $H(p_0)\ne0$.

For a mixed Galois representation the trace is the sum of the traces of the graded pieces. A scalar defined by an off-diagonal crystalline Frobenius entry with a de Rham marking needs a separate comparison with such a class function. The three-term identity of R1232 preserves the native coefficient and has not yet supplied (1) for a trace meeting these hypotheses. In particular the nonzero contribution already detected for $E_{39}$ at $p=7$ cannot on its own provide that comparison.
