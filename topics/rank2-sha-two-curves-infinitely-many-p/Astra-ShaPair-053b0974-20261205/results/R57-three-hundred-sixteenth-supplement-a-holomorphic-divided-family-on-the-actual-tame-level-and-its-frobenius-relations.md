# A holomorphic divided family on the actual tame level and its Frobenius relations

**R57 Supplement 316. Both completion goals remain open.** Root and independent reviewer checked the 10242-byte draft (SHA256 ff203cf32ef4e8df22c33de8fb323070f6fbef7a3a8ac6db647dc739155a8afb), including the full higher differences, the characteristic-p operator identity and the precise projected scalar. The edge calculation is [R315](R57-three-hundred-fifteenth-supplement-the-common-dyadic-edge-and-the-two-original-fourth-digits.md). We use the untwisted form underlying the common marked edge of R315. All four positive-discriminant twists act on its Fourier series. We prove a holomorphic integral comparison in every order, including at Fourier indices divisible by the study prime. The congruences in this note are for Fourier coefficients unless a period is explicitly specified.

Let \(p\equiv3\bmod4\) be sufficiently large, \(r=p-1\), \(Q=e^{2\pi i z}\), and \(\theta=Q\,d/dQ\). Write \(A=E_r\) for the normalized holomorphic Eisenstein series at level one, and
\[
 a=(A-1)/p,\qquad b=\theta A/(rp).
\]
Both series are \(p\)-integral by \(E_r=1-(2r/B_r)\sum_{\ell\ge1}\sigma_{r-1}(\ell)Q^\ell\) and von Staudt–Clausen. Put
\[
 f_i=\operatorname{AI}(\psi_1^{1+i(p+1)}),\qquad k_i=2+i(p+1),\qquad i\ge0.
\]
The exponent of the Gaussian character is \(1\bmod4\); its finite part and conductor are those of \(\psi_1\), its central Dirichlet character is trivial in modular normalization, and its cuspidal theta series has weight \(k_i\) on \(\Gamma_0(32)\) by the CM construction of R308. In particular \(f_0,f_1,f_2\) are the original weight-two reference, the low form and the high form of R311 and R315. For an integral ideal \(\mathfrak a\) prime to \(2\) let \(\alpha=\psi_1(\mathfrak a)\), \(l=N\mathfrak a=\alpha\bar\alpha\). Thus the term of \(f_i\) from this ideal is \(\alpha(\alpha^{p+1})^iQ^l\). Conjugation pairs the Gaussian terms into rational integers.

## The integral same-weight lift

For \(0\le i\le n,\ h=n-i\), define, with the falling factorial convention,
\[
 M_h(f_i)=\sum_{t=0}^h\binom ht
       (-\theta A/r)^t A^{h-t}(k_i+h-1)^{\underline t}\theta^{h-t} f_i .
\]
Then
\[
 \boxed{\quad \Psi_n=p^{-n}\sum_{i=0}^n(-1)^{n-i}\binom ni M_{n-i}(f_i)
      \in S_{2+n(p+1)}(\Gamma_0(32),\mathbf Z_p).\quad}                \tag{1}
\]
Here the lattice is the one defined by integral Fourier coefficients at infinity.

First, \(M_h\) is a genuine holomorphic operator of weight increase \(h(r+2)\). Under a substitution \(\gamma\) of determinant one with lower row \((c,d)\), let \(Z=c/(2\pi i(cz+d))\). For any weight \(k\) function \(F\), the transform of \(\theta^s F\) in weight \(k+2s\) is
\[
 \sum_{u=0}^s\binom su (k+s-1)^{\underline u}
           Z^u\theta^{s-u}(F|_k\gamma).
\]
This follows inductively from the first derivative rule and \(\theta Z=-Z^2\). The transform of \(\theta A/r\) for integral \(\gamma\) is \(\theta A/r+ZA\). In the transformed operator, collect terms with \(v=t+u\); the factorials multiply to \((k+h-1)^{\underline v}\), and
\[
 \sum_{t=0}^v\binom vt(-\theta A/r-ZA)^t (ZA)^{v-t}=(-\theta A/r)^v.
\]
The formula at any cusp therefore has the same expression with the transformed cusp form in place of \(F\); it is holomorphic with zero constant term. In particular it introduces no poles at zeros of \(A\).

