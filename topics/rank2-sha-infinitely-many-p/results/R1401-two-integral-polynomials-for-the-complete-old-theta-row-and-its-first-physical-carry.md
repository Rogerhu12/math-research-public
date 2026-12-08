# R1401 — 完整原 theta 行的两个显式整多项式与物理首数位

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md)。以下保留全部证明正文。

# The two explicit integral polynomials in the original four-division theta row

Let \(E:y^2=x^3+1\), \(D=d/dz\), and let \(\sigma\) be the sigma function for \(dx/(2y)=dz\), so \(Dx=2y\). Use the complete old comparison of [the degree-eighteen quotient](../notes/2026-12-08-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md). It takes the reference and target for \(E_{81}\) and \(E_{-648}\) to \(G(z)\) and \(\tfrac12\sum_{g\in\mu_6}T_{gU}G(z)\), in the smaller coordinate there. Here
\[
 G(z)=\sigma(z)^{18}(x(z)^3+4)(x(z)^6+20x(z)^3-8),\qquad
 U=-\delta\Omega/4,\quad\delta=\sqrt{-3}.
\]
Translation of a section of degree \(m\) means \(T_w^m f(z)=\exp[-m\bar w(z+w/2)/A_0]f(z+w)\), where \(A_0\) is the area of the lattice divided by the real number \(\pi\). We write \(G_w=T_w^{18}G\). Take the generator \(\Omega\) so that \(\delta\Omega\) is a real primitive period. Then \(2U=T=(-1,0)\). Rotating \(\Omega\) only permutes the six terms. The half-period need not be chosen in the original Weyl basis if its unit multiple is chosen throughout.

Both rows descend on pullback by \([2]\) to the same degree-seventy-two line with trivial semicharacter. With \(X=x(z)^3\) and \(Y=X+1\), the two polynomials are
\[
\begin{split}
 P_0(X)&=\big[X(X-8)^3+256Y^3\big]
        \big[X^2(X-8)^6+1280X(X-8)^3Y^3-32768Y^6\big],\\
 P_1(X)&=XY(X-8)(X+4)(X^2+20X-8)\\
 &\hspace{8mm}\cdot\big[X(X-8)^3(7X+4)-512(X-2)Y^3\big].
                                                               \tag{1}
\end{split}
\]
More precisely \(G(2z)=\sigma(z)^{72}P_0(X)\), and the full translated target at \(2z\) is a nonzero fixed scalar times \(\sigma(z)^{72}P_1(X)\). Normalizing the target by its sixth jet removes this scalar. The two leading terms are \(X^{12}\) and \(7X^{11}\). For example, the normalized value of the sixth derivative of the displayed target is \(7\cdot6!\). All statements on relative valuations below use this fixed normalization outside finitely many primes. In particular they are independent of scaling both complex old vectors to norm one.

## The even part of a single primitive shift

