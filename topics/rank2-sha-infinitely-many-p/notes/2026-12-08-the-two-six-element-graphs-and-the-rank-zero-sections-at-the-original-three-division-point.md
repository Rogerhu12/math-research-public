# The two six-element graphs and the rank-zero sections at the original three-division point

We use the [positive binary comparison](2026-12-08-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md). The curves, differential \(dz=dx/(2y)\), CM lattice generator \(\Omega\), and reduced translation \(\mathcal T\) have the same normalization there. Denote by \(f,g\) the degree-72 target and reference for \(E_{-648},E_{81}\). The two surviving output factors are \(h,j\) for \(E_{-200},E_{5625}\), with \(h(0)=0,\ j(0)\ne0\). We will evaluate the whole 27-point projector as two six-element graphs. Its two underlying functions are translates of the actual rank-zero sections for \(E_{-8}\) and \(E_1\). A translate contributing to \(f\) has a simple zero at its own origin; the six-member sum gives the original zero of order six.

## Two graphs in the high three-adic orbit

At 3 keep \(w=\delta/9\), \(\zeta=\psi_3(1/6)=\omega\), and the old scalar-one wave functions \(f_{wg}^{(1)}\) for \(g\in\mu_6\). In equations (4)–(6) of the binary comparison the second new center \(k\) is a unit. Pulling its projected wave back to the old coordinates gives only pairs of unit centers. At \(k=1\) they are
\[
 (g,h)=(-\omega,\omega^2),\quad (-\omega^2,\omega)
\]
for \(e=+1,-1\) respectively. Thus \(h/g=-\omega,-\omega^2\). In the new frame the coefficients were \(e\,\xi'(k)\), and when that new basis vector is expressed in the old basis the scalar is the inverse of the phase in the inner-product calculation (5). At \(k=1\) the resulting coefficients are \(\omega^2,-\omega\). At \(k\mapsto\omega k\) the forward phase acquires \(\omega^2=\xi'(\omega)\), precisely cancelling in the inverse change. Simultaneous negation of \(e,k\) preserves the coefficients. Each of the resulting two graphs runs once over all six \(g\)'s. Therefore in the old coordinates the complete three-adic operation, up to a common nonzero normalization, replaces the wave by
\[
 \sum_{g\in\mu_6} f_{wg}^{(1)}\boxtimes
              \big(\omega^2 f_{-w\omega g}^{(1)}
                        -\omega f_{-w\omega^2g}^{(1)}\big).                         \tag{1}
\]
This statement uses the odd low part in the new coordinates. It retains neither an uncalibrated choice of a sign nor a low-center vacuum in the old pair. The other finite places on the old side are still precisely the ones of \(f\) and \(g\), since the remaining two old projectors were already removed at the specified archimedean degrees.

## The actual single-center functions

First replace the three-adic finite factor by its vacuum \(\phi={\bf1}_{(1/3)\mathbf Z_3}\). This reference at 3 is the vacuum for the splitting of \(E_1\). Its Hecke conductor is \(\delta\) at 3 and the vacuum has trivial torus character (the values at \(\omega,-1\) are both one and it is trivial on the first principal group). At 2 the \(E_1\)- and \(E_{81}\)-splittings are already the same. At good nonsplit places their unramified components agree on the whole compact torus and at good split places the vacuum gives the indicated spherical test for each curve. Thus with the two respective old dyadic waves the vacuum functions are the actual fixed rank-zero rows \(E_{-8},E_1\). The defining theta sums in the common argument do not depend on relabeling these splittings. The two reference centers can alternatively be verified nonzero by the homogeneous section argument below.

