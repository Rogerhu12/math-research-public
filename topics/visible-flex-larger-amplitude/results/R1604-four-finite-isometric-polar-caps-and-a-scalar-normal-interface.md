# R1604. Four finite isometric polar-cap families and one scalar interface on the thick dihedral sphere

**Status: proved.** For the exact material sphere of [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md), the complete north disks $x\ge X$, $X=3,3.25,3.5,4$, each admit a continuous family of embedded realizations of the **unchanged full initial metric**. The family starts at the actual initial cap and ends with the adjacent material reflection realized in space. The largest material disk has horizontal coordinate radius $r(3)>1.2103587$, with all interior points and the pole included. On each true cap the entire boundary normal derivative lies between two explicit functions at every angle and every parameter. The largest pointwise width of this interval is below $.051593$ for $X=3$ and below $.013715$ for $X=4$. Reflection supplies the other pole. At an interface with a regular positively projected isometric development from the waist, the remaining boundary test is one scalar normal derivative after the common height trace has been fixed.

These four large cap families have a classical isometric-embedding proof independent of the approximate cap position fits. A new quantitative curvature or normal-tube bound for their interpolating solutions does not follow from the Dirichlet theorem. The [whole thick movie](R1600-supplement-a-whole-thick-motion-with-an-exact-finite-dihedral-waist-belt.md) retains its separately proved exact waist belt and two smaller exact polar disks. Joining across the intervening material with full metric, tube and fixed-input refinement remains open.

## Two true heights and the complete boundary data

Use the north polar chart $y=(r\cos q,r\sin q)$ and all physical functions and rational coefficients of R1600. In each of the four disks the coordinate $r=1/G(x)$ is strictly decreasing towards the pole. Write
$$
 H=-z(x),\qquad D=-b(x)\cos 2q,\qquad
 \mathcal Q(w)=\det_g\nabla_g^2 w+K_g|dw|_g^2 .
$$
Height sign is opposite the upward spatial coordinate. A regular vertically projected isometric graph with this convex height satisfies $\mathcal Q(w)=K_g$. Conversely, that equation and $|dw|_g<1$ make $g-dw^2$ positive and flat, so its normalized planar development $U$ gives a local isometric immersion $(U,-w)$.

The two heights $H+eD$ and $H-eD$ are actual isometric caps for the same $g$, by the exact metric identity of R1600. Both are strictly convex functions on these disks: the directed bounds below give positive Gaussian curvature, positive upward normal and negative second form of the initial cap, and the opposite branch follows by its quarter material rotation. Thus $\nabla^2 H$ is positive definite. Quadratic polarization gives the pointwise identities
$$
 \mathcal Q(H)+e^2\mathcal Q(D)=K_g,\qquad
 \mathcal Q(H+D)-\mathcal Q(H)-\mathcal Q(D)=0.
$$
Fix $X$ among the four cuts, let $R=r(X)$, $H_b=H(X)$ and prescribe on $r=R$ the height $H_b+\alpha D$, $0\le\alpha\le e$. The boundary is a fixed material circle on this single sphere.

## The two explicit barriers

Let $c_-<\inf\mathcal Q(D)/\mathcal Q(H)$ and $c_+>\sup\mathcal Q(D)/\mathcal Q(H)$ on the disk. The certified choices in the source satisfy $c_->-1/e^2$. Set
$$
 k_\pm=\sqrt{1+c_\pm(e^2-\alpha^2)},\qquad
 w_\pm=H_b+k_\pm(H-H_b)+\alpha D .
$$
These are height functions with the required boundary trace. The plus subscript gives the lower barrier since $H-H_b\le0$ inside the disk. Both are strictly convex: $k_\pm\ge\alpha/e$, and at each parameter their Hessians are positive linear combinations of the definite Hessians of $H+eD$ and $H-eD$. At $\alpha=e$ they both coincide with the original height. For $\alpha<e$ the exact residual is
$$
 \mathcal Q(w_\pm)-K_g=(e^2-\alpha^2)
 \big[c_\pm\mathcal Q(H)-\mathcal Q(D)\big].
$$
It has the strict subsolution sign for $w_+$ and the strict supersolution sign for $w_-$. Both boundary gradients have norms strictly smaller than one on every certified cap. A nonzero maximum of gradient norm of a strictly convex function on a compact disk occurs on the boundary: the derivative of its squared norm is twice its Hessian on its gradient. This also bounds both gradients throughout the disk.

