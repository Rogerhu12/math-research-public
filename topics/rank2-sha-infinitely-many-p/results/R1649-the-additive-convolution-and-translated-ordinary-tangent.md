# R1649 — The additive convolution and the translated ordinary tangent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-additive-convolution-of-the-two-original-sections-and-the-spectrum-of-the-translated-ordinary-tangent.md)。以下保留全部证明正文。

# The additive convolution of the two original sections and the spectrum of the translated ordinary tangent

Work at a sufficiently large good ordinary prime \(q=\pi\bar\pi\) for the two marked degree-ninety sections \(C=s_{225}\) and \(V=a_{5625}/a_{5625}(0)\) on \(E:y^2=x^3+1\). Use the place where \(\pi\) is connected and the original Igusa isomorphism. The sections have expansions \(C(z)=35z^6+O(z^{12})\), \(V(0)=1\) in the same reduced frame. For \(s\ge2\), put \(N=q^s\) and let \(u_{S,s}(j)\) be the mass of \(j+N\mathbf Z_q\) in the full additive measure of \(S=C,V\). In this note all Fourier transforms are on the additive group of order \(N\). Write \(K_{S,s}\) for the circulant of convolution by its mass vector. The native test is the logarithm on the multiplicative units.

## The section quotient on the actual finite group

Let \(R=C/V\), a rational function on \(E\). Over the study ring of integers the circulant
\[
                  K_{R,s}=K_{C,s}K_{V,s}^{-1}
\]
is defined integrally. Its Fourier eigenvalue at an additive character with parameter \(\zeta\) is precisely \(R(Q)\), where \(Q=\iota^{-1}(\zeta)\in E[\pi^s]\). Indeed the finite group algebra is the quotient of the integral Amice ring by \((1+T)^N-1\). The two series evaluate in the same connected torsion frame, whose factor cancels in the ratio. This uses the algebraic evaluation on the actual connected ray; the individual cylinder masses themselves are on the opposite ray. See [the two marked Fourier transforms](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). At \(Q=O\) the eigenvalue is zero. The unit augmentation of \(V\) makes \(K_{V,s}\) invertible over the study ring at every depth.

In this ring \(R\) has Amice series \(T^6\) times a unit, by its displayed order, the Igusa unit, and \(q\nmid35\). Its Smith factors therefore consist of \(N-6\) units, five factors \(q^s\), and one zero. To see this, the cokernel is the quotient by \(T^6\) and \((1+T)^N-1\). Modulo \(T^6\) the second polynomial equals \(NT\) times an integral unit, since \(\binom Nj/N=\binom{N-1}{j-1}/j\) for \(1\le j\le5\).

Fix a finite set \(S_0\) of rational primes for integral models, vertical factors, intersections between distinct zeros and poles of \(R\), and the fixed torsion in the divisors. After exclusion of finitely many \(q\), no nonzero point of \(E[\pi^\infty]\) is a zero of \(V\) in characteristic zero. Indeed its divisor is fixed and has finitely many torsion points. At every exterior place \(v\nmid S_0q\), in a common number field containing the torsion and Fourier roots, the finite Fourier matrix and its inverse are integral. The nonzero-mode Smith exponents of \(K_{R,s}\) there are exactly the valuations \(v(R(Q))\), sorted. They are all nonpositive. In fact the divisor of \(C\) is supported on fixed prime-to-\(q\) torsion, including the origin, by [the six sigma factors](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md). Such torsion cannot collide with a nonzero \(q\)-primary point at these places. The rigidifying sigma factor is an exterior unit, as follows from the unit derivative of the odd separable division polynomial at a nonzero kernel point. Consequently \(C_\pi(Q)\) is an exterior unit. A negative exponent of \(K_{R,s}\) is the negative of the intersection multiplicity of \(Q\) with the zero divisor of \(V\).

In particular let \(P\) run through the nontorsion poles of \(R\), of multiplicity \(e_P\). Every individual minor of \(K_{R,s}\) has absolute exterior denominator height at most
\[
                  N\sum_P e_P\widehat h(P)+O_{C,V}(1).                 \tag{1}
\]
Cauchy–Binet uses each nonzero Fourier label at most once. At an exterior place, summing the intersections with \(P\) over the full kernel gives at most the formal depth of \([\pi^s]P\) when it reduces to \(O\), and zero otherwise. The derivative of \([\pi^s]\) is a unit there. The sum of these depths with the normalized logarithmic weights is at most \(h(x([\pi^s]P))/2=N\widehat h(P)+O_E(1)\). This upper bound needs no lower estimate for an elliptic logarithm. Torsion poles have no exterior contribution after the fixed exclusions.

