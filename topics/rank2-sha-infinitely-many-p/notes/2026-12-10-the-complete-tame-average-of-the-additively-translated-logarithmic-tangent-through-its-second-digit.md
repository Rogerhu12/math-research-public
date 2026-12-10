# The complete tame average of the additively translated logarithmic tangent, through its second digit

Let \(q>7\) be a sufficiently large split ordinary prime, put \(g=1+q\), and let \(\mu\) be the full integral additive Igusa measure of the coefficient-225 section \(C\), in the original marking. Write \(\ell(x)=\log\langle x\rangle/\log g\) on the units, and set \(\ell(x)=0\) off the units. The measures of both \(\mathbf Z_q^\times\) and \(q\mathbf Z_q\) are zero: \(C(0)=0\) and the connected Euler formula carries the latter mass to a multiple of \(C(0)\). The native tangent is \(m=\int\ell(x)\,d\mu(x)\). Define
\[
 B(t)=\frac1{q-1}\sum_{\epsilon\in\mu_{q-1}}\int\ell(x+\epsilon t)\,d\mu(x).
\]
At level \(N=q^s\) form \(B_s(t)\) by the same average of the [actual finite logarithmic translates \(A_s\)](2026-12-10-the-additive-convolution-of-the-two-original-sections-and-the-spectrum-of-the-translated-ordinary-tangent.md), using reduction of the Teichmüller units modulo \(N\). For every lift of \(t\), \(B_s(t)\equiv B(t)\bmod q^{s-1}\) by integrality of the measure. The tame average is taken after translating the test, with the full original numerator and its original reference normalization.

For all \(s\ge3\) the following holds simultaneously at every point:
\[
   B_s(t)\equiv
    \begin{cases}
       m,&t\equiv0\bmod q,\\
       (q-2)m/(2(q-1)),&t\not\equiv0\bmod q
    \end{cases}\pmod{q^2}.                                             \tag{1}
\]
Hence the finite matrix \((B_s(i-j))_{i,j\bmod N}\) is zero modulo \(q^2\) if and only if the *unshifted* native tangent belongs to \(q^2\). Modulo \(q\) its entries are all \(m\).

## The disk of the origin

Let \(F(Y)=\int_{\mathbf Z_q^\times}(1+Y)^{\ell(x)}\,d\mu(x)\). This is the integral Amice series of the pushforward of the unit restriction, with \(F(0)=0\) and \(F'(0)=m\). For \(t\in q\mathbf Z_q\), expand the logarithm and take the finite tame trace. For \(d=q-1\) the result is
\[
 B(t)=m-\sum_{r\ge1}
   \frac{F(g^{-dr}-1)}{d r\log g}\,t^{dr}.                             \tag{2}
\]
The trace keeps exactly exponents divisible by \(d\). The coefficients of \(t^{dr}\) in (2) are congruent to \(m\bmod q^{1+v_q(r)}\): divide the integral expansion \(F(Y)=mY+Y^2E(Y)\) by \(-dr\log g\) and use \(Y=\exp(-dr\log g)-1\). Thus on \(q^b\mathbf Z_q,\ b\ge1\),
\[
      B(t)\equiv \frac{m}{1-t^{q-1}}\pmod{q^{(q-1)b+1}}.              \tag{3}
\]
The same formula at finite level holds up to the minimum of the displayed precision and \(s-1\). This proves the first case of (1).

## The unit disks

Put \(v=\ell(t)\) for a unit \(t\), and \(I_j=\int_{\mathbf Z_q^\times}\ell(x)^j\,d\mu(x)\), so \(I_0=0,\ I_1=m\). When \(x\) is a unit, exactly one \(\epsilon\) has \(x+\epsilon t\in q\mathbf Z_q\). Removing this factor from the product of the \(q-1\) translated arguments gives, up to a Teichmüller factor, \(t^{q-2}(y^{q-1}-1)/(y-1)\), where \(y=\langle x/t\rangle\); at \(y=1\) use the polynomial value \(q-1\). For \(x\in q\mathbf Z_q\) every translated argument is a unit and their product is \(x^{q-1}-t^{q-1}\). The two zero masses cancel all terms independent of \(x\) on their respective domains. Consequently
\[
\begin{split}
 B(t)={}&\frac{q-2}{2(q-1)}m
  +\sum_{\substack{n\ge2\\ n\ {\rm even}}}
       c_n \int_{\mathbf Z_q^\times}(\ell(x)-v)^n\,d\mu(x)\\
 &+\frac1{(q-1)\log g}\int_{q\mathbf Z_q}
               \log(1-(x/t)^{q-1})\,d\mu(x),\\
 c_n={}&\frac{B_n((q-1)^n-1)(\log g)^{n-1}}{(q-1)n\,n!},             \tag{4}
\end{split}
\]
where \(B_2=1/6\). Indeed logarithmically differentiating \((e^{dz}-1)/(e^z-1)\) gives the constant \((d-1)/2\) and the coefficients \(B_n(d^n-1)/n!\) at \(z^{n-1}\) for even \(n\). Integration supplies (4) on substituting \(z=(\ell(x)-v)\log g\). The last integral is divisible by \(q^{q-2}\), including its displayed denominator.

For even \(n\) the valuation of \((q-1)^n-1\) is \(1+v_q(n)\). Von Staudt–Clausen and the factorial valuation bound give
\[
          v_q(c_n)\ge n-v_q(n!)-\mathbf 1_{q-1\mid n}.
\]
This proves uniform convergence and \(v_q(c_n)\ge4\) for even \(n\ge4\). In particular \(c_2=q(q-2)\log g/(24(q-1))\) has exact valuation two. We obtain also
\[
 B(t)\equiv \frac{q-2}{2(q-1)}m+c_2(I_2-2v m)\pmod {q^4}
                    \qquad (t\in\mathbf Z_q^\times).                 \tag{5}
\]
This proves the second case of (1). At depth \(s\ge5\), two units \(t_1,t_2\) with \(\ell(t_1)-\ell(t_2)\) a unit now recover the first two digits of \(m\) from the difference of their *complete* tame orbit measurements after division by \(-2c_2(\ell(t_1)-\ell(t_2))\). This read uses only unit translates; the constant \(I_2\) cancels.

## Smith factors visible modulo \(q^2\)

When \(m\) is a unit, precisely one Smith exponent of the matrix in (1) is zero and \(q-2\) exponents are one. Every remaining exponent is at least two, with allowance for zero factors. When \(v_q(m)=1\) there is exactly one exponent one and every other exponent is at least two. Indeed after grouping residues modulo \(q\) the matrix in (1) up to the scalar \(m\) is obtained by repeating the rows and columns of \(aJ+bI\), where \(a=(q-2)/(2(q-1)),\ b=q/(2(q-1))\) and \(J\) is the \(q\)-by-\(q\) all-ones matrix. Subtract repeated rows and columns integrally. The size-\(k\) minors of \(aJ+bI\) are divisible by \(b^{k-1}\); for \(1\le k<q\) a minor with just one mismatched index equals \(\pm a b^{k-1}\). Its determinant is \(b^{q-1}(b+qa)\) with \(b+qa=q/2\). Thus this smaller matrix has one unit factor, \(q-2\) factors of valuation one and one of valuation two. Reduction modulo \(q^2\) completes the proof.

Equations (3) and (5) provide two finite-level return tests for the original tangent, respectively on its zero residue class and on the unit residue classes. The unrestricted translated logarithmic spectrum can have many nonzero modes even when every entry of (1) is zero. A nonzero returned value in the stated precision at infinitely many study primes remains to be established.