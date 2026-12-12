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
