# R1198. A finitely precurved inward waist makes every material path short on a single thick macroscopic shell with four exact axial panels

We jointly design the initial and terminal meridians before fixing the reference metric. The cross-sectional convex curve, both meridian clocks, phase range, closure and all constants are fixed once. The resulting family of embedded spheres has signed reach at least $1.10>.1D_0$ at every phase, a fixed open lower grip of diameter greater than four, terminal held displacement greater than $2.24>.2D_0$, and positive quotient displacement. All three first-form entries are exact on four entire two-dimensional axial panels and both polar disks. On the *whole* surface, every meridian length and the mixed row are exact, and the remaining angular row is everywhere no larger than its initial value. In particular every material path has length at most its initial length, including all opposite-shoulder cap routes and the neighboring-panel endpoint chords which excluded the outward shot of R1196. We also give full-shell shortest-distance identities for pairs on the same marked planar panel.

The sole unresolved component of the first form is a specified, finite angular compression. Its integrated deficit cannot be removed by re-marking this image. The result uses a different initial metric from R1176; the original cross-panel shortage was not removed by changing labels. All numerical bounds below are analytic inequalities on the complete continuous body.

## 1. A small smooth convex seed with four true straight intervals

Choose once a smooth convex closed plane curve $c(\sigma)$ with arclength $\sigma$, nonnegative curvature $\kappa(\sigma)$, central symmetry and four axis-aligned flat arcs, contained in the disk of radius $.12$ about the origin. It may be made completely explicit without corners. On a period of length $.16$, prescribe nonnegative curvature of total $\pi/2$ supported on the middle half, using a positive $C^\infty$ bump there and zero outside. Repeat this four times on a period of length $.64$, integrate the unit tangent and center the resulting curve at its quarter-turn center. Choose its starting direction horizontal so the flat arcs have directions $\pm e_x,\pm e_y$. The four repeated tangents are quarter-rotations, so their integral over the full period is zero. The tangent turns monotonically by $2\pi$; the curve bounds a convex body and is embedded. For a direct support proof, on each side of any selected tangent the dot product of the velocity with its outward normal has successive signs $-,+$ in one period, so the line supports the curve, and equality away from its basepoint occurs only on its own straight interval. Finally apply a single uniform factor smaller than $1/4$, for example $1/4$ itself gives centered radius at most $.08$ by the bound of half the original perimeter on diameter. Reparametrize by true arclength after this fixed operation. Thus the desired seed $K$ (the filled convex body) is contained in the stated disk and the four arcs have positive widths. Its outward plane normal is $n(\sigma)$ and $n'=\kappa c'$ for the counterclockwise orientation.

For any scalar radius $r>0$, the full parallel curve $c+r n$ bounds $K+r\overline{\mathbb D}$, the disk being the Euclidean unit disk. Its derivative is $(1+\kappa r)c'$. Each normal foot on this outer parallel projects to its unique nearest point on the convex body $K$. This is true on the straight sides as well. In particular the Euclidean distance function to $K$ equals $r$ on the entire parallel curve. These are genuine noncircular smooth curves and the endpoints of a flat side do not form corners.

## 2. Two fixed unit-speed axial profiles

Set $L=3.50$, $R_e=3.38$. In $[0,L]$ take the triangular function $T$ supported on $[.005,L-.005]$, of height one at $L/2$, linear on its two halves, zero elsewhere on the real line. Let $f$ be its convolution with an even nonnegative smooth bump of integral one supported on $[-.001,.001]$. For specificity use the normalization of $\exp[-1/(1-(u/.001)^2)]$ there and zero outside. Then $f$ is symmetric around $L/2$, increases to a single maximum and decreases, and has open vanishing intervals at both ends. Its slopes have magnitudes at most $2/3.49$, its maximum is greater than $.9994$, and $\|f-T\|_\infty\le.001(2/3.49)<.000574$.

Use the single moving amplitude $a(t)=.10+1.38t^2$, $0\le t\le1$. On the upper active half the meridian is
$$
 r_t(s)=R_e-\int_s^L\sin(a(t) f(u))\,du,\qquad
 Z_t(s)=\int_0^s\cos(a(t)f(u))\,du,\qquad 0\le s\le L.            \tag{1}
$$
Its velocity has length one and its radius grows towards the outer end. Extend the radius evenly and the centered height oddly across zero. In particular there is no seam singularity in the smallest waist. The initial angle is already nonzero and its finite curvature below is computed. As $t$ increases the radius decreases at every common material point in the active part, since $0\le af\le1.48<\pi/2$ and $\sin$ increases there. Outside this part all radial profiles will agree. Centered height is strictly increasing everywhere before the horizontal tip. The absolute meridian curvature in (1) is at most $1.48(2/3.49)<.849$.