The dyadic reference vacuum is fixed by \(D_{2\mathcal O_2}\), and the three-adic vacuum by \(D_{\delta^{-1}\mathcal O_3}\). Thus for all \(v\in2\delta^{-1}\mathcal O_K\) the rational Weyl shift is trivial on the complete reference. In the old degree-72 coordinate the corresponding shift is \(\delta\bar v\Omega/12\), hence these are exactly the shifts by \(\Lambda/6\) with their reduced constants. The descending degree-two section divided by \(\sigma^2\) is elliptic with only a pole of order at most two at \(O\), and is of character \(g^{-2}\) under the six unit rotations. It is therefore a nonzero multiple of \(x\). Nonzeroness holds already for the entire function, by a simultaneous nonzero even CRT coefficient of its finite waves (or by the known \(E_1\) central value). Its normalization with value 1 at \(O\) is
\[
              G_1(z)=\sigma(z)^2 x(z)={\sigma(\delta z)\over\delta\sigma(z)}.
\]
The reference vacuum in the original coordinate is a fixed multiple of \(G_1(6z)\).

The target dyadic change is the same six-member Weyl average as for \(E_{-648}\). The three-adic vacuum stays fixed for \(v=g/2\), so it is the entire six-member translate of the preceding section. In the degree-two coordinate the six shifts are the unit orbit of \(\delta\Omega/4\). After pullback by \([2]\) all six share a degree-eight line with trivial semicharacter, and their sum is \(\mu_6\)-invariant. In this smaller coordinate the entire target vacuum is therefore \(\sigma^8 x(a x^3+b)\): the invariant numerator has only the indicated powers, by its pole order and CM character. In the original coordinate this degree-eight function is evaluated at \(3z\). Its entire theta series is nonzero, by the same even CRT argument with the dyadic target wave.

Restore the individual center \(w g\). The actual operation is \(D_{-wg}^{(1)}\phi\). Take its global lift \(v_g=8wg\): at 3 the difference from \(-wg\) is \(\delta g\) in the vacuum lattice, collinear with \(wg\); at 2 it fixes even the quarter shells and at all other places it fixes the unit balls. Hence the actual analytic shift of either original vacuum is \(\bar gT\), where
\[
                              T=2\Omega/9 .
\]
For \(g=1\) denote the shifted functions by \(U,V\) for the \(E_{-8},E_1\) vacua. Equivariance with the reduced exponential included shows that the other five are \(U(gz),V(gz)\). In particular \(f(z)=\sum_gU(gz)\), \(g_{\rm ref}(z)=\sum_gV(gz)\) in the finite-wave normalization. The original \(f(0)=0\) implies \(U(0)=0\) individually. The point \(3T=2\Omega/3\) is a nonzero three-division point outside \(E[\delta]\); there \(x^3=-4\). Thus the aforementioned coefficients satisfy \(b=4a\). If \(a=0\) the entire target vacuum would vanish, already excluded. The center-normalized degree-eight vacuum is consequently
\[
               G_{-8}(z)=\sigma(z)^8 x(z)(x(z)^3+4)
                                   ={\sigma(3z)\over3\sigma(z)}.                   \tag{2}
\]
Its zeros are all eight nonzero three-division points, simple.

