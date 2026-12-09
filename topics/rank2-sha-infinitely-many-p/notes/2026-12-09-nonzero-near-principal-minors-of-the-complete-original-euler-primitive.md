# Nonzero near-principal minors of the complete original Euler primitive

Use the complete marked primitive
\[
 \mathfrak P(v)=\frac{W}{AB}(3\theta+5)^{-1}
                       \left(\frac{f_2WA}{B^2}\right),
 \qquad \theta=v\,d/dv,\quad W=(1-v)^{-1}.                           \tag{1}
\]
The periods and the six original Eisenstein terms in \(f_2\) are those in
[the single-coefficient theorem](2026-12-09-a-single-integral-weight-coefficient-of-the-original-six-term-primitive-for-the-complete-inert-theta-angle.md).
No quotient term replaces the Euler primitive. Write \(a_j=[v^j]\mathfrak P\).

There is a fixed integer \(d\) such that for every \(m\ge1\) some \(m\)-row minor of \((a_{i+j})\), with columns \(0,\ldots,m-1\) and rows in \(0,\ldots,m+d-1\), is nonzero. Every such minor obeys
\[
             \log|\det|\le-(\log R)m(m-1)+O_R(m\log(m+1))
                       \quad(1<R<4).                             \tag{2}
\]
These bounds concern the original rational entries. The same assertion holds, with \(4\) replaced by \(8\), for the actual rational coefficients of
\[
 \mathfrak P_1(w)=(1-w/4)(1+w/4)^{-13/3}
               \mathfrak P\!\left(\frac{w}{(1+w/4)^2}\right).      \tag{3}
\]
For every sufficiently large good inert prime \(p\) and \(n=(p-5)/3\),
\[
                    [w^n]\mathfrak P_1
                       \equiv [v^n]\mathfrak P\pmod p.             \tag{4}
\]
Thus both the nonzero minors and the coefficient tested at \(p\) now belong to the complete original primitive. The arithmetic costs of its poles and logarithmic singularities have not been removed by (2).

## The complete primitive has a real nonzero jump

Put \(R=f_2WA/B^2\) and \(T=(3\theta+5)^{-1}R\). On
\(D=\mathbf C\setminus[1,\infty)\) the [marked period and theta continuation](2026-12-09-the-slit-continuation-of-the-marked-theta-kernels-and-a-radius-four-transform-preserving-the-inert-test.md) gives holomorphic \(R\), with \(A,B\) nonzero. The integral
\[
                         T(v)=\int_0^1 s^4R(s^3v)\,ds
\]
is locally uniformly convergent there and gives the specified Taylor solution at zero. The multiplier \(W/(AB)\) is holomorphic there. Hence (1) is single valued and holomorphic on \(D\), with real rational Taylor coefficients.

It is not algebraic. Here is a direct check which does not require a statement about the monodromy of an unspecified primitive. If \(\mathfrak P\) were algebraic, pass to a finite cover on which it, \(f_2\), and \(t\) with \(v=-4t^3/27\) are single valued. In
\[
 B^2(3\theta+5)(\mathfrak P AB/W)=f_2WA                         \tag{5}
\]
the left is homogeneous of degree four in the periods \(A,K=tB\) and their derivatives; the right is homogeneous of degree one. The [period monodromy](2026-12-09-the-infinite-monodromy-span-of-the-fixed-inert-coefficient-kernels.md) remains Zariski dense in \(\mathrm{SL}_2\) on this cover. Continuing (5) therefore makes it a polynomial identity on this group, at each ordinary base point. Its central element \(-I\) fixes the left and negates the nonzero right, which is impossible.

The boundary values of \(\mathfrak P\) on the two banks of the open cut are real analytic. The continued periods do not vanish over a smooth \(v\ne0,1\): their real-linear period map has positive area determinant, while a zero of the second period would give the original equianharmonic ratio and hence \(v=0\). This is the [period-area calculation](2026-12-09-the-real-jump-and-the-fixed-row-excess-for-the-original-inert-kernels-with-an-unscaled-hankel-bound.md). The analytic first-order equation for \(T\) gives its continuation through any open subinterval of either bank.

