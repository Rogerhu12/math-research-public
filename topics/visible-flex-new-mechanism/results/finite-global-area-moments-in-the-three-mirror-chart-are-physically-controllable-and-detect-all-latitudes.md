# Finite whole-sphere area moments can be controlled by physical shape changes and detect all Green latitudes

Use the hypotheses and fixed, three-marked round chart \(Z_X:M\to S^2\) of the [three-mirror theorem](three-mirrors-select-the-only-conformal-waist-circle-and-preserve-four-true-material-marks.md). Write \((x,y,z)\) for the round Cartesian coordinates; write \(Z\) for the corresponding complex stereographic coordinate when needed. A true complete smooth reference sphere with an available flat product buffer is assumed for the local design assertion. The pushed-forward physical area is \(\mu_X=(Z_X)_*dA_X=\lambda_X\,dA_{\rm round}\). This uses the actual density on the entire sphere, including both polar disks. No pointwise physical finite-element gradient is part of the definition.

Let \(A Y\) be the average of \(Y\) under all round rotations about the vertical axis. A **nonzonal test** here means \(A Y=0\). Use real polynomials in \(x,y,z\) restricted to \(S^2\), invariant under the three independent coordinate sign flips. For such a test set
\[
M_Y(X)=\int_M Y(Z_X(p))\,dA_X(p).
\]

**Whole-domain criterion.** All these nonzonal polynomial moments vanish if and only if \(\lambda_X\) is radial. Indeed polynomials are uniformly dense on the round sphere. Average an approximant under the three mirrors and subtract its axial average. The resulting tests are dense in the continuous three-mirror-invariant functions of zero axial average. The measure \(\mu_X\) itself has all three mirror symmetries, so testing this class suffices for \(\mu_X=A^*\mu_X\). Equivalently, for all \(a,b,c\geq0\),
\[
\int x^{2a}y^{2b}z^{2c}\,d\mu_X
=\frac{(2a)!(2b)!}{4^{a+b}a!b!(a+b)!}\int(1-z^2)^{a+b}z^{2c}\,d\mu_X.
\]
The coefficient is the circular mean of \(\cos^{2a}\theta\sin^{2b}\theta\). Algebraically redundant equations may be discarded.

**Physical finite submersion.** Take *any* finite list \(Y_1,\ldots,Y_m\) of such tests that are linearly independent as functions on \(S^2\). On the true physical open collar let \(X(s,v)=\gamma(s)+v e_z\) with arclength \(s\bmod L\). Suppose one nonempty open patch \(B\) with \(\kappa_\gamma\ne0\), away from the retained waist and the ends, is available for shape changes together with its mirror copies. Then a finite family of actual three-mirror shapes supported there gives a locally onto map to \((M_{Y_1},\ldots,M_{Y_m})\). This concerns *whole internal area moments*, not just the boundary harmonic-measure moments.

### A variation keeping the entire normalized conformal coordinate fixed to first order

In the true product chart \(g=ds^2+dv^2\), \(II=\kappa(s)ds^2\), using the normal sign convention \(\dot g=-2hII+\mathcal L_Wg\) for velocity \(h n+dX(W)\). For \(f\in C_c^\infty(B)\) take
\[
h=(f_{ss}+f_{vv})/\kappa,\qquad W=f_s\partial_s-f_v\partial_v.
\]
Then the two diagonal components of the true metric derivative equal \(-2f_{vv}\), and the mixed component vanishes. Extend by zero and, for a symmetric variation, average the transported vector fields over the physical mirror group. Reflection sends the signed principal normal curvature and the outward normal consistently; the local computation before averaging suffices. The three true marks and an open waist collar are untouched.

