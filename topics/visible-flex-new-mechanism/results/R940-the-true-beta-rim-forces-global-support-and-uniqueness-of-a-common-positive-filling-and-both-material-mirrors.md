# The actual transverse port forces global support, fixed-metric uniqueness and both mirrors

**Proved.** Take the literal upper [Beta rim](R940-the-true-transverse-beta-rim-has-complete-rolling-center-exposure-and-a-closed-thick-reflected-sphere-with-a-moving-circular-seat.md) at $b=.42+1/8192$ with its full material jets. Let a $C^2$ immersed disk continue these jets, with strictly positive Gaussian curvature inside and smooth metric there. No convexity, spatial reflection, graph hypothesis or a priori rolling-support representation of the cap is assumed.

1. Its Gauss map is a homeomorphism onto the closure of the spherical domain $\Omega$ **above** the true rim normal graph, a diffeomorphism on the interior. The entire position disk is a supported patch of a convex body. If its principal curvatures are bounded by $1/r$, $0<r\le .296$, the inward centers $X-rN$ also form a supported patch, possibly with coincidences. In particular every center lies in all the true rim half-spaces.
2. For a fixed full material metric and the same boundary data this positive filling is unique. This part does not require a circle action or an intrinsic comparison of the upper and lower disks.
3. For a radial disk both spatial mirrors of the marked boundary extend over the **whole** disk as the corresponding material mirrors. The four principal mirror meridians must connect the actual boundary to a single axial point and have **the same physical length**. This necessity applies to every such positive radial filling of this port, including ones outside a chosen support ansatz.

## The Gauss map has no extra sheet

Write $T,V,N=T\times V$ in boundary order, $V$ inward. The second form $dN$ is positive definite inside because it is definite there, the interior is connected and $k=S(T,T)>0$ at the rim. The boundary normal has strictly increasing horizontal azimuth of degree one and stays below the equator by the linked certificate. Its positive (left) side on the outward oriented sphere is $\Omega$.

Gauss–Bonnet gives
$$
 \int K\,dA=2\pi+P J'(b)<4\pi .
$$
Here $P$ is waist perimeter and $\nabla_T T=-(J'/J)V$ on the boundary. It suffices that $P\le 2\pi\max\rho<8\pi$ and $J'(b)\le .5\sinh(.5b)<.107$ from the actual transverse metric. Gauss–Bonnet may be applied on smooth interior exhaustions tending to this rim in $C^2$ coordinates: the extrinsic turning term converges by the $C^2$ position and the intrinsic curvature is the continuous Gauss determinant.

Off the normal graph the two preimage counts are nonnegative integers, constant on each component by compactness and positive local degree. Their difference is one, with the larger on $\Omega$: the oriented boundary of the pushed-forward disk is exactly the graph traversed once, by Stokes. Equivalently subtract the integration current of $\Omega$ to obtain constant multiplicity on the sphere. Any nonzero count on the lower component would therefore give area at least $4\pi$. The interior cannot hit the graph itself, since a local diffeomorphism there would cover points on the empty side. The compact bijection on the closures has continuous inverse.

## Extending the actual support, including the parabolic seam

In $\Omega$ set $h(n)=n\cdot X(N^{-1}n)$ and denote by $Q$ the spherical Hessian plus the function times the unit sphere metric. Then
$$
 X=hn+\nabla h,\qquad Q(h)=(dN)^{-1}.
$$
The inverse extends continuously as a **map of points** to the rim, hence the displayed gradient has continuous trace there even when $Q(h)$ becomes unbounded. Use $r=0$ for the bare assertion, or the stated curvature bound for positive $r$. Thus $Q(h-r)\ge0$ in the open domain.

On the complementary side use
$$
 H_{\rm out}(n)=\max_s n\cdot (X_b(s)-r N_b(s)).
$$
At each boundary normal the maximizer is unique, at its own mark. This is the certified ordered-pair exposure for $.296$; decreasing the radius adds $(.296-r)(1-N_i\cdot N_j)$ to each gap. Consequently values and gradients match those of $h-r$. For the gradient claim, all maximizing points tend to the unique exposed point as the direction tends to that rim direction, by compactness. There is no need to differentiate a choice among nonunique exterior maximizers.

The positive homogeneous extension to $\mathbb R^3$ of the joined function is convex. Here is a direct verification avoiding any regularity assumption on the inverse shape at the rim. A line segment avoiding zero meets the open inner cone in disjoint intervals. On each interval the restriction is convex by $Q(h-r)\ge0$; on the complement it agrees with the global convex exterior support. At each interface their one-sided slopes agree by the continuous gradient trace and the unique exterior contact. In particular, replacing the global exterior restriction on any **finite** collection of inner intervals preserves convexity on the segment, including intervals cut by either end. Replacing successively all intervals gives the asserted function by pointwise convergence. Segments through zero follow by translation and continuity. The resulting support has spatial gradient $X-rN$ in the open inner cone; all corresponding supporting inequalities extend to its rim. For $r=0$ its body has nonempty interior (a planar convex set cannot contain the positive-curvature patch). This proves the support assertion. For instance
$$
 (X-rN)\cdot N_b(s)\ \le\ X_b(s)\cdot N_b(s)-r
$$
simultaneously for **all** marks and **all** points, not just the two axial meridians.

## The two-sided flux and the mirrors

For two fillings let $D=S_1-S_2$ in the common material metric. It is Codazzi, $\det D\le0$ by equality of the positive determinants, and it vanishes at the rim. Use the [cofactor identity](R940-a-rotation-flux-on-the-entire-marked-boundary-tests-every-convex-radial-cap-and-fixes-the-negative-strip-exit-scale.md) on each of the positions with origins chosen independently in their convex bodies, giving positive support distances $h_i$. Since $\operatorname{cof}D:S_1=\det D$ and $\operatorname{cof}D:S_2=-\det D$, one obtains
$$
 \int{\rm tr}\,D=\int h_1\det D=-\int h_2\det D .
$$
The sole boundary term vanishes by $D=0$ (or by exhaustion). No equality of the integrated mean curvatures was assumed. Strict positivity of $h_1+h_2$ forces $\det D=0$, hence $D=0$ in the interior by the positive common determinant. The fundamental equations give a single rigid congruence; the matching position and full frame at the rim fix it to the identity.

For either true vertical mirror compose the corresponding material reflection with that spatial reflection. Both reversals together preserve the normal convention. By the actual mirror jets and the radial metric this gives a second immersion with exactly the original marked rim data. Uniqueness proves equivariance. The two fixed planes intersect on the polar axis, and each material radial arc fixed by its mirror lies in the corresponding plane. Its mixed curvature vanishes by symmetry. Each meridian has length the common radial distance from pole to rim. Thus the [linear meridian-length tests including unequal northern and southern positive caps](R940-two-complete-meridian-lengths-are-linear-in-the-physical-support-of-a-positive-cap-on-the-true-transverse-beta-rim.md) apply under these hypotheses. The proof enforces this conclusion even when a proposed immersion was not built by a symmetric ansatz. For a nonradial metric one can only infer equivariance for symmetries actually present in the metric.

All assertions are at exact isometry and positive interior curvature. They do not assume an exact solution is forced by a sequence of small pointwise Gram errors with no second-jet control.
