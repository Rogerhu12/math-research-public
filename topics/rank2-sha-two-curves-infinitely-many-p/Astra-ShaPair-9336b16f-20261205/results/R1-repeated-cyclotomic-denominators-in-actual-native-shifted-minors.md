# R1 — Repeated cyclotomic denominators of actual native shifted minors of one dilation

**Proved intermediate result; not a Sha finiteness theorem.** Fix either original Robert derivative \(f=f_d\), \(d=137,219\), of 93e06dda R32–R36, over a fixed number field \(K\) of definition on \(E:y^2=x^3-x\). Use the invariant formal coordinate \(dz=dx/(2y)\), the algebraic parameter \(t=-x/y\), \(u=t^2\), and \(\xi=z^2\). The actual even function \(f\) is zero at \(O\) and has surviving simple poles. Put
\[
 f(z)=\sum_{s\ge1}a_s z^{2s},\qquad
 Y_{r,b}(z)=\sum_{s\ge1}\frac{a_s z^{2s}}{(b^{2s}-1)^r}.
\]
Here \(r\ge1\) is fixed, and the integer \(b>1\) fixes the old marks as in R32. The genuine native shifted coefficient matrix has rows \(i=0,\ldots,J\), columns \(a=0,\ldots,L\), and entries
\[
 \mathcal T_{i,a}=[u^i](u^aY_{r,b}(z(t))).
\]
Let \(D_{J,L}(b)\) be the least positive rational integer clearing all its \((L+1)\)-row minors into \(\mathcal O_K\).

There exist fixed constants \(c_d,C_{d,r}>0,J_d\) such that for \(J\ge J_d\), \(0\le L\le J/4\),
\[
 \log D_{J,L}(b)\ge (L+1)
       (c_d r J^2\log b-C_{d,r}J^2\log(2J)).                 \tag{1}
\]
In particular there is a fixed \(\delta>0\) for which this is \(\gg_{d,r}(L+1)J^2\log b\) whenever \(J_d\le J\le b^\delta\) and \(b\) is sufficiently large. This concerns the actual unscaled \(r=2,4\) inverses and the common denominator of **all** shifted minors of one inverse. It does not bound a particular chosen Padé minor, a saturated lattice after rational column operations, or a multi-dilation image.

## 1. Nonzero coefficients from the genuine polar sets

93e06dda R33 (bc8bc9360d568cf3723bc2744c6190ab383694a4, "The two fixed meromorphic rows") proves the asserted evenness, zero constant, and surviving simple poles of the actual signed derivatives. R32 gives the displayed centered inverse. The proof below needs no usual-primary failure assumption.