The entire first-order change in the metric is conformal in the original material chart. Consequently \(\dot Z_X=0\). For instance, the first variation of the Beltrami coefficient is zero, and the normalized sphere solution depends differentiably on that coefficient; equivalently its derivative would be a holomorphic vector field on the round sphere vanishing at three fixed marks. The remaining area variation is \(-2f_{vv}\,ds\,dv\) on \(B\). Thus, for the unaveraged variation,
\[
\dot M_Y=-2\int_B f\,\partial_{vv}[Y(Z_X(s,v))]\,ds\,dv . \tag{1}
\]
The derivative against a mirror-invariant \(Y\) is unchanged on averaging this speed over the group. Tangential \(W\) gives a legitimate reparametrization with fixed marks. In particular this is a derivative of a functional of an actual physical shape. A finite chart of embeddings can use the velocities themselves as Euclidean increments, with \(C^2\)-small parameters. [Ahlfors–Bers, original normalized parameter-dependence theorem](https://www.cimat.mx/~mmoreno/teaching/fall10/AhlforsBers.pdf)

### Polynomial tests have no nonconstant left kernel

Suppose a combination \(Y=\sum c_jY_j\) annihilates (1) for all test speeds. On \(B\), \(\partial_{vv}[Y(Z_X)]=0\). Set
\[
w=\exp(2\pi i(s+iv)/L).
\]
On the full two-sided product this is a complex collar coordinate, with orientation chosen consistently. Denote the normalized stereographic map there by \(F(w)\). It is holomorphic, univalent and nonzero on a sufficiently small annular neighborhood of \(|w|=1\) and on the connected product collar. Its mirror identities give \(F(-w)=-F(w)\) and \(F(1/\bar w)=1/\overline{F(w)}\). The real function \(Y(Z_X(s,v))\) is real analytic throughout the flat product collar. Its second \(v\) derivative vanishes there by analytic continuation. Horizontal reflection makes the function even about \(v=0\), so it depends only on \(s\). By half-turn invariance it has period \(L/2\). Its real-analytic boundary trace therefore defines a holomorphic function \(a\) on a neighborhood of the unit circle such that
\[
Y(Z_X(s,v))=a(w/\bar w).
\]

Write the complexification of the round polynomial \(Y\), in stereographic variables \((\zeta,\eta)\), as \(P(\zeta,\eta)/(1+\zeta\eta)^N\) with \(P\) of bidegree at most \((N,N)\). This follows by substituting the Cartesian stereographic formulas in each monomial, using a common denominator. On a sufficiently narrow product of complex annuli \((w,v_1)\) about the two unit circles the following identity is holomorphic after the denominators are cleared:
\[
P\big(F(w),1/F(v_1)\big)
=\big(1+F(w)/F(v_1)\big)^N a(wv_1). \tag{2}
\]
It holds first on \(v_1=1/\bar w\), by the physical equation and the Schwarz mirror identity. The identity theorem applies to this open totally real slice: locally \(w=\exp(i\zeta_1-\zeta_2)\), \(v_1=\exp(i\zeta_1+\zeta_2)\) are independent complex coordinates for the complexifications of the two real parameters. A holomorphic function vanishing for both parameters real in an open rectangle vanishes locally by two one-variable identity theorems and then on the connected product. In particular one can use \(w=-v_1\), where \(a(-v_1^2)\) is finite.

If \(N>0\), (2) implies \(P(\zeta,-1/\zeta)=0\) for \(\zeta\) in an open set. Thus \(1+\zeta\eta\) divides \(P\) as a polynomial. For example, the evaluation homomorphism \(\mathbb C[\zeta,\eta]\to\mathbb C[\zeta,\zeta^{-1}]\), \(\eta\mapsto-1/\zeta\), has kernel precisely this principal ideal. Cancelling the factor reduces both the denominator exponent and the two numerator degree bounds by one. Repeat (2) for the reduced representation. After \(N\) cancellations the numerator has bidegree at most \((0,0)\). Hence \(Y\) is constant and, being nonzonal, is zero. The assumed independence gives \(c_j=0\) for all \(j\).

Finite-dimensional duality gives \(m\) symmetric test speeds with invertible moment matrix. The normalized uniformizations, area integrals and embeddings depend differentiably on those finitely many physical parameters. The ordinary inverse function theorem gives an open attainable neighborhood of the present vector of whole-sphere moments, with no prior zero assumption. Small parameter changes preserve strict geometric margins already present. The source of the variation must be legitimately available. It cannot be inserted into a prefix that is required to stay pointwise fixed.

The finite interior area conditions can be imposed **together** with any finite collection of the [true-waist harmonic boundary moments](finite-true-waist-harmonic-moments-are-controlled-by-physical-normal-shapes-on-an-available-flat-buffer.md). The variations (1) preserve the entire normalized chart to first order, the pole, the rim shape and its labels, hence give zero derivative for all boundary moments. Equivalently the Dirichlet energy in dimension two is unchanged to first order under this conformal metric change. These variations span the whole finite area block. The unrestricted normal speeds in the boundary theorem span the finite boundary block; subtracting a suitable combination of the first variations cancels their undesired area-block derivative. The full finite Jacobian is onto, and one ordinary inverse function theorem realizes both lists in one actual nearby physical shape. The same smallness and available-support qualifications apply.

### Closing the full angular equation under explicit compactness and finite feasibility

Choose increasing finite bases exhausting all nonzonal mirror-invariant polynomials. A concrete rate test uses the normalized positive polynomial kernel
\[
J_N(p,q)=\frac{N+1}{4\pi}\left(\frac{1+p\cdot q}{2}\right)^N .
\]
For a fixed \(p\) its integral is one. The mass at round **chord** distance \(>\delta\), \(0<\delta<2\), is \((1-\delta^2/4)^{N+1}\), by integration in \(p\cdot q\). The smoothed density \(S_N(p)=\int J_N(p,q)d\mu_X(q)\) is determined by physical moments of degree at most \(N\). Given \(\|\lambda_X\|_\infty\leq B\) and a true modulus \(\omega\) for \(\lambda_X\) on the normalized round sphere, one has
\[
\sup_{p,h}|\lambda_X(p)-\lambda_X(R_hp)|
\leq \sup_{p,h}|S_N(p)-S_N(R_hp)|
 +2\omega(\delta)+4B(1-\delta^2/4)^{N+1}.
\]
Here \(R_h\) is the vertical round rotation. With \(\lambda_X\geq b_0>0\), division by \(b_0\) bounds the full \(g_0\)-relative phase Gram. In particular exact cancellation of all the indicated moments through degree \(N\) eliminates the first term. For uniform \(\omega,B,b_0\) take, for example, \(\delta=N^{-1/4}\); the resulting bound tends to zero. This is an all-latitude criterion with a genuine tail, including both poles.

An alternative limit argument requires no numerical \(B,\omega\) if a strongly \(C^2\)-precompact family of actual marked embeddings is supplied with nondegenerate limits, the protected true waist and uniform strict diameter, reach and material margins. The coordinate changes to a common material reference are to preserve the three marks and the mirrors. Along a subsequence \(X_N\to X\) strongly in \(C^2\), the metrics converge in \(C^1\); their normalized charts converge at least uniformly. For example their Beltrami coefficients relative to the limit conformal structure converge uniformly to zero with uniformly bounded dilatation and the three marks fixed; normalized quasiconformal compactness gives the identity as the only subsequential coordinate limit. The area measures converge, so every fixed polynomial moment passes to the limit. If the moments through increasing degrees tend to zero **for the same sequence**, the whole-domain criterion supplies an exact radial limit and the corresponding full material action. Under strong \(C^2\) convergence, uniform positive reach and rank prevent a loss of embeddedness as in [the global gap criterion](../GAPS.md); strict macro and reach margins permit the marked disk change on that limit.

The finite submersion does **not** assert existence of such a sequence. In particular it gives no uniform lower bound for its inverse neighborhood as the degree grows. A useful check on this distinction uses two generic round points of the same latitude, whose disjoint mirror orbits lie a fixed positive distance from the available compact support and its mirrors. Subtract the two mirror-averaged kernels \(((1+p\cdot q)/2)^N\) at those points. Their axial averages agree, their difference has supremum bounded below for large \(N\), whereas its second \(v\) derivative on the fixed support is \(O(N^2 c^{N-2})\) for some \(c<1\), by the chain rule and separation. Thus the particular flat-buffer tests (1) can become exponentially ill conditioned for interior features far from that buffer. Finite feasibility with uniform geometry, or controls on the actual interior regimes supplemented by a uniform inverse or degree argument, is what remains to turn this finite physical accessibility into existence of a wide closed solution.