Put \(R=\Omega/3\), and \(S_A(z)=e^{-\bar A z/A_\Lambda}\sigma(z+A)/\sigma(A)\) with \(A_\Lambda=\operatorname{area}(\Lambda)/\pi\). The quotient for a given nonzero division point is independent of its lift. Applying the reduced shift to \(G_{-8}(3z)\), respectively \(G_1(6z)\), gives
\[
            {U(z)\over U'(0)}
              ={\sigma(9z)\over9S_{-R}(3z)},\qquad
            {V(z)\over V(0)}
              ={S_{\delta R}(6\delta z)\over S_R(6z)}.                             \tag{3}
\]
Indeed \(9T\in\Lambda,\ 3T=-R,\ 6T=R\) in the elliptic group. The linear exponential cancels by the exact degree in each quotient, including the sign on \(\delta\) in the second numerator. In particular \(U'(0),V(0)\) are nonzero. Their values only set the common fixed scalar for subsequent identities. For \(6\mid a\), the derivatives of \(U,V\) in the original finite-wave normalization are exactly one sixth of the old complete derivatives of \(f,g_{\rm ref}\).

## Original first carry with both endpoint corrections accounted for

Write \(d_a=U^{(a)}(0),v_b=V^{(b)}(0)\), set
\[
                  e_b=\omega^{2+b}-\omega^{1+2b},\qquad
                  W(z)=\omega^2 V(\omega z)-\omega V(\omega^2 z).
\]
Thus \(e_b=0\) for \(b=1\bmod3\), \(e_0=-\delta\), and \(e_b=\delta\) for \(b=2\bmod3\). Inserting (1) in the two *different* axes of the positive binary comparison yields, for every \(6\mid n\),
\[
 \begin{split}
 A_n&=\sum_{b=0}^n {n\choose b} 2^b e_b\,d_{n-b}v_b,\\
 0&=\sum_{b=0}^n {n\choose b}(-1)^b 2^{n-b} e_b\,d_{n-b}v_b .                    \tag{4}
 \end{split}
\]
Here \(A_n\) is a fixed nonzero scalar times \(\delta^n h^{(n)}(0)j(0)\); the six equal terms are absorbed in that scalar. In the first axis the old variables are \((z,-2z)\), so the two elements \(-\omega,-\omega^2\) on the second center graph produce \(+2\omega z,+2\omega^2z\). In the other axis the old variables are \((2z,z)\), and the negative signs remain. The left side of that second axis is zero because \(h(0)=0\). These explanations do not require omission of either total or separately odd archimedean derivatives. A common normalization of \(U,V\) by (3) multiplies both equations by the same scalar. All such relative constants can be normalized in a fixed number field by evaluating the algebraic Taylor series at a single nonzero coefficient; they and fixed CM units then have zero valuation outside finitely many primes. For the first identity the nonzero sixth coefficients on both sides suffice.

In particular take \(n=p+1\), \(p\equiv11\bmod12\). Add \(2^{p-1}\) times the second equation to the first. The \(b=p\) coefficient is *exactly* zero over characteristic zero. The \(b=1\) term vanishes because \(e_1=0\), and \(b=n\) vanishes because \(d_0=0\). At \(b=0\) the term is \((1+2^{2p}) e_0 d_n v_0\), in which \(d_n\) is the old physical carry times \(p\), with its known fixed normalization. All other \(b\) have \(2\le b\le p-1\) and \({p+1\choose b}/p\equiv(-1)^b/(b(b-1))\bmod p\). For the normalized series (3) their ordinary Taylor jets in these lower degrees are integral away from the fixed bad primes and the exceptional supersingular \(p+1\) degree. For instance \(\sigma(z)/z\) and \(x(z)^{-1/2}/z\) through \(p-1\) are integral by the inert formal coordinate of the [physical coefficient formula](2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md); for each \(S_R\) use its reduced translated line and the addition law for zeta at prime-to-\(p\) torsion. Equivalently integrate \(D\log S_R(z)=a_R+g(z,R)+\zeta(z)\) in this range; the simple pole cancels, the Néron coefficients and \(a_R=\zeta^*(R)\) are integral and all integration and exponential denominators below \(p\) are units. Hence
\[
 \frac{A_{p+1}-(1+2^{2p})e_0 d_{p+1}v_0}{p}
    \ \equiv\ 
 \sum_{b=2}^{p-1}
    e_b\,{(-2)^b+4\,2^{-b}\over b(b-1)}\,d_{p+1-b}v_b\pmod p .                  \tag{5}
\]
In particular simultaneous vanishing of both original physical carries forces the right side to vanish. The two inputs there are exactly (3), with no unidentified local lines or unsummed endpoint terms. A nonzero right side for infinitely many physical primes would settle the requested existence by the two original usual-primary criteria. Nonvanishing of an individual coefficient, including \(U'(0)\), does not establish that infinitude.

## A single rank-zero section and a fixed three-division cover

In (3) the two vacuum sections have the same degree and the same reduced translate. Before taking that translate there is the exact rational quotient
\[
 \frac{G_{-8}(s)}{G_1(2s)}
 =\frac{\delta}{3}\frac{\sigma(3s)\sigma(2s)}{\sigma(s)\sigma(2\delta s)}
 =r(s),\qquad r(P)=\frac{x(P)^3+4}{x(P)^3-8}.                         \tag{6}
\]
Indeed \(G_{-8}(s)=\sigma(s)^8x(s)(x(s)^3+4)\), while doubling gives \(G_1(2s)=\sigma(s)^8x(s)(x(s)^3-8)\): here \(\sigma(2s)=-2y(s)\sigma(s)^4\) and \(x(2s)=x(s)(x(s)^3-8)/(4y(s)^2)\). Both sides of (6) have value one at \(O\). Their ratio also satisfies \(r(s)\,d\log x(\delta s)=d\log x(s)\), by \(x(\delta s)=-(x(s)^3+4)/(3x(s)^2)\). At the actual old point, \(r(-R)=0\) and \(Dr(-R)=-x(-R)^2y(-R)/2\ne0\), where \(D=d/ds\). The common reduced shift in (3) cancels when dividing the two entire functions. Thus in the derivative and value normalizations of that formula,
\[
       \frac{U(z)}{U'(0)}=\frac{r(3z-R)}{3Dr(-R)}\,\frac{V(z)}{V(0)}.                \tag{7}
\]
This compares all Taylor coefficients in the same invariant parameter.

The flat factor of \(V\) relative to \(G_1(6z)\) is also algebraic on one fixed cover. For a nonzero three-division point \(A\), let \(L_{-A}(P)\) be the tangent line at \(-A\), normalized to have coefficient one on \(y(P)\). Its divisor is \(3[-A]-3[O]\); in the invariant parameter its leading coefficient at the pole is \(-1\). Cubing the reduced translation has trivial relative multipliers because \(3A=O\). Comparing its divisor and value at zero gives \(S_A(z)^3=-\sigma(z)^3 L_{-A}(P(z))\). Consequently, with \(P=P(6z)\),
\[
 \left(\frac{V(z)}{V(0)G_1(6z)}\right)^3
     =\delta^3\frac{L_{-\delta R}([\delta]P)}{L_{-R}(P)}.                           \tag{8}
\]
The divisor on the right is triple the degree-zero divisor
\(
 [\delta]^*([-\delta R]-[O])-([-R]-[O]).
\)
Its class in \(E=\operatorname{Pic}^0 E\) is
\(\bar\delta(-\delta R)-(-R)=-3R+R=R\), of exact order three. Thus (8) defines a geometrically connected étale cyclic cubic cover in characteristic zero, and at every prime of good reduction outside a fixed finite set. The specified branch at \(O\) has value one, since the quotient of tangent lines has value \(\delta^{-3}\) there. Pullback by \([6]\) kills the class and selects the actual translated germ. In particular the fixed cover accounts for the finite old character in (5); the remaining positive-degree factor is the same \(G_1\) at the requisite multiples of its argument.

There is a fixed ordinary-power-series reading of (5). In the physical normalization put
\[
       B_*(z)=U(z)\{W(2z)+4W(-z/2)-5W(0)\}.
\]
Then the right side of (5) equals \(-[z^{p+1}]B_*(z)\bmod p\). To see the integrality and exact endpoints, first replace \(4\) by \(2^{2p}\) and \(5\) by \(1+2^{2p}\). At degree \(n=p+1\) the second identity of (4) says exactly \([z^n]U(z)W(-z/2)=0\). Thus the resulting coefficient equals the left numerator of (5) divided by \(n!\). The coefficient of its difference with \(B_*\) is \(-(2^{2p}-4)W(0)[z^n]U(z)\), zero modulo \(p\), since \(d_n\in p\mathcal O\) by \(U(0)=0\) and the restricted-power identity (or by the original sixth-root sum). Finally \(n!/p\equiv-1\bmod p\). Equivalently, for the interior terms \((p+1-b)!(b-2)!\equiv(-1)^{b-1}\bmod p\); this cancels the apparent double Euler denominator in the divided-power expression. Equations (7) and (8) give a single rank-zero theta factor and explicit algebraic factors for this entire computation. The three summands of \(B_*\) have respective degrees \(360,90,72\) in the original analytic variable, the middle term being taken on the double cover. After the common substitution \(z=2w\) these degrees are \(1440,360,288\). Thus (8) algebraizes a flat ratio of sections, while \(B_*\) still involves a direct sum of different positive degrees. The nonvanishing of its indicated coefficient at infinitely many primes remains open.
