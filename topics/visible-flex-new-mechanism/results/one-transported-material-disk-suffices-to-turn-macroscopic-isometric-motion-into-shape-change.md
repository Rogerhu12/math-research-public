# One transported material disk suffices for genuine shape change

Let $X_t:M\to\mathbb R^3$ be a family of $C^2$ embeddings of a connected closed surface, continuous in $C^2$ on $0\le t\le1$, with $X_t^*e=g$ for a single metric. Put $D=\operatorname{diam}X_0(M)$. Suppose
\[
 \delta_{\rm mat}(X)>0.3D,\qquad
 \inf_t\operatorname{reach}(X_t(M))>0.1D .
\]
Assume that there is **one** nonempty open material disk $U\subset M$ and a continuous family $A_t\in{\rm E}(3)$ such that $X_t|_U=A_tX_0|_U$ throughout this time interval.

Then an arbitrarily small uniform $C^2$ modification gives another embedded family $Y_t$ with a single fixed metric $g'$, both strict inequalities with its own $D'=\operatorname{diam}Y_0(M)$, and $\delta_{\rm E}(Y)>0$. The modification is supported in any chosen smaller open disk compactly contained in $U$. The original family may itself be a slide of just one fixed image. The conclusion is positive Hausdorff displacement at some time in the given interval, using the full Euclidean group in each registration. The rigid motions on the disk may be rotations about a fixed axis, and no second moving region is needed.

## A small change making the intrinsic isometry group finite

Normalize $A_0=1$ by composing on the right with $A_0^{-1}$, which fixes $X_0|_U$ pointwise. In the smaller disk use a tangent-plane graph of $X_0$. If the graph is initially only $C^2$, first smooth it on a still smaller disk. Indeed mollify the height in an interior chart and use a smooth cutoff equal to one near the chosen point. With that cutoff fixed, the $C^2$ error tends to zero with the mollifier scale. This leaves an open collar of the supporting disk unchanged. Recenter a tangent-plane graph at a smooth point of the modified patch and use principal directions there. Write the smooth height as $q(x,y)$ with $\nabla q(0)=0$ and $\nabla^2q(0)=\operatorname{diag}(a,b)$. A quadratic perturbation, as small as desired in $C^2$, makes $b\ne0$ if needed.

Set the third derivatives at the origin to $q_{xxx}=c\ne0$ and $q_{xxy}=q_{xyy}=q_{yyy}=0$. Set the fourth derivatives $q_{xxxy}=d\ne0$ and $q_{xyyy}=0$; the other fourth derivatives can be left arbitrary. To prescribe these data, add the difference of the corresponding Taylor polynomials with the existing Taylor jets, multiplied by a smooth cutoff equal to one near the origin and supported in a disk of radius $\ell$. For fixed coefficients the $C^2$ cost of the cubic and quartic corrections is $O(\ell)$ and $O(\ell^2)$ respectively. For a quadratic change of size $\beta$ it is $O(|\beta|)$ independently of $\ell$. Thus these changes and the preliminary smoothing fit any prescribed $C^2$ tolerance. The final patch is smooth near the marked point.

For a graph, $K=(q_{xx}q_{yy}-q_{xy}^2)/(1+|\nabla q|^2)^2$. At the marked point the inverse metric is the identity and its first derivatives vanish. The first derivatives of the denominator vanish and its mixed second derivative vanishes since the Hessian is diagonal. The selected cubic terms kill the quadratic-in-third-derivative terms in $K_{xy}$. Thus
\[
 K_x=bc,\qquad K_y=0,\qquad K_{xy}=bd,\qquad
 (dK\wedge d|\nabla K|^2)_{xy}=2K_x^2 K_{xy}=2b^3c^2d\ne0 .
\]
Denote the changed initial embedding by $\widetilde X$. The [finite intrinsic symmetry theorem](finite-intrinsic-symmetry-makes-nonzero-material-motion-an-unmarked-shape-change.md) gives finiteness of the isometry group of $\widetilde X^*e$. It requires smoothness only on the marked patch and applies to a $C^2$ closed embedding elsewhere. No uniqueness of a maximum or identification of several marked points is required.

