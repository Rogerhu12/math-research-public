# The original supersingular unit line at fourth precision

Use the same \(E_d,K,\omega,p,q=p^2,N=q-1,B_a,r,Z\) and \(S_{d,s},M_{d,p}\) as in the accompanying calculation of the first return. All study primes here are inert and sufficiently large to be outside the fixed old exceptions. Denote by \(\mathcal O\) the unramified integer ring of \(K_p\). The formal primitive
\[
 I(Z)=\int_0^Z B_a\,\omega,\qquad
 A_j=[Z^{jN}](B_a\,\omega/dZ),\qquad
 b_N=[z^N]B_a
\]
includes the actual \(f=8d\) old row. Write \(e_\chi^+\) for the Teichmüller projection with weight \(+1\) in the chosen \(\mathcal O\)-coordinate, so that \(e_\chi^+I(t)=N^{-1}\sum_{\xi\in\mu_N}\xi^{-1}I(\xi t)\) for a nonzero division point \(t\) in the Honda coordinate. \(A_0=B_a(O)=0\). Integrality holds for all \(A_j\); the unit \(\omega/dZ=l_H'(Z)\) reduces to 1. We prove the following necessary condition:
\[
 \Sha(E_d/\mathbf Q)[p]\ne0\quad\Longrightarrow\quad
 b_N\in p^3\mathcal O,\qquad
 p^{-3}b_N\equiv -u^{-1}([S_{d,s}]_w+M_{d,p})^p\bmod p. \tag{3}
\]
Here \(b_N=f^{q-1}\Omega_d^{-q}L_{(f)}(\bar\psi_d^{\,q},q)\) is the actual normalized primitive-weight endpoint of R294, since \(q\equiv1\bmod4\). The implication also holds under the alternative hypothesis \(\ell\ge4\) on the original R159 class length. On the common Chebotarev set both inhomogeneous terms \([S_{d,s}]_w\) are nonzero.

**The actual global unit.** Let \(G=\Lambda_b/\Lambda_b(O)\) be the smoothed integral rational function of R159, where \(b>1\) is the fixed smoothing integer (called \(a\) in R159). Its constant is immaterial for each nontrivial projection. Set \(\lambda=(f_0/f)\varepsilon(b_0)\) in the notation of R290, in which \(b_0\) specifies the original primitive old point. At all the study places under consideration \(\lambda\in\mathcal O^\times\), \(b^2-b\) is a unit, and \(p\nmid 12f\). For a primitive row with additive variable \(z\), the identity for the full old orbit in R290 and the absolutely convergent expansion in R294 give, at every \(k\equiv1\bmod4,\ k\ge5\),
\[
 [z^{k-1}]\,D\log G
   =12 f\, \lambda^k (b^2-b^k)[z^{k-1}]B_a .
\]
To recall the full modulus, each prime-to-\(f_0\) ideal has precisely one generator \(m\) with \(\varepsilon(m)=\varepsilon(b_0)\). The complete modulo-\(f\) weighted sum contributes its four Gaussian associates exactly once after division by 4; the ideals are the same since the two moduli have the same prime support. This explains both the finite character and the power of \(f_0/f\). Integrating and projecting the function to the \(\mu_4\)-weight \(+1\) gives an equality of formal power series
\[
 (\log G)_1(Z)
   =12f\{ b^2 I([\lambda]Z)-I([b\lambda]Z)\}+c\,l_H(Z).
\]
Only the linear coefficient is not determined by the preceding identities. Every term in this formula converges in the open unit disk; integration of integral power series introduces only the usual integer denominators. Since \(l_H(t)=0\), \([\lambda]t=[\tilde\lambda]t=\tilde\lambda t\) and similarly for \(b\), the complete true specialization is
\[
 e_\chi^+\log G(t)=12f\,\tilde\lambda\,(b^2-\tilde b)\,e_\chi^+ I(t). \tag{4}
\]
The tildes denote Teichmüller lifts from \(\mathbf F_q^\times\). The scalar is a \(p\)-unit. In particular \(\chi^1\) throughout this calculation is the one in the full global units of \(K(E_d[p])\); the weight \(p-1\) derivative in the distinct finite-order character of R282 is not substituted.

**Convergent digits.** The true \(t\) has \(v(t)=1/N\). From \(l_H(t)=0\) one gets
\(t^N/p=1+O(p^{q-1})\), because the next term \(t^{q^2-1}/p^2\) has valuation \(q-1\), and subsequent terms have higher valuations. The polynomial Lubin–Tate coordinate with \([-p]X=-pX+X^q\) would give literal equality \(t^N=p\); this change is unnecessary. Termwise Teichmüller projection of the single analytic integral yields
\[
 \frac{e_\chi^+ I(t)}t=\sum_{j\ge0} \frac{A_j(t^N)^j}{1+jN}
 \equiv \frac{A_1}{p}+\frac{p^2 A_2}{2q-1}\pmod{p^3}. \tag{5}
\]
Indeed \(j=0\) contributes zero and \(1+N=q\); replacing \(t^N\) by \(p\) at \(j=1\) introduces valuation at least \(q-2\). For \(j\ge3\), if \(j\not\equiv1\bmod p\), its denominator is a unit. Otherwise \(j\ge p+1\), and \(1+j(p^2-1)<p^{j-2}\) for \(j\ge p+1,\ p\ge7\), so \(j-v_p(1+jN)\ge3\). The valuations tend to infinity. In the logarithm \(l_H(Z)=Z-Z^q/p+\cdots\), substitution in \(B_a\) leaves its degree-\(N\) coefficient unchanged, and its derivative at degree \(N\) can only multiply \(B_a(O)=0\); hence \(A_1=b_N\) exactly in characteristic zero. In characteristic \(p\), \(A_2\) is the true Honda coefficient of the accompanying transfer formula, with its second-kind correction.

**The extra digit in one local component.** Let \(L=K_p(E[p])=K_p(t)\) and \(U_L^j=1+t^j\mathcal O_L\). For an arbitrary local unit \(y\), divide it by its residue Teichmüller lift and write the result as \(H(t)\) with \(H\in1+X\mathcal O[[X]]\). Such an expansion exists since \(L/K_p\) is totally ramified of degree \(N\), with \(t\) a uniformizer and unchanged residue field. For example use the digit expansion in powers of \(t\), after fixing the initial unit. In the chosen component the normalized log has
\[
 p\,t^{-1}e_\chi^+\log y\in\mathcal O,\qquad
 p\,t^{-1}e_\chi^+\log y\bmod p
  =([X^{q-1}]H'/H)\bmod p=\bar H'(0)^q\in\mathbf F_q. \tag{6}
\]
The same convergent computation as (5) proves the first equality, now retaining the constant \(H'(0)\) before multiplication by \(p\). Two successive Cartier operators on the logarithmic differential \(dH/H\) prove the second. Its value is the first \(t\)-digit, which depends only on \(y\bmod U_L^2\). Both (5) and (6) belong to \(K_p\): division by \(t\) removes the chosen tame character. The first equality in (6) uses the residue field of this specific degree-\(N\) extension; it does not identify the full rational idempotent of the local units with a single rank-one lattice.

We identify this one digit with the local Selmer condition carefully. Rubin's CM lectures, Definition 6.7, Lemma 6.8 and Theorem 6.9 (printed pp. 25–26), give \(\delta_1(y)=\langle R,y\rangle_{-p}\) after choosing \(R\in\widehat E(K_p)\) with Néron logarithm \(-p\). The target is \(E[p]\), and the map on local units is onto. The field over which this pairing is read is \(M=L(P)\), for \([-p]P=R\). In any integral strict formal parameter \(v_K(P)=1/q\): the preparation polynomial has its single Newton slope \(-1/q\), because \([-p](X)\equiv X^q\bmod p\) and \(v_K(R)=1\). The extension has degree at most \(q\) and is Galois over \(L\), since all translates by \(E[p]\) already have their differences defined over \(L\). The value group contains both \(1/N\) and \(1/q\), so \(e(M/L)=q\) and the Galois group is all \(E[p]\). The ratio \(t/P\), referring to the corresponding formal-parameter values, is a uniformizer of \(M\). For \(\sigma\ne1\), the difference \(\sigma P-P\) has valuation \(1/N\) in \(v_K\). This follows by expanding the integral formal law \(F(P,[\xi]t)-P=[\xi]t\cdot (1+O(P,t))\). Therefore
\[
 v_M\big(\sigma(t/P)-t/P\big)
  =qN\,(2/N-2/q)=2 .
\]
The extension has a single lower and upper ramification break 1. Local reciprocity sends \(U_L^2\) trivially and identifies \(U_L^1/U_L^2\) with the Galois group (both groups have order \(q\)). Thus \(\delta_1(y)=0\) on units exactly when the first \(t\)-digit vanishes. This argument concerns the particular Kummer extension of Rubin's point \(R\); it does not impose p-divisibility on both local components of the rational isotypic unit lattice.

Let \(r,\ell\) be the original class rank and length over the unramified coefficient ring in R159, and \(s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)\). Rubin's original bounds give \(r\le s\le r+1\), \(r\le\ell\). The dimension of \(\operatorname{Sel}_p(E/K)\) over \(\mathbf F_q\) equals \(s\). Indeed restriction to the quadratic field with \(p\) odd identifies the invariants with \(\operatorname{Sel}_p(E/\mathbf Q)\), including the usual local conditions; on this \(\mathbf F_q\)-space the involution is semilinear for the nontrivial automorphism, so ordinary Galois descent gives the dimension formula. By the idèle exact sequence in the proof of Rubin, Corollary 6.10, if \(\delta_1\) on the global units is nonzero, it is onto the irreducible target by equivariance. The local quotient then vanishes, and the \(\mathbf F_q\)-dimension of the usual Selmer group over \(K\) equals \(r\); the ideal of the unique study place has order prime to \(p\). In particular \(s>r\) implies \(\delta_1\) is zero on every global unit. This applies at inert study places directly in Theorem 6.9. [Rubin, CM lectures, §6.3](https://swc-math.github.io/aws/1999/99RubinCM.pdf#page=25)

R159 gives \(R\,e_\chi G(t)=p^\ell U\) for the full global unit lattice \(U\), modulo roots of unity; \(\Lambda_b(O)\) has no nontrivial projected contribution. If \(\ell\ge4\), (6) already gives \(t^{-1}e_\chi^+\log G(t)\in p^3\mathcal O\). If \(\Sha[p]\ne0\), the established evenness and Mordell–Weil rank two give \(s\ge4\). The only remaining case is \(r=\ell=3\), \(s=4\). Then \(\delta_1\) is zero on global units, so (6) gives \(t^{-1}e_\chi^+\log U\subseteq\mathcal O\) in this one coordinate. Multiplying by \(p^\ell\) gives the same \(p^3\) bound. Passing to \(\mathcal O\)-multiples or a rational isotypic projection does not affect this implication: the linear functional (6) transforms by the specified Teichmüller scalar on the chosen coordinate. This proves the required precision of the actual original log via (4).

Insert this bound into (5). First \(A_1\in p^3\mathcal O\). After division by \(p^2\), reduction modulo \(p\) gives \(A_1/p^3=A_2\bmod p\) because \(2q-1\equiv-1\bmod p\). This proves (3). A violation therefore proves \(\Sha(E_d/\mathbf Q)[p^\infty]=0\) for that study prime. On the common Frobenius subray the two fixed nonzero terms \(S_{d,s}\) are established independently of this implication. The analytic central values and the second-kind coefficients on the remaining sides of (3) vary with \(p\); the first-return proof does not identify the two curves' mixed coefficients with a single shared multiple of \(J_{d,1}\).

## Registration and verification

This is R57 Supplement 300. The accompanying first-return calculation is now [Supplement 299](R57-two-hundred-ninety-ninth-supplement-the-first-original-index-return-and-its-honda-correction.md). Root read the complete 10,187-byte draft and independently checked the local degree, ramification break, convergent tail and the remaining class-rank-three case. The independent reviewer read the complete argument. Root also read Rubin's CM lectures, section 6.3, Definition 6.7, Lemma 6.8, Theorem 6.9 and the full proof of Corollary 6.10 on printed pages 25–27, including its idelic quotient and irreducible local target.

The proof keeps the entire original Kummer condition and its full residual Selmer group, including contributions from a finite Sha quotient. It treats the local rational isotypic component as having two coordinates; only the explicitly defined logarithmic coordinate is used in this supplement. The study-prime Euler factor is not deleted. This necessary condition supplies no infinite set of its violations and does not settle G1 or G2.
