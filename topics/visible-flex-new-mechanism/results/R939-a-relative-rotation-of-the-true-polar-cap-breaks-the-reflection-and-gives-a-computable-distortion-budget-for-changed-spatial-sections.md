# A relative polar rotation changes the actual bridge and quantifies the loss of its reflection isometry

Let a polar sphere have two original vertical reflection planes and a horizontal waist reflection. In the upper half write the true position as $(X_h,z)$. At the five area-shaped inputs the lower native ring is $s=.045$, the waist lies at zero height and each upper hard disk has the same spherical intrinsic metric of radius $S=1.49$ with cut $\alpha=.723$. The disk shape has $h=.944+.056t$ and the pole height is $H=1.771+.025t$. The material labels on both hard circles rotate by $\pi t/2$ relative to their two original world mirrors. The [moving-reflection restriction](R939-moving-spatial-reflections-force-a-circle-of-intrinsic-isometries-and-test-the-initial-nonrotational-metric-on-both-hard-circles.md) applies while the whole spatial sphere has that reflection. Here one can move an entire cap through a separately chosen angle.

Choose functions $L(z)$, $w(z)$ and $\theta(z)$. The first is a positive definite real horizontal matrix, $1+w'>0$, and all three functions are smooth. Below $z=.061$, set $L=I,w=\theta=0$, with the first equality understood as $L=I$ and the latter two as scalar equalities. Above $z=1.035$, set $L=I,w=0,\theta=\gamma$. The upper map is
$$
 (X_h,z)\longmapsto (R_{\theta(z)}L(z)X_h,\ z+w(z)). \tag{1}
$$
Reflect the construction in the waist to define its lower half. The coordinate $z+w(z)$ has a single-valued inverse and each horizontal linear map is invertible. Thus (1) extends to a diffeomorphism of space. Strict convexity of each horizontal section and its horizontal half-turn are preserved. The original upper hard shoulder has $z\le s=.045$. On its hard polar disk the standard disk coordinates satisfy $|v|\le\alpha$ and $|\varphi|\le\alpha/h$ in the spindle chart. The height is $H-Sh+Sh\cos v\cos\varphi$. The uniform lower bound $1.771-1.49(1-\cos(.723)\cos(.723/.944))>1.07$ leaves a hard open collar at the upper end of (1). All material derivatives there are rigidly rotated. The waist remains pointwise fixed by (1).

A vertical mirror preserving the entire image must preserve its equatorial section. In the stated centered waist the distinct principal width directions restrict the candidate planes to the two original ones. More explicitly, an even, $\pi$-periodic horizontal support with nonzero second Fourier coefficient allows only these two reflection axes, by transformation of that coefficient. The initial relieved waist has distinct terms in that coefficient, as follows directly by integrating its squared angular window or by the original monotonicity of the first-quadrant density. Its shifted average at time $t$ multiplies the coefficient by $\cos(.66t)>0$. For $0<t<1$ the highest point is the original nonumbilic spindle pole, now rotated through $\gamma$. Its two distinct principal lines prescribe both candidate vertical planes there. If $\gamma\notin(\pi/2)\mathbb Z$, the two requirements are inconsistent. This argument uses an unchanged horizontal height axis and unique top pole. At the terminal round cap, the nonumbilic-pole argument ceases to apply. The produced motion still contains intermediate times with genuine loss of the two reflection planes.

## Actual derivatives and the area cost of a pure twist

Write $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, $v=\theta'$, $a_i=z_i$, $a_{ij}=z_{ij}$. The following matrices are the first two height derivatives of $R_\theta L$, expressed in the rotating output frame:
$$
 B=L,\quad C=L'+vJL,\quad D=L''+2vJL'+v'JL-v^2L.
$$
The true horizontal components of the new material jets, in this frame, are
$$
 Y_h=BX_h,\qquad Y_{i,h}=BX_{i,h}+a_iCX_h,\quad
 Y_{ij,h}=BX_{ij,h}+C(a_iX_{j,h}+a_jX_{i,h}+a_{ij}X_h)+a_i a_jDX_h. \tag{2}