## All additive translates of the native finite-level measurement

For a unit \(j\bmod N\), let \(L_s(j)\in[0,q^{s-1}-1]\) be the integer representing \(\log\langle j\rangle/\log(1+q)\bmod q^{s-1}\). Set \(L_s(j)=0\) on nonunits. Define
\[
       A_s(t)=\sum_{j\bmod N} L_s(j+t)u_{C,s}(j)
              =\sum_{j\bmod N} L_s(j+t)(K_{R,s}u_{V,s})(j).           \tag{2}
\]
The equality is exact. In particular \(A_s(0)\equiv M\bmod q^{s-1}\), where \(M\) is the [original tame-trivial tangent](../notes/2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md). The unit reference in that tangent comparison is retained. The rational function \(R\) acts here by additive convolution before applying the multiplicative logarithm.

The circulant \(K_{A,s}\) of (2) has rank \(N-1\) in characteristic zero. At every exterior place its Smith exponents on the augmentation summand are exactly those of convolution by the explicit integer vector \(L_s\) on that summand. This follows by integral Fourier diagonalization: the Fourier transform of (2) is the Fourier transform of \(L_s\) times \(C_\pi(Q)\) with the inverse label for \(C\). Every such nontrivial factor \(C_\pi(Q)\) is a unit. Thus even the exterior poles in (1) cancel upon application to the original reference. Moreover the entries \(A_s(t)\) have unit exterior content. Indeed the image of \(L_s\) on the nontrivial Fourier summand has unit content: otherwise its reduction would be constant in the original coordinates, whereas \(L_s(1)=0\) and \(L_s(1+q)=1\). Its trivial Fourier component is killed by \(C(O)=0\).

Normalize \(v_q(q)=1\). At a character of exact order \(q^k\) the valuation of the Fourier coefficient of \(A_s\) is
\[
 \begin{cases}
 s-1+6/(q-1),& k=1,\\[2mm]
 s-1-(q-7)/\varphi(q^k),& 2\le k\le s .
 \end{cases}                                                         \tag{3}
\]
Here the Fourier transform is the unnormalized sum. For the proof, summing \(L_s\) over lifts of a unit modulo \(q^k\) gives \(q^{s-k}L_k\) plus a constant on the units: the logarithm indices of the lifts run once through the corresponding arithmetic progression. For \(k\ge2\) that constant has zero primitive Fourier coefficient. For \(k=1\) the sum at each nonzero class is \(q^{s-1}(q^{s-1}-1)/2\), and the sum of the nontrivial \(q\)th roots is \(-1\).

For \(k\ge2\) expand \(L_k\) in its \(k-1\) base-\(q\) digits. The first \(k-2\) digits, extended by zero on the nonunits, are periodic modulo \(q^{k-1}\). Their primitive Fourier coefficients vanish exactly. Write \(d\) for the remaining digit. For a unit \(a\bmod q^{k-1}\) the increment of \(d(a+bq^{k-1})\) modulo \(q\) equals \(b/a\) relative to \(d(a)\). This is the logarithm addition formula and \(\log(1+q)/q\equiv1\bmod q\). To evaluate the polynomial of the digit vector write \(X=1+T\). In characteristic \(q\) its constant-in-\(b\) part is divisible by \(T^{\varphi(q^k)}\). Its remaining part is
\[
 -X^{q^{k-1}}T^{(q-2)q^{k-1}}
       \sum_{\substack{0\le a<q^{k-1}\\q\nmid a}}a^{-1}X^a .
\]
The sum has \(T\)-order \(q^{k-1}-q+1\): the lifts of \(1,\ldots,q-1\) give \(T^{q^{k-1}-q}\), and \(\sum_{a=1}^{q-1}a^{-1}X^a\) has zero constant and nonzero linear coefficient at \(X=1\). Consequently the total order is \(\varphi(q^k)-(q-1)<\varphi(q^k)\). At a primitive root this gives precisely the valuation of the digit transform, since a coefficient divisible by \(q\) has strictly higher valuation. Restoring \(q^{k-2}\) and the number of lifts gives \(s-1-(q-1)/\varphi(q^k)\). The factor from the original section contributes \(6/\varphi(q^k)\), proving (3) and the rank assertion.

