# One common conformal class on the entire actual motion and the exact scalar comparison cost

**Proved.** The [66-chord closed motion](./R940-the-full-thick-sphere-at-2095-ppm-on-sixty-six-physical-time-intervals.md) has a new material registration on one round sphere in which the first forms all belong to a single conformal class. It preserves initial diameter, the tube, and the two simultaneous displacement bounds at the [late mesh time](./R940-simultaneous-displacements-on-an-entire-final-interval-and-three-meshes-for-the-66-chord-motion.md). One linear scalar Poisson problem with prescribed poles per time, followed by a conjugate integral, gives this registration. We give the exact remaining metric error on the full continuum by two scalar formulas. The second also optimizes over a family of **physical** time-dependent dilations preserving the geometry. A scalar level over the ellipsoidal directions can now be varied to change the shape itself without solving a separate material alignment problem.

These are new maps of the material sphere. No previous numerical Gram tolerance or previous triangulated label correspondence is assumed for them. Exact constancy of the scalar multiplier, or its approximation at fixed data down to solver tolerance, is still needed.

## Coordinates from a single scalar solve

Take a $C^{2,\alpha}$ embedded sphere $Y$ with the three coordinate mirrors on material and world, with the signed axes labeled compatibly, and $G=Y^* e$. The maps of the cited continuous motion have this regularity, for example at $\alpha=1/2$, by the [regularity and cylinder calculation](./R940-an-ellipsoidal-level-replaces-the-failed-star-coordinate-on-all-the-real-cylindrical-disk-families.md). Denote the positive and negative third axis labels by $P_+,P_-$. Use the nonpositive Laplacian and solve
$$
       -\Delta_G U=2\pi(\delta_{P_+}-\delta_{P_-}),\qquad
                           \int U\,dA_G=0.                      \tag{1}
$$
The deltas use the metric area convention. In local isothermal coordinates the singular parts are $-\log|z|$ at $P_+$ and $\log|z|$ at $P_-$. To construct the solution, cut off these logarithms in disjoint charts. The remaining zero-integral source is supported off the singularities and the ordinary mean-zero Poisson inverse completes (1). Local isothermal coordinates of class $C^{2,\alpha}$ suffice: these are obtained by solving the local harmonic equation with linear boundary data on a sufficiently small disk in coordinates normalized at its center and adjoining the harmonic conjugate. After rescaling the disks the metrics approach the constant one in $C^{1,\alpha}$, so the interior gradients of the harmonic functions approach the chosen nonzero coordinate covector. The conjugate is integrated in a simply connected subdisk.

On the punctured sphere use $d\theta=-*_G dU$ with the orientation such that the polar angle increases from the first to the second positive axis around $P_+$. Set $\theta=0$ at the first positive axis label. The period around $P_+$ is $2\pi$ by the stated logarithm, and all periods are multiples of that one. The map with complex coordinate
$$
                         \zeta=\exp(-U+i\theta)
$$
is holomorphic, extending with a simple zero and a simple pole respectively, because each remaining local harmonic function has a regular conjugate. Its degree is one by the single simple pole, so it is a conformal diffeomorphism. Explicitly a regular value has one preimage counted with positive multiplicity, and the local multiplicity at any branch point would exceed one. In unit sphere coordinates this map $n_G$ is
$$
              (\operatorname{sech} U\cos\theta,\ 
               \operatorname{sech} U\sin\theta,\ \tanh U).
$$
The third mirror negates $U$ and the other two preserve it by uniqueness. The third preserves $\theta$, the second negates it, and the first sends it to $\pi-\theta$ modulo $2\pi$. For the last assertion, the induced reflection in the round coordinates fixes the two poles and is distinct from the second reflection. Their product is a nonidentity order-two rotation about the third axis, so they have perpendicular fixed circles. The orientation and the chosen first axis fix the positive second axis as well. Hence all six axis labels and their signs are preserved.

Continuous dependence for a path of inputs in $C^{2,\alpha}$ follows by the same construction, for instance in $C^{2,\beta}$ with $0<\beta<\alpha$. Locally in time use common small coordinate neighborhoods, construct the harmonic coordinates with the same boundary data, and normalize their conjugates at the centers. Interior elliptic estimates and invertibility of the Dirichlet and mean-zero Poisson problems give continuous dependence of the regular parts in $C^{2,\beta}$. The singular logarithms are combined with their conjugates by the displayed exponential, so these same charts give continuity across both poles. Constants of angular integration are taken along fixed paths off the poles, and choices agree after exponentiation. Inversion of the diffeomorphisms gives continuity in spatial $C^2$.

## Actual geometry of the new registration

Put $X_t=Y_t\circ n_{G_t}^{-1}$ on the **same unit sphere** at all times. In the normalizations above,
$$
       X_t^*e=e^{2w_t}\sigma,\qquad
     w_t\circ n_{G_t}=\log\cosh U_t-\log|\nabla_{G_t} U_t| .
                                                               \tag{2}
$$
This is immediate from $\sigma=\operatorname{sech}^2 U\,(dU^2+d\theta^2)$ and the orthogonality and equal lengths of the two covectors in $G$. Use the regular chart limits at the poles.

For the 66-chord input put $t_*=8639/8640$. The physical images and their reach are unchanged. At this time the first axis half-chord difference is bounded below by
$$
  1.40535794625-.50726621386
           -(.52448296165-.50726621385)/40 > .8976613 .
