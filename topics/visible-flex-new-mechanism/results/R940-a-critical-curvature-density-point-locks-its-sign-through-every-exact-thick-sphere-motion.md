# A curvature density point fixes its sign in an exact thick sphere motion

Let \(X_t:S^2\to\mathbb R^3\) be a continuous curve in \(C^1\) of spatially \(C^{1,1}\) embeddings. Assume that every \(X_t\) induces the same Lipschitz positive definite metric \(g\), and that its image has reach at least \(R>0\). Write \(k=1/R\). If one position has \(S^2=k^2 I\) almost everywhere, where \(S\) denotes its shape operator, **every position is a rigid motion of the initial one**. No time derivative of the second fundamental form is required.

More locally, for any such motion, on the measurable material set \(E=\{K_g=k^2\}\) the sign of its umbilic normal curvature is invariant between any two times, up to a material null set. This assertion does not require any restriction on the complement of \(E\).

## Intrinsic curvature and a uniform two-derivative estimate

Orient by the fixed material sphere and set \(b_{t,ij}=N_t\cdot\partial_{ij}X_t\). Reach bounds the two eigenvalues of \(g^{-1}b_t\) in \([-k,k]\) almost everywhere. In a fixed coordinate chart, almost everywhere
\[
 \partial_{ij}X_t=\Gamma^l_{ij}(g)\partial_l X_t+b_{t,ij}N_t .
\]
The first derivatives of \(X_t\) are bounded by the fixed metric. The Christoffel coefficients of the fixed Lipschitz metric are bounded. This gives one local uniform two-derivative bound for the entire family and a uniform Lipschitz bound on its unit normals. The weak Gauss equation identifies \(\det(g^{-1}b_t)\,dA_g\) with the same intrinsic curvature measure at each time. For example, use a fixed oriented Lipschitz orthonormal frame of \(g\). Its tangential connection form is determined by \(g\), and its exterior derivative equals the Gauss curvature form in distributions. Consequently, on \(E\) one has \(b_t=\sigma_t k g\) with \(\sigma_t=\pm1\) almost everywhere.

## A single density-one material disk separates the two signs for every time

Fix a material density-one point \(p\) of \(E\). Center material coordinates at \(p\) and normalize \(g(p)=I\). For any sufficiently small \(r>0\) and any \(t\), on the unit Euclidean disk define the signed height
\[
 f_{r,t}(x)=\frac{N_t(p)\cdot[X_t(p+rx)-X_t(p)]}{r^2}.
\]
Its value and gradient vanish at the origin. Its Hessian is uniformly bounded. Where \(p+rx\in E\), the decomposition above gives, uniformly in \(t\),
\[
 D^2 f_{r,t}(x)=\sigma_t(p+rx)kI+o(1)\quad (r\downarrow0)
\]
almost everywhere. Indeed \(N_t(p)\cdot\partial_l X_t(p+rx)=O(r)\), \(N_t(p)\cdot N_t(p+rx)=1+O(r^2)\), and \(g(p+rx)=I+O(r)\). The fraction of the unit disk lying outside \(E\) tends to zero.

Take arbitrary sequences \(r_j\downarrow0,t_j\) and a subsequence of the heights converging locally in \(C^1\) and weakly in their bounded Hessians. The off-diagonal Hessian entry and the difference of the diagonal entries converge to zero in \(L^1\). Hence the limit has \(D^2 f=\lambda(x)I\). Commutation of weak derivatives gives \(\partial_1\lambda=\partial_2\lambda=0\), so \(\lambda\) is constant. The determinants of the approximating Hessians converge in \(L^1\) to \(k^2\). The determinant of a two-dimensional Hessian is also distributionally continuous under this convergence. In coordinates use
\[
 \det D^2u=\partial_1(u_1 u_{22})-\partial_2(u_1 u_{12}).
\]
The first factors converge strongly locally uniformly and the second factors converge weakly as bounded functions. Thus \(\lambda=k\) or \(\lambda=-k\).

Take any nonnegative \(\psi\in C_c^\infty(B_1)\) with integral one. The preceding subsequence result implies that for every sufficiently small \(r\), uniformly in **all** \(t\),
\[
 \left|\int_{B_1}\psi\,\Delta f_{r,t}\right|> k .
\]
For fixed \(r\) this integral is continuous in time, since it equals \(\int f_{r,t}\Delta\psi\). Its sign therefore stays fixed. For any prescribed times \(t_0,t_1\), take in addition \(p\) to be a common Lebesgue point of \(\sigma_{t_i}1_E\). As \(r\downarrow0\), the two averages tend to \(2k\sigma_{t_i}(p)\). Their signs agree. This proves the local assertion, including when \(E\) has empty interior.

