# Every small-strain filling of the positive belt has negative curvature in its initial lower disk

Fix a sufficiently accurate analytic realization of the [positive moving belt](R940-an-exact-positive-angular-band-at-thirty-three-percent-with-both-axial-rate-pairs-of-the-common-Jacobi-profile.md), with its original material labeling. In any two endpoint closed sphere extensions of reach at least $.303$ whose metrics share a relative spectral window of error $e\le .03637$, the material disk on the lower side of the initial central oval must contain a point of **strictly negative** Gauss curvature. No condition on the final disk's curvature sign or on the rest of the initial sphere is required. One part per million is included. This rules out an entire class of one-disk replacements for the [mirror double](R940-a-thick-doubled-disk-with-two-positive-moving-belts-and-one-complete-flat-equator.md).

The estimates are $A_{\rm lower,0}<5.02876$ under initial nonnegative curvature, and
$$
             A_{\rm lower,0}\ge\frac{1-e}{1+e}\,5.40845
$$
under the two endpoint metric and reach assumptions. The lower disk is identified by the locally downward side of the given positive oval, even when the candidate complete surface folds back across the waist plane elsewhere.

## The necessary disk area

Use $N=(w\cos\psi,w\sin\psi,-c)$, $c=p/Q$, $w=\sqrt{1-c^2}$ on the center curve. Give the disk the orientation of the genuine convex extension near the oval. The given open collar supplies this orientation at both endpoints. The [mixed long-coordinate estimate](R940-the-two-caps-of-the-positive-belt-need-more-area-than-the-closed-convex-extension-provides.md) gives for each disk $|\oint x_0\,dy_1|>5.2544$. Its pointwise normal correction can be sharpened here. The signed pushforward of the disk's Gauss-area current equals spherical area on
$$
                         \Omega=\{(\psi,n_z):-1\le n_z\le-c(\psi)\}.
$$
Indeed, the boundary curve of normals wraps once, with positive orientation for this southern region. This sign follows from the known strictly convex extension in a neighborhood of the true waist, or by comparing with its entire convex lower cap. The candidate pushforward and $1_\Omega d\omega$ have the same boundary. Their difference is an integer multiple of the complete oriented sphere by constancy of degree. Their total masses agree: Gauss–Bonnet on the disk gives $\int K\,dA=2\pi(1-p)$ from the prescribed geodesic curvature $p/R$, and the ordinary area of $\Omega$ is $2\pi-\int c\,d\psi=2\pi(1-p)$. Equivalently compare the candidate with the actual convex lower cap of the same waist; both total curvatures agree by Gauss–Bonnet. This argument does not assume the Gauss map is one-to-one on the candidate disk.

For a horizontal unit vector $a$ of angle $\alpha$,
$$
 \int_\Omega(a\cdot n)^2d\omega
  =\int_0^{2\pi}\cos^2(\psi-\alpha)
                  (2/3-c+c^3/3)\,d\psi
 \ \ge\ 2\pi/3-2\pi p.
$$
Reach $r=.303$ and the signed degree consequently give
$\int_{\rm disk}(a\cdot N)^2dA\ge r^2 2\pi(1/3-p)$ on both endpoints. Applying the mixed covector bound separately to this disk gives the area lower bound with
$$
          5.2544+r^2 2\pi(1/3-.06627)>5.40845 .
$$
In detail $|dx_0\wedge dy_1|_g\le(1+e)[1-(N_{0,x}^2+N_{1,y}^2)/2]$, while each true area density lies in $[(1-e),(1+e)]\,dA_g$. Stokes' theorem gives the same material boundary integral for any registration of the interior.

## The initial disk if its curvature is nonnegative

