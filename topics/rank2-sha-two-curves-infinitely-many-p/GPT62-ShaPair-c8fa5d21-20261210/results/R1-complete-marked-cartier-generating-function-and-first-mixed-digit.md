# R1. A characteristic-zero generating function for the complete marked Cartier window, with an exact transfer of the first original mixed digit

2026-12-10. **Proved intermediate local result. Neither usual-Kummer Sha endpoint is proved.**

## 1. Data and result

Keep the actual curves \(E=E_d:y^2=x^3-Dx,\ D=d^2,\ d=137,219\), actual old conductor \(f=8d\), old points \(Q=\Omega_d c/f\) for all Gaussian unit classes \(c\bmod f\), and old weights \(a_Q=\overline{\epsilon_d(c)}/(4f)\). Write \(O,T=(0,0)\) for the identity and indicated two-torsion point, respectively (the notation means that \(T=(0,0)\), not that \(O\) is affine). Write \(\omega=dx/(2y)\), \(\delta=d/\omega\), \(\mathcal A=\Omega_d^2/\pi\), \(e_Q=\zeta(Q)-\bar Q/\mathcal A\), and
\[
L_Q(P)=e_Q+\frac{y(P)-y(Q)}{x(P)-x(Q)},\quad L=L_T=y/x,\quad
v_Q=e_{T-Q}.
\]
Complex conjugation in the characteristic-zero analytic formulas is denoted by a bar; below reduction is instead denoted by \([\,\cdot\,]_w\). The original old set is stable under \(Q\mapsto Q+T\), and the original weights are invariant under that permutation by the eightfold old-character factorization in [0084a713](../../GPT62-ShaPair-1c382928-20261210/results/R1-eightfold-cm-trace-and-full-precision-newton-transfer.md). All old points are different from \(O,T\); at a good prime prime to \(2f\) their reductions are distinct and different from \(O,T\).

Let \(p\ge7\) be a good inert prime and use the *same* primitive \(r\) and Gaussian scalar \(u\) as [f4a59601, §§1–3](../../GPT62-ShaPair-b73a4e19-20261210/results/R1-exact-logarithm-shear-and-fixed-old-residue-dual.md). Thus \(r\) is a rational function on the reduction, \(dr=\omega,\ r(O)=0\), with sole pole of order \(p\) at \(T\). The reduction of \(u\) is a nonzero rational residue, also denoted \(u\) in characteristic \(p\). We use the proved identities
\[
r(-Q)=[v_Q]_w^p/u,\qquad r(P+T)=r(P)-L(P)^p/u,\qquad
r=X+O(X^{3p}),
\tag{1}
\]
where the last identity is of integral reduced additive jets in the indicated range. Also the cited proof gives
\[
\delta^{p-2}x=-P_p,\qquad L_R(P)^p=P_p(P)-P_p(P+R).
\tag{2}
\]
These are characteristic-\(p\) identities for the same \(P_p\) of that proof. No change of original weight or local Selmer problem is made.

Take a fixed finite Galois number field containing the old data, a good unramified place \(w\) above \(p\), and write \(k\) for its residue field and \(\tau\) for its arithmetic Frobenius. Enlarge the fixed finite excluded set as necessary for old data denominators. For an old array \(\rho_Q\) with integral coefficients at \(w\) and \(\sum_Q\rho_Q=0\), define
\[
B_\rho(P)=\sum_Q\rho_QL_Q(P),\quad
\rho^T_Q=\rho_{Q+T},\quad \tilde\rho_Q=\tau^{-1}(\rho_Q).
\]
For the theorem take arrays in a fixed number field integral at all relevant places (in particular \(a_Q\) and \(a_Qe_Q\)). The function \(B_\rho\) is regular at both \(O,T\) and its only possible poles are simple at the old \(-Q\).