The computational enclosures use the normalized polar tangent pair $(F_r,F_q/r)$ and the three corrected second derivatives of R1600. Let $a,b,c$ be their Gram entries and $d=ac-b^2$. For a scalar $v$ the polar first entries are $(v_r,v_q/r)$; its coordinate Euclidean Hessian entries are $v_{rr},\partial_r(v_q/r),v_{qq}/r^2+v_r/r$. Subtract the Christoffel difference obtained by tangential projection of the corrected second derivatives of $F$. This computes the actual covariant Hessian of the frozen $g$ including its nonzero mixed coefficient. All determinant quotients and barrier gradient tests use these same entries.

| $X$ | Radius of the material disk, lower bound | Upper bound for $|dw_\pm|_g^2$ | Upper width of boundary normal bracket | Certified ratio boxes |
|---:|---:|---:|---:|---:|
| 3 | 1.2103587 | .999953 | .051593 | 249235 |
| 3.25 | 1.1757301 | .913197 | .037874 | 195677 |
| 3.5 | 1.1224170 | .752314 | .027497 | 173984 |
| 4 | .9754059 | .438086 | .013715 | 158618 |

The [directed polarization verifier](../scripts/r1604/polarized.py) finds outer bounds for the ratio, widens both ends by $.001$, and verifies the two square roots, all boundary gradients and the projected boundary turning inequality. It includes the whole polar ray using the same ODE as R1600 and a strictly positive lower bound for $k=hG^2$ there. Indeed at $T=16$ one may take
$$
 k(x)\ge h(T)\left[\min\{G(T),(G(T)+G'(T)/B)/2\}
 -\max\{G(T),G'(T)/B\}(10B+5)e^{-2T}\right]^2
$$
for $x\ge T$. This is the finite-ray variation-of-constants estimate in the R1600 supplement, retaining the smaller of the initial coefficient and its limiting coefficient in the homogeneous term. All sources, parameter choices, returned output hashes and the two narrower uncertified cuts are in the [physical record](../notes/2026-12-10-r1604-convex-cap-solutions-and-boundary-normal-data.md).

## Global Dirichlet existence and spatial regularity

We use Bo Guan, *The Dirichlet problem for Monge–Ampère equations in non-convex domains and spacelike hypersurfaces of constant Gauss curvature*, Trans. Amer. Math. Soc. 350 (1998), 4955–4971, Theorems 2.1 and 5.1. The Riemannian theorem requires a positive smooth right side and a strictly convex subsolution. It gives uniqueness when the right side is nondecreasing in the unknown height. The height equation here is independent of height. [Author's paper](https://people.math.osu.edu/guan.19/Papers/guan1998a-tams.pdf)

Choose $b_0<1$ strictly larger than all the certified squared barrier gradient norms. Extend $K_g(1-|p|_g^2)$ smoothly as a strictly positive bounded function of $|p|_g^2$ for $|p|_g^2>b_0$, keeping it unchanged below $b_0$. For smooth data the lower barrier and Guan's Theorem 5.1 give a strictly convex solution above $w_+$. The upper barrier gives the reverse comparison with $w_-$ since its residual has the supersolution sign and the extended equation is proper. The two barriers have the same boundary data as the solution. Consequently the boundary tangential derivative is fixed and the boundary conormal derivative is bracketed by those of the barriers. The squared norm on this scalar interval is convex as a function of the conormal derivative. Thus the actual boundary gradient lies in the unchanged range; convexity places the interior gradient in that same range. This solves precisely the unmodified Darboux equation.

The actual pole has finite regularity, which can be handled without assuming an analytic material change there. The polar expansions of R1600 give horizontal coordinates with smooth terms through degree five and their first potentially noninteger remainder of order at least $3+2/B$. For the vertical height the first such remainder has order at least $2+2/B>5.5$. The expansions can be differentiated with their indicated orders. In particular $g$ has $C^{4,\gamma}$ regularity and $K_g$, computed from the initial immersion, has $C^{3,\gamma}$ regularity near the pole for some $\gamma>0$. In the interior away from the pole and near the boundary all data are analytic. Fix $\alpha<e$ and smooth the metric, the right side and the two barriers inside a small neighborhood of the pole, preserving them near the boundary. The strict convexity and strict residual margins above persist for sufficiently close smooth approximations, and the height-independent extension of the right side can keep the same positive upper and lower bounds. The uniform Hessian estimate is Guan's Theorem 2.1 with the Riemannian boundary estimates of §5: the defining constants use positive Hessian margin of the subsolution, its $C^2$ bound, the boundary $C^{3,1}$ data and the positive right side with its $C^2$ bound. The background geometry derivatives in the commuted equations are uniformly bounded by the present $C^{4,\gamma}$ approximations. These bounds and the positive determinant provide uniform ellipticity. Interior and boundary $C^{2,\gamma'}$ estimates for the concave log determinant, for a possibly smaller positive exponent, give compactness in $C^2$. Equivalently the boundary compactness may be taken on the fixed analytic collar where no datum was smoothed. The limit solves the original equation. At $\alpha=e$ the original graph supplies the solution directly. Uniqueness for the Dirichlet equation applies throughout. At each solution the fixed-boundary linearization is a uniformly elliptic operator with first-order terms and zero zeroth-order term. The Dirichlet maximum principle and Schauder theory give its inverse. The resulting local parameter branches agree by uniqueness and give the asserted continuity in spatial $C^2$, including the original end.

Normalize planar development at the pole with its center and orthogonal tangent frame. Half-turn invariance gives $dw=0$ there. At $\alpha=e$ this gives the original cap after a fixed spatial alignment. At $\alpha=0$ the boundary height is constant and the solution has the full dihedral symmetry of $g$ by uniqueness; the normalized planar development realizes each corresponding reflection.

For global injectivity of that development orient the boundary by its induced positive direction, let $s$ be its $g$-arclength, $\nu$ its inward unit conormal and $\kappa_g$ its inward geodesic curvature. If $P$ is the horizontal boundary projection and $n_z=\sqrt{1-|dw|_g^2}$, then
$$
 \det(P_s,P_{ss})=\frac{\kappa_g(1-w_s^2)-w_\nu w_{ss}}{n_z}.
$$
This follows by projecting the decomposition of the spatial boundary acceleration into $\kappa_g\,dF(\nu)$ and its normal component. The directed calculation gives $\kappa_g(1-w_s^2)>|w_{ss}|$ over every boundary point and parameter; hence the projected turning is strictly positive. The turning number is one by Gauss–Bonnet on the flat disk $g-dw^2$. The projected boundary is a simple strictly convex loop. The development is a local diffeomorphism, and the degree at any point in its bounded Jordan component is one. Its image is the closed convex disk and the development is globally injective. This proves each cap is an embedded graph.

## Boundary normal map and a single scalar joining condition

With inward unit conormal, the true solution satisfies
$$
 \partial_\nu w_+(q,\alpha)\ \le\ \mathcal N_X(q,\alpha):=\partial_\nu w(q,\alpha)
 \ \le\ \partial_\nu w_-(q,\alpha).
$$
The barrier traces are fully explicit, including their angular dependence. For either sign use
$$
 \partial_\nu w_\pm=
 -\frac{c[k_\pm H_r+\alpha D_r]-b\,\alpha D_q/r}{\sqrt{c d}}
 \quad (r=R).
$$
Here $H_r=Lr/u$ and the other derivatives use the same known scalar ODE as in R1600. The width is $(k_+-k_-)H_r\sqrt{c/d}$. The table bounds this over the whole boundary and the whole parameter interval. It is a necessary numerical gate for any trial waist-side trace. It is not a substitute for exact matching.

In particular suppose the outer edge of the waist-side development has this same height trace, is regularly projected on the same vertical branch, and has the same fixed metric. Its Cartesian interface agrees with this cap up to an in-plane rigid adjustment exactly when the single scalar inward-normal derivative agrees as a function of the material label, provided the two developments have the same choice of horizontal orientation. Necessity follows by differentiation after matching the vertical directions. For sufficiency, equal height and its full first derivative give the same horizontal metric at the interface. Along it the tangential and mixed covariant second derivatives of the height agree by differentiating the two given traces and using the shared metric connection. The remaining second derivative is determined by the determinant equation because the tangential covariant Hessian is positive for this cap. The two flat horizontal metrics and their first jets thus agree there. Match one point and one oriented frame by an in-plane rigid motion; developing along the connected boundary matches the horizontal position and frame everywhere. The derivative equations then match both complete spatial two-jets along the interface. The argument is local to this genuine positive-curvature, regularly projected interface. Full annular development, matching of $\mathcal N_X$, and the movie's global quantitative tube after any replacement by one of the larger caps remain open.