Put \(S_V(z)=\exp[-\bar V z/A_0]\sigma(z+V)/\sigma(V)\) for a nonzero tame point, using any elliptic logarithm \(V\). The function \(S_V\) is independent of the lift of \(V\). Its value at the origin is 1 and \(S_V(-z)=S_{-V}(z)\). The division formula \(G=(\delta/6)\sigma(3z)\sigma(4z)/(\sigma(2z)\sigma(\delta z))\), with its characteristic factors, gives the exact identity
\[
 \frac{G_U(z)}{G_U'(0)}
     =\frac{\sigma(4z)}{4S_T(2z)}\,A_U(z),\qquad
 A_U(z)=\frac{S_{-U}(3z)}{S_{\delta U}(\delta z)}.             \tag{2}
\]
Indeed \(4U\) is a period, \(3U=-U\) modulo the lattice, and the degree equation \(9+16-4-3=18\) cancels the entire linear exponent of the translation. Its constant is fixed by the derivative at zero. The derivative is nonzero by the simple four-division zero. Quotients in (2) are interpreted by continuation at a common zero.

Take the even part \(\mathcal B(z)=(G_U(z)+G_U(-z))/(2G_U'(0))\). The function \(\sigma(4z)/S_T(2z)\) is odd with trivial character in degree twelve. Its twelve zeros are precisely the points \(4z=0,\ 2z\ne T\). Each of \(G_U(z)\) and \(G_U(-z)\) vanishes at all twelve, since \(z\pm U\) then has order four. Hence
\[
 Q(x(z))=\frac{A_U(z)-A_U(-z)}{2\sigma(z)^5 S_T(z)}
\]
is an even elliptic function. To check the characters, \(\mathcal B\) has the flat character of \(18U=T\) in degree eighteen. The degree-six factor \(\sigma^5S_T\) has that same character. The two powers of the odd sigma multiplier in degree twelve from \(\sigma(4z)/S_T(2z)\) are trivial upon evaluating a period. After the twelve zeros have been canceled, only \(O\), of possible order five, and \(T\), of possible order one, can be poles of this ratio. Evenness forbids the pole at \(T\) and bounds the pole at \(O\) by four. Thus \(Q(x)=a x^2+b x+c\). In particular
\[
 \mathcal B(z)=\frac{\sigma(4z)\sigma(z)^5S_T(z)}{4S_T(2z)}Q(x(z)).
                                                               \tag{3}
\]
This is also a finite-jet description: writing \(a_j=[z^j]A_U(z)\), one obtains \(a=a_1,\ b=a_3-a_1/2,\ c=a_5-a_3/2+3a_1/8\) since \(x(T)=-1,\ S_T=1+z^2/2-z^4/8+\cdots\). The old three-division relation determines the ratios of these constants directly.

For \(e=x(T)=-1\) let \(b_e(x)=x^2-2ex-2e^2\). The exact addition formula at the half-period, with its sign fixed at zero, gives
\[
 S_T(z)^2=(x-e)\sigma(z)^2,\quad
 S_T(2z)=b_e(x)\sigma(z)^4,\quad
 \sqrt{x(2z)-e}=\frac{b_e(x)}{-2y}.
\]
Here the square root on the left has leading term \(1/(2z)\). Indeed \(x(2z)=x(X-8)/(4Y)\) and \(\sigma(2z)=-2y\sigma(z)^4\). Write \(t=(X-8)/(4Y)\) and \(w=xt\). At \(2z\), \(\sigma(4z)/\sigma(z)^{16}=-4y(x^6+20x^3-8)\) gives from (3), using \(y(2z)=(X^2+20X-8)/(8y^3)\),
\[
 \frac{\mathcal B(2z)}{\sigma(z)^{72}}
   =2^{14}Y^7(X^2+20X-8)(x^2+2x-2)
                 (w^4-2w^3+6w^2+4w+4)Q(w).                    \tag{4}
\]
In this calculation \(w^6+20w^3-8=(w^2+2w-2)(w^4-2w^3+6w^2+4w+4)\). This division cancels a genuine common zero.

## The remaining three-division projection

After forming (3), the full six translates are obtained, up to a common constant, by averaging over the three unit rotations. On the right of (4) this means retaining precisely powers of \(x\) divisible by three; \(X,Y,t\) are fixed. Remove the overall \(2^{14}\), and call the averaged polynomial \(P(X)\). Before averaging the degree in \(x\) is at most 35, accounting for cancellation of the denominators of \(t\). Hence \(\deg P\le11\).

Let \(\tau=\Omega/\delta\). The reference satisfies \((1+T_{\tau}^{18}+T_{-\tau}^{18})G=0\). To transfer this identity to the entire target at \(2z\), first move \(T_{\tau}^{72}\) past pullback by \([2]\), which gives \(T_{2\tau}^{18}\). Then commute it past \(T_{gU}^{18}\). In the alternating commutator, \(18(2\tau)\wedge(gU)\) is integral in lattice area units since \(3\tau,4U\) are periods and \(36/(3\cdot4)=3\). Thus the commutator is one. Also \(T_{2\tau}^{18}=T_{-\tau}^{18}\) since \(3\tau\) is a period and the two representatives are parallel. This proves the same three-term identity for the true averaged degree-seventy-two section.

Set \(H(y)=P(y^2-1)\), of degree at most 22, and
\[
 {\cal V}H(y)=\frac{(y+1)^{24}}{2^{24}}H\!\left(\frac{y-3}{y+1}\right).
\]
The degree-seventy-two factor is the fourth power of the degree-eighteen factor in the explicit quotient. The inverse can equivalently be evaluated on an even polynomial by replacing \(y\) by \(-y\) in \({\cal V}H\). We have \((1+{\cal V}+{\cal V}^{-1})H=0\). Its \(y^{24}\) coefficient gives \(H(1)=0\). In (4), at \(X=0\) the averaged term is \((-2)4c\), times nonzero prefactors. Thus \(c=0\). At order \(y^{22}\), expanding \(H(1-4/(y+1))\) gives
\[
                2^{23}[X^{11}]P=168P'(0)-32P''(0).              \tag{5}
\]
Before conversion to \(P\) the right side is \(92H'(1)-8H''(1)\).

Here are direct arithmetic details to fix the remaining sign. With \(c=0\), write \(P=Y^7(X^2+20X-8)(X F_1(t)+X^2F_2(t))\). Coefficient extraction in (4) gives
\[
\begin{split}
 F_1(t)&=-2(4a+6b)t^3+4bt+2(4a+4b)t^2,\\
 F_2(t)&=-2at^6+(6a-2b)t^4+2(b-2a)t^5.
\end{split}
\]
The left side of (5) is \(2^{23}F_2(1/4)=159744a-49152b\). On the right, \(t(0)=-2,\ t'(0)=9/4\), the prefactor has value \(-8\) and derivative \(-36\), and the result is \(960F_1(-2)+1152F_1'(-2)+512F_2(-2)=-6144a-132096b\). Thus \(b=-2a\). The scalar \(a\ne0\) since the target has nonzero sixth jet, equivalently the known nonzero value \(H_D(6)\). Now \(F_1=8a t(2t+1)(t-1)\) and \(F_2=-2a t^4(t+5)(t-1)\). On substituting \(t\), the claimed \(P_1\) follows up to scale. Direct substitution in \(G(2z)\), retaining both factors of \(G\), gives \(P_0\) with the exact scalar in (1).

## A single coefficient for the physical first carry

Define \(V_i(u)=u^{12}P_i(1/u)\), and let \(v=x(z)^{-1/2}\) have leading term \(z\), so \(u=v^6\). Put
\[
 h(u)=(1+u)^{-1/2}=\sum_{j\ge0} h_j u^j,\quad
 A(u)=\sum_{j\ge0}\frac{h_j}{6j+1}u^j,\quad
 C(u)=-\sum_{j\ge0}\frac{h_j}{6j-1}u^j .
\]
In this section \(A\) is a formal series, not the complex-area normalization. The invariant differential gives \(z=v A(u)\) and \(\zeta(z)=C(u)/v\), by integration of \(dz=h\,dv\) and \(d\zeta=-x\,dz\) with the odd normalization. Define \(B(0)=1\) by
\[
              6u\,\frac{d\log B}{du}=h C-1 .
\]
Thus \(\sigma(z)=v B(u)\). In particular the two complete normalized rows are \(V_i(u)B(u)^{72}\). Residue substitution gives the exact identity, with \(s_i(z)=\sigma(z)^{72}P_i(x^3)\),
\[
 \frac{s_i^{(6l)}(0)}{(6l)!}=
       [u^l]V_i(u)B(u)^{72}h(u)A(u)^{-(6l+1)}.                \tag{6}
\]
Here \(V_0(0)=1,\ V_1=7u+O(u^2)\). The contact removes exactly the exceptional top term for the target.

For \(p=6l-1>7\), \(A\) is integral through degree \(l\). In this range the unique nonintegral coefficient of \(C\) is \(-h_l/p\), at \(u^l\). Each \(6j\) and each exponential factorial for \(j\le l\) is a \(p\)-unit. Consequently all coefficients of \(B^{72}\) below degree \(l\) are integral and
\[
       p[u^l]B^{72}\equiv -72h_l/(6l)\equiv -72h_l\pmod p .
\]
For this prime \(h_l=(-1)^l\binom{2l}{l}/4^l\) is a unit. Substitution into (6) with \((p+1)!/p\equiv-1\pmod p\) gives
\[
 \begin{split}
 s_0^{(p+1)}(0)&\equiv72h_l\pmod p,\\
 \frac{s_1^{(p+1)}(0)}p
   &\equiv-[u^l]\frac{V_1 B^{72}h}{A^2}\pmod p.               \tag{7}
 \end{split}
\]
One can also compute its full divided coefficient to depth two. Write \(M=V_1 B^{72}h\) and retain the factorial on the left as in (6). In the original split and inert orientations one has, respectively,
\[
 \begin{array}{ll}
 p=6l+1 :&
 \displaystyle\frac{s_1^{(p-1)}(0)}{(p-1)!}
   \equiv [u^l]M(1-p\log A)\pmod{p^2},\\[2mm]
 p=6l-1 :&
 \displaystyle\frac{s_1^{(p+1)}(0)}{(p+1)!}
   \equiv [u^l]\frac{M}{A^2}(1-p\log A)\pmod{p^2}.
 \end{array}                                                     \tag{8}
\]
Indeed all of \(A,C,B,\log A\) through \(l-1\) are integral in both cases, and terms of degree \(l\) in these factors are never needed because \(V_1(0)=0\). Thus \(A^{-p}=\exp(-p\log A)\) has the stated expansion throughout the necessary window, even in the split case where \(A_l=h_l/p\). Equivalently the two right sides are degree-\(l\) coefficients of **fixed** series \(M-(6u\partial_u+1)(M\log A)\) and \(M/A^2-(6u\partial_u-1)((M/A^2)\log A)\). Formula (8) requires no integrality beyond its stated window.

For example, on the inert subray \(p\equiv11\bmod12\) the degree \(p+1\) belongs to the original twelve-divisible square-root comparison. By (7) the reference is a unit outside the fixed bad normalizations. The same-degree normalized central-value ratio is the square of \(s_1^{(p+1)}(0)/s_0^{(p+1)}(0)\) times a fixed nonzero scalar of zero valuation for almost all \(p\), by division by the calibrated jets at weight twelve. Thus a unit right side in the second line of (7) gives exact valuation two for the high central value and the original usual-primary finiteness criterion of [the signed comparison](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md). The characteristic-zero nonvanishing of the high central value alone gives no bound on this residue. The open arithmetic question is whether the number in (7), or the corresponding ordinary derivative, is nonzero for infinitely many physical study primes.