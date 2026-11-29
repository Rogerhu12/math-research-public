# R827. A clamped rank-one Codazzi field on the actual increasing-radius annulus is zero

Let \(M=[0,\ell]\times\mathbb S^1\) have the \(C^2\) metric \(ds^2+R(s)^2d\phi^2\), with \(0<R_i\le R\le R_o\), \(R'\ge\gamma>0\). This includes R814, R821 and R824 by using material meridian arclength \(s\) and \(R=r\). Let \(B\) be a symmetric covariant two-tensor, viewed also as a self-adjoint endomorphism using this metric. Its eigenvalues below are in an **orthonormal frame**. Suppose \(B\) is continuous on the closed annulus, zero on both complete rims, and satisfies the Codazzi equation in the interior.

**Theorem.** If \(B\) is \(C^1\) in the interior and \(\det B=0\) everywhere, then \(B=0\). The conclusion also holds for a bounded continuous weak Codazzi tensor with \(\operatorname{tr}B\in W^{1,1}(M)\). For a trace of one sign the weak proof does not need this Sobolev assumption.

In R824 the physical half-turn odd tensor is \(B=Q/r\) in the orthonormal frame \((C,T)\); \(Q\) is the dimensionless matrix used in that paper. It is Codazzi by linearity, even though it alone need not be the second form of another immersed surface. Thus any nonzero classical global odd candidate has \(\det Q\not\equiv0\). For fixed even field and a fixed nonzero odd direction the squared-amplitude projection denominator in R824 is strictly positive. The result is stronger than a finite angular-mode exclusion and uses no angular expansion.

## Geodesic proof, including zero sets and conjugate points

A unit-speed material geodesic has conserved Clairaut quantity \(h=R^2\dot\phi\) and satisfies
\[
 \dot s^2+h^2/R^2=1,\qquad \ddot s=R'h^2/R^3 .
\]
If \(|h|<R_i/2\) then \(|\dot s|>\sqrt3/2\) with fixed sign; its time within the annulus is at most \(2\ell/\sqrt3\). If \(|h|\ge R_i/2\), then \(\ddot s\ge\gamma R_i^2/(4R_o^3)>0\); the time inside is at most \(8R_o^3/(\gamma R_i^2)\) since \(|\dot s|\le1\). This proves uniform finite exit in both time directions, including trajectories with a turning point. A geodesic reaching an interior point with bounded time extends there by the geodesic equations. Therefore a maximal geodesic started in the interior either reaches a rim in finite time or has first left a chosen interior subregion. No characterization by the angular winding number is involved.

Suppose \(B\) is nonzero at an interior point. On its nonzero set its one nonzero eigenvalue is \(\lambda=\operatorname{tr}B\). Choose local unit eigenvectors \(u,v\) with \(Bu=0,\ Bv=\lambda v\). Extend their orientation continuously along the chosen \(u\)-curve. Codazzi in these two directions gives
\[
 \langle\nabla_u u,v\rangle=0,\qquad
 u\lambda=-\lambda\langle\nabla_v u,v\rangle .                    \tag{1}
\]
For the first relation compare \((\nabla_uB)(u,v)\) with \((\nabla_vB)(u,u)\); for the second compare \((\nabla_uB)(v,v)\) with \((\nabla_vB)(u,v)\). Hence the integral curve of \(u\) is a unit-speed intrinsic geodesic, and \(v\) is parallel along it. Vary its starting point on a transverse arc initially tangent to \(v\), taking the initial velocity to be the corresponding local oriented \(u\). On each compact portion staying in the nonzero set this is the ordinary geodesic variation by the local null lines. Its transverse Jacobi amplitude \(j=\langle \partial_{\rm variation},v\rangle\) obeys
\[
 j(0)=1,\qquad j'=\langle\nabla_vu,v\rangle j,\qquad
 j''+Kj=0 .
\]
These identities apply along any compact subsegment by continuity of the oriented local eigenline; a global orientation on the full annulus is unnecessary. By (1), \(\lambda j=\lambda(0)\) throughout the maximal forward segment in the nonzero set.

This segment has finite length by the exit bound. The metric curvature \(K=-R''/R\) is bounded, so the scalar Jacobi equation with its finite initial data has bounded \(j,j'\) all the way to that endpoint, regardless of the choice of eigenvectors outside the segment. A putative conjugate zero of \(j\) would force \(\lambda\) to diverge, contradicting continuity of \(B\) on the compact annulus. In particular \(|\lambda|\) stays bounded below by \(|\lambda(0)|/\sup|j|>0\). If the segment ends at an interior boundary of the nonzero set, continuity contradicts this lower bound. If it ends at an interior point with nonzero tensor, the local null eigenline extends through it and gives the same geodesic, contradicting maximality. If it ends at either actual rim, the zero boundary value is contradicted. This proves the classical theorem.

## A weak proof from a strict convex test function

In two dimensions \(C=\operatorname{cof}B=(\operatorname{tr}B)I-B\) has zero covariant divergence by the contracted Codazzi identity, also distributionally. The function \(f(s)=e^s\) is globally strictly convex here. Its Hessian eigenvalues in the meridional and angular orthonormal directions are \(e^s\) and \(e^s R'/R\). Let constants \(0<c_0\le c_1\) bound this Hessian as endomorphisms. They exist on the full compact annulus.

Set \(T=\operatorname{tr}B\) and \(\chi_\epsilon(t)=t/\sqrt{t^2+\epsilon^2}\). Test the divergence identity against \(\chi_\epsilon(T)\nabla f\). The cap terms vanish: use a cutoff equal to one off collars of width \(h\), with derivative bounded by \(2/h\); their area is \(O(h)\) and the uniform norm of \(C\) on them tends to zero. For an interior test the \(W^{1,1}\) chain rule and approximation by smooth tests are legitimate because \(C\) is bounded. One obtains
\[
 \int_M\chi_\epsilon(T)\, C:\nabla^2 f\,dA
 =-\int_M \chi_\epsilon'(T)\, C(\nabla T,\nabla f)\,dA .           \tag{2}
\]
When \(\det B=0\), \(\|C\|_{\rm op}=|T|\). The factors \(|t\chi_\epsilon'(t)|\) are uniformly bounded and tend pointwise to zero. The right side of (2) tends to zero by dominated convergence against \(|\nabla T|\). On the left \(\operatorname{sign}(T)C\) is positive semidefinite with trace \(|T|\); hence its integral is at least \(c_0\int|T|\). Therefore \(T=0\) and \(B=0\). With a global one-sided trace use the constant test sign directly, requiring no derivative of \(T\).

This weak extension does not assume that the nonzero set has finitely many components or a rectifiable boundary. An arbitrary merely \(C^2\) isometric embedding has a continuous second form; a Sobolev derivative of its mean curvature is not automatic. The theorem asserts only its stated regularity hypotheses.

## Quantitative determinant cost for a prescribed nonzero odd tilt

Let \(A=\operatorname{area}(M)\), \(F_1=\|\nabla f\|_\infty\), \(L_1=\|\nabla T\|_{L^1}\) and \(d=\sqrt{\|\det B\|_\infty}>0\). For \(0<d<\epsilon\), choose the Lipschitz odd test \(\chi\) which is zero on \(|t|\le d\), equals \(\operatorname{sign}(t)\) on \(|t|\ge\epsilon\), and on the intervening band is \(\operatorname{sign}(t)\log(|t|/d)/\log(\epsilon/d)\). At every point \(\|C\|_{\rm op}\le |T|+d\): if the eigenvalues have opposite signs, the smaller absolute eigenvalue is at most \(d\), while for equal signs the trace already bounds both. The negative eigenvalue of \(\operatorname{sign}(T)C\), if present, has magnitude at most \(d\). Thus
\[
 \chi(T) C:\nabla^2 f\ge c_0(|T|-\epsilon)-(c_1-c_0)d.
\]
On the active transition band \(|\chi'(T)|(|T|+d)\le2/\log(\epsilon/d)\). The chain rule in (2) gives the explicit inequality
\[
 c_0\int_M|T|\,dA\ \le\
 c_0 A\epsilon+(c_1-c_0)A d+
 \frac{2 F_1 L_1}{\log(\epsilon/d)} .                             \tag{3}
\]
The test can equivalently be smoothed at its two corners by taking limits. The same boundary cutoff works.

For a classical or weak R824 odd Codazzi field at its true finite tilt and winding \(k\), let \(\Theta=|\theta_{\rm lift}-\pi k|=|\int_0^L V^-(x,0)dx|\). Every periodic mean-zero scalar has pointwise magnitude at most half its total angular variation, so \(|V^-(x,0)|\le\frac12\int|y^-|\,d\phi\). Since \(|y^-|\le r\|B\|_{\rm op}\), \(dA=r^2 e\,dx\,d\phi\) and \(r e\ge r_i e_{\min}\), it follows that
\[
 2r_i e_{\min}\Theta\le\int_M(|T|+d)\,dA .
\]
Combining with (3) gives, for *every* \(\epsilon>d\),
\[
 2c_0 r_i e_{\min}\Theta\le c_0 A\epsilon+c_1 A d+
                 \frac{2 F_1 L_1}{\log(\epsilon/d)}.              \tag{4}
\]
This supplies an explicit lower bound on the even-sector Gauss payment because \(\|\det Q\|_\infty\ge r_i^2 d^2\). For example, for \(\Theta>0\) put \(U=2c_0 r_i e_{\min}\Theta\) and \(\epsilon=U/(4c_0 A)\). If simultaneously \(d<\epsilon\), \(d<U/(4c_1 A)\) and \(d<\epsilon\exp(-4 F_1 L_1/U)\), then (4) is impossible. Consequently \(d\) is at least the minimum of those three positive thresholds. The result uses the actual odd trace variation when invoking a numerical lower bound. A reach estimate restricts principal curvatures but supplies no derivative bound on this trace by itself.

For an exact R824 pair, \(\det P-H=-\det Q\) everywhere, so a nonzero fixed-angle odd motion cannot be placed atop an unchanged Gauss-compatible even shape. The finite cost (4) does not prove existence of an even field paying it, nor does it convert a nonzero Gauss residual directly into a quantitative lower bound on the user's Cartesian metric discrepancy.