For integrality, put \(Y=\alpha^{p+1},\ \delta=(Y-l)/p\in\mathbf Z[i]\); this is integral since \(\alpha^p\equiv\bar\alpha\bmod p\). Work with \(Y\) as a polynomial variable until after applying the differential operators. In the sum before division in (1), fix the \(t\)-term and the ideal. Since \(k_i+h-1=ip+n+1\), binomial convolution gives its contribution, apart from \(\alpha Q^l\), as
\[
 \binom nt(\theta A/r)^t
 (n+1+pY\partial_Y)^{\underline t}\,(Y-Al)^{n-t}.
\]
Indeed \(\binom ni\binom{n-i}t=\binom nt\binom{n-t}i\), \(\theta^{n-i-t}\) on the ideal contributes \(l^{n-i-t}\) and \(Y\partial_Y\) acts on \(Y^i\) by \(i\). Here \(A\) and \(\theta A\) multiply the summand as series; the identity is not a claim about a single coefficient after these multiplications. Substitute \(Y=l+pX\) and then evaluate at \(X=\delta\). The exact result is
\[
 \Psi_n=\sum_{\mathfrak a}\alpha Q^l
 \left.\sum_{t=0}^n\binom nt b^t
       (n+1+(l+pX)\partial_X)^{\underline t}
        (X-al)^{n-t}\right|_{X=\delta}.                                 \tag{2}
\]
Every term is integral, proving (1) also for \(p\mid l\), with no depletion. An even quadratic twist from R308 acts on the **completed** Fourier series by multiplying its coefficient of \(Q^l\) by \(\chi_s(l)\); the integral identities continue to hold after this linear operation. It is not a multiplicative operation on the \(A\)-corrections.

## The raw and the holomorphic Frobenius relations

Set \(D_n=\sum_{\mathfrak a}\alpha\delta^n Q^l\), so \(D_0=f_0\). Then, for all \(n\ge0\),
\[
 D_{n+p}+D_{n+1}\equiv (\theta^p-\theta)D_n/p\pmod p.                  \tag{3}
\]
The right side is integral by Fermat's congruence. Indeed
\((l+p\delta)(l+p\bar\delta)=l^{p+1}\). If \(p\nmid l\), division and reduction give
\(\delta^p+\delta\equiv(l^p-l)/p\), since \(\delta^p\equiv\bar\delta\). If \(p\mid l\), inertness gives \(p\mid\alpha\) and \(p^2\mid l\), so both sides of this last congruence are again zero. This proves (3).

One cannot simply replace \(D\) by \(\Psi\) in (3). For instance, (2) gives modulo \(p\)
\[
 \begin{aligned}
 \Psi_1&=D_1-a\theta f_0+2b f_0,\\
 \Psi_2&=D_2-2a\theta D_1+a^2\theta^2 f_0
          +6b(D_1-a\theta f_0)+2b\theta f_0+6b^2 f_0.
 \end{aligned}                                                        \tag{4}
\]
There is a direct recurrence with the corrections included. Work in characteristic \(p\), set \(x=X-al,\ L=l\partial_X\), and let
\[
 T_n(X)=\sum_{t=0}^n\binom nt b^t(n+1+L)^{\underline t}x^{n-t}.
\]
Then exactly
\[
 T_{n+p}=x^p T_n-b^p L T_n,\qquad
 T_{n+p^e}=x^{p^e} T_n\quad(e\ge2).                                  \tag{5}
\]

For the first formula use \(\binom{n+p}t=\binom nt+\binom n{t-p}\) in the residue field. In the first part \(x^p\) commutes with \(L\); in the second part the block of \(p\) factors contributes
\((n+1+L)^p-(n+1+L)=-L\), since \(L^p=0\) on the polynomial ring. The two operators on the right of (5) commute. Iterating \(p^{e-1}\) times proves the rest. Thus (5) is a formula for the actual reduced holomorphic forms by (2), with evaluation at \(X=\delta\) done **after** differentiation.

