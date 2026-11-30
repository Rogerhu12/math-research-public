# R1082：完整换参补偿抵消后原全读数的三个固定临界值

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

此前W/Z的p/64项确实存在。下面先把全部修正放进同一原I′=G和真实Wronskian，再证明其整体在所需精度消去；因此这次删除有完整整性依据。所得三个固定临界值仍按唯一规定组合，未由单项非零推断组合非零。

Keep precisely the data of [E1--E3](R1082-one-cayley-primitive-original-trace.md): \(p\ge11\) inert, \(m=p+1,\ c=B_0/p,\ P=p/B_0,\ N=3m+1\). All full tame marks in the true \(E_{137}\) source are retained. In the central disk \(z=W(Z)/(1+cZ^m)\), write \(z_0=Z/(1+cZ^m)\). The previously checked finite Dwork congruence \(W/Z=1+pK(Z)\) holds through degree \(3m\). Its leading correction is \([Z^2](W/Z)\equiv p/64\bmod p^2\). The argument below keeps this correction until after placing it in the *whole* physical Cayley primitive.

**F1. An integral differential operator with one controlled denominator.** Put \(T(Z)=R(\lambda(Z))A(\lambda(Z))\). The actual origin input gives \(T\in Z^2O[[Z]]\) to the needed degree. Here \(O\) is the appropriate finite unramified valuation ring. Write
\[
 D=W'(1+cZ^m)-mcZ^{m-1}W
     =\frac{4\lambda'(Z)}{(4-\lambda(Z)^2)A(\lambda(Z))^2}.
\]
The second equality is the actual Picard--Fuchs Wronskian for \(z=V/U\). In particular \(D\) and \(D^{-1}\) are integral units to the required order. Integrality of \(\lambda(Z)\) through degree \(3m+2\) follows directly from \(B/B_0,A\) and their inverses/binomial powers there, since \(4m+2<p^2\). Thus
\[
 z\,\partial_z=(W/D)(1+cZ^m)\partial_Z,\qquad
 G(z(Z))=T(Z)(1+cZ^m).
\]
The summand \((W/D)\partial_Z\) preserves every \(Z\)-adic order ideal with integral coefficients. The other summand introduces one power of \(c\) and increases the \(Z\)-adic order by at least \(m\).

For \(r\ge1\) let \(B_r(Z)=z(Z)^rG^{(r-1)}(z(Z))\). Then \(B_1=WT\) is integral and divisible by \(Z^3\). The exact recurrence \(B_{r+1}=(z\partial_z-r)B_r\) gives
\[
 B_r\ \in\ \sum_{j=0}^{r-1} p^{-j} Z^{3+jm} O[[Z]]
                      \pmod {Z^{N+1}} .
\]
In particular the coefficients of every \(B_r\) through \(N\) have valuation at least \(-\min(r-1,2)\); \(3+3m>N\). This statement uses the full identity for \(G\) on the true branch.

**F2. The alternate coordinate costs at least four after normalization.** Put \(\delta=1-Z/W=pK/(1+pK)\) to the indicated order. As a formal Taylor identity at the genuine central \(z\), with \(I'=G\),
\[
 I(z)-I(z_0)=\sum_{r\ge1}\frac{(-1)^{r-1}}{r!}\delta^r B_r .
\]
All computations take place in the truncated characteristic-zero ring. Since \(\delta\) starts at positive \(Z\)-degree the sum is coefficientwise finite; its coefficients through \(3m\) are in \(pO\), which suffices because \(B_r\) starts in degree three. For \(r=1,2\) the respective costs from F1 are zero and one power of \(p\). For \(r\ge3\) the cost is at most two powers, and \(r-v_p(r!)\ge3\) for \(p\ge11\). Consequently every coefficient through \(N\) of \(I(z)-I(z_0)\) is in \(pO\). Multiplication by \(P^3\) kills the entire correction modulo \(p^4\).

**F3. Three fixed critical values, with their actual coefficients.** In E1 one may therefore replace \(z(Z)\) by \(z_0\), at this precision and only after the full transposition. Expanding \(I(z_0)=\sum g_n Z^{n+1}(1+cZ^m)^{-(n+1)}/(n+1)\), only \(n=0,m,2m,3m\) can contribute to degree \(3m+1\), and \(g_0=0\). The result on the original marked trace is
\[
 C^{\rm norm}\equiv-\frac{h_0 b_p d_0}{p^2-1}
 \left(P^3g_{3m}-(3m+1)P^2g_{2m}
 +\frac{(3m+1)(m+2)}2\,P g_m\right)\pmod {p^4}.
\]
Here all \(g_n\) belong to the *same fixed* Cayley expansion of the transported source. With the single transported finite-character phase removed, the companion calculation identifies for even \(n\)
\[
 g_n=\frac{4f}{\Omega_J}
 \left(\frac{\pi f}{2\bar f\Omega_J^2}\right)^n
 L(\bar\psi^{\,2n+1},n+1).
\]
The removed phase is common to all three entries and is a \(p\)-unit. The letter \(\pi\) in this last Archimedean formula is the real circle constant. Each of \(P^3g_{3m},P^2g_{2m},Pg_m\) is in \(pO\) by E3. The true bad implication supplies divisibility of the displayed combination by \(p^4\). Establishing a smaller valuation on infinitely many research primes remains necessary.


## 有限jet与物理相位核对

For the slightly enlarged jet in F1, the inequality 4m+2<p² rules out higher prime-power factorial terms. The one-p counts also have the required sign: for the coefficient B_(2r)=p U_(m+2r), put 2n=m+2r<=4m+2. Its valuation is 1+2#{0<=j<n:p divides 4j+1}-floor(2n/p). The numerator multiples start at 3p and 7p. Before the first one the denominator count is at most one; before the second it is at most three; after the second it is at most four in this range. Thus every such B coefficient is integral. Inverting its unit constant and taking the exponent 1/m preserve integrality, and compositional inversion gives the needed lambda jets. This accounts for the derivative in D; no omitted high coefficient is assumed integral.

Write g_n^+ for the coefficients in the [fixed marked Cayley theorem](R1082-fixed-marked-cayley-critical-coefficients.md). The g_n used in F1--F3 are exactly epsilon(c_sigma)^(-1)g_n^+. Consequently the common phase remains outside the entire three-term expression. Likewise b_p and d_0 remain the actual physical crystalline and angular units. The [primitive Tate cup](R1082-primitive-cup-finite-sha-residual-condition.md) still identifies the valuation of this complete quantity with the same finite companion component; the sufficient bound on infinitely many p has not been established here.