Two exact triangle integrals pay the radius and displacement budgets. The triangle's positive interval has length $3.49$ and its values are uniformly distributed in $[0,1]$ there. Replacing it by $f$ changes the integral of a sine or cosine of $a T$ by at most $3.50a(.000574)$. At the terminal phase,
$$
 \int_0^L\sin(1.48 f)\,du
 \le3.49(1-\cos(1.48))/1.48 +3.50(1.48)(.000574)<2.16 .
$$
Hence $r_t(s)>1.22$ throughout the whole waist. The drop of the two halves together satisfies
$$
 2[Z_0(L)-Z_1(L)]\ge
 2\left(3.49[1-\sin(1.48)/1.48]-3.50(1.48)(.000574)
                    -3.50(.10)^2/2\right)>2.24 .
$$
Here the last term bounds the possible loss of initial height relative to $L$. The actual reference $D_0$ estimate below leaves a strict macroscopic margin.

## 3. Common rounded return and the two genuine closed disks

Attach a single material round at $s=L$ on the upper half. Its angle $\psi$ from the vertical starts at zero and ends at $\pi/2$; in this shoulder the radius decreases and the height increases. Put $R_c=1.16$, $e=.006$, $d=\pi R_c/2+e$. For $0\le u\le d$ set
$$
 \psi'(u)=R_c^{-1}Q(u/e)Q((d-u)/e),\qquad
 r(L+u)=R_e-\int_0^u\sin\psi(v)\,dv,\quad
 Z_t(L+u)=Z_t(L)+\int_0^u\cos\psi(v)\,dv.                          \tag{2}
$$
The original quintic $Q$ is extended by zero and one. Its symmetric ease has integral one half on the unit interval, so $\psi(d)=\pi/2$. Its derivatives at both ends agree to the required orders with constant angle continuations. This shoulder is literally the same meridian up to translation at every phase. At $S=L+d$ fill the horizontal section by the entire flat disk $K+r(S)\overline{\mathbb D}$. Reflect the return to the other end. These are ordinary Cartesian material disks and attached smoothly with matching two-jets: near each return endpoint $r'$ approaches $-1$ and $Z'$ approaches zero, so the graph over its smooth horizontal parallel collar has both height derivatives vanishing at the join. At the active-circle join the angle and curvature also agree, as $f$ vanishes there and $\psi'(0)=0$.

For an enclosing estimate compare (2) to a circular quadrant parameterized by $\psi$: write $E(u)=u-R_c\psi(u)$. Then $E$ is increasing from zero to $e$, since $0\le R_c\psi'\le1$. Integration against $du=R_c\,d\psi+dE$ gives
$$
 r=R_e-R_c(1-\cos\psi)-\int\sin\psi\,dE,\quad
 Z_t=Z_t(L)+R_c\sin\psi+\int\cos\psi\,dE.
$$
In particular $r(S)\ge R_e-R_c-e>2.21$. For each time translate the whole centered construction vertically by $o_t=(Z_t(S)-Z_0(S))e_z$, so that the lower disk and its common rounded shoulder keep their actual initial positions. The upper disk is translated downward by exactly twice that axial loss. This fixes a planar grip of diameter greater than $4.42$; one may take the closed subdisk of radius two, or a slightly larger one, contained in the true lower polar face and having nonempty interior. At terminal time the distance from a highest initial point to the entire new image is at least $2.24$, since the actual highest plane has moved down by that amount.

In the initial centered coordinates all active positions have horizontal norm $\le .12+R_e$ and height $\le L$. On an upper return the pair of horizontal norm and height is bounded componentwise by
$$
 (.12+R_e-R_c,\ L)+R_c(\cos\psi,\sin\psi)+(0,e).
$$
The lower return is symmetric. On the filled plane disk at the end use the same bound at $\psi=\pi/2$. Consequently the whole initial diameter satisfies
$$
 D_0\le2\max\{\sqrt{(.12+R_e)^2+L^2},\
      \sqrt{(.12+R_e-R_c)^2+L^2}+R_c+e\}<10.76.
$$
Hence the grip diameter and the displacement exceed $.2D_0$. The bound uses all opposite meridians and both cap disks, not just the axial height.

## 4. Actual first form, all material paths and the complete signed tube