We prove that the real jump has finitely many zeros, taking account of the Euler integral. The following elementary observation is convenient.

### Two real primitives with nonoscillating coefficients

Let \(\mathcal E\) be a differential field of real germs on \(0<x<\epsilon\) in which each nonzero germ has no zeros after decreasing \(\epsilon\). Suppose \(U'=r_1\) and \(V'=r_2\), where \(r_1,r_2\in\mathcal E\). For \(c,d\in\mathcal E\), the function
\[
                              cU+dV                              \tag{6}
\]
either is identically zero near the endpoint or has only finitely many zeros there.

For a proof one can discard a coefficient identically zero; a nonzero coefficient has no zeros sufficiently near the endpoint. If \(c\ne0\), divide (6) by \(c\) and put \(a=d/c\). The derivative is
\(r_1+a r_2+a'V\). If \(a'=0\), this belongs to \(\mathcal E\), so is either identically zero or has a fixed nonzero sign; Rolle's theorem proves the assertion. Otherwise divide this derivative by \(a'\). The result is \(V+b\), with
\(b=(r_1+a r_2)/a'\in\mathcal E\), whose derivative
\(r_2+b'\) belongs to \(\mathcal E\). Again it is either identically zero or has a fixed nonzero sign. Applying Rolle's theorem twice, and treating the intervening constants directly if a derivative is identically zero, proves the assertion. The case \(c=0\) is the same one-primitive argument.

For the endpoint fields used here, take rational functions in \(\log x\) with coefficients that are convergent real Laurent series in one fixed root \(x^{1/e}\). This is a differential field with the stated nonzero property. Clear the denominator of any expression. In a nonzero finite polynomial in \(\log x\) with Laurent coefficients, first take the smallest power of \(x^{1/e}\) with a nonzero coefficient, then the highest logarithmic degree at that power. The resulting leading term dominates, so has no zeros near the endpoint. The same applies to the denominator. Enlarging the root \(e\) finitely many times does not affect this argument.

At \(v=1\), the two Gauss periods are convergent analytic functions plus convergent analytic functions times a single logarithm. At infinity their Frobenius expansions have real rational exponents with no resonance, hence are convergent Puiseux series; allowing finite logarithms would also suffice. The marked \(f_2\) is algebraic. It follows that the real and imaginary parts of \(R\), \(W/(AB)\), and their fixed rational powers of \(v\), on either boundary bank, belong to a field \(\mathcal E\) of the preceding kind near each endpoint.

More explicitly, along the upper bank put
\[
 I(v)=v^{5/3}T_+(v),\qquad
 I'(v)=\tfrac13v^{2/3}R_+(v).
\]
Near either endpoint take a positive small real coordinate, \(x=v-1\) or \(x=1/v\). The real and imaginary parts \(U,V\) of \(I\) have derivatives in \(\mathcal E\), including the real coordinate change. The jump
\(\operatorname{Im}\mathfrak P_+(v)\) is \(cU+dV\) with \(c,d\in\mathcal E\), since its multiplier is \(W/(ABv^{5/3})\). Observation (6) proves that it has finitely many zeros near each endpoint unless it vanishes identically. On compact subintervals the zeros of a nonzero real analytic function are finite.

The primitive has moderate growth in endpoint sectors. The preceding rational functions of convergent Puiseux and logarithmic series have a power growth bound, and an antiderivative of such a function still has a power growth bound (increase the exponent to cover a logarithm). The remaining multipliers have the same property. If the jump vanished identically, gluing the banks would yield a single-valued holomorphic function off \(1\), and moderate growth at \(1\) and infinity would make it meromorphic on the sphere, hence rational. This contradicts (5). We have proved a nonzero real jump with finitely many sign changes.

## Rank with a fixed row excess and the same determinant

Let \(\Lambda(x^j)=a_j\), and put
\(\rho(x)=\pi_{\mathbf R}^{-1}\operatorname{Im}\mathfrak P_+(1/x)\) for \(0<x<1\). Choose fixed powers \(x^\alpha(1-x)^\beta\) killing the endpoint boundaries in the coefficient contour integral. For every real polynomial \(Q\), contour deformation gives
\[
 \Lambda(x^\alpha(1-x)^\beta Q)
  =\int_0^1x^\alpha(1-x)^\beta Q(x)\rho(x)\,\frac{dx}{x}.           \tag{7}
\]
The powers are independent of \(Q\). A fixed real polynomial with simple roots at the sign-changing zeros of \(\rho\), and a choice of its sign, changes the density to a nonnegative, nonzero one. Multiply this polynomial by the endpoint factors and call the result \(g\). If \(d=\deg g\), then \(\Lambda(gP^2)>0\) for every nonzero real polynomial \(P\). A column dependence in the first \(m+d\) rows of the first \(m\) Hankel columns would make \(P\) orthogonal to every polynomial of degree less than \(m+d\). Taking that polynomial to be \(gP\) gives a contradiction. This proves the asserted nonzero minors; the real polynomial only proves rank, while the matrix entries remain rational.

For clarity the analytic estimate uses the same rational determinant. The generating kernel of the Hankel matrix is
\[
 \frac{x\mathfrak P(x)-y\mathfrak P(y)}{x-y}.
\]
Compose each variable with \(q(w)=w/(1+w/4)^2\). This is an injective holomorphic map from the disk of radius four to \(D\), so the composed divided difference is holomorphic on the whole bidisk. The coefficient matrix has the form \(L H L^{\mathsf t}\), with \(L_{ij}=[w^i]q(w)^j\) lower triangular and diagonal one. For leading square minors the determinant is unchanged exactly. For rows in the first \(m+d\), inversion of \(L\) and Cauchy–Binet use only \(\binom{m+d}{d}\) row sets and total index excess at most \(dm\). Coefficients of the fixed analytic inverse chart bound each resulting change-of-basis minor by \(\exp(O_d(m\log(m+1)))\). Cauchy and Hadamard on any bidisk of radius \(R<4\) therefore prove (2), as in the real-jump proof. No new dyadic denominator has been charged to the original determinant.

## The original residue in the double-cut chart

For \(v=q(w)\), the coefficient-residue substitution at \(n=(p-5)/3\) reads
\[
 [v^n]\mathfrak P
  =[w^n]\frac{wq'(w)}{q(w)}
             \left(\frac{q(w)}w\right)^{5/3}
             \mathfrak P(q(w))
             \left(\frac{q(w)}w\right)^{-p/3}.
\]
The first three factors give (3). The last one is a \(p\)th power of an integral unit series, and is congruent to one through degree \(p-1\) modulo \(p\). The original coefficient window through \(n\) is integral, including its last coefficient: the single-coefficient theorem pays the sole Euler denominator \(3n+5=p\) before reduction. This proves (4).

The function in (3) is holomorphic on the plane with the two cuts \((-\infty,-4]\) and \([4,\infty)\). Away from zero its chart avoids \(0,1,\infty\); its chosen germ at zero is holomorphic. The periods and original algebraic factor continue as above, and the first-order primitive continues along this simply connected domain. Near each end of either cut, including infinity, the pullback of \(R\) has convergent Puiseux-logarithmic expressions and the primitive is still an antiderivative of such a function, multiplied by a fixed power. The two-real-primitives argument again gives finite sign variation. It is not algebraic, since the chart has a local algebraic inverse and the multiplier is nonzero algebraic. The signed moment proof works on the compact interval \([-1/4,1/4]\), adding endpoint factors at its two ends and at zero, and a sign polynomial on both parts. It again gives a fixed row excess.

Finally \(w=u/(1+u^2/64)\) maps the radius-eight disk conformally to this double-cut domain and has derivative one at zero. Applying the same bivariate unit-triangular determinant argument proves the radius-eight version of (2) for the original rational coefficient matrix of \(\mathfrak P_1\). Only the already present coefficient costs of the first chart remain; they can be bounded directly from its \(4^{j-n}\) coefficient formula. These results establish nonidentity, near-principal nonzero minors, and complex upper bounds for the full native primitive. They do not assert its bad-prime matrix rank or an arithmetic budget small enough to conclude infinitely many nonzero native reductions.
