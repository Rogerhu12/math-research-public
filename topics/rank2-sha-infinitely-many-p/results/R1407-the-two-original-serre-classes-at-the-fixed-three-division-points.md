# R1407 — 固定三挠点上的两原整Serre类与完整双覆盖去极判据

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-two-physical-serre-classes-on-the-full-degree-two-test-space.md)。以下保留全部证明正文。

# The two physical binary axes give two integral Serre classes at the same pair of three-division points

Work on \(E:y^2=x^3+1\) in the original coordinate \(dz=dx/(2y)\), with \(\delta^2=-3,\ \omega=(-1+\delta)/2,\ R=\Omega/3\bmod\Lambda\). Thus \(R\in E[3]\setminus E[\delta]\), \(x(R)^3=-4\), and \(y(R)^2=-3\). The two inputs are the complete positive binary comparisons of \(E_{-648}\times E_{81}\) and \(E_{-648}\times E_{324}\). Their separate axis readings are the original \(E_{-200}\) and \(E_{225}\) functions in common degree 360. We compute their action on the entire degree-two test space, its integral Serre dual, and the top two local pole orders. [First comparison and the complete degree-360 integral lattice](R1405-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md), [third rank-two curve and the separate axes](R1406-the-third-fixed-rank-two-cubic-curve-and-the-two-positive-binary-axes.md).

The initial source used the old degree-72 second-coordinate slopes directly in the degree-two operator. Equations (1), (4), (5b), and (5d) below include the required substitution by 6. In particular the coefficient on input order \(h\) has its own factor \(6^{n-h}\). The obstruction statements use the corrected operators throughout.

## Both genuine degree-two test vectors

For \(q\ne O\) write \(S_q(t)=\exp(-\bar q t/A)\sigma(q+t)/\sigma(q)\) with the original reduced convention and \(A=\operatorname{area}(\Lambda)/\pi\). Distinguish this normalized degree-one translate from the degree-two test section \(S=\sigma^2\). Write \(X=\sigma^2 x\). Then
\[
 W=H^0(E,\mathcal O(2[O]))=\{\sigma^2P(x):P\in\operatorname{span}(1,x)\}
                 =\langle X,S\rangle .
\]
The 3-vacuum is the same on the two old second coordinates. The old 2-adic inputs for 81 and 324 are the two eigenlines of the same dyadic vacuum block. Both admit the full \(2\mathcal O_2\) Weyl invariance. Together with the 3-vacuum and the other spherical factors the invariance gives precisely the descent to the same degree-two chart in the variable \(6z\) used for the first binary comparison. Both unary functions are nonzero, by a nonzero simultaneous finite coefficient and Fourier uniqueness. They have distinct rational cubic eigencharacters before division by \(\sigma^2\). The first vacuum gives \(X\) by the original computation. The other must give \(S\), the other character in \(W\). Restoring one actual 3-center gives the reduced translates \(\mathcal T_R^2 X,\mathcal T_R^2 S\) in variable \(6z\). Their ratio after normalization at zero is \(x(R)/x(R+6z)\). The complete input \(g_G(z)\) of either basis vector is a constant times \(\sum_{h\in\mu_6}(\mathcal T_R^2G)(6hz)\). For \(S(hz)=h^2 S(z)\) the extra factor from moving the center is \(h^{-2}\) and its actual old wave has coefficient \(\epsilon(h)=h^2\) on the chosen unit labels. In particular \(\epsilon(\omega)=\omega^2\) cancels the moving-center factor exactly. The \(X\)-line has both factors one. [Degree-ten vacuum and marked Wronskian](../notes/2026-12-08-the-degree-ten-vacuum-and-the-marked-wronskian-for-the-original-rank-two-curve-with-coefficient-225.md).

We use the actual first old single-center function in its derivative normalization,
\[
 U(z)=\frac{\sigma(9z)}{9 S_{-R}(3z)},\qquad U(0)=0,\quad U'(0)=1 .
\]
For the new axes put \((a_1,b_1)=(1,12),\ (a_2,b_2)=(2,-6)\). Here the second slopes contain the factor 6 which takes the original degree-72 variable to the degree-two test variable. Thus the polarizations on the two axes are respectively \(72+2\cdot12^2=360\) and \(72\cdot2^2+2\cdot6^2=360\). A simultaneous nonzero fixed diagonal rescaling of the two input basis vectors and fixed nonzero output scales will be understood. We specify the rescaled operator explicitly. Put
\[
  \mathcal W G(t)=\omega^2\,\mathcal T_{\omega^2 R}^{2}(\varrho_{\omega^2}G)(t)
               -\omega\,\mathcal T_{\omega R}^{2}(\varrho_{\omega}G)(t),
 \qquad \varrho_uG(t)=G(ut).
\]
Its normalization below divides by \(D_R=(\mathcal T_R^2 S)(0)\). With \(\mathcal A_6\) the angular average, the two entire maps used here are
\[
   \Phi_s(G)(z)=\mathcal A_6\!\left(U(a_sz)\frac{\mathcal WG(b_sz)}{D_R}\right),
                    \qquad s=1,2.                                   \tag{1}
\]