For $-S<s<S$ use the one Cartesian field
$$
 F_t(\sigma,s)=c(\sigma)+r_t(s)n(\sigma)+Z_t(s)e_z+o_t.             \tag{3}
$$
Here the plane vectors are included in the horizontal world plane. Since $F_\sigma=(1+\kappa r_t)c'$ and the two summands in $F_s=r_t'n+Z_t'e_z$ are perpendicular to $c'$, the exact first form is
$$
           ds^2+(1+\kappa(\sigma)r_t(s))^2d\sigma^2.                 \tag{4}
$$
The period is the fixed seed perimeter; it includes every material corner at every height. At $t=0$ this defines the single target $g_0$, extended to the Cartesian disks by their Euclidean metrics. The cap charts and (3) agree on collars by using the actual radial graph from Section 3 continued flat beyond its edge. The position, first and second derivatives all match there. The shape is embedded, since the nonplanar circles have distinct heights and their parallels are embedded, and the two horizontal polar faces close the surface on its extreme planes. It is one closed connected sphere, with strong $C^2$ dependence on time.

Equations (1)–(2) give $r_t(s)\le r_0(s)$ everywhere. Thus $g_t\le g_0$ as quadratic forms throughout the sphere. On the two disks, both rounded returns, and all four complete flat-side axial panels equality holds in all three entries. The same true field has $g_{ss}=1,\ g_{s\sigma}=0$ everywhere on its nonplanar annulus. For any rectifiable material path the physical length in (3) is no larger than its original length, by pointwise integration. In particular the physical Euclidean chord of *every* marked pair is bounded by its original intrinsic distance, even for two different panels with distinct angular and axial labels. The new fixed input has no cross-panel Euclidean route violation of the R1196 type.

For points on a single panel there is also a converse for the true shortest distance. Let $w$ denote the Cartesian coordinate along one straight side of $K$, with endpoints $w_a,w_b$. The perpendicular support coordinate of that side is constant. Convexity implies that, for $w_a<w<w_b$, every exterior point beyond that support line projects orthogonally to the side if it is on its outward side. On the opposite outward side it projects orthogonally to the matching opposite parallel side: the seed has the fourfold symmetry and the reflection symmetry of the bump around each curved sector midpoint. The latter follows by reversing the arclength parameter and the symmetric curvature law, matching positions and tangents by its planar reflection. Its upper and lower edges thus have exactly the same tangential interval. Within the intervening interval of the perpendicular coordinate the point is inside $K$. Hence
$$
 (x,y,Z)\longmapsto
 \big(\operatorname{dist}((x,y),K),\
          \operatorname{clip}(w,w_a,w_b),\,Z\big)
$$
is nonexpanding on the whole ambient space. Where the clipped derivative is one, the distance gradient, if nonzero, is perpendicular to it. Off the tangential interval the clipped derivative vanishes and the ordinary distance to a convex set is 1-Lipschitz. Continuity and integration along line segments give the estimate also at the boundary of the slab. On a regular level of (3) the distance-to-$K$ coordinate is exactly $r_t(s)$. Extend the common meridian at both tips by its planar radial continuations down from $r(S)$ to zero, with arclength as coordinate. On a true polar disk the distance coordinate passes into this extension at constant height, or stays zero on $K$. The complete projected surface lies in the product of this single plane arc with the clipped interval; its induced length is the product length. Consequently the distance between any two marks $(s_1,w_1),(s_2,w_2)$ on the same signed panel is at least $\sqrt{(s_2-s_1)^2+(w_2-w_1)^2}$. A straight developed segment in that panel attains the bound. This holds at the endpoints by continuity and is also the original full-shell distance. For other pairs the shortness assertion in the preceding paragraph is one-sided; it does not identify their shortest intrinsic distances.

We prove the full normal tube separately; no approximation by a convex enclosure is used for reach. Write $r_t'=\sin\alpha$ and $Z_t'=\cos\alpha$ on the regular meridian. Here $\alpha=af$ in the upper waist, $\alpha=-\psi$ in the upper return, and it extends oddly to the bottom. Thus $\cos\alpha>0$ up to the polar join, $|\alpha'|<.863$ and $r_t>1.22$ on (3). The outward surface normal is $N=\cos\alpha\,n-\sin\alpha\,e_z$. For any signed offset $|\ell|\le1.10$, its annular image has the same planar normal label and meridian
$$
 r_\ell=r_t+\ell\cos\alpha,\qquad Z_\ell=Z_t-\ell\sin\alpha.