Two integral consequences describe the size of this same matrix. Its rank modulo \(q\) is exactly \(2q-7\). Indeed \(L_s\bmod q\) is periodic modulo \(q^2\). Thus its polynomial has \(T\)-order \(N-q^2+\varphi(q^2)-(q-1)=N-2q+1\), by the preceding calculation at \(k=2\). Convolution by \(C\) adds six, and \(T^N=0\) in the special fibre. Also every cofactor of \(K_{A,s}\) has the same valuation
\[
            (N-1)(s-1)+6-(s-1)(q-7)-s .                              \tag{4}
\]
Its two null lines are the constant line. The signed cofactor is the product of all nontrivial Fourier eigenvalues divided by \(N\), by the adjugate on that line. Formula (4) follows from (3). In particular the translate vector has unit content at the study place too.

## Precision at the specified center and its nearby translates

For \(t\in q\mathbf Z_q\) let \(M(t)\) be the integral of \(\log\langle x+t\rangle/\log(1+q)\) over the original units with respect to \(\mu_C\). For every \(b\ge1\),
\[
 M(t)\equiv M(0)\pmod {q^{6b-1}}\quad(t\in q^b\mathbf Z_q),\qquad
 A_s(t)\equiv M(0)\pmod {q^{\min(s-1,\,6b-1)}}.                     \tag{5}
\]
Indeed the convergent logarithm expansion gives
\[
 M(t)-M(0)=\frac{1}{\log(1+q)}
       \sum_{\substack{n\ge1\\6\mid n}}
       \frac{(-1)^{n-1}t^n}{n}\int_{\mathbf Z_q^\times}x^{-n}\,d\mu_C(x).
\]
All other terms vanish by the exact \(\mu_6\)-invariance of the original measure. For \(q>7\), \(bn-v_q(n)\ge6b\) on the displayed terms. Approximation shell by shell by \(L_s\) gives the second congruence. In particular at depth \(s\) all \(q^{s-\lceil s/6\rceil}\) translates with \(t\equiv0\bmod q^{\lceil s/6\rceil}\) give the native answer at full precision \(q^{s-1}\).

The first nonzero Taylor degree \(n_0\) of \(M(t)-M(0)\) satisfies \(6\mid n_0\) and \(6\le n_0\le q-7\). For \(n=q-7\), the moment modulo \(q\) equals the full sixth moment because \(x^{-(q-7)}\equiv x^6\) on units and \(x^6\equiv0\) on nonunits. Its value is \(35\cdot6!\) times the sixth power of the Igusa unit. Hence if \(I=\int_{\mathbf Z_q^\times}x^{-n_0}\,d\mu_C(x)\), then uniformly for \(v_q(t)=b\) sufficiently large one has
\[
        v_q\big(M(t)-M(0)\big)=b n_0+v_q(I)-1 .
\]
Here \(q\nmid n_0\); the remaining convergent tail has strictly larger valuation for large \(b\). The estimates (3) and (5) respectively control the full spectrum and the evaluations returning to the specified tangent. A value in (5) with valuation below its precision proves \(M(0)\ne0\). Proving this for infinitely many study primes requires control of the sum at these particular translates.

## 补证：The complete tame average of the translated tangent

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-complete-tame-average-of-the-additively-translated-logarithmic-tangent-through-its-second-digit.md)。以下保留全部证明正文。

# The complete tame average of the additively translated logarithmic tangent, through its second digit

Let \(q>7\) be a sufficiently large split ordinary prime, put \(g=1+q\), and let \(\mu\) be the full integral additive Igusa measure of the coefficient-225 section \(C\), in the original marking. Write \(\ell(x)=\log\langle x\rangle/\log g\) on the units, and set \(\ell(x)=0\) off the units. The measures of both \(\mathbf Z_q^\times\) and \(q\mathbf Z_q\) are zero: \(C(0)=0\) and the connected Euler formula carries the latter mass to a multiple of \(C(0)\). The native tangent is \(m=\int\ell(x)\,d\mu(x)\). Define
\[
 B(t)=\frac1{q-1}\sum_{\epsilon\in\mu_{q-1}}\int\ell(x+\epsilon t)\,d\mu(x).
\]
At level \(N=q^s\) form \(B_s(t)\) by the same average of the [actual finite logarithmic translates \(A_s\)](../notes/2026-12-10-the-additive-convolution-of-the-two-original-sections-and-the-spectrum-of-the-translated-ordinary-tangent.md), using reduction of the Teichmüller units modulo \(N\). For every lift of \(t\), \(B_s(t)\equiv B(t)\bmod q^{s-1}\) by integrality of the measure. The tame average is taken after translating the test, with the full original numerator and its original reference normalization.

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