# R1818. Endpoint image separation after changing the interior metric and the pole positions

Fix the actual input $\epsilon=\delta=.001$, $\psi=.785921669176776$, $s=.12,L=.78,e_2=.323,e_8=.000035$ from [R1759](R1759-an-affine-balanced-thick-pair-and-its-exact-moving-equatorial-belt.md) and [R1806](R1806-forced-time-exponent-and-full-polar-spectrum.md). Let $P_+,P_-$ be its two complete centrally symmetric embeddings in the coordinates of the R1763 model.

Let $\widehat P_+,\widehat P_-$ be any two centrally symmetric $C^2$ embeddings of the same material sphere with the following properties.

* On a neighborhood of each pole $\widehat P_\pm$ is $P_\pm$ plus a constant vector. The constants may differ between endpoints and between poles.
* Away from the poles each embedding is locally piecewise $C^3$ on a locally finite decomposition with regular seams, with bounded one-sided third derivatives and common two-jets across the seams.

Then the endpoint images are noncongruent under the full Euclidean group. Their finite-radius geometry and the metric on it are allowed to change arbitrarily subject to these hypotheses. No fixed relative position of the two poles is imposed.

## An intrinsic-to-the-image characterization of the poles

In horizontal ambient coordinates $\zeta$ at the north pole, subtract the pole value and use the outward orientation. The actual Jacobi asymptotics of R1751 and R1759 give
$$
 h_\pm(\zeta)=\pm A\,\frac{\zeta^\top C_\psi\zeta}{|\log|\zeta||}
 +O\!\left(\frac{|\zeta|^2\log|\log|\zeta||}{|\log|\zeta||^2}\right),\qquad A\ne0,
$$
where
$$
 C_\psi=
 \begin{pmatrix}(1+\epsilon)^{-1}&0\\0&1\end{pmatrix}
 \begin{pmatrix}\cos2\psi&-\sin2\psi\\-\sin2\psi&-\cos2\psi\end{pmatrix}
 \begin{pmatrix}(1+\epsilon)^{-1}&0\\0&1\end{pmatrix}.
$$
The error has its corresponding first and second differentiated bounds. The radial part of the reference height is $O(|\zeta|^2/|\log|\zeta||^2)$, and the extra affine contribution of the horizontal bending is smaller still. Passing from the material radius to $|\zeta|$ changes the logarithm by a bounded amount at leading order and so does not change this matrix.

Let $H_\pm$ denote outward mean curvature, with the half-trace convention. The graph formula and the differentiated estimates give
$$
  H_\pm(0)=0,\qquad
  \lim_{\zeta\to0}|\log|\zeta||\,H_\pm(\zeta)
      =\pm A\operatorname{tr}C_\psi,
  \qquad
  \operatorname{tr}C_\psi=
       \big((1+\epsilon)^{-2}-1\big)\cos(2\psi)\ne0.             \tag{1}
$$
The limit is independent of direction. Reversing the graph convention changes the common sign of $A$ and has no effect on the argument. Nonvanishing follows from $\epsilon>0$ and $\pi/4<\psi<\pi/2$ for the exact decimal input. Central symmetry gives the same oriented limit at the other pole of each image.

At all finite meridian levels the mean curvature is locally Lipschitz. This follows from its smooth formula in the two-jet, the immersion bound on any compact local chart, bounded one-sided third derivatives and agreement of the two-jets across the locally finite regular seams. At a pole (1) excludes local Lipschitz regularity. The poles are therefore characterized by their images as the only points where outward mean curvature fails to be locally Lipschitz.

An ambient congruence between two embedded spheres takes the bounded component to the bounded component and preserves outward mean curvature, including for an orientation-reversing ambient isometry. It must permute the two characterized poles. At such a point the ratio of Euclidean distance to $|\zeta|$ tends to one, so the limit (1) is an ambient invariant. The two endpoints have opposite nonzero values at both poles, an impossibility. Independent translations of the polar neighborhoods do not affect the calculation.

The piecewise regularity hypothesis covers the quintic corrections and the $C^2$ central reflection of R1814. A finite seam can fail to be $C^3$ while its mean curvature remains Lipschitz. The proof consequently makes no claim that the two poles are the only non-$C^3$ points.

## Retaining the quantitative material motion

At the material labels $(0,-\psi)$ and $(0,\pi-\psi)$, central symmetry makes the two distances $2L_\pm$, with $L_\pm=|\widehat P_\pm(0,-\psi)|$. The elementary two-point inequality yields
$$
 \inf_{Q\in O(3),\,a\in\mathbb R^3}
       \sup_p|\widehat P_-(p)-Q\widehat P_+(p)-a|
       \ \ge |L_+-L_-|.
$$
The estimate in R1759 applies to the original half-chord lengths at these labels after its fixed ambient rotation and material clock change, and gives $L_+^{\rm old}-L_-^{\rm old}>.6423$. Therefore it suffices to require
$$
 |L_\pm-L_\pm^{\rm old}|\le.001,\qquad
       \sup_p|\widehat P_+(p)|\le1.595.
$$
These conditions imply
$$
 D_0\le3.19,\qquad
       \delta_{\rm mat}>.6403>.638\ge.2D_0.
$$
They impose just two scalar endpoint constraints and the true whole initial radius bound. They leave both endpoint interiors free.

For a complete movie, if in addition every image satisfies the R1751 offset transversality test at $\rho=.32$ and has all principal curvatures in $(-1/.32,1/.32)$, its reach is at least $.32>.1D_0$. These remain actual global conditions to certify on the new family. No curvature or tube estimate is transferred from the old endpoints to a changed interior.

## Consequence for a search with a shared unknown metric

The metric can be designed together with a genuinely time-continuous movie while keeping the explicit endpoint conditions above. Once a candidate passes the preliminary whole-family tests, its initial map supplies one fixed metric for all subsequent refinement. For comparison, writing $g_t$ for the candidate metrics and $\bar g$ for any fixed weighted time mean, if
$$
        g_0\ge\alpha g_{\rm ref},\qquad
        \|g_t-\bar g\|_{g_{\rm ref}}\le\eta
$$
for all space and time, the triangle inequality and the positive-definite comparison give
$$
             \|g_t-g_0\|_{g_0}\le 2\eta/\alpha .
$$
This is a way to convert a joint search into a test against its single actual initial metric. Sampled time variance alone supplies no all-time bound. The global embedding, common metric, finite-error tests and fixed-input refinement are still required.
