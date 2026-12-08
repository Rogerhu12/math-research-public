# The six sigma factors of the degree-ninety section and the fixed ratio of the two physical axes

Put \(E:y^2=x^3+1,\ dz=dx/(2y)\), let \(\Lambda=\Omega\mathbf Z[\omega]\), and take \(\delta=i\sqrt3,\ \omega=(-1+\delta)/2\). The Weierstrass sigma function has \(\sigma'(0)=1\), \(x(z)=z^{-2}+\cdots,\ y(z)=-z^{-3}+\cdots\). Use the reduced translated sigma
\[
 S_Q(z)=e^{-\bar q z/A_\Lambda}\,\frac{\sigma(z+q)}{\sigma(q)},\qquad q\bmod\Lambda=Q\ne O.
\]
It is independent of the lift and \(S_{-Q}(z)=S_Q(-z)\). Let \(U=\Omega/3\bmod\Lambda,\ Q=[\delta]U\), and set \(r=x(U)^2/(2y(U))\). One has \(x(U)^3=-4,\ y(U)^2=-3,\ x(U)=3r^2,\ y(U)=9r^3/2\).

We use the physically normalized degree-90 row \(a_{225}(z)=F_{225}(c_*\delta z/4)\) of [the two original axes](2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). Its complete three-adic orbit, with its first-order single-translate normalization, is
\[
       H_U(s)=\frac{\sigma(3s)}{3}\,
           \frac{S_{-U}(2s)}{S_Q(\delta s)},\qquad
       G(z)=\frac16\sum_{u\in\mu_6} H_U(-3uz).                        \tag{1}
\]
Thus \(H_U'(0)=1\). The original finite Hermite normalization of \(a_{225}\) differs from \(G\) by a fixed nonzero constant. In particular this normalization is independent of the derivative index. The [degree-ten vacuum and marked Wronskian, equations (3)–(5)](2026-12-08-the-degree-ten-vacuum-and-the-marked-wronskian-for-the-original-rank-two-curve-with-coefficient-225.md) give (1). The reduction of the high row uses the original low dyadic vector \(u_-\), the actual five-adic cubic \(v_5\), and the third-place coefficients \(\gamma(\omega)=\omega,\gamma(-1)=-1\). Its single-center vacuum has scalar multiple \(\sigma(3s)\sigma(2s)/\sigma(\delta s)\) in degree ten. Pulling the center back through the true Weyl translation gives (1); summing just a cubic suborbit would leave a different section. We compute the entire sum, not only its first coefficient.

In the normalization (1) the result is
\[
 \boxed{\quad
 G(z)=\frac{27r^5}{2\delta}\,
       \sigma(3\delta z)\sigma(2\delta z)^2\,\sigma(5z)\,
       \sigma((2+3\omega)z)\sigma((2+3\omega^2)z).
       \quad}                                                        \tag{2}
\]
The second kernel occurs twice. The six norms sum to \(27+12+12+25+7+7=90\). With \(E[\alpha]\) meaning its reduced kernel divisor, including \(O\), the divisor is precisely
\[
 E[3\delta]+2E[2\delta]+E[5]+E[2+3\omega]+E[2+3\omega^2].
\]
In particular it has order six at \(O\), and the coefficient of \(z^6\) is \(-17010r^5\).

## A cubic projection in degree nine

For \(\delta\) multiplication the division formula in this normalization is \(\sigma(\delta z)=\delta\,\sigma(z)^3x(z)\). The zeros and poles of the two sides agree by \(\ker\delta\) and the leading term specifies the constant; the reduced CM multipliers agree. The sigma addition formula gives \(S_Q(t)S_{-Q}(t)=\sigma(t)^2(x(t)-x(Q))\). Since \(x(Q)=0\) and \(\delta^2=-3\), it follows that
\[
 S_Q(\delta s)S_{-Q}(\delta s)=-\frac{\sigma(3s)}{\delta\sigma(\delta s)},\qquad
 H_U(s)=-\frac{\delta}{3}\sigma(\delta s)S_{-U}(2s)S_{-Q}(\delta s). \tag{3}
\]
Both formulas hold at removable zeros by continuation. As \(Q\in E[\delta]\), rotation by \(\omega\) fixes \(Q\) and \(S_{\pm Q}(\omega t)=S_{\pm Q}(t)\). More explicitly,
\[
     S_{-Q}(\delta s)=\sigma(s)^3\bigl(y(U)-y(s)\bigr),\qquad
     S_Q(\delta s)=\sigma(s)^3\bigl(-y(U)-y(s)\bigr).                 \tag{4}
\]
For the first equality the three zeros are the inverse image of \(Q\) by \(\delta\), namely the three distinct points \(U,\omega U,\omega^2U\). They have common ordinate \(y(U)\). The fiber is reduced and \(y(U)^2=-3\ne1\). The degree-three multipliers match because \(\bar\delta Q=0\) and the odd sigma semicharacter on the equianharmonic lattice is preserved by \(\delta\bmod2\). Both sides have value one at zero. The second equality follows by replacing \(s\) with \(-s\).

Define
\[
 B_{-U}(z)=\sum_{j=0}^2\omega^j S_{-U}(3\omega^j z),\qquad
 B_U(z)=B_{-U}(-z).
\]
The quotient \(B_{-U}/\sigma^9\) is elliptic with only a pole of order at most nine at \(O\). Indeed the three terms have degree nine and the same semicharacter as \(\sigma^9\): the flat three-division translate disappears after the pullback by \([3]\). The quotient has character \(\omega^2\) under \(z\mapsto\omega z\). In the affine coordinate ring of \(E\), \(x(\omega z)=\omega x(z),\ y(\omega z)=y(z)\); with that character the only monomials of weighted degree at most nine are \(x^2,x^2y\). Consequently
\[
           B_{-U}(z)=\sigma(z)^9x(z)^2(a+b\,y(z)) .                   \tag{5}
\]

The two algebraic constants in (5) come from the second and fifth Taylor terms of the actual normalized translated sigma. The reduced zeta addition law at \(U+U=-U\) gives \(a_{\rm red}(U)=-x(U)^2/(2y(U))=-r\). Since \((\log S_P)''(s)=-x(s+P)\), the differential equations \(Dx=2y,\ Dy=3x^2\) give, with \(t=rs\),
\[
 \log S_{-U}(s)=t-\tfrac32 t^2+\tfrac32t^3-\tfrac94 t^4+\tfrac{27}{10}t^5+O(t^6).
\]
For the exponential series the second coefficient is \(-1\) and the fifth is \(-1/6\). For clarity its first five positive-degree coefficients through this order are \(1,-1,1/6,-1/3,-1/6\), by the logarithmic derivative recurrence. In \(B_{-U}\) only the terms of degree \(2\bmod3\) survive. Using the equianharmonic expansions, \(\sigma^9x^2\) starts with \(z^5\) and \(\sigma^9x^2y\) with \(-z^2\); all later terms of each have index increments divisible by six. It follows that
\[
                   b=27r^2,\qquad a=-243r^5/2=-b\,y(U).              \tag{6}
\]
In particular both members of the complete pair of opposite three-division translates have been fixed in one normalization.

## The remaining three kernels

Since \(-\mu_6=\mu_6\), the sum in (1) may be taken at \(3uz\). In (3), the positive cubic suborbit gives
\(\sigma(3\delta z)S_{-Q}(3\delta z)B_{-U}(2z)\), times \(-\delta/3\). The negative cubic suborbit gives the same expression with \(Q,U\) reversed and the opposite sign from \(\sigma\). Substitute (4)–(6). The bracket involving the two ordinates is exactly
\[
 (y(U)-y(3z))(y(2z)-y(U))
     -(-y(U)-y(3z))(y(2z)+y(U))
     =2y(U)\bigl(y(2z)+y(3z)\bigr).
\]
Hence the full **sum** before division by six is
\[
 -\frac{2\delta b\,y(U)}{3}\,
 \sigma(3\delta z)\sigma(3z)^3\sigma(2z)^9x(2z)^2
                      \bigl(y(2z)+y(3z)\bigr).                        \tag{7}
\]
The final ordinate combination has a complete divisor identity
\[
 y(2z)+y(3z)
       =-\frac{\prod_{j=0}^2\sigma((2+3\omega^j)z)}
                        {\sigma(2z)^3\sigma(3z)^3}.                  \tag{8}
\]
For finite \(2P,3P\), equality of the two ordinates at \(2P,-3P\) says \(2P=-\omega^j 3P\) for some \(j\). The three kernels in (8) have orders \(25,7,7\). Their nonzero points are distinct: a point in the last two kernels is killed by their difference \(3\delta\), coprime to their norm seven, and the first kernel is coprime to both. They are also disjoint from the nonzero two- and three-torsion points. Thus the numerator accounts for 36 finite zeros away from \(O\). Poles of the left side away from \(O\) are the nonzero two- or three-torsion points, all of order three. At \(O\) the leading coefficient is \(-35/216\) times \(z^{-3}\). The pole divisor has degree \(3(4+9-1)=36\), so all 36 zeros just listed are simple and exhaustive. In the sigma quotient the norms sum to \(39=3N2+3N3\); its semicharacters also cancel (three nonzero odd multipliers upstairs, three copies of the odd multiplier 3 downstairs). Its leading coefficient is \(35/216\) times \(z^{-3}\). This proves the identity including its sign.

Apply (8) and \(\sigma(2z)^6x(2z)^2=\sigma(2\delta z)^2/\delta^2\) in (7), then divide by six. The coefficient is \(b\,y(U)/(9\delta)=27r^5/(2\delta)\), giving (2). Equivalently, the product of the six sigma multipliers is \(-1260\delta\), giving the stated sixth coefficient. This independently matches the coefficient of the whole orbit in (1).

## An integral degree-fourteen polynomial with the same leading normalization as the other rank-two axis

Write \(X=x(z)^3,\ Y=X+1\) and set
\[
 \begin{split}
 L&=X^3-96X^2+48X+64,\\
 P_7&=7X^2-4X+16,\\
 \Psi_5&=32Y^2(X^2+20X-8)-27X(X+4)^3 .
 \end{split}
\]
Normalize \(s_{225}\) to be \(-1/(36\delta)\) times the product of sigma factors in (2), so \(G=-486r^5s_{225}\). Then
\[
  s_{225}(z)=\sigma(z)^{90}P_{225}(X),\qquad
  P_{225}(X)=X\,Y\,(X-8)^2(X+4)\,L\,\Psi_5\,P_7.                    \tag{8a}
\]
In particular its leading germ is \(35z^6\), matching the normalization of \(h_{-200}\). To check the factors directly, the usual division formulas give
\[
 \begin{split}
 \sigma(3\delta z)/\sigma(z)^{27}
      &=3\delta\, x(X+4)L,\\
 \sigma(2\delta z)/\sigma(z)^{12}
      &=-2\delta\,x(X-8)y,\\
 \sigma(5z)/\sigma(z)^{25}&=\Psi_5,\\
 \sigma((2+3\omega)z)\sigma((2+3\omega^2)z)/\sigma(z)^{14}&=P_7 .
 \end{split}
\]
For the first line use \(\sigma(3s)/\sigma(s)^9=3x(s)(x(s)^3+4)\) at \(s=\delta z\), together with \(x(\delta z)=-(X+4)/(3x^2)\) and \((X+4)^3-108X^2=L\). For the second use \(\sigma(2s)/\sigma(s)^4=-2y(s)\) and \(y(\delta z)=(8-X)y/(3\delta X)\). The fifth division polynomial comes from the ordinary Weierstrass recurrence, as in (12) of the original five-adic calculation. The two norm-seven kernels in the final line are those of \(2\pm\delta\), since \(2+3\omega=(2-\delta)\omega\) and its conjugate gives the other one. The nonzero points are precisely the two cases \(x(2z)=\omega^{\pm1}x(z)\); removing the points with \(x=0\) and using \(x(2z)/x(z)=(X-8)/(4Y)\) gives \(P_7=0\). Its degree and its leading coefficient fix the displayed identity. Multiplying the four lines, including the square in the second, proves (8a). In the equal-leading polynomial normalization, (10) below is equivalently \(s_{225}(2z)=-(64/27)h_{-200}(\delta z)\mathcal U(z)\).

## The fixed degree-zero function on the actual common physical curve

Normalize the row \(h_{-200}\) by the previously computed formula
\[
 h_{-200}(s)=-\tfrac1{72}\sigma(s)\sigma(4s)\sigma(5s)\sigma(6s)
                 \sigma(\delta(2+\delta)s)\sigma(\delta(2-\delta)s).
\]
The two positive binary axes in this coordinate are \(G(2z)\) and \(h_{-200}(\delta z)\). Their quotient is now known as a meromorphic function on the very same elliptic curve in both factors. The factors \(\sigma(6\delta z)\) cancel, as does one of the two copies of \(\sigma(4\delta z)\) in the numerator. The identities \(2+3\omega=(2-\delta)\omega,\ 2+3\omega^2=(2+\delta)\omega^2\) give a combined unit multiplier of one. The ratio divided by its value at \(O\) is exactly
\[
 \mathcal U(z)=-\frac{27}{32\delta}\,
       \frac{\sigma(4\delta z)\sigma(10z)
              \sigma(2(2+\delta)z)\sigma(2(2-\delta)z)}
            {\sigma(\delta z)\sigma(5\delta z)
              \sigma(3(2+\delta)z)\sigma(3(2-\delta)z)} .              \tag{9}
\]
Both norm sums are 204 and the same sigma semicharacter occurs on the two sides. The quotient before the factor \(-27/(32\delta)\) has value \(-32\delta/27\) at zero, since the product of the four denominator multipliers is \(-945\) and that of the numerator is \(1120\delta\). In terms of the actual normalizations,
\[
                G(2z)=256r^2 y(U)\,h_{-200}(\delta z)\mathcal U(z).   \tag{10}
\]
The quotient is rotation invariant, with full divisor supported on the indicated fixed torsion kernels. After canceling intersections in this degree-zero divisor, (9) still holds without an extra exponential factor. In particular the original derivative at order \(n\) satisfies the complete binomial convolution furnished by differentiating (10). Dividing by the value of \(\mathcal U\) at zero, or taking a logarithmic derivative of (9), does not erase the other terms of this convolution. This exact common-field comparison leaves the required simultaneous constraint on the prime-index central coefficients open.
