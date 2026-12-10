# The angular rotation field of a positive radial disk has a convex-hull constraint

Take the disk in the [supported single-sheet setting](R940-the-true-beta-rim-forces-global-support-and-uniqueness-of-a-common-positive-filling-and-both-material-mirrors.md), with inward material arclength $s$ from the mouth, metric $ds^2+C(s)^2d\phi^2$, material period $2\pi$, and $K>0$ off the mouth. Use the outward sign $S=dN$, and frame $T=X_\phi/C,V=X_s,N=T\times V$, shape entries $k,m,n$. Assume $C^2$ position and metric, a regular pole and the actual circle action smooth there. The parabolic boundary may have a continuous second jet only. Define the spatial field
$$
 \omega=C(kV-mT)-C'N.
$$
Then on any compact subdomain of the disk (including one reaching the mouth) the range of $\omega$ is contained in the closed convex hull of its boundary values. This assertion is for the whole vector in space, with no sign restriction on the vertical normal.

Indeed $dX_\phi=\omega\times dX$ by the moving-frame equations. Thus $\omega$ is continuous through the pole with value $N_{\rm pole}$. The identity $d\omega\times dX=0$ in alternating differential notation holds weakly, by commuting derivatives. In local coordinates the two normal components of $d\omega$ vanish and its tangential trace in position coordinates is zero. All these identities can be tested against $C^1$ functions: derivatives of the continuous field act by one integration by parts.

## Interior regularity needed for the maximum principle

Use a local Gauss chart $N=p/|p|$, $p=(x,y,1)$ after rotating the frame. Let $H=p\cdot X$, $h=p\cdot\omega$. Then $X_1=H_x,X_2=H_y$, $\omega_1=h_x,\omega_2=h_y,\omega_3=h-xh_x-yh_y$ since $p\cdot d\omega=0$. The inverse normal chart is $C^1$ and $H\in C^2$, $D^2 H$ positive definite. One can obtain the trace equation directly by taking the third component of $d\omega\times dX=0$ in this chart: the curl of $h_x\,dH_y-h_y\,dH_x$ vanishes. Equivalently
$$
  \operatorname{div}(A\nabla h)=0,\qquad A=\operatorname{cof}D^2H.
$$
The weak curl identity is invariant under the $C^1$ chart change by pullback of the exact differential $dX_\phi$. No multiplication of a second distributional derivative by a merely continuous coefficient is required.

Here $h$ is locally $W^{2,2}$. To see this, make a constant linear change setting $A=I$ at one point, up to a scalar. On a sufficiently small square the Frobenius norm of $I-A$ is below $1/2$. The columns are divergence free. For a smooth compact cutoff $\eta$, $u=\eta h$ has $\operatorname{div}(A\nabla u)=F=2\nabla\eta\cdot A\nabla h+h A:D^2\eta\in L^2$. Solve
$\Delta v=F+(I-A):D^2v$ with zero boundary by contraction in the Hessian norm: the zero-Dirichlet Poisson inverse on a square has $\|D^2v\|_2=\|\Delta v\|_2$ by the sine series. The resulting $W^{2,2}$ solution is a weak divergence-form solution by approximation and the divergence-free identity. Energy uniqueness identifies $v=u$.

Fix a unit $e$. Away from $N=\pm e$ choose the first Cartesian axis $e$ and the third axis orthogonal to it, with positive normal component. Then $u=\omega\cdot e=h_x$ satisfies
$$
 \partial_x[(A_{11}u_x+2A_{12}u_y)/A_{22}]+\partial_y u_y=0 .
$$
Indeed the first flux is $-h_{yy}$; the second is $h_{xy}$. The symmetric part of this coefficient matrix is $A/A_{22}$ and the full matrix is bounded on smaller charts. The interior strong maximum principle for continuous weak solutions of uniformly elliptic divergence-form equations gives the component test there.

At the exceptional normal choose instead that normal for the third axis, so the component up to sign is $h-xh_x-yh_y$. Subtract the affine first jet from $h$ at zero. A local maximum implies $h-\rho h_\rho\le0$ and hence $h/\rho$ is nondecreasing on every ray from zero. Thus $h\ge0$ nearby, with equality at the center; the same maximum principle for $h$ makes it identically zero there. Local minima follow by negation. The set attaining an interior global extreme is therefore open as well as closed. This proves the hull test by separation.

## A crossing order at the maximum circumference

Assume both vertical mirrors act with the standard material labels on the disk and the pole normal is north. On the $x>0$ side assume $\omega_x\le0$ on the mouth, not identically zero there; on the $y>0$ side assume $\omega_y\ge0$, also nontrivial. These are tests on the physical mouth alone. On each dividing mirror the corresponding component vanishes by symmetry (both the angular differentiation and the orientation change sign). The strict interior conclusions apply to each open half-disk.

Denote the latitudes along the positive mirror radii by $\beta_x,\beta_y$. The normal is $e_i\cos\beta_i+e_3\sin\beta_i$, the unit inward tangent its latitude derivative, and $\beta_i'=n_i>0$. In particular
$$
 C k_x\tan\beta_x>-C'> C k_y\tan\beta_y .
$$
At $C'=0$, which occurs exactly once if $C'(0)>0$ by strict concavity and regularity of the pole, $\beta_x>0>\beta_y$. Starting with both negative, the $x$ mirror therefore crosses first, then comes the unique longest orbit, then the $y$ mirror crosses. At the pole taking first tangential limits yields the non-strict order $n_x(\mathrm{pole})\le n_y(\mathrm{pole})$: indeed $\cos\beta_i\sim n_i(\mathrm{pole})(s_*-s)$ and $k_x(\mathrm{pole})=n_y(\mathrm{pole})$.

For the [4.24 input](R940-the-new-424-noncircular-shoulder-closes-to-a-thick-moving-sphere-with-equal-mirror-lengths-by-weighted-flow.md), a separate 3072-angle development has $\omega_z$ about $3.04743,.25232$ at the two mirrors. The $x$ component at the long tip is only about $-1.055\,10^{-6}$. The component signs on the finite trace are compatible, but this small value does **not** give a rigorous one-sided whole-rim bound. The crossing assertion above is conditional. Nothing in the maximum principle prescribes the boundary signs for a general shoulder.

## The entire quarter of every interior parallel

The same signs imply more. The material first quadrant has $N_x,N_y>0$ by the one-sheet Gauss map and mirror correspondence. There
$$
 \partial_\phi N_3=(\omega\times N)_3=\omega_x N_y-\omega_y N_x<0.
$$
Consequently on every interior circle the maximum and minimum normal latitudes occur at the two stated mirrors. No principal curvature derivatives enter. Also, for the polar orthonormal frame,
$$
 k\,\partial_\phi X_3+C m\,\partial_s X_3<0 .
$$
This is an inequality on the same material positions that have to realize all three Gram coefficients.