$$
The two endpoints of this chord are fixed material labels by the normalization. Thus either sign of rigid alignment has marked distance above $.3004181D_0$ using $D_0<2.98804$. The volume and tube proof at the very same time gives $\delta_E>.00003088D_0$ because it depends only on the two images. This gives one common conformal class with all these geometry tests. It also applies to the axes and image tests of the finite control families separately.

## Exact scalar costs, allowing a physical change of scale

Equation (2) computes the time-dependent scalar in the ellipsoidal chart with the one fixed class $\sigma$. In particular there is no additional class continuation hypothesis for this choice of the **levels**: they are $X_t^t T X_t/2$ in the new coordinates. For a given time-dependent logarithmic dilation $a(t)$ set
$$
 c(t,s)=\max_{z\in\mathbb S^2}(w_t(z)-w_s(z)),\qquad
 d(a)=\max_{t,s}\{a(t)-a(s)+c(t,s)\}.
$$
The exact best relative spectral error on $e^{a(t)}X_t$ against a static tensor is $\tanh d(a)$ by the pointwise optimum of the one-multiplier result. One can alternatively compute each $w_t$ up to its mean by convolving the signed measure $(K_{X_t}\,dA_{X_t}-dA_\sigma)$ with
$$
                   -\frac1{4\pi}\log(1-z\cdot y)
$$
on this material sphere, then fixing the scale by area. Indeed the curvature change under the conformal factor gives the negative Laplacian of $w_t$ as that measure. The kernel has negative Laplacian equal to a unit point mass minus the round mean density by direct differentiation and its logarithmic pole. These formulas also apply distributionally by smoothing.

For arbitrary continuous finite bounds $L\le a\le U$, the minimum possible $d(a)$ equals
$$
 D_*=\sup_{k\ge1,\ t_0,\ldots,t_k}
 \frac{L(t_0)-U(t_k)+\sum_{j=0}^{k-1}c(t_j,t_{j+1})}{k}.       \tag{3}
$$
The formula includes coincident times, so $D_*\ge0$. Necessity follows by summing $a(t_{j+1})\ge a(t_j)+c(t_j,t_{j+1})-d(a)$. To attain it, take $a(s)$ to be the supremum of
$$
        L(t_0)+\sum_{j<k}\big(c(t_j,t_{j+1})-D_*\big)
$$
over all finite paths ending at $s$, including the zero-step value $L(s)$. It lies between the bounds by (3), is continuous by the uniform modulus in the final argument and the modulus of $L$, and appending one edge gives the required inequality. Thus every continuous choice of the physical images, including nonuniform ellipsoidal deformation, can have all its permitted scales optimized at once. For the 66-chord registration, lower and upper bounds that are zero at $0,t_*$ and with $L\ge-.00015$ preserve the initial diameter, the two late displacements, and reach at least $.1D_0$ since $.29887\exp(-.00015)>.298804$.

## A necessary physical change and an explicit one on all first-half intervals

The original first chord already gives a nonzero lower bound for $d(0)$ for the new registration, irrespective of the efficiency of the angular solver. In the **old** parameter take a quarter of the waist between the first two positive horizontal axes, with initial arclength parameter $s$ of total length $l=1.0477\pi/2<1.646$. At the first two time nodes $0,1/216$ denote the derivatives there by $A,B$. The first speed is one by construction, and the original estimate against the center with its identical constant waist speed gives $||B|-1|<.00105$. The integrated vector $B-A$ has norm greater than $.0224$ by the four axis coordinates in the 66-chord calculation: the coordinate changes have magnitudes greater than $.01441$ and $.01721$. With $M=(A+B)/2$, the difference of squared speeds gives
$$
 \frac{1+|B|}{2}-|M|
  =\frac{|A-B|^2-(1-|B|)^2}{4((1+|B|)/2+|M|)} .
$$
By Cauchy–Schwarz the quarter lengths at these times and their physical midpoint satisfy
$$
  \frac{(l_0+l_1)/2-l_{\rm mid}}{l}
        \ \ge\ \frac{(.0224/1.646)^2-.00105^2}{8.005}
        \ >\ .000022 .
$$
All three are lengths of the same material arc also in the **new** registration since the mirrors and signs are fixed. The longer endpoint divided by the midpoint length exceeds $1+.0000219$ since $l_{\rm mid}\le1.00105l$. The pointwise conformal factor ratio must be at least that large somewhere. In particular the optimal unchanged-scale error exceeds $21$ ppm. This conclusion uses an actual arc integral, and only concerns that fixed movie with the waist arc preserved.

Here is a change of images preserving all the indicated geometry while canceling this type of interior loss. On each of the first 33 affine segments let $l_i,l_{i+1}$ be the two actual quarter lengths and $l(t)$ the actual intermediate one. Multiply the physical map on that interval by
$$
        \frac{(1-\lambda)l_i+\lambda l_{i+1}}{l(t)}
$$
with $\lambda$ its affine time fraction. This factor is continuous and at least one by the triangle inequality applied to the old material derivatives, and exactly one at every node. Leave the second half unchanged. The new shape has exactly the linearly interpolated quarter length on every corrected interval, including the first, with unchanged late witnesses and no decrease in reach. In (2) this adds precisely the logarithm of that factor without changing the direction registration. The ratio is bounded by $\sqrt{1.002095/.997905}$ by the old whole-domain length estimates. Endpoint lengths may still differ, and the other directions and pointwise changes must be paid for in the same scalar cost. An exact or refining solution of that full cost is not claimed.