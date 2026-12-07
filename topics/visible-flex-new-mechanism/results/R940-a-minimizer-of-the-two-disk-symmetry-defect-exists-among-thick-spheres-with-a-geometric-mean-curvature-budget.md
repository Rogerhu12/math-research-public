# A compact shape problem for an exact registered sphere without first prescribing the radial metric

Fix the literal flat cylindrical waist with its original curve, world placement, period, and open seat. Consider smooth embedded bare spheres $\Sigma_j$ containing the whole protected cylinder as the same open surface there, with the same normal orientation and material arclength on the equator. The free physical shape can change at every step. Suppose there are constants $d,r,C>0$ and $p>2$ such that
$$
 \operatorname{diam}\Sigma_j\le d,\qquad \operatorname{reach}\Sigma_j\ge r,\qquad
 \int_{\Sigma_j}\bigl(|H_j|^p+|\nabla_{\Sigma_j}H_j|^p\bigr)\,dA_j\le C .
$$
Here $H_j$ is half the trace of the shape operator. These are physical continuum bounds. Assume the diameter and tube constants satisfy the protected-cylinder panel conditions with strict margin for the final motion; for example the previous installation proof also needs $2r>b$ and $\min\{r,.943\}>d/10$ in its own units.

On the two disks cut by the true waist, form the nonnegative shape functional
$$
 \mathcal J(\Sigma)=\sum_{\pm}\left(E_\pm-\pi+
 \sum_{\substack{a,b\ge0\\a\ne b}}4^{-(a+b)}|M_{ab,\pm}|^2\right).
$$
The two energies use the true harmonic extension of the fixed boundary value $e^{2\pi i s/P}$, and the moments use its image with the whole physical area measure. If $\mathcal J(\Sigma_j)\to0$, there exists a single embedded $C^{2,\alpha}$ carrier with the exact registered circle action, with $\alpha=1-2/p$. In particular one can fix its actual metric and run the panel on that carrier. Approximate radial coordinates and approximate identifications between consecutive input metrics are not hypotheses. [Definitions, full zero criterion and one-ppm necessary bounds](R940-two-harmonic-disks-and-their-area-moments-characterize-a-whole-sphere-with-the-registered-circle-action.md) · [Tube of the full moving panel and both endpoint requirements](R940-the-moving-panel-retains-its-normal-tube-at-smaller-radii-and-its-removed-volume-detects-unmarked-change.md)

### Geometric compactness in physical space

The fixed seat and the diameter bound put the enclosed regions in a common bounded ball. Bare reach at least $r$ gives interior and exterior rolling open balls of radius $r$. The uniform-ball compactness theorem supplies a Hausdorff-convergent subsequence of the boundaries whose limit has the same rolling ball property. At each point of the limit a common fixed frame represents each sufficiently late surface in a full cylinder as one graph with uniform gradient and Lipschitz-gradient bounds. The graph convergence is strong in $C^{1,\gamma}$ for every $\gamma<1$ on smaller charts. The graphs cover the limiting surface, which is connected as a Hausdorff limit of connected compact sets. The original open waist remains present. [J. Dalphin, *Uniform ball property and existence of optimal shapes for a wide class of geometric functionals* (2018), Proposition 3.2 and Theorem 3.3](https://doi.org/10.4171/IFB/401)

In such a fixed chart write the graphs as $f_j(x)$ over a planar disk. The uniformly bounded slopes give uniform equivalence of the Euclidean and induced metric matrices and measures. Thus $H_j(x,f_j(x))$ is bounded in ordinary $W^{1,p}$ on that disk. Morrey's inequality gives a uniform $C^{0,\alpha}$ bound on smaller disks. Up to a consistently chosen local sign, the graph equation for half mean curvature is
$$
 a_j^{mn}\,\partial_{mn} f_j=2H_j,\qquad
 a_j=\frac{I}{\sqrt{1+|\nabla f_j|^2}}-
 \frac{\nabla f_j\otimes\nabla f_j}{(1+|\nabla f_j|^2)^{3/2}} .
$$
The slope and Lipschitz-gradient bounds make the coefficients uniformly elliptic and uniformly Lipschitz. Interior Schauder estimates now give a uniform $C^{2,\alpha}$ bound on the graphs. A finite covering and extraction yield a $C^{2,\alpha}$ limiting surface $\Sigma_*$ and local strong $C^{2,\beta}$ convergence for every $\beta<\alpha$. The rolling-ball compactness theorem retains reach at least $r$ for this boundary; the diameter bound passes by Hausdorff convergence.

In a small fixed tube of $\Sigma_*$, its normal projection from $\Sigma_j$ is a local diffeomorphism for large $j$ by the $C^1$ convergence. It is a surjective finite covering by compactness and connectedness. Its fiber over an interior point of the fixed waist consists of one point: the distance of each preimage to this point tends uniformly to zero, and the full local graph there is the same original cylinder. The covering has degree one. In particular the limit is a sphere and the inverse identifications preserve the equator and the two disk labels. On the static limiting sphere pull back the induced metrics by these identifications. They converge uniformly to its induced metric $h_*$, including the area densities. This claim uses only $C^1$ control of the identifications. It does not require different raw meshes to have the same original coordinates.

### Continuity of the two Dirichlet problems

Use these identifications on one limiting disk. The energy forms $a_j$ of its two real components are uniformly elliptic and converge in coefficient norm to $a_*$. Their harmonic solutions $U_j$ and $U_*$ have the same fixed boundary trace. For $w_j=U_j-U_*$, in $H^1_0$,
$$
 a_j(w_j,w_j)=(a_*-a_j)(U_*,w_j).
$$
Consequently $U_j\to U_*$ strongly in $H^1$, and $E_j\to E_*$. Since the maps are disk-valued, each fixed polynomial of them converges in $L^2$. The area densities converge uniformly and the areas stay positive. Thus every normalized moment tends to its moment on $\Sigma_*$. The geometric series has a uniform summable tail. This proves continuity of $\mathcal J$; alternatively, nonnegativity and convergence one moment at a time suffice if the limit sought is zero.

The two disk equalities on $\Sigma_*$ now give an actual isometric circle action. Its harmonic coordinates are $C^{2,\alpha}$, with nonsingular derivatives in the interior and at the equator, and give the prescribed exact formula on the genuine flat waist. The group acts continuously in the $C^2$ topology. The old rigid panel can therefore be installed on one fixed metric, with its initial diameter, continuous tube, material excursion and unmarked image test governed by the separate transfer theorem. No sequence of different smooth approximate solutions replaces this exact limiting $C^2$ identity.

Equivalently, one may minimize $\mathcal J$ on the compact closure of any nonempty family of the stated physically admissible shapes. Continuity gives an attained minimum. The fixed collar and geometric inequalities hold at the minimizing shape. The curvature budget itself is lower semicontinuous in the graph limit: after extracting in $W^{1,p}$ on each chart the weak limit is the actual mean curvature identified by the $C^2$ convergence, and a finite partition of unity with the convergent metrics and area elements preserves the lower bound for its integral. The decisive missing construction is an upper bound driving this attained minimum to zero. The existing eight finite-basis steps measured a different full Gram residual. They give neither these vanishing harmonic quantities nor a uniform physical curvature-gradient bound across refinements. Numerical samples, approximate plots and finite angular truncations do not establish the needed continuum hypotheses.