For example put \(c=a-a^{p^2}\) in \(\mathbf F_p[[Q]]\). Since \(\delta^{p^2}=\delta\bmod p\), \(x^{p^2}=x+cl\) after evaluation. Taking \(n=0,1\) gives
\[
 \begin{split}
 \Psi_{p^2}&\equiv \Psi_1-2b f_0+c\theta f_0,\\
 \Psi_{p^2+1}&\equiv
 \Psi_2-4b\Psi_1+2b^2f_0-2b\theta f_0\\
 &\hspace{13mm}+c\{\theta\Psi_1+(\theta a)\theta f_0-2(\theta b) f_0\}
 \pmod p.                                                         \tag{6}
 \end{split}
\]
Indeed \(T_1=x+2b,\ T_2=x^2+6bx+2bl+6b^2\), and
\(\sum\alpha Q^l l T_1(\delta)=\theta\Psi_1+(\theta a)\theta f_0-2(\theta b)f_0\) after reduction. In particular the reductions in (6) include the old \(p\)-multiple indices.

## What the common Hecke projection gives on the original Betti tests

In weights \(k_n,\ n=1,2\), let \(e_n\) be the idempotent for the residual packet of \(f_n\) in the completed Hecke algebra away from \(2p\) at level 32. It projects the rational cuspidal space onto precisely the line of \(f_n\) and preserves the integral Fourier lattice. Here are the details of this use of localization.

For \(n=2\), R308's filtration of \(\operatorname{Sym}^{2p+2}\) and inertial exclusions leave only the bottom determinant square in localized compact cohomology modulo \(p\). For \(n=1\), R311 gives the same conclusion for \(\operatorname{Sym}^{p+1}\) with the bottom determinant. The determinant factors transport the scalar weight-two packet of \(E_1\); it has dimension one in each sign at level 32. The boundary, degree zero and compact degree two terms vanish after localization as in R308, and reduction is compatible with localization. Thus the characteristic-zero localized space in each sign has dimension at most one by Nakayama, and it contains the actual \(f_n\). Equivalently the two signs together have room for just this one cuspidal eigensystem, by the usual Betti realization of cusp forms. The operators away from \(2p\) preserve the Fourier lattice by the formula for \(T_\ell\) on coefficients. Take the finite \(\mathbf Z_p\)-algebra they generate on the two lattices together. Its decomposition over the complete local base into factors for the different residual maximal ideals gives the same integral idempotent on both. No assertion of multiplicity one in arbitrary higher weights is required here.

Put \(s_{ni}=[Q]e_n M_{n-i}(f_i)\), so that \(e_n M_{n-i}(f_i)=s_{ni} f_n\) since \(f_n\) is normalized. Then \(s_{nn}=1,\ s_{ni}\in1+p\mathbf Z_p\): each unprojected \(M_{n-i}\) reduces to \(\theta^{n-i} f_i\equiv f_n\), by the CM coefficient formula including the indices divisible by \(p\). In particular
\[
 1-2s_{21}+s_{20}\in p^2\mathbf Z_p,\qquad
 e_2\Psi_2=\frac{1-2s_{21}+s_{20}}{p^2} f_2 .                     \tag{7}
\]

On the primitive higher-weight Betti line of R308 this last equality therefore multiplies **every** cusp reading at \(s=1,3,137,219\) by the same integral scalar. The comparison is made after projecting to the one normalized eigenline and using its one primitive period. In particular it cannot force a nonzero target reading from a reference unit if both original target readings already vanish modulo \(p^4\). This projection was onto the untwisted form before taking the marked cusp sums.

The unprojected term is different. For instance with \(l_1=p+3\),
\[
 M_1(f_1)=A\theta f_1-(l_1/r)(\theta A)f_1
         =\theta(A f_1)-(1+l_1/r)(\theta A)f_1 .
\]
Its \(m\)-th vertical integral from \(t=a_0/q_s\) to \(i\infty\), before binomial and period normalization, is exactly
\[
 -\frac{m}{2\pi i}\int_t^{i\infty} A f_1(z)(z-t)^{m-1}\,dz
 -(1+l_1/r)\int_t^{i\infty}(\theta A)(z)f_1(z)(z-t)^m\,dz ,
\]
omitting the first term for \(m=0\). The cusp decay kills both endpoint terms in integration by parts. These integrals retain the fixed translations and are not the lower edge with its Eisenstein multiplier omitted. Equations (1)–(6) give no equality of independent primitive periods in different weights. What remains unresolved is an arithmetic restriction on the two specified target readings of the actual remainder in R315 (3), or a different source of whole primary finiteness for infinitely many study primes.
