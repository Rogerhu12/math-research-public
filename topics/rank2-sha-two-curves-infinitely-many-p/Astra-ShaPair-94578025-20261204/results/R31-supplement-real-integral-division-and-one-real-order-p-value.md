# R31 supplement — Integral symmetric division and one real order-p value

**Status: proved intermediate result.** This gives an exact valuation test for the original two curves; no infinite supply of successful primes is asserted. Use the original [R31 cyclotomic comparison](R31-the-original-cyclotomic-robert-projection-and-mazur-tate.md), including its true modular-symbol periods and fixed denominator.

Retain the original \(E_d\), good \(q\equiv3\bmod4\), sufficiently large ordinary \(p\mid q-1\), group \(P=\langle g\rangle\) of order \(n=p^e\), and even Mazur–Tate element \(\Theta=\Theta_{d,q}\) of the cyclotomic Hall comparison. The coefficient ring may be \(\mathbf Z_{(p)}\) since the modular symbols are rational of fixed denominator. Its true zero augmentation and functional equation give \(\Theta^\#=[N_d]\Theta\) in these conventions. Put \(S=[N_d]^{1/2}\Theta\), using the unique square root in the odd-order group \(P\). Then \(S^\#=S\) and \(\operatorname{aug}S=0\).

There is an integral symmetric element \(T\) satisfying
\[
  S=(g+g^{-1}-2)T .
\]
Indeed the invariant subring has basis \(1,g^j+g^{-j}\) for \(1\le j\le(n-1)/2\), each a monic polynomial in \(g+g^{-1}\) by the two-term Chebyshev recurrence. Thus the invariant \(S\) has a polynomial representative \(F(Z)\in\mathbf Z_{(p)}[Z]\) of degree at most \((n-1)/2\), and \(F(2)=0\). Factor \(F(Z)=(Z-2)F_0(Z)\) over that same ring and take \(T=F_0(g+g^{-1})\). Even without this representative the value \(T(\chi)\) is unique for every nontrivial character. Since \(g+g^{-1}-2=(g-1)^2/g\), the degree-two residual coefficient of \(\Theta\) is \(\operatorname{aug}(T)\bmod p\). For \(p>3\) one also has \(\bar\Theta\in I^3\Longleftrightarrow\bar\Theta\in I^4\), by reducing a symmetric polynomial in \(g+g^{-1}-2\).

Let \(\chi\) be any character of \(P\) of exact order \(p\), set \(\zeta=\chi(g)\), and put \(z=\zeta+\zeta^{-1}-2=(\zeta-1)^2/\zeta\). This is a uniformizer at the unique prime over \(p\) of \(F_p^+=\mathbf Q(\zeta+\zeta^{-1})\): the cyclotomic field is totally ramified, and the absolute rational norm of \(z\) from \(F_p^+\) is \(p\) up to sign, by the cyclotomic polynomial at 1. Then
\[
  \bar B_{d,q,2}\ne0
   \quad\Longleftrightarrow\quad T(\chi)\in\mathcal O_{F_p^+,(z)}^\times
   \quad\Longleftrightarrow\quad
       \operatorname{ord}_{p}N_{F_p^+/\mathbf Q}\bigl(S(\chi)\bigr)=1.      \tag{1}
\]
This follows from \(T(\chi)\bmod z=\operatorname{aug}T\bmod p\), including \(e>1\). It is a single exact valuation-one test. It is stronger than nonzero \(S(\chi)\) in characteristic zero. Its success implies the original usual \(\Sha(E_d/\mathbf Q)[p^\infty]=0\) by the cyclotomic Hall result.

There is also an exact, positive-semidefinite rational expression without an auxiliary phase. Product over all the conjugate order-\(p\) characters gives
\[
 N_{F_p^+/\mathbf Q}\bigl(S(\chi)\bigr)^2
 = q^{(p-1)/2}\,
 \frac{\prod_{j=1}^{p-1} L(E_d\otimes\chi^j,1)}
      {(\Omega_d^+)^{p-1}}.                                                \tag{2}
\]
Indeed \(S(\chi)\) is real by the integral symmetry, so its norm in the full cyclotomic field is the square of the real norm. Its group-translation factors multiply to one. The pairwise products \(\tau(\chi^j)\tau(\chi^{-j})=q\) give the displayed power because the characters are all even. The zero cases are included. This expression uses no relative BSD hypothesis.

## Source check on actual minimal valuation

- Kriz–Nordentoft, *Horizontal p-adic L-functions*, Theorem 1.4, Corollary 5.16 and Remark 5.2 give a bound \(r/(p-1)\) under a pre-existing nonzero modular-symbol Kurihara number with \(r\) Kato primes. Their route in Theorems 5.13–5.14 requires surjectivity of the residual representation, unavailable for these Gaussian CM curves. Even a rank-two input there allows composite conductor containing prescribed Kato primes. Our single inert auxiliary has \(a_q=0\), whereas a Kato prime of their Definition 5.11 has \(a_q\equiv2\bmod p\). Their general positive-proportion nonvanishing conclusion does not produce the valuation in (1) at prime conductor here. https://arxiv.org/abs/2310.20678
- Lee–Sun, *Dynamics of continued fractions and distribution of modular symbols*, Theorem D gives nonvanishing modulo the displayed exponent \(1+v_p(\phi(n))\) for varying characters and denominators \(n\le M\). It neither specifies the order-\(p\) character of one inert prime modulus nor gives the \(2/(p-1)\) valuation required here. Their Theorem E and Constantinescu–Nordentoft's joint distribution refer to individual modular symbols averaged over rational cusps, rather than one quadratic-weight sum of a complete fixed-denominator orbit. https://ems.press/content/serial-article-files/51142
- *On L-values of elliptic curves twisted by cubic Dirichlet characters*, Proposition 5.1, requires \(L(E,1)\ne0\), the order prime to the input \(c_0(E)\operatorname{BSD}(E)\#E(\mathbf F_q)\), and the stated two BSD equalities. Its rank-zero unit congruence cannot supply the rank-two leading unit in (1). In the present problem \(\#E_d(\mathbf F_q)=q+1\) is a unit at \(p\), but \(L(E_d,1)=0\). Equation (2) is only a character product, not an arithmetic identification of either side with a ratio of Shafarevich–Tate group orders. https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/on-lvalues-of-elliptic-curves-twisted-by-cubic-dirichlet-characters/B85C01BBE3730C23ECFFA2C35E5B63DF