$$
The new radius is positive, and $(r_\ell',Z_\ell')=(1-\ell\alpha')(\sin\alpha,\cos\alpha)$ has positive scale. Every regular fixed height of the offset therefore contains exactly one simple parallel curve of $K$. Its two polar continuations are the original disk shapes at their offset heights, whose joins remain regular even when $\cos\alpha=0$ by the meridian tangent there. This also bounds the local angular principal curvature by $1/r_t$, and the radial principal curvature by $|\alpha'|$.

For distinct signed offsets, the vertical interval has endpoints $-Z_t(S)-\ell$ and $Z_t(S)+\ell$ in centered coordinates, and strictly increases by inclusion with $\ell$. At fixed physical height in the common open range,
$$
        \left.\partial_\ell r_\ell\right|_{Z_\ell}
            =\cos\alpha+\frac{\sin^2\alpha}{\cos\alpha}
            =\frac1{\cos\alpha}>0 .
$$
It follows that the two distinct regular sections have strictly ordered distance to $K$ and do not meet. At a height where the inner offset ends in its entire polar disk, take the one-sided limit of the section and note that the derivative above is at least one on the range of larger offsets. The outside parallel at that height has radius strictly greater than the inner disk boundary radius, so cannot meet any point of the filled disk either. This proves injectivity of the full signed normal parametrization, as well as regularity of each offset. For a compact embedded closed surface a point at distance less than this tube radius has a nearest point and its nearest segment is normal there; injectivity gives uniqueness. Hence reach is at least $1.10>.1D_0$ for every phase, including the deepest physical waist.

The two polar planes are identifiable in the image without material marks. They both contain planar disks of radius two. Any other open plane piece, intersected with a horizontal plane, must run along a straight segment of a parallel section, because the sections have strictly positive curvature off the four seed flats. Each such horizontal segment has length no greater than the original perimeter, less than $.64$. A nonhorizontal plane disk of radius two would have a horizontal chord of length four. Thus the two large plane faces have to be carried to their counterparts by any rigid congruence including a reflection. Their mutual distance drops by more than $2.24$, ruling out such a congruence. The usual compactness argument for rotations and for translations in every bounded-Hausdorff-distance set gives strictly positive $\delta_E$.

## 5. The remaining angular deformation on the same fixed metric

The initial body has actual negative Gaussian curvature. For (4) the identity $K_{\rm surf}=-(1+\kappa r)_{ss}/(1+\kappa r)=-\kappa r''/(1+\kappa r)$ gives
$$
       \int(-K_{\rm surf})_+\,dA=2\pi\int_{-S}^S(r'')_+\,ds
                               =4\pi\sin(a\,\max f).
$$
In the last equality the increasing part of the upper waist supplies the positive variation of $\sin(af)$ from zero to its maximum, the reflection supplies the other half, and $r''=-\psi'\cos\psi\le0$ on the returns. The flat disks add zero. At the initial phase $a=.10$ the integral exceeds $1.25$. This is a fixed nonzero budget of the target metric. At the terminal phase the specified physical field has a different value; equality of the whole metric on this fixed image would fail.

The angular strain can be read directly at every point: the only nonzero eigenvalue of $g_0^{-1}(g_t-g_0)$ on the side is $[(1+\kappa r_t)/(1+\kappa r_0)]^2-1$. There is also a substantial area gap, including after an arbitrary re-marking of the physical image. Per unit $ds$ the true area is $\operatorname{perimeter}(K)+2\pi r_t(s)$, and both cap areas are unchanged. By the symmetry of $f$ on $[0,L]$,
$$
 A_0-A_1=2\pi L\int_0^L[\sin(1.48f)-\sin(.10 f)]\,du>42.
$$
Indeed the first integral exceeds $3.49(1-\cos(1.48))/1.48-.003>2.13$, whereas the second is at most $.10\int f=.1745$. The initial area is below $270$: the total annular length is $2(L+d)<10.66$, each parallel perimeter is below $.64+2\pi(3.38)$, and the two disks have combined area at most $2\pi(.12+3.38-1.16)^2$. If the terminal relative Gram error were $\epsilon<1$ after re-marking, its area would be at least $(1-\epsilon)A_0$. Thus this physical image itself has a genuine relative metric gap greater than $.15$, despite the uniform reach, the globally nonexpanding material field and the exact two rows. Recovering the missing length in the curved angular sectors requires changing their physical images or the fixed input. No numerical precision or finite-frequency claim is used to remove it.