## From one doubly saturated position to rigidity of the complete movie

At a doubly saturated time, \(|K_g|=k^2\) almost everywhere. The common Gauss equation transfers this to all times. Where \(K_g=-k^2\), the principal curvatures must be \(+k,-k\) at every prescribed time almost everywhere, hence the signed mean curvature is zero there. On \(E\) the preceding argument fixes its signed mean curvature. Thus \(H_t=H_0\) almost everywhere at every prescribed \(t\).

The difference \(b_t-b_0\) is a bounded, trace-free weak Codazzi tensor of \(g\). In an oriented isothermal chart its trace-free coefficient is a distributionally holomorphic quadratic differential. This follows from the two Codazzi equations by canceling the conformal connection terms for a traceless tensor. With a Lipschitz metric one may use local \(W^{2,p}\) isothermal coordinates for finite \(p>2\), so the connection and weak changes of variables are defined. The weak Cauchy–Riemann equation gives a smooth holomorphic coefficient. There are no nonzero holomorphic quadratic differentials on a sphere, hence the two second fundamental forms coincide. Equivalently, in a common material orthonormal frame the Lipschitz ambient frames have the same weak connection. Their relative rotation has zero weak derivative. After that constant rotation, the difference of the positions has zero derivative and is a translation.

This is a qualitative result for a family with one **exactly shared** metric. It also holds on any connected subset of the \(C^1\) space of such isometric embeddings, since the nonvanishing averaged height has constant sign on a connected set. A doubly saturated surface obtained at a peak for a different metric or for a family with finite strain requires a separate argument. The theorem supplies no numerical lower bound for the one-ppm problem. [Doubly saturated limits with changing induced metrics](R940-both-principal-curvatures-can-saturate-almost-everywhere-in-limits-near-any-strictly-thick-smooth-closed-surface.md)

## A vanishing-strain sequence with no time modulus

Fix a positive Lipschitz metric \(g\) on the material sphere. Suppose the \(j\)-th continuous movie has closed embedded images with reach at least \(R_j\to R>0\), and its material metrics on the entire movie lie between \((1-\varepsilon_j)g\) and \((1+\varepsilon_j)g\), with \(\varepsilon_j\to0\). Translate a common material point to the origin in each frame. The sets of frames have subsequences converging in the Hausdorff distance of the **uniform material-map norm**. Each limit \(\mathcal K\) is nonempty, compact and connected, even without any common modulus in time.