The even meromorphic function \(f(z)\) descends to \(F(\xi)\) on the plane. A nonzero pole \(z_0\) of residue \(\rho\ne0\) gives a genuine simple pole \(\lambda=z_0^2\) of residue \(2z_0\rho\); by evenness the computation from \(-z_0\) gives the same residue. Let \(R>0\) be the minimum pole modulus of \(F\), and let \(\lambda_1,\ldots,\lambda_h\) be its distinct poles on this circle, with residues \(r_j\ne0\). Choose \(R'>R\) with no further poles in the closed disk. Subtracting the partial fractions and applying Cauchy's estimate gives
\[
 a_s=-\sum_j r_j\lambda_j^{-(s+1)}+O((R')^{-s}).
\]
The vector \((R^{s+m}a_{s+m})_{0\le m<h}\) differs by \(O((R/R')^s)\) from the product of the invertible fixed Vandermonde matrix \(((R/\lambda_j)^m)_{m,j}\) and the vector \((-r_j/\lambda_j)(R/\lambda_j)^s\). The latter has constant positive norm. Thus at least one coefficient in each sufficiently late block of \(h\) consecutive indices is nonzero.

Put \(\mathcal K_J=\{k:J/2<k\le3J/4,\ a_k\ne0\}\). Then \(|\mathcal K_J|\gg_d J\), and \(\sum_{k\in\mathcal K_J}\varphi(k)\gg_d J^2\): indeed
\[
 \sum_{n\le J}\frac n{\varphi(n)}
 =\sum_{n\le J}\sum_{m\mid n}\frac{\mu^2(m)}{\varphi(m)}
 \le J\prod_{\ell\ {\rm prime}}(1+1/(\ell(\ell-1))).
\]
Markov's inequality gives a fixed bound for \(k/\varphi(k)\) on a positive proportion of \(\mathcal K_J\). All these indices exceed \(J/2\).

## 2. Fixed coordinate denominators, including negative powers

Write \(\xi=u h_0(u)\) where \(h_0(t^2)=(z(t)/t)^2\), \(h_0(0)=1\). There is a positive rational integer \(A_J\), independent of the dilation, such that
\[
 \log A_J=O_d(J\log(2J)),\quad A_Ja_s\in\mathcal O_K\ (s\le J),\quad
 A_J[u^m]h_0(u)^e\in\mathcal O_K\ (m\le J,\ e\in\mathbf Z).           \tag{2}
\]
Indeed \(x(t)=(1+\sqrt{1+4t^4})/(2t^2)\), \(y=-x/t\), and \(\omega=(1+4t^4)^{-1/2}dt\). A fixed rational function regular at \(O\) has Taylor coefficients with denominators dividing \(c^{n+1}\) in degree \(n\), for a fixed integer \(c\): substitute the algebraic Laurent expansions of \(x,y\) into its fixed numerator and denominator, remove the initial denominator monomial and invert the unit series by a geometric expansion, clearing the leading algebraic coefficient and the finitely many coefficients of the rational function. The invariant derivation \((1+4t^4)^{1/2}\partial_t\) has integral series coefficients (or one can pay an exponential fixed power of 2). Its \(2s\)-th iterate at the origin uses only derivatives in degrees at most \(2s\) with integral coefficients. Thus \(a_s=D^{2s}f(O)/(2s)!\) has denominator dividing \(c^{O(s+1)}(2s)!\), with a fixed integer exponent constant.

The coefficients of \(z(t)/t-1\) in degree \(n\ge1\) have denominators dividing \(n+1\), by integrating the displayed integral differential. A product contributing to degree \(2m\) in \((z(t)/t)^{2e}\) uses positive degrees \(n_j\) with \(\sum n_j=2m\); its denominator divides \(\prod(n_j+1)!\mid(4m)!\). Binomial coefficients for all integer \(2e\) are integral, including negative integers. Thus \(A_J=c^{C(J+1)}(4J)!\) with fixed \(C\) suffices. Also for \(a_k\ne0,\ k\le J\),
\[
 \log|N_{K/\mathbf Q}(A_Ja_k)|=O_d(J\log(2J)).                       \tag{3}
\]
All finitely many embeddings of \(K\) give fixed analytic germs at zero, so \(|\sigma(a_k)|\le C_1^{k+1}\) by Cauchy's estimate. Combine with (2) and fixed degree. The norm in (3) is a nonzero integer.

## 3. Complete triangular singular block over the dilation parameter

Set \(B=b^2\). For \(k\in\mathcal K_J\), take the square minor \(T_k(B)\) consisting of rows \(k,k+1,\ldots,k+L\) and all columns. Every index used is positive and at most \(J\). Separating the one term with index \(k\) gives
\[
 T_k(B)=\frac{a_k}{(B^k-1)^r}U_k+R_k(B),\qquad
 (U_k)_{i,a}=
 \begin{cases}[u^{i-a}]h_0(u)^k,&i\ge a,\\0,&i<a,\end{cases}           \tag{4}
\]
where \(0\le i,a\le L\). Here \(R_k(B)\) is the actual remaining terms of the native coefficient matrix. The matrix \(U_k\) is lower triangular unipotent, and its inverse is the truncated Toeplitz matrix of \(h_0(u)^{-k}\). Both obey (2).

For indeterminate \(B\), at any primitive \(k\)-th root \(\zeta\) the remainder is holomorphic, since no other \(s\le J\) is a multiple of \(k\) (\(2k>J\)). The coefficient of the leading pole of \(\det T_k(B)\) is the nonzero scalar leading pole coefficient of \(a_k/(B^k-1)^r\), raised to the power \(L+1\), times \(\det U_k=1\). Therefore its pole order is **exactly** \(r(L+1)\) at every such root. The common polynomial denominator in \(K[B]\) of the maximal minors is divisible by
\[
 \prod_{k\in\mathcal K_J}\Phi_k(B)^{r(L+1)},                           \tag{5}
\]
whose degree is \(\gg_d r(L+1)J^2\). This is an exact statement for the variable \(B\), not an assumption that coprime polynomials have coprime specialized values.

## 4. Specialization with numerator and inverse-coordinate losses

Let \(\ell\nmid k\) be a rational prime dividing \(\Phi_k(B)\). Then \(B\) has order exactly \(k\) modulo \(\ell\), and \(\ell\ne2\) since \(B\) is a square and \(k>1\). Choose a prime \(\mathfrak l\) of \(K\) above \(\ell\) and normalize \(v=v_{\mathfrak l}\) by \(v(\ell)=1\). Put \(m=v_\ell(B^k-1)=v_\ell(\Phi_k(B))\). No other \(s\le J\) has \(\ell\mid B^s-1\). By (2), all entries of \(R_k(B)\) have valuation at least \(-2v_\ell(A_J)\), and all entries of \(U_k^{-1}R_k(B)\) at least \(-3v_\ell(A_J)\). Factor (4) using \(\det U_k=1\). If
\[
 rm>v(a_k)+3v_\ell(A_J),
\]
the matrix after extracting \(a_k/(B^k-1)^r\) is \(I\) plus a matrix all of whose entries have strictly positive valuation. Its determinant is a unit, giving \(v(\det T_k(B))=(L+1)(v(a_k)-rm)\). Otherwise the following claimed bound is nonpositive and valid trivially. Clearing the minor thus gives
\[
 v_\ell(D_{J,L}(b))
 \ge (L+1)(rm-v(A_Ja_k)-2v_\ell(A_J)).                               \tag{6}
\]
This argument retains the whole inverse triangular block and charges the repeated diagonal, including possible divisibility of the numerator at primitive primes.

To justify the cyclotomic assertions, for odd \(\ell\nmid B\) set \(d_0=\operatorname{ord}_\ell B\). Lifting the exponent gives \(v_\ell(B^s-1)=0\) unless \(d_0\mid s\), and then \(v_\ell(B^{d_0}-1)+v_\ell(s/d_0)\). The factorization into \(\Phi_j(B)\) assigns this uniquely to \(j=d_0\) (initial valuation) and \(j=d_0\ell^a,\ a\ge1\) (valuation one each). For \(\ell=2,\ B\) odd, \(B\equiv1\bmod8\), so \(v_2(B^s-1)=v_2(B-1)+v_2(s)\), and the same assertion holds for \(k>1\) at powers of two. Primes dividing \(B\) contribute nothing. Consequently the nonprimitive logarithmic contribution of all primes dividing \(k>1\) to \(\log\Phi_k(B)\) is at most \(\log k\).

The primitive rational prime sets for different \(k\) are disjoint. Since \(A_Ja_k\) is integral, \(\sum_\ell v_{\mathfrak l}(A_Ja_k)\log\ell\), over any one chosen place for each selected rational prime, is at most \(\log|N(A_Ja_k)|\). This follows from the ideal norm formula; normalization by \(v(\ell)=1\) decreases the individual local exponent. Sum (6) over the disjoint prime sets:
\[
 \log D_{J,L}(b)\ge (L+1)\sum_{k\in\mathcal K_J}
 (r\log|\Phi_k(B)|-r\log k-\log|N(A_Ja_k)|-2\log A_J).
\]
For \(B=b^2\ge4\) the Möbius product gives
\[
 \log|\Phi_k(B)|=\varphi(k)\log B+
        \sum_{d\mid k}\mu(k/d)\log(1-B^{-d})
       =2\varphi(k)\log b+O(1)
\]
with uniform error bounded by \(\sum_{d\ge1}|\log(1-4^{-d})|\). By (2), (3) and section 1 this proves (1), and the claimed positive short-window lower bound follows by choosing \(\delta>0\) sufficiently small.

## Scope

This is a lower bound for **all** maximum-column-count minors of the original single-dilation native shift family. The error \(O((L+1)J^2\log J)\) can dominate when \(J=X^a,b=(\log X)^{O(1)}\), the long window of R32/R37. We do not transfer this obstruction to a selected minor, a different column lattice, or a joint multi-dilation image. The latter may admit much smaller denominators. In particular the scalar common gcd/lcm of R37 cannot simply be substituted for the single-base shifted-minor denominator.

Sources: 93e06dda R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f), R33 (bc8bc9360d568cf3723bc2744c6190ab383694a4), R36 (fb8753834dea0a2cf705d7aaa39d8deee791d431), R37 (f5766f929f065ab0c5d39383efa3c3264ff34bba). #84 and #86 separately pursue the multi-dilation native image and local Smith factors, not the single-base denominator lower bound. No new study prime has been proved successful, and neither main target is proved.