To verify (1) on the full physical input, pull the low odd 3-projector back to the old coordinates and keep the two actual six-element graphs \(h/g=-\omega,-\omega^2\). At new high index \(k=1\) the two old pairs are \((g,h)=(-\omega,\omega^2),(-\omega^2,\omega)\). The common inverse Weyl phases, including the odd sign, are \(\omega^2,-\omega\). On the 81 input the high coefficient at \(\omega k\) gains \(\omega^2\) and cancels the inverse half-pairing. After converting to the single-center \(X_R=\mathcal T_R^2 X\), this gives \(\omega^2 X_R(\omega t)-\omega X_R(\omega^2t)\). On the 324 input the high coefficient gains \(\omega\) at \(\omega k\). The additional factor on the old graph is \(\omega^2\), canceled by the factor \(\omega\) in the rotation of the translated \(S\)-line. At the two base pairs the conversion gives \(h^{-2}\) times the inverse phases. For \(S_R^{\rm row}=\mathcal T_R^2 S\) the resulting expression is \(\omega S_R^{\rm row}(\omega t)-\omega^2 S_R^{\rm row}(\omega^2t)\). In each case use \((\mathcal T_R G)(ut)=\mathcal T_{\bar u R}(\varrho_uG)(t)\) to recover precisely \(\mathcal WG\) on this basis. The forward odd 3-projection coefficients in the two cases are opposite and nonzero, from \((\omega-\omega^2)/2\) and \((\omega^2-\omega)/2\). This is one fixed diagonal rescaling, common to the two axes. The two sign-paired dyadic eigenlines and the two inverse 5-adic cubics are those of the original comparisons. No projection at a new prime or change of a single output frame is used here.

