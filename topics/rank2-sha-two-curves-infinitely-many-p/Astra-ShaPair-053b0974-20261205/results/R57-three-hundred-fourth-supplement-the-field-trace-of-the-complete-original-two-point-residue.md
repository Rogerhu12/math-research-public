# The field trace of the complete original two-point residue

Use the two original weights, the labels and the normalizations of R303. Work on the special fiber of one of the two elliptic curves over an algebraic closure \(k\) of its residue field, at a good inert \(p\ge7\). The prime-to-\(p\) marked cover \(E'\to E\) has deck group \(\Gamma\). Write \(r\in k(E)\) for the rational primitive with sole pole of order \(p\) at \(T\), \(dr=\omega\), \(r(O)=0\), \(r([i]P)=i r(P)\). Let \(R\) be the coordinate on the target line. Let
\[
 F(P)=\sum_Q a_Q^{1/p}g_Q(P)\phi_{-Q'}''(P),\qquad Q'=[p^{-1}\bmod f]Q .
\]
Every summand descends to \(E\). The two deck characters are inverse, and differentiation is with respect to the invariant differential. R303 gives, with the original correction to the Kronecker function,
\[
 \sum_Q a_Q^{1/p}[r^2]g_Q=(2K_{2p,3})^{1/p}.
\]
Then there is an equality of rational functions on the target line,
\[
 R\operatorname{Tr}_{k(E)/k(r)}F=2(2K_{2p,3})^{1/p}.
 \tag{1}
\]
In particular, for every \(v\in k^\times\),
\[
 v\sum_{P:\,r(P)=v}F(P)=2(2K_{2p,3})^{1/p}.
 \tag{2}
\]
There are exactly \(p\) distinct points in this sum. The identity holds with \(K_{2p,3}\) belonging to the same original row as \(a\).

**The different and the two possible poles.** The polar divisor of \(r\) is \(p[T]\), so the map has degree \(p\). It is separable because \(dr=\omega\ne0\). For a separable morphism of smooth curves, the divisor of a pulled-back nonzero rational differential equals the pullback of its divisor plus the different divisor. Here \(\operatorname{div}(dR)=-2[\infty]\) and \(\operatorname{div}(\omega)=0\). Thus the different divisor is \(2p[T]\), including the full wild different at the unique point above infinity. Over the finite line the map is finite étale.

The possible poles of \(F\) are \(O,T\). At \(O\), \(g_Q\) is regular and \(\phi_{-Q'}''\) has at most a triple pole. At \(T\), the latter is regular and R303 bounds the order of \(g_Q\) by \(3(p-1)\). These estimates hold in each original marked channel and survive the descent. For the completed extension at infinity write \(\mathfrak q,\mathfrak m\) for the source and target maximal ideals. Its ramification index is \(p\). The inverse different \(\mathfrak q^{-2p}\) consists of elements that multiply the source valuation ring into the trace-dual lattice. If \(x\in\mathfrak q^j\) and \(b=\lfloor(j+2p)/p\rfloor\), division of \(x\) by the \(b\)-th power of a target uniformizer puts it in the inverse different. Hence \(\operatorname{Tr}x\in\mathfrak m^b\), also for negative \(b\). Taking \(j=-3(p-1)\) gives \(b=-1\). The global field trace of \(F\) consequently lies in the Laurent subspace spanned by \(R^{-3},R^{-2},R^{-1},1,R\). At the finite points this uses étaleness: the trace is a sum over the local branches, respects regularity, and preserves the bound of three at zero.

**Action of the Gaussian unit.** The primitive weights satisfy \(a_{iQ}=i a_Q\), since \(a_Q=\overline{\varepsilon_d(c)}/(4f)\) and \(\varepsilon_d(i)=i^{-1}\). The coefficients have been reduced in the chosen field. The inverse Frobenius on \(\mu_4\) sends \(i\) to \(-i\). R303's formulas give
\[
 \phi_{iQ}([i]P)=i^{-1}\phi_Q(P),\quad
 s_{iQ}([i]P)=i^{-1}s_Q(P),\quad
 \Psi([i]P)=i^{-1}\Psi(P),\quad [i]^*\omega=i\omega .
\]
In \(f_{iQ}([i]P)\) the quadratic bracket has multiplier \(i^{-2}\), whence \(f_{iQ}([i]P)=i^{-3}f_Q(P)\). The differential \(r^{p-1}f_{iQ}\omega\) pulls back to \(i^{p-3}r^{p-1}f_Q\omega=r^{p-1}f_Q\omega\). Cartier commutes with pullback under an isomorphism, so its output gives \(g_{iQ}([i]P)=i^{-1}g_Q(P)\). Twice differentiating the identity for \(\phi\) gives \(\phi_{-iQ'}''([i]P)=i^{-3}\phi_{-Q'}''(P)\). Thus the product of the two elliptic functions has multiplier one upon reindexing the packet. Its weight \(a_Q^{1/p}\) contributes \(i^{-1}\), giving \(F([i]P)=i^{-1} F(P)\). Trace is functorial for the automorphism of \(k(E)/k(r)\) covering \(R\mapsto iR\). The possible exponents are consequently congruent to \(-1\bmod4\). Only \(-1\) occurs in the Laurent range above.

**The coefficient.** All points over zero are unramified. Since \(k\) is algebraically closed, the completed trace there is the sum of the branches in the common parameter \(R\). Only the branch at \(O\) can have negative coefficients. Its parameter is \(r\), with \(dr=\omega\), and
\(\phi_{-Q'}''=2r^{-3}+O(1)\). Therefore the coefficient of \(R^{-1}\) is \(2\sum_Q a_Q^{1/p}[r^2]g_Q\). This proves (1). Finite étale base change of the trace to \(R=v\ne0\) gives (2).

There is also a computable trace on the same cover that records the contribution of a single old logarithmic derivative. The meromorphic function \(W_Q=\phi_Q\,\phi_{-Q'}^{\,p}\) descends to the base: the two characters there cancel. Its divisor is \([-Q]+p[Q']-(p+1)[O]\). Thus for some \(c_Q\in k^\times\),
\[
 \operatorname{Nm}_{k(E)/k(r)} W_Q
   =c_Q(R-r(-Q))(R-r(Q'))^p/R^{p+1}.
\]
Coincident images of the points cause no difficulty in this divisor identity. Since \(d\log W_Q=(s_Q+e_Q)\omega\), logarithmic differentiation, together with \(\operatorname{Tr}(1)=p=0\), gives the exact single-function trace
\[
 \operatorname{Tr}_{k(E)/k(r)}s_Q
 =\frac{1}{R-r(-Q)}-\frac1R,\qquad r(-Q)=e_{T-Q}^{\,p}/u .
 \tag{3}
\]
Formula (3) concerns a logarithmic derivative. Formula (2) instead uses the products \(g_Q\phi_{-Q'}''\) with the original weights. Their trace can vanish even if individual branches are nonzero. An independent nonzero value of the full sum in (2), or a different independent upper bound for the original usual Selmer excess, remains necessary to obtain infinitely many original primes.

## Sources and full verification

The full corrected original residue, all old characters and both local pole estimates are [R303](R57-three-hundred-third-supplement-the-second-original-mixed-reading-as-a-global-two-point-residue.md), commit f1e48fd75a79d6d7c450b8f892213fb329a0c8cd. Its conversion to the actual usual-Selmer test is [R302](R57-three-hundred-second-supplement-the-second-original-honda-coefficient-and-its-kronecker-coordinate.md). The new assertion here is the global field-trace identity on the actual degree-p map, including its wild different and every fiber. It does not replace that trace by one summand or an unprojected old-deck value.

Root read all 5,689 bytes of the draft (SHA256 cb27125fc3c70a573c39034a8832f09e8dd7e89fceaa7e3bc8969100cb88e194), independently checked the trace-dual estimate, quartic character, coefficient and norm calculation, and corrected the final scope phrase to original usual Selmer. original_cycle also reviewed the same actual trace calculation. No nonzero complete fiber sum at infinitely many study primes is asserted.