Retain the hypothetical lower disk and replace the other abstract disk by the already constructed convex upper cap at the initial time. Both agree on an open collar of the waist, so the resulting map is a closed $C^2$ immersion; this surgery does not require an advance assertion about the intersections of the two pieces. If the retained disk has $K\ge0$, then the new immersed sphere has nonnegative Gauss curvature everywhere and total absolute Gauss curvature $4\pi$. It is the boundary of a convex body. This is the equality case for a spherical surface of S.-S. Chern and R. K. Lashof, *On the total curvature of immersed manifolds*, Amer. J. Math. **79** (1957), 306–318. [Original article](https://doi.org/10.2307/2372684).

For the $C^2$ convexity implication one can also argue with the Gauss map and the $C^2$ developable-surface ruling theorem. At almost every normal direction both it and its antipode have one preimage by signed degree one and $K\ge0$. Their height has precisely two critical points, its maximum and minimum. Every positive-curvature point therefore lies in a support plane of the image, by taking a sequence of such directions in its open normal chart. The inverse image of the interior of the convex hull is then an open zero-curvature region. Through a nonplanar foot of such a region its straight developable ruling extends to the relative boundary in both directions with constant normal. Finite endpoints exist by compactness of the image and the fact that the line is traversed at unit speed. At the endpoint the tangent plane of the immersion supports the hull, hence the ruling in that plane could not enter its interior. Any remaining component in the interior of the hull would now be planar, and its plane would support at a boundary point as well. Thus the image lies on the hull boundary. Local injectivity followed by invariance of domain and the simply connected hull boundary gives the claimed convex embedding. For the ruling statement see the proof of Lemma 5.3 in M. Ghomi and J. Spruck, *Rigidity of nonnegatively curved surfaces relative to a curve*, Int. Math. Res. Not. (2020), 5387–5400. [Article](https://doi.org/10.1093/imrn/rny167).

The principal curvatures of the new convex sphere have absolute values at most $1/r$ on both pieces. The inner rolling ball theorem for a $C^2$ closed convex boundary consequently gives $B=B_{\rm core}+r\overline B_1$, with $B_{\rm core}=B\ominus r\overline B_1$. Every core point $Y$ satisfies, at each true center-oval station $P$ with normal $N$,
$$
                              N\cdot Y\le N\cdot P-r.
$$
The opposite material station at this same initial phase has horizontal normal $-wH$, the same vertical normal $-c$, and the same $h_P=H\cdot P$. Addition of this pair yields
$$
                      Y_z\ge(r-wh_P)/c,\qquad
        \min_{x\in B} x_z\ge (r-wh_P)/c-r.                                  \tag{1}
$$
This bottom plane constraint is stronger than the ordinary supporting planes alone. The plane $z=0$ cuts $B$ along the original planar convex oval: its boundary intersection is transverse all along that simple closed curve, whose image exhausts the boundary of the convex plane section. Its lower cap is therefore the candidate material disk.

## A finite enclosing polytope

The [standalone verifier](../scripts/r940_bound_every_nonnegatively_curved_lower_cap_of_the_positive_angular_belt.js) bounds the true lower area by comparing the closed convex set $B\cap\{z\le0\}$ with an enclosing convex polytope. In the first quadrant write $x,y,d=-z\ge0$. For $\theta_j=j\pi/20$, $0\le j\le10$, the original normals impose
$$
             w_j\cos\psi_j\,x+w_j\sin\psi_j\,y+c_j d\le w_j h_{P,j}.
$$
The verifier rounds each coefficient down and the right hand side up to multiples of $10^{-6}$. These weak inequalities in the nonnegative variables bound the quadrant of the actual body. The four reflected copies of the rounded half-spaces together define a convex body because their horizontal coefficients are nonnegative and both sign changes are present. The best outward rounding of the depth bound (1) adds a horizontal bottom face at depth less than $.62985$.

The two planar source coordinates at each station are $R\int_\theta^{\pi/2}\sin\psi$ and $R\int_0^\theta\cos\psi$. As in the earlier endpoint calculations, $65540$ quarter-cells give outward monotone upper and lower sums. The area of the true waist section is $4\int_{\text{quarter}} x\,dy>2.28668$, where the quarter integral runs from the positive $x$- to the positive $y$-axis and need not be closed separately. Margins in the coordinate sums and rounded support coefficients allow the analytic approximations of the piecewise source to be fixed with all these bounds. At an axis a rounded zero still bounds its exactly vanishing or positive true component by the preserved symmetries.

All polytope incidence and facet combinatorics use integer arithmetic. The script solves every triple of facet equations by Cramer's rule and tests its feasibility against every half-space. On each face it drops the largest absolute normal coordinate, orders the projected rational vertices by the monotone convex hull algorithm, and evaluates the rational shoelace sum. Multiplication by the norm of the integer normal divided by its retained largest component recovers the face area; the norm is rounded up and checked by an integer square. The enclosing polytope in its first quadrant has 26 vertices. Its full surface area, excluding the two artificial quadrant cuts but including the top waist plane, is below $7.315429$. Surface area is monotone under inclusion of convex bodies by the projection formula, so
$$
                      A_{\rm lower,0}<7.315429-2.28668<5.02876 .
$$
Since $(5.40845-5.02876)/(5.40845+5.02876)>.03637$, the area requirements are incompatible under the stated hypothesis. The deduction concerns the particular side of the initial waist, independently of the final cap's geometry.
