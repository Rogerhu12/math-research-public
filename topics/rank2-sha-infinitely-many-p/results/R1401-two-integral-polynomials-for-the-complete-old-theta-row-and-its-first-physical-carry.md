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

---

## 精确计算核查凭据

# Actions certificate for the two complete old theta polynomials

GitHub Actions verified the exact symbolic identities in equations (1), (4), and (5) of the [two-polynomial source](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md). Run [48035608026](https://github.com/Rogerhu12/math-research-public/actions/runs/48035608026) and job [147371468339](https://github.com/Rogerhu12/math-research-public/actions/runs/48035608026/job/147371468339) completed successfully. The mathematical verification recorded here is the Actions run. An earlier V8 check of two integer columns was outside the project's computation procedure and supplies no part of this certificate.

| Input or implementation | Immutable identifier |
| --- | --- |
| Mathematical source blob | `80b95a8279a7dbc8ea03e686251b58e93163ef26` |
| Source SHA-256 | `9d2f4b2d4d944e28fe9d18369c3cb757d4baeb7ec9ec6f991015312fa2420ce1` |
| [Certificate script](../scripts/check_two_integral_old_theta_polynomials.py) commit | `8d52a41618508501943be8199ee36ac0090b6f8b` |
| Script SHA-256 | `9e52d2ad83c299dd0e6d1ea5a04e9219952cbad4dfeb99244813cbddf9677020` |
| [Workflow](../../../.github/workflows/rank2-two-old-theta-polynomials.yml) and run commit | `e1b9832270a84ad761eceead8a686355178e17d0` |

The script used SymPy 1.13.3 and exact rational polynomial arithmetic. The parameters were degree 72, rotation order 3, binary weight 24, and (t=(X-8)/(4(X+1))). It retained the variables (a,b) when computing both sides of equation (5). Their coefficient pairs were ((159744,-49152)) and ((-6144,-132096)). After imposing (a=1,b=-2), the averaged polynomial with the source's common factor (2^{14}) removed was exactly (9P_1/2048). The script verified the full three-term identity at binary weight 24 and both displayed polynomials, with degrees 12 and 11 and leading coefficients 1 and 7. The certificate addresses the finite algebraic identities and leaves the nonvanishing of the moving physical residue to the arithmetic argument.


---

## 补证：原完整截面的六个 CM 核与物理单元之比的范数

完整原稿见[六核及范数补证](../notes/2026-12-08-the-six-cm-kernels-of-the-complete-rank-two-section-and-the-norm-of-the-physical-cell-ratios.md)。以下保留全部证明；椭圆单位的乘法范数关系尚未证明原加权对数矩非零。

# The six CM kernels of the complete rank-two section and the norm of the physical cell ratios

Use the two integral polynomials \(P_1,P_0\) of [the complete degree-seventy-two old row](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md). Let \(s_i(z)=\sigma(z)^{72}P_i(x(z)^3)\) in the Néron coordinate \(dz=dx/(2y)\) of \(E:y^2=x^3+1\). In the last application of that result, the central-value ratio with a fixed calibration independent of the weight is \(b_n^2\) in [the indefinite comparison](../notes/2026-12-08-a-rational-square-root-on-the-indefinite-shimura-curve-of-discriminant-fifteen.md). Comparing instead the primitive \(H_D(n)/H_{D_0}(n)\) retains the previously computed powers of fixed algebraic numbers such as \(2^n\). Those factors have zero valuation outside the fixed exceptional primes. In particular the physical valuation test in the polynomial result is unchanged.

## Divisor with positive multiplicities

Write \(\delta=\sqrt{-3}\) and \(E[a]=\ker[a]\) also for the sum of its geometric points. The last factor of \(P_1\) factors further:
\[
 X(X-8)^3(7X+4)-512(X-2)(X+1)^3
       =(7X^2-4X+16)(X^3-96X^2+48X+64).
                                                               \tag{1}
\]
The cubic equals \((X+4)^3-108X^2\). Since the CM isogeny by \(\delta\) has \(x([\delta]P)=-(X+4)/(3x^2)\), its roots are exactly \(E[\delta^3]\setminus E[\delta^2]\). Here the points with \(x^3=-4\) are \(E[\delta^2]\setminus E[\delta]\). The quadratic in (1) is the equation
\[
                  x([2]P)=x([\delta]P),
\]
after clearing \(3X(X-8)=-4(X+1)(X+4)\). Consequently it consists of the nonzero kernels of \(2+\delta\) and \(2-\delta\). These are distinct prime ideals of norm seven. In particular no non-torsion zero survives the full projection. The empty denominators in these tests give no additional affine solutions: \(x=0\) is \(\delta\)-division, and \(y=0\) is nonzero two-division.

The following entries list the divisor cut out by each factor away from the origin, with the multiplicity of \(X=x^3\) included.

| Factor | Geometric divisor |
|---|---|
| \(X\) | \(3(E[\delta]-[O])\) |
| \(X+1\) | \(2(E[2]-[O])\) |
| \(X-8\) | \(E[2\delta]-E[2]-E[\delta]+[O]\) |
| \(X+4\) | \(E[\delta^2]-E[\delta]\) |
| \(X^2+20X-8\) | \(E[4]-E[2]\) |
| \(7X^2-4X+16\) | \(E[2+\delta]+E[2-\delta]-2[O]\) |
| \(X^3-96X^2+48X+64\) | \(E[\delta^3]-E[\delta^2]\) |

For \(X-8\) the duplication formula gives \(x([2]P)=0\), excluding \(E[\delta]\) which already has \(X=0\). For \(X+1\) use \(X+1=y^2\); all displayed unramified affine factors have simple roots in characteristic zero. At the origin the section has order six, with leading term \(7z^6\). Adding the entries and \(6[O]\) gives simply
\[
        \operatorname{div}(s_1)
         =E[\delta]+E[2\delta]+E[4]+E[\delta^3]
                                      +E[2+\delta]+E[2-\delta].   \tag{2}
\]
This is the entire degree-seventy-two target, including the six marked shifts before descending.

In particular, for every complex \(z\) one has the single product
\[
 s_1(z)=
 \frac{\sigma(\delta z)\sigma(2\delta z)\sigma(4z)
       \sigma(\delta^3 z)\sigma((2+\delta)z)\sigma((2-\delta)z)}
      {72\delta}.                                                 \tag{3}
\]
The sum of the six norms is \(3+12+16+27+7+7=72\). Their reduced multipliers therefore have the correct quadratic exponential. The two even arguments have trivial sigma semicharacter and the four odd arguments are all \(1\bmod2\mathcal O_K\), so their four signs cancel at every period. Equation (2) now makes the quotient constant; the product of the six linear arguments is \(504\delta\) and the leading term in (1) of the polynomial result is \(7z^6\). This gives the displayed scalar. Equivalently the six factors up to sixth-root units are the six differences of the four fixed points
\[
                       0,\quad \delta,\quad 3\delta,\quad 2+2\delta
                       \qquad\text{in }\mathcal O_K .
\]
Indeed the differences with the first point give \(\delta,3\delta,2+2\delta\); the other three give \(2\delta,2+\delta,2-\delta\). Here \(3\delta=-\delta^3\) and \((2+2\delta)/4\in\mu_6\). This is the \(A_3\) root-product arrangement; (3) fixes its actual phase before passing to that description. Its individual factors vanish at zero and its complete sixth derivative is nonzero. Higher derivatives at weights \(p-\epsilon(p)\) still involve the entire product.

## A fixed normalization with an exact norm law

The genuine ratio
\[
                  r(P)=\frac{s_1}{s_0}(P)=\frac{P_1(X(P))}{P_0(X(P))}
\]
is rational over \(\mathbf Q\), with \(r(P(z))=7z^6+O(z^{12})\). Its divisor is supported on torsion of order supported at \(2,3,7\): (2) handles \(s_1\), and \(s_0=G(2z)\) is the pullback by \([2]\) of the previously determined reference divisor. More precisely the latter is the sum of the two differences \(E[2\delta^2]-E[2\delta]\) and \(E[8]-E[4]\). For any nonzero \(\gamma\in\mathcal O_K\) prime to \(42\), multiplication by \(\gamma\) permutes all the points of every kernel in these divisors, also preserving their multiplicities. If
\[
       {\cal N}_\gamma r(P)=\prod_{Q\in E[\gamma]}r(P+Q),
\]
then \(\operatorname{div}{\cal N}_\gamma r=[\gamma]^*\operatorname{div}r\). Thus \({\cal N}_\gamma r=c_\gamma\,r\circ[\gamma]\) with \(c_\gamma\in K^\times\). Galois invariance of the complete fibers gives the field assertion. At \(\gamma=5\) the constant is rational and is given entirely by finite tame data:
\[
                      c_5=5^{-6}\prod_{0\ne Q\in E[5]}r(Q).
\]
Each entry is regular and nonzero, by the computed divisor. If \(\gamma,\eta\) have coprime ideals, then \([\gamma]\) permutes \(E[\eta]\) and the two complete product operations commute. Applying them in both orders gives
\[
                 c_\gamma^{N\eta-1}=c_\eta^{N\gamma-1}.
\]
Therefore for every \(\gamma\) prime to \(210\) there is a fixed exact normalization
\[
 \boxed{\quad \rho=r^{24}/c_5,\qquad
                     {\cal N}_\gamma\rho=\rho\circ[\gamma].\quad} \tag{4}
\]
In fact the same identity holds for nonzero \(\gamma\) prime to \(42\), even when \(5\mid\gamma\). The norm here is the field norm to the quotient, identified with \(E\) by \([\gamma]\). For example first take the product over the fibers of \([\gamma]\), then over the fibers of \([5]\); the result is the product over the fiber of \([5\gamma]\). Reversing these two operations gives \(c_{5\gamma}=c_\gamma^{25}c_5=c_5^{N\gamma}c_\gamma\), with no assumption that \([\gamma]\) permutes \(E[5]\). The coprime version alone suffices at every study prime under consideration.

Thus the same rational function gives a norm-compatible system of elliptic units at primitive opposite division points. To see the support assertion without terminology, discard the fixed primes of bad reduction, any fixed vertical components, and those over \(2,3,5,7\). At any other place away from the study prime a nontrivial point of order a power of \(p\) retains its exact order after reduction, as do the old divisor points. Their reductions are disjoint, so \(r\) has unit value there. At a physical split place where the points are étale the same argument applies without any degree or nonanomaly restriction on their reductions. At the opposite, connected place every nonzero \(p\)-division point reduces to \(O\), with the entire local order exactly six for \(r\) in the good integral parameter. Its valuation is \(6/\varphi(p^a)\) at a point of exact order \(p^a\), for sufficiently large \(p\), by the height-one formal group. These assertions concern both original cell rows through their quotient. The factors defining \(s_i\) also have exclusively old horizontal zeros.

## The orientation of the physical additive cells

Use the common degree \(d=288\) frame and the positive-density split ray of [the opposite-division Fourier identity, (4)–(8)](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md). Use compatible \(\zeta_{p^k}\) and connected frame, so \([p]P_{k+1}=P_k\). Rescale the two measures once, by their common fixed old normalizations in the reference and target, so their ratio at every nonzero physical cell is \(r([2]Q_{k,c})\). The \([2]\) is required because the degree-288 frame there is pulled back from the present degree-72 frame. For almost all study primes the two denominators at these points are units, by the old torsion support, including at every imprimitive nonzero label.

Let \(q_k\in E[\bar\pi^k]\) be the unique element with \(e_{p^k}(q_k,P_k)^d=\zeta_{p^k}^{-1}\), using the Weil orientation of that identity. The compatibility of the Weil pairing gives \([p]q_{k+1}=q_k\). In the actual Fourier definition \(v\) with \([\bar\pi^k]v=P_k\) is \([\bar\pi^{-k}]P_k\) in the connected cyclic group. Its adjoint on the opposite cyclic group is multiplication by \(\pi^{-k}\). Consequently
\[
 Q_{k,c}=[c\pi^{2k}]q_k,\qquad
                     [\bar\pi]Q_{k+1,c}=[\pi]Q_{k,c}.            \tag{5}
\]
If \(c\ne0\bmod p^k\), the \(p\) points \(Q_{k+1,c+jp^k}\) are exactly the fiber above \([\pi]Q_{k,c}\) of \([\bar\pi]\), all nonzero. Equation (4) yields the true multiplicative relation for the original ratios:
\[
 \prod_{j=0}^{p-1}\rho\big([2]Q_{k+1,c+jp^k}\big)
                   =\rho\big([2\pi]Q_{k,c}\big).                \tag{6}
\]
In contrast, additive distribution puts the weighted arithmetic sum over the same children at the unrotated point. Writing \(b_{0,k,c}\) for the reference cells, it is exactly
\[
 \sum_{j=0}^{p-1} b_{0,k+1,c+jp^k}\,r\big([2]Q_{k+1,c+jp^k}\big)
                   =b_{0,k,c}\,r\big([2]Q_{k,c}\big).
\]
The label rotation in (6) can be removed by labeling level \(k\) by \(\pi^{-k}\) times its old opposite coordinate. The values then form an actual norm-compatible tower, also for the field traces in multiplicative notation: the extension at each stage acts transitively through its order-\(p\) translations by the ordinary Lubin–Tate action at the connected opposite place. For the original additive labels the order-\(p\) fiber is already complete, independently of this Galois reformulation. Relations (5) and (6) concern full physical cell ratios, while the physical derivative is a *sum* weighted by the reference cell values and the logarithm of the original label. A nonzero logarithm of an individual norm-compatible elliptic unit does not imply nonvanishing of this derivative.