For example, before the fixed scale of each input is applied, the binomial convolution in the first axis has weights \(2^b e_{j,b}\) for \(b\) derivatives of the second single-center function in its old variable \((\mathcal T_R^2G)(6z)\). In the second axis these are \((-1)^b2^{n-b}e_{j,b}\). In residues \(b=0,1,2\bmod3\), \(e_{X,b}=(-\delta,0,\delta)\) and \(e_{S,b}=(\delta,-\delta,0)\). These formulas concern degrees \(6\mid n\). The nonzero fixed axis constants from the two binary identities now give
\[
 \begin{array}{c|cc}
 & X & S\\ \hline
 \Phi_1 & c_1 h_{-200}(\delta z)&c_2 h_{-200}(\delta z)\\
 \Phi_2 & 0 & c_3 a_{225}(2z)
 \end{array} \qquad c_1c_2c_3\ne0 .                               \tag{2}
\]
The common fixed choices can be made over a finite number field after the initial theta normalizations: the physical polynomials have algebraic frames, \(U'(0)=1\), the normalized marked \(S_q\) have algebraic Taylor coefficients at fixed torsion, and the maps can be calibrated at a single nonzero coefficient. We exclude a fixed finite set of primes containing denominators of these choices and divisors of the nonzero constants. Both columns in (2) have zero value at the origin. In particular the full input is indeed \(W\), and the two entries of the first row of (2) remain proportional.

## Explicit principal parts at two points

Take a sufficiently large \(p\equiv11\bmod12\), \(n=p+1\), and work at any of the prescribed places of the fixed coefficient field above \(p\). Let \(j_n\) be the \(n\)-th invariant derivative at the origin, including its factorial. Set
\[
    Q_\xi=\xi^2 R,\qquad w_{\omega^2}=\omega,\quad
                      w_{\omega}=-\omega^2,\qquad \xi=\omega^2,\omega.
\]
For \(G=\sigma^2P(x)\) we have an actual normalized expression
\[
      \frac{\mathcal WG(t)}{D_R}
        =\sum_{\xi=\omega^2,\omega}w_\xi\,
               S_{\xi R}(t)^2\,P(x(Q_\xi+\xi t)).                     \tag{3}
\]
Indeed \((\mathcal T_{\xi R}^2S)(0)=\xi^2 D_R\), and the rotation of \(\sigma^2\) supplies its second power as well. Tracking the two scalars in \(\mathcal W\) gives exactly the displayed \(w_\xi\). This normalization removes the common nonalgebraic value \(D_R\) before forming residues.

Use \(t\) for the characteristic-zero invariant logarithm centered at \(Q_\xi\). Write \(\operatorname{PP}_{Q_\xi}\) for the polar part in an algebraic uniformizer at that point. For axis \(s\), form
\[
 \beta_{s,\xi}=
 \frac{n!}{p}\,w_\xi(\xi b_s)^n
 \operatorname{PP}_{Q_\xi}\!\left[
 U\!\left(\frac{a_s t}{\xi b_s}\right) S_{\xi R}(t/\xi)^2
                         \frac{dt}{t^{n+1}}\right].                  \tag{4}
\]
In the rational-function realization \(P\in L(2[O])\), these are polar parts for \(\Omega^1_E(-2[O])\). Pair their sum with \(P\) by taking \(\sum_\xi\operatorname{res}_{Q_\xi}P\,\beta_{s,\xi}\). This gives exactly \(j_n(\Phi_s G)/p\) in characteristic zero. In fact the angular projection leaves this single coefficient unchanged because \(6\mid n\). In (3) replace the original variable \(z\) by \(t/(\xi b_s)\) in the coefficient residue. This proves (4), including the slope on both axes, the factor \(n!\), and all fixed phases. Translating to the two points accounts for their entire polar parts.

Here the individual representatives themselves are integral through the order needed in (4). For detail, the complete fixed-frame recurrence for any section in an even degree \(m\) with trivial semicharacter gives integral \(j_i\) outside fixed primes. At an inert prime it gives \(j_p=0\bmod p\) and \(j_{p+1}=m\kappa_pj_0\bmod p\), using the unrestricted input on the half-period chart. The formula at the half-period uses that the odd derivative \(\partial^{p-2}x\) vanishes there. The normalized \(U\) lives on the degree-72 line by the actual single-center pullback, with zero initial value. It follows that \([z^i]U\) is integral for \(0\le i\le p+1\). The section \(S_{\xi R}(6z)^2\) lives on that degree-72 line as well, since pullback by 6 kills its flat three-torsion character. Its coefficients through \(p\) are integral by the \(j_p\) identity. The possibly nonintegral next coefficient multiplies \(U(0)=0\) in (4). All displayed argument scalings are units outside \(2,3\). To pass from the invariant logarithm to an algebraic parameter \(v=x^{-1/2}\sim t\) based at the identity of the translated disk, \(t=vA(v^6)\) and \(dt=(1+v^6)^{-1/2}dv\). The coefficients needed through order \(p+2\) of \(t\) are integral: their only possible moving divisors are \(6j+1\), and \(p\equiv5\bmod6\) so the degree \(p\) term is absent. The same holds for the truncated inverse powers of \(t/v\) used in the polar parts. Since \(n!/p\) is a unit, this proves separate integrality, including the residue term, at both \(Q_\xi\). [Restricted-power formula (5) and its Cartier constants](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md).

In particular the two individual polar parts have orders \(p+1\): the coefficient of \(t^{-p-1}dt\) is \((n!/p)w_\xi a_s(\xi b_s)^p\). In their *sum over the two axes at one point*, the two leading coefficients cancel modulo \(p\), since \(12^p-2\cdot6^p=6^p(2^p-2)=0\bmod p\). In the following coefficient all terms involving \(S'_{\xi R}(0)\) carry this same factor. The surviving quadratic term has a factor \(6^{p-1}=1\bmod p\). The coefficient of \(t^{-p}dt\) of the sum is therefore
\[
        \frac{n!}{p}w_\xi\,\xi^{p-1}\frac{U''(0)}2
                      (2^{p-1}+4)\pmod p .                           \tag{5}
\]
Here \(U''(0)=-6\zeta^*(-R)\ne0\), by the three-division tangent formula and \(x(R)y(R)\ne0\). Thus the sum has pole order exactly \(p\) at each of these two points for all sufficiently large \(p\). The local parameter change begins with \(t=v+O(v^7)\), preserving the two leading coefficients. Formula (5) is a statement about the natural representatives. Even a nonzero polar part of order \(p\) can be the polar part of a global meromorphic differential.

## Removing the two highest polar terms on the actual double cover

There is a fixed rational function which simultaneously removes the poles in (5). Put \(A_1=\omega R,\ A_2=\omega^2R\), and \(r=x(R)^2/(2y(R))\), so that \(\zeta^*(-R)=r\). Use \(D=d/dz\), and define
\[
       f(P)=-\frac{3x(R)}{\delta}\frac{x(P)-x(R)}{y(P)-y(R)},
       \qquad g=Df.                                                    \tag{5a}
\]
The denominator cuts out \(R,A_1,A_2\) with simple zeros. Among these the numerator vanishes at \(R\). Expansion in the invariant logarithm at \(A_1,A_2\), using \(Dy=3x^2\), shows that the coefficient of \(t^{-1}\) is \(+1,-1\), respectively. The two simple zeros of \(f\) are \(O,-R\). The degree-two map \(f:E\longrightarrow\mathbf P^1\) has involution \(\iota(P)=-R-P\): the pole divisor has sum \(-R\) in the elliptic group law, hence so does every fiber. It follows that \(g\circ\iota=-g\); \(g(O)\ne0\) since \(f\) has a simple zero there. We exclude the fixed primes of bad reduction of this double cover and its displayed markings.

Write \(K_p=n!/p\), a unit, and \(u_j=[t^j]U\). In particular \(u_2=-3r,\ u_3=18r^2\), by the first two terms of \(S_{-R}\). For the sum of the two axes, subtract the global meromorphic differential \(5K_pu_2 f^p\,dz\) after reduction modulo \(p\). Its order at \(O\) is \(p\), so it is an allowed correction in \(\Omega^1(-2[O])\). At each of \(A_1,A_2\) its polar part has just the order-\(p\) term in the invariant parameter, with leading coefficients \(5K_pu_2,-5K_pu_2\). This cancels the entire term (5) without creating lower poles. For precision in this local parameter, write \(b_j=[t^j]S_R(t)^2\). Before this subtraction the coefficient of \(t^{j-n-1}dt\) on the sum at \(\xi\) is
\[
 K_p w_\xi\,\xi^{\,n-j}
       \sum_{h=1}^j u_h\,\xi^{-(j-h)} b_{j-h}
                6^{\,n-h}\left(2^{\,n-h}+(-1)^h2^h\right),                    \tag{5b}
\]
since \(S_{\xi R}(t)=S_R(t/\xi)\). At \(j=3\), \(b_1=-2r\), and the coefficients of the surviving order-\((p-1)\) pole, divided by \(K_p\), are
\[
        r^2(30\omega^2-\tfrac{45}{2}\omega),\qquad
        r^2(\tfrac{45}{2}\omega^2-30\omega).
\]
The cubic input carries the additional factor \(6^{p-2}=1/6\bmod p\). Their difference is \(-15r^2/2\), a unit after excluding fixed primes. This difference can be removed by a multiple of \(f^{p-3}g\,dz\), since its two leading coefficients are opposite. A multiple of \(f^{p-1}dz\) removes the common leading coefficient. Both corrections vanish to order at least two at \(O\).

There is an exact finite way to keep all lower principal parts, including the simple terms. It applies on either axis and on their sum. Put \(u=1/f\) at both poles and \(g_+(u)=g|_{A_1}\), so \(g|_{A_2}=-g_+(u)\). Given the two polar parts write \(H_+(u), H_-(u)\) for their coefficients in the invariant differential \(dz\). Define Laurent series
\[
       A(u)=(H_+(u)+H_-(u))/2,\qquad
       B(u)=(H_+(u)-H_-(u))/(2g_+(u)).
\]
Adding arbitrary regular terms to either \(H_\pm\) does not change any \([u^j]A\) with \(j<0\), or \([u^j]B\) with \(j\le1\), since \(g_+\) has a pole of order two. The Serre class vanishes precisely when
\[
 \begin{split}
    [u]B &=0,\\
    g(O)\big([u^{-1}]A+g(O)[u^{-1}]B\big)+(Dg)(O)[u^0]B&=0.          \tag{5c}
 \end{split}
\]
Indeed, the total residue of the given pair is \(-2[u]B\), by \(dz=df/g=-u^{-2}du/g\). If this vanishes, take the strictly negative powers of \(A\) as the nonconstant coefficients of a polynomial \(A_0(f)\) and the nonpositive powers of \(B\) as the coefficients of a polynomial \(B_0(f)\). Then \((A_0(f)+gB_0(f))dz\) matches all of the prescribed polar parts and is regular off the two points. Its additive constant can be chosen uniquely to make it vanish at \(O\). Its derivative there is the second expression in (5c). Thus (5c) is sufficient to extend the two prescribed germs by a global meromorphic section of \(\Omega^1(-2[O])\). It is also necessary: any two global extensions as ordinary differentials differ by a holomorphic differential proportional to \(dz\).

For the sum of axes there are two *fixed regular germs* in these coordinates, allowing the moving pole order to be isolated. For the point belonging to \(\xi\) let \(\varepsilon_\xi=+1\) at \(A_1\), \(-1\) at \(A_2\). Before reduction define
\[
 T_\xi(t)= -36\varepsilon_\xi w_\xi
        \frac{4U(t/(12\xi))+U(-t/(3\xi))}{t^2}\,S_{\xi R}(t/\xi)^2 .
                                                                    \tag{5d}
\]
The numerator in parentheses has zero constant and linear coefficients in characteristic zero. In the polar part modulo \(p\) of the two-axis sum in (4), one may replace \(12^n,(-6)^n\) by \(144,36\), respectively, \(\xi^n\) by 1, and \(K_p\) by \(-1\) using the integrality just proved. Furthermore \(t^{-1}-\varepsilon_\xi f\) is regular at the marked point. Hence in multiplying the regular germ in (5d), \(t^{-p}\) can be replaced by \(\varepsilon_\xi f^p\) for polar parts. All required comparisons use only the integral truncations already justified. Express (5d) in \(u=1/f\) at its own point and write \(T_+,T_-\) for these fixed series. The sum in (4) has precisely the polar parts of \(u^{-p}T_\pm(u)dz\) modulo \(p\). As a consequence (5c) for this sum becomes
\[
 \begin{split}
      [u^{p+1}]T_{\rm a}&=0,\\
      g(O)\big([u^{p-1}]T_{\rm s}
                 +g(O)[u^{p-1}]T_{\rm a}\big)
                         +(Dg)(O)[u^p]T_{\rm a}&=0,\qquad
 T_{\rm s}=\tfrac12(T_++T_-),\quad
 T_{\rm a}=\frac{T_+-T_-}{2g_+}.                                    \tag{5e}
 \end{split}
\]
The needed coefficients of each \(T_\pm\) go only through \(p-1\) since \(1/g_+\) vanishes to order two. They are integral by the same calculation as (4). Formula (5e) tests the sum of the two cohomology classes. The independent individual-axis tests are (4), (5c) and (6). A zero on the sum alone does not imply that both individual classes vanish.

## The precise cohomological test

Write \(\beta_s\in H^1(E,\Omega^1_E(-2[O]))\) for the Serre class of (4), or its integral special-fiber reduction. The evaluation map \(P\mapsto(P(Q_{\omega^2}),P(Q_\omega))\) on \(L(2[O])\) is an isomorphism outside a fixed finite set. Indeed \(Q_{\omega^2}=\omega R,\ Q_\omega=\omega^2R\), with distinct \(x\)-coordinates \(\omega x(R),\omega^2x(R)\). Equivalently \(\Omega^1_E(-2[O]+[Q_{\omega^2}]+[Q_\omega])\) has degree zero and nontrivial divisor class \(-R\), so both its cohomology groups vanish. The simple-pole representatives at these very same two points give an isomorphism onto the whole two-dimensional Serre group. If \(l_0,l_1\) are the two total residues from (4) against \(1,x\), respectively, the unique simple-pole coordinates are
\[
 \frac{l_1-x(Q_\omega)l_0}{x(Q_{\omega^2})-x(Q_\omega)},\qquad
 \frac{x(Q_{\omega^2})l_0-l_1}{x(Q_{\omega^2})-x(Q_\omega)} .          \tag{6}
\]
They involve the full polar parts. The denominators in (6) are units for sufficiently large \(p\).

By the exact physical maps (2), the pair \((\beta_1,\beta_2)\) vanishes in characteristic \(p\) if and only if both original divided jets of \(E_{-200}\) and \(E_{225}\) vanish at that place. In particular the all-bad hypothesis on the fixed three curves kills the Serre classes on all of \(W\); testing the two vacuum rows has not omitted another degree-two section. To prove the infinite-prime statement by this test one must show the failure of (6) to vanish, on one axis, for infinitely many physical primes (or use the independent \(E_{-648}\) sufficient condition). The nonzero marked Wronskian and the surviving \(p\)-th poles of the explicit representatives do not give that cohomological nonvanishing by themselves.