$$
The corresponding vertical components are $z+w$, $(1+w')a_i$ and $(1+w')a_{ij}+w''a_i a_j$. Consequently the first form and principal curvatures at one material point only use $v,v'$ and the two-jet of $L,w$. A distance involving points at different heights uses the actual rotations in (1).

If $L=I,w=0$, let $b_i=\langle JX_h,X_{i,h}\rangle$. Then exactly
$$
 I_v=I+v(ab^T+ba^T)+|X_h|^2v^2aa^T. \tag{3}
$$
In old physical height and position angle $(z,\beta)$ suppose $X_h=R(z,\beta)e_\beta$. At fixed $z$ the twisted area integrand is
$$
 \sqrt{R^2[1+(R_z-vR_\beta)^2]+R_\beta^2}.
$$
Its derivative at $v=0$ integrates to zero over an original mirror-symmetric section since $R_\beta$ reverses sign and $R,R_z$ agree at the reflected point. Its second derivative is
$$
 \frac{R^2R_\beta^2(R^2+R_\beta^2)}
 {[R^2(1+(R_z-vR_\beta)^2)+R_\beta^2]^{3/2}} .
$$
A pure twist therefore increases the area wherever its nonzero speed meets noncircular sections on a set of positive measure. A subsequent full-area match requires an additional spatial adjustment. The independently adjustable symmetric matrix $L$ and vertical field $w$ in (1) provide such directions. If $B_5$ are clamped degree-five radial splines, vanishing the first and last three coefficients makes value and two derivatives vanish at the finite endpoints. A positive lower eigenvalue at each control matrix and a positive lower bound on each derivative control of $z+w$ certify global injectivity, including time interpolation by nonnegative weights.

## The distortion still carried by the old reflection

Let $S$ be either old horizontal mirror matrix, with the spatial map $(X_h,z)\mapsto(SX_h,z)$. Real deformation transports the old reflection to a genuine boundary-preserving diffeomorphism of the new annulus, $\sigma=\Phi S\Phi^{-1}$. It keeps the marked boundary action and can have nontrivial distortion. In old material coordinates $S^*I_\Phi$ is the true first form of (1) with data $(SLS,-\theta,w)$: postcompose $\Phi S$ by the constant orthogonal matrix $S$ to see this equality. This computation uses the old copy of the same material point in both tensors, with the tangent transformed by the old exact symmetry. It needs no inverse of the final two material maps.

Let $K_\sigma=\operatorname{ess\,sup}\sqrt{\lambda_{\max}/\lambda_{\min}}$ for this relative pair of metrics. Dirichlet energies on the new two-dimensional annulus change by a factor in $[1/K_\sigma,K_\sigma]$ under $\sigma$. Suppose its registered metric $I_t$ obeys $(1-\epsilon)I_0\le I_t\le(1+\epsilon)I_0$, where the initial metric is fixed and has its exact original mirror $\sigma_0$. Dimension two bounds the energies of $I_t$ and $I_0$ in either direction by $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$. A boundary datum $f$ and its hard rotation $f_\delta$ induced by $\sigma\sigma_0$ must therefore obey
$$
   \mathcal D_{I_0}(f_\delta)\le k^2K_\sigma\,\mathcal D_{I_0}(f). \tag{4}
$$
To prove (4), transfer an admissible competitor to $I_t$, compose with $\sigma$, transfer it back to $I_0$ and use the initial exact mirror. Taking the Dirichlet infimum gives the inequality. The reverse boundary action gives the reciprocal inequality. This estimate holds under every interior registration that fixes the given hard labels. When both initial and later frames are compared only to an independent common $g$, comparison through $g$ gives $k^4K_\sigma$ for the ratio on $I_0$. A measured positive distortion supplies an allowance in (4). A lower bound on a boundary-energy ratio together with an upper bound on $K_\sigma$ is necessary for an exclusion. Continuum claims require corresponding integral and global distortion enclosures.

The [physical six-jet implementation](../scripts/r939_apply_a_genuine_height_dependent_rotation_and_linear_horizontal_deformation_to_the_registered_spindle_sphere_with_all_cartesian_derivatives.py) acts after composing the saved material registrations. Initial diameter, ordered normal balls, macro displacement and the full common tensor are tested on the changed object. The construction of the ambient map alone gives no curvature bound for the free bridge.