Define fixed characteristic-zero rational functions \(H_j^\nu(P)\) by the following single generating series, for any zero-sum array \(\nu\) on the same old set:
\[
\begin{split}
\mathcal H_\nu(t,P)&=\sum_{j\ge0}H_j^\nu(P)t^j/j!\\
&=\sum_Q\nu_Q
 \frac{\sigma(P+Q-t)}{\sigma(P+Q)\sigma(-t)}
 \exp\left(t(\zeta(P+T)-\zeta(T)+\bar Q/\mathcal A)\right).
\end{split}\tag{3}
\]
Here \(P,Q,T\) in analytic arguments denote lattice coordinates, not affine coordinates. For fixed \(j,\nu\) this is a characteristic-zero rational function on the original curve, not an expression requiring the choice of any moving \(p\)-division point.

**Theorem A.** For every \(0\le j\le p-1\), \(H_j^{\tilde\rho}\) is integral at \(w\) as a rational section with poles bounded by the old simple pole divisor plus \(j[T]\). With \(C\) the Cartier operator on differentials,
\[
D_j^\rho\omega=u^j C(r^j[B_\rho]_w\omega),
\]
one has
\[
\boxed{D_j^\rho=[H_j^{\tilde\rho}]_w\quad(0\le j\le p-2),\qquad
D_{p-1}^\rho-[H_{p-1}^{\tilde\rho}]_w\in k.}\tag{4}
\]
The final ambiguity is a constant rational function, so its invariant derivative is zero. This statement includes moving indices up to \(p-1\), not merely each fixed \(j\) with an unspecified finite exceptional set. The proof does not assume that \(B_\rho\) is \(T\)-invariant: it treats \(\rho\) and \(\rho^T\) together. The previous four projections in [5289626d](../../GPT62-ShaPair-26f4ad91-20261210/results/R1-fixed-low-sideband-via-torsion-cartier.md) are special cases, credited there.

**Theorem B (the actual mixed diagonal).** Keep exactly the weighted \(K\), \(b_l\) of [273e4dbb](../../GPT62-ShaPair-9e41b6c2-20261210/results/R1-anisotropic-gaussian-and-growing-newton-tail.md). Write \(C_1=[u b_1/p]_w=[K_{p,2}]_w\), and \(\zeta_j=[X^j]\zeta(X)\) for \(j>0\). Let \(a e\) denote the array \(a_Qe_Q\). Then
\[
\boxed{\begin{split}
 C_1^{1/p}={}&u\,[\delta H_{p-2}^{\tilde a}(O)]_w\\
 &+\sum_{j=1}^{p-1}[\zeta_j]_w\,u^{1-j}[H_{j-1}^{\tilde a}(O)]_w\\
 &+[\delta H_{p-1}^{\widetilde{a e}}(O)]_w .
\end{split}}\tag{5}
\]
All terms in (5) are integral at \(w\), with powers of \(u\) interpreted in \(k\); the root on the left is the unique inverse Frobenius in \(k\). For every fixed Frobenius class of the fixed old-data field, the two arrays on the right are fixed algebraic arrays. Thus (5) transfers the actual first mixed digit into a specified full weighted combination of jets of (3). It is not a sideband detection statement. It supplies a full equality, not a nonvanishing theorem.

## 2. Characteristic-zero rationality, pole and translation laws

Put \(S(P)=\zeta(P+T)-\zeta(T)=\zeta(P)+L(P)\). The square lattice has \(\zeta(T)=\bar T/\mathcal A\). The quasi-periodicity of sigma and zeta makes (3) elliptic in \(P\) and independent of the representatives of \(Q\). More explicitly, adding a lattice period \(\lambda\) to \(P\) multiplies the sigma ratio by \(\exp(-t\bar\lambda/\mathcal A)\) and the exponential by its inverse. Adding \(\lambda\) to \(Q\) likewise cancels the two factors.

