# R1403 — 第二条秩二曲线的完整五进原向量、六核截面及同位首数位

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md)。以下保留全部证明正文。

# The five-adic old vector and the six sigma factors for the second rank-two curve

Put \(K=\mathbf Q(\delta)\), \(\delta=i\sqrt3\), \(\omega=(-1+\delta)/2\), and \(E_d:y^2=x^3+d\). We use the splitting character of \(C=E_{25}\) and the quadratic norm twist \(D'=E_{-200}\). Throughout the analytic sections live on \(E_1\) with \(dz=dx/(2y)\), period lattice \(\Lambda=\Omega\mathcal O_K\), \(A=\operatorname{area}(\Lambda)/\pi\), and Weierstrass sigma with \(\sigma'(0)=1\). Choose \(\delta\Omega\) to be the primitive positive real period. Write \(\mathcal T_w^{d}f(z)=\exp[-d\bar w(z+w/2)/A]f(z+w)\). The reference section of degree 30 with value one at zero is
\[
 G_{25}(z)={1\over2\delta}
  {\sigma(4z)\sigma(\delta^3z)\over\sigma(2z)\sigma(\delta^2z)}.                 \tag{1}
\]
The true second row comes from the six reduced translates by the orbit of \(U'=-\Omega/4\). After pullback by \([2]\) and a fixed nonzero scalar, it is
\[
 S_{-200}(z)=-{1\over72}\,
 \sigma(z)\sigma(4z)\sigma(5z)\sigma(6z)
 \sigma(\delta(2+\delta)z)\sigma(\delta(2-\delta)z).                              \tag{2}
\]
We choose the scalar in (2) so that its first coefficient is \(35z^6\). Both (1) and the direction (2) are determined by the original old data. In particular the sign of the order-three eigenvalue in the five-adic model matters. We first recover the reference without assuming its central value is nonzero.

## The common Hermitian space and its three finite tests

Use the conventions of [Yang, JRAM 485, (2.3), (2.7), Theorems 2.6, 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf) and [Yang, Compositio 117, Propositions 1.2, 1.5, 1.6 and (1.11)](https://people.math.wisc.edu/~tonghaiyang/rank.pdf). Fix \(\psi_v(t)=\exp(-2\pi i\{t\}_v)\). The splitting is \(\chi=\phi_{25}N^{-1/2}\) in the unitary normalization, with infinity character \(|z|/z\). The two torus characters for the low weights are \(1,\vartheta\), with \(\vartheta(z/\bar z)=\chi_{-8}(Nz)\). The finite nonsplit characters coming from the additional archimedean weight are trivial on the compact norm-one group for \(12\mid n\). At split good places the spherical vector gives Yang's unramified factor. With these choices the respective primitive complex factors at the central argument are those for \(C,D'\) raised to the \(2n+1\) Hecke-character powers (a finite quadratic character to that odd power is itself). The class number one evaluation and the common Hermite factor are as in the [fixed unary sections](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md).

The parameter of the common Hermitian space is \(\alpha=5\). At 2 this is a unit norm in the unramified quadratic extension. The old Hecke character of \(C\) there is that of \(E_1\), since 5 has a cube root in \(\mathbf Q_2\). At 3 the splitting agrees with that of \(E_{16}\), since \(5/4\equiv-1\bmod9\) is a cube in \(\mathbf Q_3\). The latter has the good-away-from-3 model \(y'^2+y'=x'^3\) of conductor 27. Its Hecke conductor at 3 is \(\delta^2\), by the conductor-discriminant identity. Its values on \(\omega,\delta\) at 3 are \(\omega,i\) by the principal idele relation. The dyadic component of \(E_1\) gives \(\chi_2(\omega)=\omega\). Thus \(\chi_5(\omega)=\omega^2\) by the principal idele of \(\omega\), including its infinity value \(\bar\omega\). The component at 5 has a nontrivial tame cubic part on \(\mathbf F_{25}^{\times}\), trivial on \(\mathbf F_5^\times\), and \(\chi_5(5)=-1\). For example, the tame ramification follows directly by adjoining a cube root of 5 to identify \(E_{25}\) with the good \(E_1\). Its conductor-one Gauss sum, in the absolute trace convention, is \(5\): split the sum into the six \(\mathbf F_5^\times\)-lines; the unique trace-zero line has representative \(\delta\), on which the cubic is trivial. Its contribution is 4, and the sum from the other lines is 1. Thus the epsilon factor is negative after including \(\chi_5(5)\). The factors at \(\delta\) and the change of additive character by 2 have trivial cubic value. This requires odd valuation of \(\alpha\) at 5. The twist \(\vartheta\) is trivial there and at 3: at 5 its unramified quadratic character sees an even norm valuation, and \(-8\) is already a square at 3. At 2 the existing two tests occur for the unit-norm class. At infinity take the positive form. The good primes away from \(2,3,5\) have the unramified sign, and global reciprocity fixes the sign at 3. The actual three-adic test below also verifies occurrence directly.

For \(v=a+b\delta\), the finite Weyl operator for \(\alpha=5\) is
\[
                D_vf(t)=\psi(-15a(t+b/2))f(t+b).
\]
The dyadic reference and target factors are
\[
 \begin{split}
 A_0(t)&=e_0(t)-c_+e_1(t),\qquad
 e_0=(-1)^t{\bf1}_{\mathbf Z_2},\
 e_1={\bf1}_{1/2+\mathbf Z_2},\quad c_+=(1+\sqrt3)/\sqrt2,\\
 A_1(t)&={\bf1}_{\mathbf Z_2}(t)+
 \sqrt2\Re\bigl(e^{7\pi i/12}\psi_2(15t^2/2)\bigr){\bf1}_{v_2(t)=-2}
        ={1\over2}\sum_{g\in\mu_6}D_{g/2} A_0(t).
                                                                            \tag{3}
 \end{split}
\]
Here the invariants of \(2\mathcal O_{K,2}\) again have basis \(e_0,e_1\). In the computation of the [dyadic vacuum and its translated cells](../notes/2026-12-08-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md), multiply the exponent of each Weyl or Fourier kernel by 5. The commutator on the residual two-element cells, the phase detecting each negative shell, and the missing tame character are unchanged. Indeed the last-coset traces are unchanged modulo 2 and 5 is a local norm. In the \(2\)-by-\(2\) Fourier matrix the entry parameter changes from \(\rho=\exp(-3\pi i/4)\) to \(\exp(-15\pi i/4)=-\rho\). Its diagonal entries stay \(1,-\rho^2\) before the common normalization and the two off-diagonal entries switch sign. Conjugating by \(\operatorname{diag}(1,-1)\) and using the true spectrum \(1,\omega\) proves the first line of (3). The even part of \(D_{1/2}A_0\) is \({\bf1}_{\mathbf Z_2}\). The cubic projection gives (3) by integration of \(\psi_2(15s^2/2+30st)\) over \(\mathbf Z_2\). There is a second realization with \(D_{\delta/2}\) in place of \(D_{1/2}\): its even part is \(-c_+{\bf1}_{\mathbf Z_2}\), since translation by \(1/2\) makes the \(e_0\) contribution odd. Its cubic orbit sum therefore gives the same target up to \(-c_+\).

At 3 Yang's \(\psi'(w)=\psi_3(\operatorname{Tr}(5\delta w)/4)\) has conductor \(-2=2n_0\). For the vacuum character \(\xi\), \(\delta(\omega-1)=3\omega^2\), \(\chi_3(3)=1\) and \((-3,-1/2)_3=1\) give \(\xi(\omega)=\omega^2\); its value at \(-1\) is \(\chi_3(5\delta)(-i)=-1\). On the second principal subgroup it is trivial: in the Hilbert-90 formula for the change from a conductor-one splitting the extra character has conductor two (squaring is an automorphism on the pro-three group). The conductor of \(\eta'=\xi^{-1}\) is thus two. In Proposition 1.6 take \(k=1,\ w=-1/3\); the test on the generator \(\omega\) of the first graded group is \(\psi'(-Nw\,\omega)=\psi_3(5/12)=\omega\), as required. Representatives \(1,-1\) yield the complete common three-adic function, up to fixed scale,
\[
       A_3(t)=(\psi_3(5t)-\psi_3(-5t))\,{\bf1}_{(1/3)\mathbf Z_3}(t).             \tag{4}
\]
It is odd and invariant under \(D_{\mathcal O_{K,3}}\). The larger Weyl operators modulo this lattice give the three-dimensional finite Heisenberg representation on functions of \(3t\bmod3\). Its odd subspace is one-dimensional. The trace \(1+D_v+D_{-v}\) kills (4) for every nonzero \(v\in(1/3)\mathcal O_{K,3}/\mathcal O_{K,3}\) with the standard odd-characteristic half-product. For the modulation axis the invariant space is the even delta function; every line is taken to that axis by the finite Weil representation, which commutes with parity. This uses the entire order-three translation orbit in each of the four lines.

At 5, \(n(\psi')=-1=2n_0-1\), \(n_0=0\). Set \(\zeta=\psi_5(1/5)\), and write \(v_j\) for the difference of the two indicators of \(5t=j,-j\bmod5\) on \((1/5)\mathbf Z_5\), \(j=1,2\). Restriction of the symmetric Fourier kernel at \(\omega\), with quadratic exponent \(15(s^2+t^2)/2+30st\), gives on this ordered odd basis the following matrix up to its common unitary scalar:
\[
 M={1\over\sqrt5}
 \begin{pmatrix}\zeta^4-\zeta^2&\zeta^2-\zeta^3\\
                 \zeta^2-\zeta^3&\zeta-\zeta^3\end{pmatrix}.
\]
Indeed the exponent on \((s,t)=(i/5,j/5)\) is \((4(i^2+j^2)+ij)/5\) modulo \(\mathbf Z_5\), and the odd basis subtracts the entry at \(-i\). The real part of its trace is fixed by the usual positive \(\sqrt5\) in \(1+2(\zeta+\zeta^{-1})=\sqrt5\); its trace and determinant are both 1. Starting with the unramified splitting, the missing tame character is trivial (Propositions 1.2(3), 1.5, accounting for the quadratic lattice character). The finite odd space carries the two nontrivial cubic characters. Thus the unramified-splitting operator is \(-M\). To pass to the actual splitting (1.11) multiplies by the value of the change of splitting at \(\delta(g-1)\). For \(g=\omega\) this value is \(\chi_{\rm cubic}(3\omega^2)=\omega\). The desired trivial torus character therefore selects the eigenvalue \(-\omega^2\) of \(M\). The actual five-adic vector for both rows is
\[
          A_5=v_1+{ -\omega^2-M_{11}\over M_{12}} v_2.                           \tag{5}
\]
Here \(M_{12}\ne0\); symmetry and unitarity give a real ratio (the real and imaginary parts of a symmetric unitary matrix are commuting real symmetric matrices). These functions are fixed by \(D_{\mathcal O_{K,5}}\). All undisplayed finite places use \({\bf1}_{\mathbf Z_v}\).

## The descent and the constant of the reference

Put \(s^2=15\sqrt3\). Both entire Hermite series are
\[
 F_i(X)=e^{-X^2/(8\pi)}\sum_{t\in(1/60)\mathbf Z}
   A_i(t)A_3(t)A_5(t)e^{-\pi s^2t^2+stX},\qquad i=0,1,                         \tag{6}
\]
with period four in the finite coefficients. Each is an actual nonzero function. For example select \(t\) integral and even at 2, \(3t=1\bmod3\) and \(5t=1\bmod5\). Such a rational \(t\) with denominator dividing 15 exists by CRT; each of the three local factors is then nonzero on this common cell, for either \(i\). The product is even: (4) and (5) are both odd, whereas (3) is even. On the imaginary axis the absolutely convergent Fourier series after removal of the Gaussian has different frequencies \(st\). Fourier uniqueness now proves the asserted nonvanishing. Equivalently the opposite frequencies form nonzero cosine coefficients. This proves nonvanishing of the entire series; its value at zero is settled below.

The period lattice in the \(X\)-coordinate is generated by \(P=8\pi s\) and \(120\pi i/s=P\delta/3\). The degree is 240 and the reduced multipliers have trivial semicharacter. With \(c_*=2P/(\delta\Omega)\) the inclusion \(c_*\Lambda\subset P(\mathbf Z+\frac{\delta}{3}\mathbf Z)\) has index two (multiply both sides by \(\delta\)). Thus \(F_i(c_*z)\) has degree 480. At \(v=a+b\delta\) the rational Weyl product on the finite factors has the effect
\[
 F_{D_v\varphi}(X)=e^{-\bar w(X+w/2)/(4\pi)}F_\varphi(X+w),\qquad
       w=2\pi s(b+\delta a/3),\quad w/c_*=-\bar v\Omega/8.                        \tag{7}
\]
Change \(t\) to \(t+b\) in (6) and use the product formula on the rational number \(-15a(t+b/2)\); this also fixes the central scalar in (7). The reference is fixed at every place by \(D_v\) for \(v\in2\mathcal O_K\) by (3)–(5) and the good vacua. Hence \(\mathcal G(z)=F_0(c_*z/4)\) descends with the actual reduced multipliers and trivial semicharacter to a section of degree 30. For the shifts \(v=g/2\) the odd prime factors are fixed. Equation (3) says
\[
               F_1(c_*z/4)=\tfrac12\sum_{g\in\mu_6}\mathcal T_{\bar g U'}^{30}
                 \mathcal G(z),\qquad U'=-\Omega/4.                               \tag{8}
\]
The shifts \(v=\delta g/2\) give the same whole target up to a nonzero scalar using the second realization after (3). These two orbits in primitive four-torsion are distinct: \(\delta\bmod4\) is not a sixth root of unity modulo 4. Rational \(\mu_6\) equivariance, trivial on the complete compact reference and of Hermite type \(g^j\) on the \(j\)th archimedean coefficient, gives \(\mathcal G(gz)=\mathcal G(z)\). Thus all six members of each orbit have the same value at the origin. The positive rational rank of \(E_{-200}\) implies \(L(E_{-200},1)=0\) by the rank-zero theorem. Yang's global central value formula at \(n=0\) therefore gives \(F_1(0)=0\). Consequently \(\mathcal G\) vanishes at all twelve primitive four-division points.

We keep \(a=\mathcal G(0)\) undetermined. Since \(\sigma^{30}\) has the same reduced multipliers and \(\sigma(gz)=g\sigma(z)\), the full \(\mu_6\)-invariant function \(\mathcal G/\sigma^{30}\) is a polynomial in \(X=x^3=y^2-1\) of degree at most five. With \(J=X^2+20X-8\), the four-division polynomial gives
\[
                 \mathcal G/\sigma^{30}=P(X)=J(X)(aX^3+bX^2+cX+d).
\]
To transfer (4) choose rational \(v\in(2/3)\mathcal O_K\). It fixes all factors away from 3 and (7) in the descended coordinate gives exactly the four order-three trace relations. For \(R=(x_R,y_R)\ne O\) of order three, denote by \(r\) an elliptic logarithm. The reduced action on \(\sigma^{30}\) is
\[
 \frac{\mathcal T_r^{30}\sigma(z)^{30}}{\sigma(z)^{30}}=
 \left({y+y_R+\frac{3x_R^2}{2y_R}(x-x_R)\over2y_R}\right)^{10}.                  \tag{9}
\]
The tangent at \(-R\) has divisor \(3[-R]-3[O]\), giving equality up to a scalar. Choose the lift of \(R\) of the form \(-2r_0\) for a logarithm \(r_0\) of \(R\), and evaluate at \(z=r_0\): both arguments are opposite, and the reduced exponential is one. Changing the lift back does not affect the action, since the semicharacter is trivial and \((30/3)\) is even in the half-area cocycle. The same observation applies to all representatives obtained in (7).

Evaluation of \(1+\mathcal T_r+\mathcal T_{-r}=0\) at zero gives \(P(x_R^3)=-a(2y_R)^{10}/2\) by (9) and evenness. The points with \(x_R=0\) and \(x_R^3=-4\) hence give \(P(0)=-512a,\ P(-4)=124416a\). For \(R=(0,1)\), write \(H(y)=P(y^2-1)\). Translation in (9) is \(H\mapsto ((y+1)/2)^{10}H((y-3)/(y+1))\); the inverse is obtained by \(y\mapsto-y\) after applying this expression to even \(H\). Taking \(y^8\) in the three-term trace gives
\[
                 512([X^4]P-5a)=-45P(0)+56P'(0)-32P''(0).                        \tag{10}
\]
Indeed the argument of \(P\) becomes \(-8/(y+1)+16/(y+1)^2\), and the two translates have equal even coefficients. The first two evaluations give \(d=64a,\ c=4b+432a\). Substitution in (10), using \([X^4]P=b+20a,\ P'(0)=20d-8c,\ P''(0)=2(d+20c-8b)\), gives \(b=-96a,\ c=48a\). If \(a=0\), all four coefficients vanish and (6) for the reference vanishes identically, contrary to its nonzero CRT cell. Thus \(a\ne0\) and \(L(E_{25},1)\ne0\) by the same global formula at \(n=0\).

The remaining cubic is \(L=X^3-96X^2+48X+64=(X+4)^3-108X^2\). The formula \(x([\delta]z)^3=-(X+4)^3/(27X^2)\) shows that the eighteen roots on \(E\) of \(L=0\) are the primitive \(\delta^3\)-division points, i.e. \(E[\delta^3]\setminus E[\delta^2]\). The twelve zeros of \(J\) are \(E[4]\setminus E[2]\). All are simple. These give the division quotient (1) after cancellation of the common zeros and normalization at zero: \(\mathcal G/a=\sigma^{30}J L=G_{25}\). In particular the reference has a simple zero at \(U'\). Its value one at the origin was obtained from the whole old vector, including its conductor-one cubic component at 5.

## Both complete sections and the common coordinate

Let \(U=\delta U'\), \(T=2U=2U'=(-1,0)\) in the elliptic group and \(S_V(z)=e^{-\bar Vz/A}\sigma(z+V)/\sigma(V)\). It is independent of the period lift of \(V\), and \(S_{-V}(z)=S_V(-z)\). Divide the reduced translate \(\mathcal T_{U'}^{30}G_{25}\) by its nonzero first derivative. Applying (1) gives
\[
 {(\mathcal T_{U'}^{30}G_{25})(z)\over(\mathcal T_{U'}^{30}G_{25})'(0)}
   ={\sigma(4z)\over4S_T(2z)}
               {S_{\delta^3 U'}(\delta^3 z)\over S_{\delta^2 U'}(\delta^2 z)}
   ={\sigma(4z)\over4S_T(2z)} A_U(\delta z),
\]
where \(A_U(s)=S_{-U}(3s)/S_{\delta U}(\delta s)\). For the second equality use \(\delta^3=-3\delta,\ -\delta^3U'=3U=-U\) in the elliptic group, and \(\delta^2 U'=\delta U\). The linear exponent cancels because the degrees in the quotient add to 30. Taking the even part keeps precisely the odd part of \(A_U\). The [primitive four-division identity, equations (2)–(5)](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md) gives
\[
 {A_U(s)-A_U(-s)\over2}
        =a_U\,\sigma(s)^5S_T(s)x(s)(x(s)-2),\qquad a_U\ne0.
\]
Thus the even part \(\mathcal B'(z)\) of the normalized translate is
\[
        {a_U\over4}{\sigma(4z)\sigma(\delta z)^5 S_T(\delta z)\over S_T(2z)}
                     x(\delta z)(x(\delta z)-2).                                 \tag{11}
\]
One must still take the third-root average of (11). The six translates before pullback need not have the same flat character. Pullback by \([2]\) takes all of them to the same degree-120 line with trivial semicharacter. Equation (8) then gives a common fixed nonzero scalar times the third-root average of \(\mathcal B'(2z)\). The other complete row is exactly \(G_{25}(2z)\) after its center normalization.

Put
\[
 \begin{gathered}
 X=x^3,\quad Y=X+1,\quad Z=X-8,\quad C_0=X+4,\quad J=X^2+20X-8,\\
 B_3=X^3+228X^2+48X+64,\quad S_7=7X^2-4X+16,\\
 t=Z/(4Y),\quad l=-C_0/(3X),\quad k=-C_0 B_3/(12XYZ^2),\\
 \Psi_5=32Y^2J-27XC_0^3,\qquad
 W=7C_0^6+108X^2 C_0^3+11664X^4 .
 \end{gathered}
\]
In terms of these integral polynomials the two originals have representatives \(\sigma^{120}P'_i(X)\), with
\[
 \begin{split}
 P'_0&=2^{30}Y^{15}J(Xt^3)L(Xt^3),\\
 P'_1&=XYZJ C_0 B_3\Psi_5 W .
 \end{split}                                                                       \tag{12}
\]
Here \(J,L\) in the first line are the polynomials in the preceding section. The first line is monic of degree 20, since \(\sigma(2z)=-2y\sigma^4\) and \(x(2z)=tx\). The second has degree 19 and leading coefficient 35. We include the complete rotation computation for this row.

The three \(x\)-coordinates at \(2z,\delta z,2\delta z\) are respectively \(tx,lx,kx\). These follow from the group law and \(XZ^3+256Y^3=C_0B_3\). In particular
\(3Xt^2k=-(Xt^3+4)\). We have
\(y(\delta z)=(8-X)y/(3\delta X)\),
\(y(2z)=J/(8y^3)\),
\(S_T(2z)=b(x)\sigma^4\) with \(b(w)=w^2+2w-2\), and
\(J(w^3)/b(w)=Q_4(w)=w^4-2w^3+6w^2+4w+4\).
Insert the division functions
\(\sigma(4z)/\sigma^{16}=-4yJ\),
\(\sigma(\delta z)/\sigma^3=\delta x\) and the duplication formula in (11). Up to one nonzero constant independent of \(z\),
\[
 \mathcal B'(2z)/\sigma^{120}
     =X^3(8-X)^5 JY^7 Q_4(tx)b(lx)kx(kx-2).
\]
For example the \(y(2z)y^{12}y(\delta z)^5x^{24}\) from the division formulas supplies \(JY^7(8-X)^5 X^3\); the denominator \(b(tx)\) cancels from \(J((tx)^3)\). The cubic projection keeps precisely the coefficients of \(x^3,x^6\) in the last product. Explicitly their sum is
\[
 \begin{split}
 &2kX(t-l)\{4(3t+l-k)-Xt^2[(k+2l)t+3lk]\}\\
 &\hspace{5mm}=2kX(t-l)\{12(t+l)-(Xt^3+4)(l+k)\}.
 \end{split}
\]
The equality uses \(3Xt^2k=-(Xt^3+4)\). Now \(t-l=S_7/(12XY)\); putting both terms in the last braces over their common denominator gives, up to nonzero constant,
\[
 XYZJC_0 B_3 S_7\big[
 C_0^2B_3(5X^3+168X^2+240X+320)
              -768Y^3Z^2(X^2+44X+16)\big]. 
\]
For clarity the remaining polynomial identity after clearing that denominator is
\[
 S_7\big[C_0^2B_3(5X^3+168X^2+240X+320)
          -768Y^3 Z^2(X^2+44X+16)\big]
            =(32Y^2J-27XC_0^3)(7C_0^6+108X^2 C_0^3+11664X^4).
\]
It follows by multiplying the indicated polynomials in \(\mathbf Z[X]\); all prefactors before this identity were nonzero. This proves (12) and specifies the normalization in (2) without assuming a sign for either physical torus functional.

Here are the divisor multiplicities. Write \(E[\alpha]\) also for the reduced divisor on its kernel. The zero divisors of \(X,Y,Z,J,C_0B_3,\Psi_5,W\), respectively, are
\[
\begin{array}{c|l}
X&3(E[\delta]-[O])\\
Y&2(E[2]-[O])\\
Z&E[2\delta]-E[2]-E[\delta]+[O]\\
J&E[4]-E[2]\\
C_0B_3&E[6]-E[2\delta]\\
\Psi_5&E[5]-[O]\\
W&E[\delta(2+\delta)]+E[\delta(2-\delta)]-2E[\delta].
\end{array}
\]
For \(C_0B_3\) use \(C_0B_3=XZ^3+256Y^3\), the numerator of \(x(2z)^3+4\), and \(X=-4\) gives the points of exact \(\delta^2\)-level. The usual five-division recurrence gives \(\Psi_5=\psi_4\psi_2^3-\psi_3^3\). For \(W\), first \(S_7\) on \(E\) has the twelve zeros of the two order-seven kernels apart from the origin: set \(x(2z)=\omega^{\pm1}x(z)\), or equivalently \(t^2+t+1=0\), and retain the nonzero finite solutions (the two resulting kernels are the ideals over 7). Now pull \(S_7\) back via \(X(\delta z)=-C_0^3/(27X^2)\), clearing \(729X^4\). This proves the last divisor including the subtraction at the common \(\delta\)-kernel. Adding the six zeros at \(O\) from \(\sigma^{120}P'_1\) gives precisely the six positive kernels in (2). Their norms sum to \(1+16+25+36+21+21=120\). The four odd multipliers act as 1 modulo 2, so their four theta semicharacters multiply to the trivial character (the other two summands are even). Degree, character, divisor and the leading coefficient now determine (2): the product of the six displayed complex multipliers is \(-2520\), while the polynomial side starts \(35z^6\). Up to units the same six multipliers are the six pairwise differences of \(0,1,6,3+2\delta\).

## The two physical coefficient windows

These polynomials live on the same \(E_1\), with exactly the same differential, as those for \(E_{-648}\). We specify the coefficient needed for comparison without assuming that the original degrees 72 and 120 are the same line. Put \(v=x^{-1/2}\sim z,\ u=v^6\),
\[
 h=(1+u)^{-1/2}=\sum h_j u^j,\quad A_1^*(u)=\sum_{j\ge0}h_j u^j/(6j+1),\quad
 C_1^*(u)=-\sum_{j\ge0}h_j u^j/(6j-1),\quad
 6u(\log B)'=hC_1^*-1,\quad B(0)=1 .
\]
Thus \(z=vA_1^*,\ \sigma=vB\); neither \(A_1^*\) nor \(C_1^*\) denotes a finite Schwartz factor. Set \(V_i=u^{20}P'_i(1/u)\), \(s'_i(z)=\sigma^{120}P'_i(x^3)\). Then \(V_0(0)=1,\ V_1=35u+O(u^2)\), and simple residue substitution gives
\[
 { (s'_i)^{(6l)}(0)\over (6l)!}
       =[u^l]V_i B^{120}h(A_1^*)^{-(6l+1)} .                                    \tag{13}
\]
When \(p=6l-1>7\), the unique nonintegral \(C_1^*\) coefficient through this window is \(-h_l/p\) in degree \(l\), and \(A_1^*\) is integral there. All factorials arising in exponentiating \(B\) through degree \(l\) are units. Thus
\[
 (s'_0)^{(p+1)}(0)\equiv120h_l,\qquad
 {(s'_1)^{(p+1)}(0)\over p}
       \equiv-[u^l]\,V_1 B^{120}h/(A_1^*)^2\pmod p.                              \tag{14}
\]
For sufficiently large primes the first is a unit. For \(p=6l+1\) (respectively \(p=6l-1\)) the left side of (13) for \(i=1\) modulo \(p^2\) is the coefficient of degree \(l\) in \(V_1B^{120}h(1-p\log A_1^*)\) (respectively in that expression divided by \((A_1^*)^2\)). In both windows only degrees at most \(l-1\) of the factors following \(V_1\) enter. This protects the split exceptional coefficient \(h_l/p\) of \(A_1^*\) as well as the inert exceptional coefficient of \(C_1^*\).

In the inert subray \(p\equiv11\bmod12\), \(n=p+1\) is an original admissible degree. To relate (14) to primitive central values, use the complete \(C,D'\) Yang formula with these same local tests on both sides. The normalized Hermite coefficients carry the identical archimedean \(n!\) and the same \(s\); ratios of the finite norms are fixed and nonzero. Calibrating at weight 12 uses the [nonzero primitive weight-twelve diagonals](../notes/2026-12-08-two-fixed-jet-determinants-of-the-cubic-packet-and-every-positive-even-diagonal.md) for \(D'\). For \(C\) one may instead normalize using the nonzero central value at 0 and the primitive central value at each weight as in the [supersingular two-slot reduction](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md): its reduction is a nonzero fixed central value times the square of the Hasse–Cartier coefficient for \(x\,dz\), hence a unit for large inert \(p\). Equivalently the ratio of a primitive \(D'\)-value to the \(C\)-value equals the absolute square of the same-degree derivative ratio, multiplied by fixed nonzero algebraic factors and their \(n\)th powers of zero valuation away from a finite set. This latter statement follows directly by cancellation of the common Yang archimedean normalization, using \(A_C=\sqrt3|\Omega_C|^2/(2\pi)\) and the fixed sextic ratio of period generators; a single common nonzero weight fixes the remaining algebraic constant. Such a weight for the reference and target exists: \(D'\) has nonzero \(H_{D'}(6k)\) for all \(k>0\) by the cited determinant; (14) gives nonzero \(C\)-values at \(p+1,\ p\equiv11\bmod12\) outside the finite fixed normalization set, or use the auxiliary ordinary interpolation of the rank-zero \(C\)-value at zero. Both normalized sections have rational Taylor coefficients, so complex conjugation on their normalized ratio causes no independent physical-place ambiguity.

Finally the [actual signed-specialization argument](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md) applies to \(D',C\): over \(K_p\) the fixed quadratic twist \(-2\) is a square for every odd inert good \(p\) (a unit of \(\mathbf Q_p\) acquires its square root in its unramified quadratic extension). The local CM isomorphism is integral with unit differential, both full Frobenii at \((p)\) are \(-p\), and \(n=p+1\in12\mathbf Z\) kills the old difference in the local interpolation character. Use the same integral plus generator and the same Tsuji exponential in the two specializations; their norm, factorial and Lubin–Tate factors cancel in the ratio. The center \(\mathscr L_C\) is a signed unit for all sufficiently large inert \(p\) by the just-proved rank-zero central value and the rank-zero unit criterion. The parameter at this specialization has valuation one. Hence a nonzero right side in (14) gives \(v_p H_{D'}(p+1)=2\) and the usual \(p\)-primary finiteness criterion for the rank-two \(D'\). This criterion detects the same physical prime as the degree-72 formula for the other rank-two curve. Proving that one of the two target residues is nonzero at infinitely many physical primes remains open.



## Supplement: the complete carry series and period continuation

The complete proof below records what a fixed linear differential-system comparison of these two entire coefficient sequences would require. It does not restrict a separately proved comparison at only the physical prime-index samples. The finite identities in the original five-adic construction have also passed the [exact Actions check](../notes/2026-12-08-actions-certificate-for-the-second-complete-old-theta-row.md).

# Period continuation of the two physical first-carry series

Let \(E:y^2=x^3+1\) have period lattice \(\Lambda\) for \(dz=dx/(2y)\). With the invariant parameter at the origin set \(v=x^{-1/2}\sim z,\ u=v^6=x^{-3},\ h(u)=(1+u)^{-1/2}\), and \(A(u)=z/v,\ B(u)=\sigma(z)/v\). The ordinary point considered here is the origin of a complex Taylor expansion. The residue test below concerns inert rational primes.

The two original target sections are
\[
 s_m(z)=\sigma(z)^m P_m(x^3),\qquad
 (m,P_m)=(72,P_1),(120,P'_1).
\]
The true degree-72 row and its fixed normalization are given in [the first polynomial comparison](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md). The degree-120 row and its independent old vector at 5 are given in [the second polynomial comparison](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). These sections begin \(7z^6\) and \(35z^6\) in the indicated normalizations. Write \(V_m(u)=u^{m/6}P_m(1/u)\) and
\[
 F_m(u)=V_m(u) B(u)^m h(u) A(u)^{-2}.
\]
For \(p=6\ell-1\equiv11\bmod12\) sufficiently large, the original quantity \(p^{-1}s_m^{(p+1)}(0)\) is \(-[u^\ell]F_m(u)\bmod p\). A unit suffices for finiteness of the usual \(p\)-primary group of the corresponding fixed rank-two curve. The assertions below describe both complete coefficient sequences in precisely this algebraic parameter.

## The continuation space has infinite dimension

For every \((c_{72},c_{120})\in\mathbf C^2\setminus\{(0,0)\}\), the holomorphic germ \(c_{72}F_{72}(u)+c_{120}F_{120}(u)\) satisfies no nonzero homogeneous linear differential equation over \(\mathbf C(u)\). The same conclusion holds over a finite algebraic extension of \(\mathbf C(u)\) after passing to the corresponding finite cover.

To prove this, pull back from \(u=x^{-3}\) to the complex logarithm \(z\). The exact identity is
\[
 F_m(x(z)^{-3})=h(x(z)^{-3})\,v(z)^2\,s_m(z)/z^2.             \tag{1}
\]
Choose any nonzero period \(\lambda\), taking a positive multiple if necessary so that the algebraic prefactor in (1) returns to its initial value. In fact \(v^2=1/x\) is elliptic and a choice of the square root in \(h\) can only contribute a sign. Use a regular base point away from all intervening branch values, zeros and poles. A path lifting translation by \(\lambda\) can be chosen there. More explicitly, remove from \(E\) the finitely many preimages of the branch values of \(u\) and any proposed differential equation's poles. The fundamental group of this punctured torus still surjects onto \(\Lambda\). Repeating one such loop gives lifts ending at \(z+k\lambda\). On any further finite cover, a fixed positive power of the same loop lifts to a closed loop.

Put \(a_\lambda=\bar\lambda/(\operatorname{area}(\Lambda)/\pi)\). The reduced Weierstrass sigma multiplier for the equianharmonic lattice is \(\exp(a_\lambda(z+\lambda/2))\) up to its semicharacter, and \(a_\lambda\lambda>0\). Thus the \(k\)-th continuation of (1), after removing its common algebraic prefactor, is
\[
    C_{m,k}\,s_m(z)\frac{\exp(mk a_\lambda z)}{(z+k\lambda)^2}
        \qquad(C_{m,k}\in\mathbf C^\times).                     \tag{2}
\]
The constants include the full sigma semicharacter and the quadratic part of translation. They are independent of \(z\).

For one \(m\), any finite linear relation among (2), with coefficients \(b_k\), after division by \(s_m(z)\) would say a rational exponential sum vanishes. The summand at any \(k\) with \(b_k\ne0\) has a double pole at \(z=-k\lambda\), and the other summands are regular there. This proves linear independence. In the two-row case let \(L_m(z)\) be the same finite sum without \(s_m(z)\). For nonzero \(b_k\) the double-pole argument makes each \(L_m\) nonzero. Since \(m\) is integral, both belong to \(\mathbf C(z,e^{a_\lambda z})\). A finite relation for the combination with both \(c_m\ne0\) would therefore imply
\[
                       s_{120}/s_{72}\in\mathbf C(z,e^{a_\lambda z}). \tag{3}
\]

Choose \(z_0\) where both sections are finite and nonzero. Their actual reduced translations give
\[
 \log |s_{120}(z_0+j\lambda)/s_{72}(z_0+j\lambda)|
    =\frac{48|\lambda|^2}{2(\operatorname{area}(\Lambda)/\pi)}j^2+O(j)
       \quad(j\longrightarrow+\infty).
\]
For a nonzero polynomial in \(z,e^{a_\lambda z}\) along this sequence, the term having highest exponential power dominates: its coefficient is a nonzero polynomial in \(z_0+j\lambda\) with finitely many zeros, and the exponent bases have distinct absolute values since \(a_\lambda\lambda>0\). The logarithm of its absolute value is \(O(j+\log j)\), also for any nonzero quotient of such polynomials. This contradicts (3). Hence the continuations of the combination span an infinite-dimensional space. At a regular base point a linear differential system of rank \(r\) has a space of solutions of dimension \(r\). Every algebraic linear functional of that system has finite-dimensional continuation after a finite base change, proving the assertion.

The same argument with the denominator \((z+k\lambda)^2\) omitted applies to the undivided numerators \(hV_m B^m\). In that case linear independence of the distinct exponentials follows after setting \(z=z_0+j\lambda\) and taking the largest exponential power. A product relation, in contrast, holds exactly: \(s_{72}^5/s_{120}^3=P_1(x^3)^5/P'_1(x^3)^3\). The ordinary product convolves lower Taylor coefficients. It gives no linear transport of the two sampled Taylor coefficients.

## The two polarizations and their CM axes

An isogeny pullback along \(\alpha\) multiplies the degree of a theta line by the degree of \(\alpha\). Over \(\mathbf C\), a common pullback of these two polarizations by endomorphisms of \(E\) would require \(72N\alpha=120N\beta\), with \(0\ne\alpha,\beta\in\mathcal O_K,\ K=\mathbf Q(\sqrt{-3})\). The valuation at 5 of any norm from \(K^\times\) is even, since 5 is inert, while \(120/72=5/3\) has odd valuation there.

The same obstruction applies at every sufficiently large inert prime even if the CM action is allowed to change to its conjugate. For the supersingular reduction, its endomorphism algebra contains \(K\); the ordinary \(p\)-power Frobenius endomorphism \(J\) from the \(\mathbf F_p\)-model has \(J^2=-p\) and satisfies \(J\alpha=\bar\alpha J\). Indeed the reduced model has trace zero (cubing permutes \(\mathbf F_p\)) and Frobenius conjugates the nonrational sixth roots. The algebra is \(K+KJ\), the entire quaternion endomorphism algebra. A quasi-isogeny preserving \(K\) by conjugation either commutes with \(K\) and belongs to \(K^\times\), or belongs to \(K^\times J\). Its reduced norm is respectively a \(K\)-norm or \(p\) times one. For \(p\ne5\) both have even valuation at 5, ruling out the same equality for two CM-normalizing pullbacks of any degrees. If a geometric endomorphism \(b\) leaves the normalizer, then its commutator with \(\delta=\sqrt{-3}\) is nonzero. The endomorphisms commute on the one-dimensional tangent space, so \([b,\delta]\) has zero derivative, hence inseparable degree divisible by \(p\). The positive quaternion norm gives \(p\le N([b,\delta])\le4N(b)N(\delta)=12N(b)\). In particular any such endomorphism of uniformly bounded degree is absent for sufficiently large \(p\).

These results constrain an interpretation of the entire two sequences as linear periods in their indicated parameter and a direct identification of the two CM-polarized lines. A comparison of only the coefficients at \(n=(p+1)/6\) with a different arithmetic object would require separate interpolation or specialization identities. The nonvanishing of one of those residues for infinitely many primes remains open.