## The same new metric at all times

Set $Y_t=A_t\widetilde X$ on $U$ and $Y_t=X_t$ off the support disk. In their common open collar the definitions agree, including all material derivatives available there. The whole family is continuous in $C^2$. It induces exactly $g'=\widetilde X^*e$ at every time: off the disk both metrics are the original $g$, and on $U$ the new map is one Euclidean motion of the new initial patch. Angular coordinates outside the moving region, when used to construct the original family, require no change in this argument.

The uniform $C^2$ change can be made arbitrarily small because each $A_t$ has orthogonal linear part. The spatial displacement of every labelled point is at most $\eta=\|\widetilde X-X_0\|_\infty$. The triangle inequality before and after an arbitrary rigid registration gives
\[
 |\delta_{\rm mat}(Y)-\delta_{\rm mat}(X)|\le2\eta,\qquad
 |D'-D|\le2\eta .
\]
These bounds also apply when a material witness is inside the modified disk. If a certificate uses finitely many labels one may instead choose the support away from those labels at the times in the certificate.

For completeness the reach bound is stable at this regularity. Choose $\rho$ strictly between $0.1D$ and $\inf_t\operatorname{reach}(X_t(M))$. For all sufficiently small uniform $C^2$ changes the maps remain embeddings and their images have reach at least $\rho$. For embedding, otherwise a sequence of times has a convergent subsequence and the corresponding perturbed maps converge in $C^1$ to a compact embedding. Uniform local graph charts separate nearby pairs and compact separation handles all remaining pairs. For the reach assertion, choose $\rho_1>\rho$ below the original infimum. A failing sequence would give embedded maps $Z_j\to X_{t_*}$ in $C^2$ and distinct labels $p_j,q_j$ with
\[
 \frac{2|\nu_j(p_j)\cdot(Z_j(q_j)-Z_j(p_j))|}
 {|Z_j(q_j)-Z_j(p_j)|^2} > 1/\rho .
\]
For distinct limiting labels, passage to the limit gives an upper bound $1/\rho_1$ by the tangent-ball characterization for $X_{t_*}$. For coalescing labels take a convergent subsequence of unit coordinate directions in one chart. Taylor's formula with uniformly converging second derivatives makes the quotient tend to the absolute normal curvature of $X_{t_*}$ in that direction. This too is at most $1/\rho_1$, by the same tangent-ball inequality on approaching pairs. Both alternatives are contradictory. A further reduction of the perturbation keeps $\rho>0.1D'$ and $\delta_{\rm mat}(Y)>0.3D'$. [Federer, *Curvature Measures*, Theorem 4.18](https://doi.org/10.1090/S0002-9947-1959-0110078-1)

Finally $Y_t$ is a continuous path of exact isometric embeddings of a metric with finite intrinsic isometry group. If all its images were congruent, its rigidly registered parameterized maps would take values in the finite collection $[\widetilde X\circ\sigma]$ for $\sigma\in\operatorname{Isom}(M,g')$, forcing $\delta_{\rm mat}(Y)=0$. Hence $\delta_{\rm E}(Y)>0$.

This removes the second rigid trajectory and the independent image-registration construction from this sufficient route. It assumes the original **whole** same-metric family with strict geometric margins. In particular it can be used after a static wide-waist completion with exact material circle symmetry and one physical circular sector of sufficient travel. A completed geometric carrier with a pre-existing fixed-metric defect still has that defect to solve. [Wide-waist input](R938-a-wider-smooth-waist-keeps-the-macroscopic-axis-gap-and-controls-its-high-angular-modes.md) · [Global completion criteria](../GAPS.md)