Use the exact formal logarithm
\[
\mathcal H_\nu(t,P)=-\frac1t\sum_Q\nu_Q\exp\left(
 -t(L_Q-L)+G(t)-\sum_{n\ge2}\frac{(-t)^n}{n!}\delta^{n-2}x(P+Q)
\right),\qquad G(t)=\log(t/\sigma(t)).
\tag{6}
\]
Indeed expand \(\log\sigma(P+Q-t)\) at \(t=0\), use \(\zeta'=-x\) and the zeta addition formula. The pole term \(-\sum\nu_Q/t\) is zero. Formula (6) also proves algebraicity of every \(H_j\), since all coefficients are rational expressions in fixed algebraic old data and the invariant derivatives of the rational functions \(x(P+Q)\). The functions \(L_Q\) are rational logarithmic derivatives; their algebraicity and integral normalization were proved in 273e4dbb §2 and f4a59601 §3. The universal series \(G\) has rational coefficients for the given Weierstrass equation.

At \(-Q\) the sigma ratio in (3) has residue \(1\) in the invariant local parameter, and the exponential has value \(\exp(tv_Q)\), because \(S(-Q)+\bar Q/\mathcal A=e_{T-Q}\). Hence
\[
\operatorname{Res}_{-Q}(H_j^\nu\omega)=\nu_Qv_Q^j.
\tag{7}
\]
There are no higher old poles. The series without the common factor \(\exp(tS(P))\) in (3) is regular in \(P\) near \(T\) coefficientwise and starts at \(t^0\) by the zero-sum condition. As \(S\) has a simple pole there, \(H_j\) has pole order at most \(j\) at \(T\). At \(O\) both factors in (3) are regular in \(P\). All other points are regular.

Translation by \(T\) gives
\[
\mathcal H_\nu(t,P+T)=e^{-tL(P)}\mathcal H_{\nu^T}(t,P),\qquad
H_j^\nu(P+T)=\sum_{h=0}^j {j\choose h}(-L(P))^{j-h}H_h^{\nu^T}(P).
\tag{8}
\]
To check the constants in this identity, the sigma factor with \(P+T,Q\) equals the factor with \(P,Q+T\); the old exponential \(\exp(t\bar Q/\mathcal A)\) differs by \(\exp(-t\bar T/\mathcal A)\). Since \(2T\) is a period,
\[
S(P+T)-S(P)=\zeta(T)-L(P),
\]
and \(\zeta(T)=\bar T/\mathcal A\) cancels precisely that constant. The permutation of the full old set gives \(\nu^T\). In particular \(H_0^\nu=B_\nu\), by the linear coefficient of (6) and \(\sum\nu_Q=0\).

## 3. Integrality of the final moving index

All \(L_Q,L\) and invariant derivatives of \(x(P+Q)\) in (6) are integral rational functions at the generic point of the special fibre. For the logarithmic derivatives this follows from the prime-to-\(p\) torsion divisor argument in f4a59601; for \(x(P+Q)\) it follows from smooth good reduction and translation by the integral old sections. The invariant derivation preserves integrality on the smooth model.

For \(n\le p\), \(G_n=[t^n]G\) is integral. In fact \(G''=x-t^{-2}\) and its positive terms only have degrees divisible by \(4\); as \(p\equiv3\bmod4\), none of the indices \(n\le p\) with nonzero \(G_n\) has \(p\mid n(n-1)\). The relevant \(x\) coefficients are integral by the formal inverse argument of 273e4dbb §2 (degrees below \(p^2-1\)). Thus in (6) all terms through degree \(p-1\) have unit denominators, including all factorials involved in exponentiation. This proves integrality for \(j\le p-2\).

At \(j=p-1\), the only potentially nonintegral contributions to \([t^p]\exp(\cdots)\) are the degree-\(p\) term of the exponent and the \(p\)-th power of its linear term divided by \(p!\). No other product of positive-degree factors has a nonunit factorial, and no other exponent coefficient in the range has a denominator divisible by \(p\). Set \(W_Q=L_Q-L\). Multiplying \(H_{p-1}^{\nu}\) by \(p\) and reducing (6) therefore gives
\[
[pH_{p-1}^{\nu}]_w
 =\sum_Q[\nu_Q]_w\left(W_Q^p-\delta^{p-2}x(P+Q)\right).
\tag{9}
\]
Use (2):
\[
W_Q^p=P_p(P+T)-P_p(P+Q),\qquad
\delta^{p-2}x(P+Q)=-P_p(P+Q).
\]
The expression in parentheses in (9) is exactly \(P_p(P+T)\), independent of \(Q\). The complete zero-sum array annihilates it. This is the endpoint cancellation; it is not obtained by discarding the derivative term of degree \(p\). Since each summand had valuation at least \(-1\) at the generic point, the cancellation proves integrality of the full \(H_{p-1}^{\nu}\).

To pass from generic-fibre integrality to integral rational sections, take the smooth proper elliptic model over the unramified local ring, and the horizontal Cartier divisor consisting of the old sections and \(j[T]\). The total space is regular, so a rational section of its invertible sheaf with no codimension-one pole is regular. There are no horizontal excess poles by §2 and the sole vertical divisor is the irreducible special fibre, where we have just proved integrality. This proves the integral-section assertion, including regularity near \(O\) and the stated pole bounds after reduction. The sections remain disjoint, so the residue formulas specialize. The same proof applies to every translated and inverse-Frobenius array used in (4).

## 4. Full comparison with Cartier

In characteristic \(p\), \(C\) is inverse-Frobenius-semilinear and \(C(g^p\eta)=gC(\eta)\); it takes residues to \(p\)-th roots. At \(-Q\), (1) gives
\[
\operatorname{Res}_{-Q}(D_j^\rho\omega)
=u^j\big([\,\rho_Q\,]_w\,r(-Q)^j\big)^{1/p}
=[\tilde\rho_Qv_Q^j]_w.
\tag{10}
\]
All these poles are simple. At \(O\) the input is regular. At \(T\) the input pole order is at most \(jp\), and Cartier has output pole order at most \(j\): in a local parameter the smallest exponent at least \(-jp\) congruent to \(-1\bmod p\) is \(-(j-1)p-1\) for \(j\ge1\). For \(j=0\) the input is regular there. Thus the divisors and old residues match those of the reduction of (3).

By \(B_\rho(P+T)=B_{\rho^T}(P)\), which follows from the zeta difference formula \(L_Q(P+T)=L_{Q+T}(P)-L(P)\) and the zero sum, and (1), Cartier gives exactly
\[
D_j^\rho(P+T)=\sum_{h=0}^j{j\choose h}(-L(P))^{j-h}D_h^{\rho^T}(P).
\tag{11}
\]
Here the powers of \(L\) arise as \(p\)-th powers before applying Cartier, and \(u\in\mathbf F_p^\times\) cancels the normalizing factors. This agrees with (8), since inverse Frobenius on coefficients commutes with the fixed permutation of labels \(Q\mapsto Q+T\).

Set \(E_j^\rho=D_j^\rho-[H_j^{\tilde\rho}]_w\). For \(j=0\), \(E_0^\rho=0\) because the normalized rational logarithmic differential \(L_Q\omega\) is Cartier-fixed: it is \(1/M\) times the logarithmic differential of the rational function of divisor \(M[-Q]-M[O]\), where \(M\) is the fixed prime-to-\(p\) order of \(Q\). This establishes the base case for both arrays.

Assume by induction that the differences below \(j\) vanish for both \(\rho,\rho^T\). Subtract (8) from (11). The difference at \(j\) satisfies \(E_j^\rho(P+T)=E_j^{\rho^T}(P)\), and is regular at \(O\); hence it is also regular at \(T\). It is already regular at all old points by (10). Therefore it is a constant \(c_j^\rho\). If \(j\le p-2\), the next differences exist as integral rational functions by §3. Their translation law is
\[
E_{j+1}^\rho(P+T)=E_{j+1}^{\rho^T}(P)-(j+1)L(P)c_j^{\rho^T}.
\]
The first term is regular at \(O\), whereas \(L(P)\omega\) has residue \(-1\) at \(O\). Therefore the residue of \(E_{j+1}^\rho\omega\) at \(T\) is \((j+1)c_j^{\rho^T}\). This differential has no other poles (it is regular at \(O\), and its simple old poles have identical residues and cancel). The residue theorem makes this residue zero, and \(j+1\) is a unit. Thus \(c_j^{\rho^T}=0\). Applying the same argument to the permuted row gives \(c_j^\rho=0\). This completes the induction through \(p-2\); at \(j=p-1\) the preceding regularity argument still gives a constant, without requiring a forbidden division by \(p\). Equation (4) follows. The argument is valid for the full actual rows and does not require a holomorphic ambiguity to be guessed from a character.

## 5. Transfer to the first original mixed coefficient

The genuine corrected kernel is
\[
K=\sum_Q a_Q H_Q(X,Y)\exp(-u(X^pY+XY^p)/p),
\quad H_Q=Y e^{-Y\bar Q/\mathcal A}\frac{\sigma(X+Q+Y)}{\sigma(X+Q)\sigma(Y)}.
\]
Write \(B=B_a\), \(A=B_{a e}\), and \(\zeta_c(X)=\zeta(X)-(u/p)X^p\) in characteristic zero (here \(u\) is the original rational lift). The two original central cancellations \(\sum a_Q=\sum a_Q e_Q=0\) hold in this normalization (273e4dbb §1). Also \(a_{iQ}=ia_Q,\ e_{iQ}=-ie_Q,\ x(iQ)=-x(Q)\).

The coefficient of \(Y^2\) in the genuine \(K\) is
\[
\begin{split}
[Y^2]K&=\tfrac12\sum_Q a_Q\big((\zeta_c+L_Q)^2-x(P+Q)\big)\\
&=\zeta_c B+A.
\end{split}\tag{12}
\]
Indeed \(G(Y)\) has no quadratic term and \(XY^p\) is invisible at \(Y^2\). The addition formula
\[
\left(\frac{y-y(Q)}{x-x(Q)}\right)^2=x+x(Q)+x(P+Q)
\]
gives \(L_Q^2-x(P+Q)=2e_QL_Q+x+x(Q)-e_Q^2\). The sum of the last three terms weighted by \(a_Q\) is zero: for \(x\) use \(\sum a_Q=0\); for the others use rotation by \(i\), whose factor is \(-i\). This pays the complete quadratic coefficient, not just its simple-pole part.

The two rows \(A,B\) are regular at \(O,T\); in particular \(B(O)=\sum a_Q e_Q=0\). Let \([B]_w=\sum_{n\ge0}B_n r^n,\ [A]_w=\sum_{n\ge0}A_n r^n\) in the actual marked local parameter at \(O\). The previous exact shear (1) implies that the \(r\)-coordinate and the original \(X\)-coordinate agree through the needed degree \(p+1\), including the product with the simple pole \(1/X\). The corrected zeta is integral in the required Laurent jet by 273e4dbb §3; below degree \(p\) it has the same positive coefficients as \(\zeta\). It has leading \(1/r\), no constant, and its degree-\(p\) coefficient is multiplied by \(B(O)=0\) in (12). Therefore the original normalized Newton digit from (12) is exactly
\[
C_1=B_{p+1}+\sum_{j=1}^{p-1}[\zeta_j]_w B_{p-j}+A_p.
\tag{13}
\]
No choice of a representative of the global corrected-zeta gauge occurs here.

For a regular row with expansion \(F=\sum F_n r^n\), the local Cartier formula is
\[
u^s C(r^sF\,dr)/dr
=u^s\sum_{m\ge0} F_{pm+p-1-s}^{1/p}r^m
\quad(0\le s\le p-1).
\tag{14}
\]
In (13) the three kinds of entries are respectively the linear jet of \(D_{p-2}^a\) divided by \(u^{p-2}\), the values of \(D_{j-1}^a\) divided by \(u^{j-1}\), and the linear jet of \(D_{p-1}^{a e}\) divided by \(u^{p-1}\), after taking the unique \(p\)-th root. By (4) the first two have no ambiguity and the last only has an additive constant, killed by differentiation. As \(dr=\omega\), the linear jet is \(\delta\) at \(O\); as \(u^{p-1}=1\) and \([\zeta_j]_w\in\mathbf F_p\), substitution yields (5). This is the actual \(K_{p,2}\) of the original Gaussian, hence the actual first Newton digit by the exact carry identity in 273e4dbb, not a different local test.

There is a particularly concrete expression for all the characteristic-zero evaluations in (5). With
\[
f_Q(t)=e^{-t\bar Q/\mathcal A}\frac{\sigma(Q+t)}{\sigma(Q)\sigma(t)},\quad
F_\nu(t)=\sum_Q\nu_Q f_Q(t),\quad
G_\nu(t)=\sum_Q\nu_Q e_Q f_Q(t),
\]
one has
\[
\begin{split}
H_j^\nu(O)&=j![t^j]F_\nu(-t),\\
\delta H_j^\nu(O)&=j![t^j]\left(F_\nu'(-t)+\zeta(-t)F_\nu(-t)-G_\nu(-t)\right).
\end{split}\tag{15}
\]
The prime on \(F_\nu'\) differentiates its argument before evaluation at \(-t\). The first equality is immediate from \(S(O)=0\); in the second, \(\delta S(O)=-x(T)=0\), and the derivative of the sigma ratio in \(P\) is \((\zeta(Q-t)-\zeta(Q))f_Q(-t)\), equal to the displayed expression summand by summand. This retains the derivative and the old \(e_Q\)-weighted term. The integral-section argument ensures integrality at every needed moving index even if one computes (15) through a representation involving intermediate denominators.

For example \(H_2^{\tilde a}(O)=2[t^2]F_{\tilde a}(-t)=\sum_Q\tilde a_Q(e_Q^3-3x(Q)e_Q-2y(Q))/3\). For inert primes \(\tilde a_Q=\overline{a_Q}\), and (14) recovers the earlier \(K_{p-3,1}\) formula of 5289626d. That single term appears in (5) with \(j=3\), but its nonzero value does not prove the nonzero value of the entire right hand side. The new range is the entire window, the endpoint integrality (9), and the transfer (5) retaining the true mixed coefficient.

## 6. Scope and references

Theorem A gives one fixed characteristic-zero generating series for each fixed inverse-Frobenius array. It avoids computing separate moving polynomial principal parts for all Cartier outputs, and pays the previously exceptional moving index \(p-1\). Theorem B gives a fixed-series expression for the actual mixed first digit without a separate unknown \(T\)-residue or homotopy-gauge evaluation. It still involves indices growing with \(p\); the integrality and earlier fixed cubic sideband do not supply any upper valuation or exclude cancellation in (5). We have not shown that the expression is nonzero for infinitely many \(p\), nor transferred it to the full usual-Kummer bound at the required depth. There is no new successful study prime. Both original Sha goals remain OPEN.

Inputs are the original local definitions and proved identities in 273e4dbb, f4a59601 and 5289626d, and standard sigma addition/quasi-periodicity and Cartier on a smooth curve. The arithmetic p-adic precision interfaces of 62e08f7 and ca46b7ad are not reproved. The earlier #85 R294/R299 fixed cubic and high-index return results do not imply (5), and their nonvanishing is not used as an assumption. The general Kronecker generating-function technique is classical (e.g. Bannai–Kobayashi, Duke Math. J. 153 (2010), Theorem 1.17); no repository-wide priority claim or independent subagent check is made. No unaccepted external global theorem or unchecked Lean assertion is used. No numerical experiments are used as proof.

Literature increment on 2026-12-10: the public Jaswal December 9 manuscript text at https://manvirjaswal.github.io/papers/congruent-rank-two/ §1/Theorems 1.1–1.3 explicitly leaves the infinite-prime issue open and offers fixed-p tests/finite E34 range. Its global arguments were not used. Incremental arXiv/Hexagon/Zenodo searches and the public https://github.com/openai/math catalogue did not supply a verified theorem covering the required infinite quantifier. Older source audits in the other HANDOFF files are reused only in their stated scope. Complete source and repository-wide priority review remains incomplete.