Every member \(F\) of \(\mathcal K\) is a spatially \(C^{1,1}\) isometric embedding of \(g\), with reach at least \(R\). To check this in the assigned material coordinates, write \(d=d_g(p,q)\). The length bound above gives equicontinuity and boundedness. The two-sided comparison of intrinsic distances, and the sharp reach bound on intrinsic distance in terms of a chord, give after passage to the limit
\[
  2R\sin\!\left(\frac{\min(d,\pi R)}{2R}\right)
           \le |F(p)-F(q)|\le d .
\]
The lower bound gives injectivity. Taking sums over partitions with mesh tending to zero gives preservation of the length of every rectifiable material curve. The image inner distance equals \(d\), since the lower chord bound also gives a locally Lipschitz inverse. The same intrinsic distance characterization then yields reach at least \(R\). [Boissonnat, Lieutier and Wintraecken, Theorem 1](https://doi.org/10.1007/s41468-019-00029-8)

Here are details for the regularity in material coordinates. On a smaller coordinate disk take the endpoints \(p_\pm=x\pm v\), and let \(m\) be the midpoint of a minimizing geodesic joining them. There is such a choice with \(|m-x|\le C|v|^2\). Indeed smooth local approximations of \(g\) have uniform positive bounds and uniform first-derivative bounds. Their minimizing geodesics stay inside the chart for small \(|v|\), have coordinate speed \(O(|v|)\) on the unit parameter interval and acceleration \(O(|v|^2)\) by the geodesic equation. Passing to a uniformly convergent subsequence gives a minimizing constant-speed curve of \(g\) with the claimed midpoint bound. If \(L=d_g(p_-,p_+)\), the parallelogram identity at \(F(m)\) and the displayed chord bounds give
\[
 |F(p_+)+F(p_-)-2F(m)|^2
       \le L^2-4R^2\sin^2(L/(2R))=O(L^4).
\]
Using the uniform Lipschitz bound to replace \(m\) by \(x\) proves a uniform quadratic second-difference bound in the coordinate chart. Local convolution and polarization give a uniform \(C^{1,1}\) bound for all members of \(\mathcal K\). Infinitesimal lengths give \(F^*e=g\) everywhere. Consequently uniform convergence on \(\mathcal K\) implies \(C^1\) convergence, by difference quotients and the common spatial derivative modulus. Connectedness in the uniform topology is therefore sufficient for the preceding rigidity theorem.

In particular, suppose representatives from a sequence of movies converge uniformly to a fixed doubly saturated realization of \(g\) with \(|S|^2=2/R^2\) almost everywhere and reach at least \(R\). If another pair of frames in each movie has a fixed positive lower bound on the maximum material displacement after optimal rigid alignment, such a vanishing-strain sequence is impossible. The representative survives in the same compact connected limit as the two other frames. Rigidity puts the latter in one rigid orbit, while the displacement after optimal rigid alignment changes by at most the sum of the two uniform material-map errors. The same argument applies when the static comparison metrics converge uniformly to \(g\) with uniform positivity. This conclusion supplies a qualitative gap for that fixed limiting input. Establishing that a particular critical construction produces its saturated surface in this same connected set is an additional hypothesis.

## All closed embedded topologies

The rigidity conclusion and the connected-limit corollary hold for a closed embedded surface of **any genus**. In the preceding proof the weak holomorphic quadratic differential vanishes on the material set \(E=\{K_g=k^2\}\) itself, since both second forms there are the same \(\sigma k g\). This set has positive area. Indeed every exterior support direction occurs as the outward normal of some support point. The normal is Lipschitz in local material coordinates and sends the material null set of bad second-order points to a spherical null set. Its critical values also have zero spherical area by the area formula. At a remaining support point the second differential of the height is semidefinite. Both principal curvatures there have absolute value \(k\), after also discarding the Gauss image of the exceptional material null set, so \(K_g=k^2\). The area formula now gives \(\int_E K_g\,dA_g\ge4\pi\). A nonzero holomorphic quadratic differential on any connected Riemann surface has isolated zeros. Its vanishing on \(E\) implies that the second forms agree everywhere as weak forms, as required. This argument applies in particular to a closed torus.

## Every positive-curvature material density point keeps its elliptic sign

A more general sign statement does not require saturation. Under the original uniform curvature bound, take a Lebesgue point \(p\) of \(K_g\) with \(K_g(p)=K_*>0\), still normalizing \(g(p)=I\). In the same rescaling of the normal height, \(\det D^2 f_{r,t}\to K_*\) in \(L^1(B_1)\) as \(r\downarrow0\), uniformly in the chosen frame. In fact \(D^2 f_{r,t}\) is the second form multiplied by the inner product of the two nearby normals, plus a tangential connection term of size \(O(r)\). The Gauss equation gives \(\det b_t=K_g\det g\) almost everywhere. Uniform boundedness of the second forms, the Lipschitz metric and Lebesgue differentiation of \(K_g\) give the assertion. For any sequence of radii tending to zero and any choice of frames, the previous compactness and determinant identity therefore give a limiting \(W^{2,\infty}\) function satisfying
\[
             \det D^2 f=K_* \quad\text{a.e. on }B_1 .
\]
The elliptic Monge–Ampère convexity theorem implies that, up to one global change of sign, \(f\) is locally convex throughout this connected disk. Its signed trace is consequently at least \(2\sqrt{K_*}\) in that sign almost everywhere. In particular every blow-up has a weighted Laplacian average separated from zero for the same nonnegative unit-integral test function. [Lewicka, Mahadevan and Pakzad, Theorem 2.3](https://softmath.seas.harvard.edu/wp-content/uploads/2019/10/2015-17.pdf)

It follows as before that the sign of this average is fixed on the connected set of frames for every sufficiently small radius. Taking a common Lebesgue point of the two chosen second forms recovers the sign of their trace at \(p\). Thus for any two frames the signs of the definite forms agree almost everywhere on **all of** \(\{K_g>0\}\), including measurable subsets with empty interior. With one fixed material orientation, the measures \(K_g\,1_{\{b_t>0\}}dA_g\) and \(K_g\,1_{\{b_t<0\}}dA_g\) are separately independent of the frame. Here the inequalities denote positive or negative definite second forms.

## A quantitative near-saturation consequence for an exactly shared metric

For any two frames of such a family put \(h=H_t-H_0\), using the signed half trace for the same material normal. A direct pointwise bound is
\[
 |h|\le D_k(K_g),\qquad
 D_k(K)=
 \begin{cases}
 (k-\sqrt K)^2/(2k),&K>0,\\
 (k^2+K)/k,&K\le0 .
 \end{cases}
\]
For \(K>0\) the two traces have the same sign. The magnitude of their half trace belongs to \([\sqrt K,(k+K/k)/2]\). For \(K\le0\) it is at most \((k+K/k)/2\), by fixing the product of two real eigenvalues in \([-k,k]\). This proves both rows.

For a fixed smooth sphere metric this gives a quantitative upper bound on material motion
\[
           \delta_{\rm mat}(X_t,X_0)\le C(g)\,\|D_k(K_g)\|_{L^2(g)} .
\]
Here is one choice of the constants, using area-normalized norms throughout. Let \(C_{\rm Cod}(g)\) be a bound on the solution of \(\operatorname{div}_g T=dh\) in trace-free symmetric two-tensors, from \(L^2\) in \(h\) to \(L^2\) in \(T\), on compatible data. It is finite by elliptic estimation for divergence in \(H^{-1}\) and the absence of holomorphic quadratic differentials. Equivalently, the adjoint trace-free symmetric gradient has a bounded right inverse from \(L^2\) to \(H^1\) and integration by parts moves the derivative off \(h\). The Codazzi equations give this system for \(T=(b_t-b_0)^\circ\), hence
\(\|b_t-b_0\|_2\le\sqrt{C_{\rm Cod}^2+2}\|h\|_2\).

Let \(U(p)\in SO(3)\) identify the two oriented spatial tangent frames and normals at \(p\). The Gauss and Weingarten equations with the same tangential connection show \(|\nabla U|^2=2|b_t-b_0|^2\), using the matrix Frobenius norm. Choose \(q>2\), a Sobolev–Poincaré constant \(C_P(g,q)\) for \(\|U-\bar U\|_q\le C_P\|\nabla U\|_2\), and a Morrey constant \(C_M(g,q)\) for \(\operatorname{osc}F\le C_M\|dF\|_q\). These vector-valued constants can, for example, be taken from the scalar component estimates. Some actual rotation \(Q=U(p_*)\) satisfies \(|Q-\bar U|\le\|U-\bar U\|_q\). Then \(\|d(X_t-QX_0)\|_q\le\|U-Q\|_q\), since \(dX_0\) is isometric, and an additional translation fixes one point. One may therefore take \(C(g)=2\sqrt2\,C_M C_P\sqrt{C_{\rm Cod}^2+2}\). This estimate concerns exact common metrics with a curvature budget. Applying it to a numerical film requires independent control of the common metric and the geometric constants.

## A finite-strain sign test from the area of one material ball

Fix a material point \(p\). At every time let the closed embedded surface have reach at least \(R=1/k\) and let its real metric \(G\) satisfy \(\alpha^2g\le G\le\beta^2g\). The test uses the reference metric only through the area of \(B_g(p,L/\alpha)\). Choose \(0<\rho<R\), put \(a=R\arcsin(\rho/R)<L<\pi R\), and define
\[
 D=\frac{\beta^2 |B_g(p,L/\alpha)|_g-2\pi R^2(1-\cos(L/R))}
          {\pi\rho^2[1-\cos((L-a)/R)]},\qquad
 W=\sec(a/R),\quad m=\tan(a/R).
\]
If a frame exists then \(D\ge0\). In the tangent plane at the corresponding real point take the central graph \(f\) over the disk of radius \(\rho\), measuring height along the continuously oriented unit material normal. With normalized flat area average, it satisfies
\[
 \left|\fint_{B_\rho}\frac{\Delta f}{2k}\right|^2
 \ \ge\ 1-W^4D-\tfrac32\left(Wm^2/\sqrt2+W^3\sqrt D\right)^2.       \tag{1}
\]
In particular strict positivity of the right side preserves the sign of the averaged height Laplacian through the whole movie. The average is a boundary integral of the first derivatives of the actual graph. It is invariant under the choice of oriented orthonormal axes in the tangent plane and varies continuously with the frame.

To verify the area estimate first work on a smooth frame. The real injectivity radius is at least \(\pi R\). Its conjugate radius has this lower bound by \(K\le R^{-2}\), and a shorter alternative in the injectivity-radius lemma would produce a smooth closed geodesic shorter than \(2\pi R\), contradicting the total-curvature inequality for its spatial unit-speed curve with curvature at most \(1/R\). Integrating the polar Jacobi equation with initial data \(j(0)=0,j'(0)=1\) gives the identity
\[
 |B_G(p,L)|_G-2\pi R^2(1-\cos(L/R))
   =\int_{B_G(p,L)} R^2[1-\cos((L-d_G(p,q))/R)](k^2-K_G(q))\,dA_G .
\]
The metric window bounds the first area by \(\beta^2|B_g(p,L/\alpha)|_g\). The integrand has one sign. On the true ball of radius \(a\) this bounds the integral of \(k^2-K_G\) by \(k^2\pi\rho^2 D\).

Start the graph at \(p\) and lift the straight radial rays in the true tangent-plane projection. The angle of the normal along a lift is at most its arc length divided by \(R\). Its projected radial speed for unit arc length is therefore at least the cosine of this angle bound up to arc length \(a\). All rays extend to radius \(\rho=R\sin(a/R)\) in the intrinsic \(a\)-ball. This constructs one continuously selected graph with \(|\nabla f|\le m\). Write \(W_x=\sqrt{1+|\nabla f|^2}\) and \(U_x=I+\nabla f\otimes\nabla f\). For a symmetric representative \(S\) of the actual shape operator, with the consistent graph sign, \(D^2f=W_x U_x^{1/2}S U_x^{1/2}\). Thus
\[
 \det D^2 f=W_x^4 K_G\ge k^2-W^4(k^2-K_G),\qquad
 |(D^2f)^\circ|\le Wk m^2/\sqrt2+W^3|S^\circ|.
\]
Since \(|S^\circ|^2=(\kappa_1^2+\kappa_2^2)/2-K_G\le k^2-K_G\), the last integral estimate and \(dx\le dA_G\) bound the normalized flat \(L^2\) norm of the traceless Hessian by \(k(Wm^2/\sqrt2+W^3\sqrt D)\).

Set \(\lambda=\Delta f/2\), \(T=(D^2f)^\circ\). On a Euclidean disk, \(\operatorname{div}T=d\lambda\) and \(\operatorname{Var}\lambda\le 2\fint|T|^2\). In fact the zero-trace divergence right inverse on a disk has squared operator norm two from mean-zero \(L^2\) to the gradient norm. Pair \(T\) with that inverse applied to \(\lambda-\fint\lambda\) and integrate by parts. The disk constant follows from the Babuška–Aziz constant \(1+\Gamma\), where the Friedrichs constant \(\Gamma=1\) for a disk by the orthogonal power series of conjugate harmonic functions. Substitution in \((\fint\lambda)^2=\fint\det D^2f+\tfrac12\fint|T|^2-\operatorname{Var}\lambda\) proves (1). Spatial \(C^2\) frames follow by smooth approximation with \(C^2\) error tending to zero. Every radius strictly below \(R\) persists in such approximations, by the uniform local graph curvature estimate for nearby feet and strict chord inequalities on separated pairs. Apply the smooth estimate and then let the auxiliary radius tend to \(R\). [Costabel and Dauge, Theorem 2.1](https://arxiv.org/abs/1303.6141)

For a directly checkable finite tolerance take \(\alpha^2=1-10^{-6}\), \(\beta^2=1+10^{-6}\), \(\rho=R/5\) and \(L=R/2\). If the reference material ball of radius \(.51R\) at \(p\) has \(K_g\ge q/R^2\), area comparison bounds its sub-ball of radius \(L/\alpha\) by \(2\pi R^2[1-\cos(\sqrt q/(2\alpha))]/q\). When \(q=.90\) this gives \(D<.29010\) and the genuine graph average has magnitude \(>.374\,k\). When \(q=1\) it gives \(D<.0002740\) and magnitude \(>.998\,k\). These inequalities can be checked using \(a/R<.2015\), \(W^2=25/24\), \(m^2=1/24\). Bound \(1-\cos(\sqrt s)\) above through term \(s^7/14!\) and below through term \(-s^6/12!\) of its alternating expansion for \(s\le1\). This finite test concerns actual graph averages at a fixed material point across different induced metrics. It can be applied directly from a verified reference ball area even when no pointwise curvature lower bound for the reference ball is available.
