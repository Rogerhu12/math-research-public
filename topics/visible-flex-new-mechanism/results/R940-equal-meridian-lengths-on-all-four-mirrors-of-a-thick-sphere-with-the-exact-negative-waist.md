# Equal meridian lengths on all four mirrors of a thick sphere with the exact negative waist

**Proved.** The [constant negative waist and its positive continuations](R940-a-constant-negative-waist-with-four-long-geodesic-mirrors-and-a-supported-curve-of-inward-centers.md) can be included in a smooth motion of closed embedded spheres with the following simultaneous properties.

* The four planar geodesic meridians from the waist to each pole all have one length independent of time. The two poles have fixed round neighborhoods. The entire $|l|\le .332$ waist, the short continuations through two parabolic circles, and both round polar disks have a common exact metric.
* The total mean curvature is fixed. On the entire closed sphere one can fix the area form pointwise. On each physical mirror, at each time, all three metric coefficients can agree with one fixed rotational metric. In material coordinates those mirrors move through the angular labels.
* The diameter is $<2.908$ and reach is at least $.291$ at every time. The registered material displacement at the last time is $>.882$ with either orthogonal sign. The unmarked displacement is strictly positive.
* These statements still leave the common metric in the interiors of the two transition annuli. Neither a bound of one ppm there nor convergence of their metric errors is claimed. In particular the four measured meridians are geodesics of equal length. We do not assert that every meridian is minimizing to the pole or even that all other initial meridians go through that point.

Here the upper disk beyond the positive collar can be strictly positively curved. The negative-curvature requirement for the [other analytic waist](R940-each-missing-disk-beyond-the-two-positive-collars-must-have-an-open-negative-curvature-region.md) used the opposite sign of the vertical normal component on its rim.

## The two actual endpoints

Retain the notation $L=.332$, $d=.93$, $r=.292$, $Y=X-rN$ of the waist result. Start with its original piecewise smooth data for the endpoint computations, and take limits back to that waist when the analytic approximation and the thin extension lengths tend to zero. Denote by $j=w,s$ the mirrors at $x=0,Q$, along $-e_y,e_x$ respectively. Write the center at the upper rim in that mirror half-plane as $(a_j,z_j)$ in horizontal and vertical coordinates and its normal as $(\sin\beta_j,\cos\beta_j)$.

On the first mirror the solution is $\alpha=f_*(x)$ by the domain of dependence up to $y=1.241$ at $x=0$. It reaches $l=L$ there since $L/\sin(.273)<1.232$. Thus for $F=d\cot(.273)$,
$$
 \beta_w=\pi/2+FL,\qquad
 a_w=b_y+(1-\cos(FL))/F-r\cos(FL),\qquad
 z_w=(1/F+r)\sin(FL).
$$
On the second mirror the constant initial data in a neighborhood give a surface of revolution with radius $b_*\cosh(dl)$, where $b_*=(d\tan(b/2))^{-1}$. Indeed its metric and Cauchy data on that arc agree and the wave equation is independent of $x$ there by domain of dependence. The needed auxiliary time is $<.36$, since $\alpha\ge b-d^2(.36)^2/2$ on this smaller cone. Its axis has horizontal coordinate $b_x-b_*$. Set $\sin\gamma=b_*d\sinh(dL)$, $0<\gamma<\pi/2$. Then
$$
 \beta_s=\pi/2+\gamma,\qquad
 a_s=b_x+b_*(\cosh(dL)-1)-r\cos\gamma,\qquad
 z_s=\int_0^L\sqrt{1-(b_*d\sinh(dl))^2}\,dl+r\sin\gamma .
$$
The following relaxed intervals follow by substitution in the waist bounds. For the last integral, bounding the decreasing integrand at the ends of 100 equal intervals suffices. All elementary functions here can equally be bounded by degree 18 Taylor expansions with exponential remainder on $[-2,2]$ (for $\gamma$ bracket its sine).
$$
 \begin{array}{c|ccc}
 &a_j&z_j&\beta_j\\ \hline
 w&(.5290,.5294)&(.5291,.5295)&(2.6734,2.6737)\\
 s&(1.1027,1.1030)&(.3573,.3576)&(1.6594,1.6596)
 \end{array}
$$

## A one-parameter family of actual caps

Use the analytic waist with an extended ring just inside the constant $.001$ positive band, and the supported closed subband around it. Write $H=1.024$, $0\le A\le.53$. On the normal sphere start with the support
$$
 h_A(n)=r+\max\{ (H+.0002)n_z,\ H n_z+A|n_y|,\ 
                          \max_{\rm subband}n\cdot Y\}.
$$
This is a radius-$r$ ball added to the convex hull of the given centers. Strict support and the $.303$ separation in the waist result give exactly the original surface on a whole neighborhood of the ring normals. Near the north pole the first term wins uniformly, giving a true spherical piece with center $(0,0,H+.0002)$. The strict inequalities persist for sufficiently accurate analytic data and short extensions. Take a rotation-invariant approximate identity on the rotation group and convolve, then restore both prescribed open regions near the ring and the pole by smooth symmetric cutoffs supported in slightly larger regular neighborhoods. The radius tensor $\nabla^2 h+h\sigma$ with $\sigma$ the round metric is at least $r\sigma$ after convolution, by convexity of the homogeneous extension of $h_A-r$. The restoration changes it by arbitrarily little in $C^0$. We can require a lower bound $.2918\sigma$, uniformly in $A$. The resulting positive surface with position $h n+\nabla h$ agrees on an open collar with the original and is continuous in $A$ in all smooth norms. The cutoffs are chosen independent of $A$. Use the disk north of the rim graph, on the side of increasing $l$ by the orientation of the positive Gauss map. Reflect the whole construction at the waist for the bottom.

## Length comparison in the mirror planes

For a mirror, restrict the support to normals $(\sin\theta,\cos\theta)$ in that plane. The horizontal and vertical position there is $h n+h'n'$, by symmetry. Its length from the pole to the rim is therefore
$$
 \int_0^{\beta_j} h(\theta)\,d\theta+h'(\beta_j)-h'(0).
$$
The first derivative at zero vanishes and the last endpoint data are fixed by the rim. This formula passes to the limit of the above construction as the analytic approximation converges, the extra widths shrink and the smoothing becomes arbitrarily small. For the integral the limit is simply $h_A$ computed from the original ring alone, by uniform convergence of support values. The rim derivative term tends to $a_j\cos\beta_j-z_j\sin\beta_j$. The derivative at zero remains zero.

For comparison, put
$$
 h^*_j=r+\max\{H\cos\theta,\ a_j\sin\theta+z_j\cos\theta\}.
$$
With the same endpoint terms its length expression equals
$\sqrt{a_j^2+(H-z_j)^2}+r\beta_j$. This follows by splitting the integral at $\tan\theta=(H-z_j)/a_j$. The actual limiting support dominates this one. For $j=s$ at every $A$, and $j=w$ at $A=0$, it exceeds it by less than $.004$ up to $\beta_j$. Here are the details.

* For $0\le\theta\le\pi/2$ consider the projected centers. The strong horizontal coordinates are at most $1.1034$. The inequality $Y_z+.604 |Y_x|<1.0246$ places the upper boundary below the line from $(0,H)$ to $(a_s,z_s)$ up to $.002$ vertical error and $.001$ horizontal error. Indeed at $a_s$ the difference between $1.0246-.604a_s$ and $z_s$ is less than $.0014$. Negative horizontal coordinates can be reflected. The two added kinds of centers project to horizontal zero there. In the weak plane at $A=0$ all the old horizontal coordinates are bounded by $.5302$ in magnitude and the heights are below $.5301$. Thus they satisfy the same segment comparison with errors $.002$ in each coordinate, and the added centers again have horizontal zero. These estimates bound the error in support.
* For $\pi/2\le\theta\le\beta_j$ a unit normal is a nonnegative combination of the horizontal unit normal and the actual rim normal. Its first coefficient is $\sin(\beta_j-\theta)/(-\cos\beta_j)\le1$. The second normal already supports at the rim, and the horizontal excess is less than $.002$.

It follows that the limiting strong length lies between $1.772$ and $1.782$ at both extremes of $A$, whereas the weak length is less than $1.52$ at zero. At $A=.53$ the projected added center has horizontal coordinate at least $a_w$ and height $H$. Up to $\pi/2$ compare with $(a_w,H)$ and thereafter with $(a_w,z_w)$. Integration now gives the lower bound
$$
 a_w+H-z_w+r\beta_w>1.803 .
$$
The strict opposite signs persist on the actual smooth family for sufficiently small choices of the extension and smoothing scales. Continuity gives equal lengths. The lengths from the original waist also agree since the entire continued strip uses unit geodesic distance in $l$. The reflected meridians are geodesics as fixed curves of reflections.

## Diameter, all normal offsets and reach

The waist and the support construction have $|X|<1.454$ with room. Indeed $|Y|+r<1.453$ on the original waist, the same bound with arbitrarily small loss persists on the extension, and $\sqrt{H^2+.53^2}+r<1.446$. The support upper bound gives the radius bound on a convex surface by testing in the direction of its position.

The ordinary radial test can fail near the weak rim. Instead take $P=\operatorname{diag}(1,1,.015)$ as in the waist proof. We claim on the whole surface
$$
 (X-rN)\cdot PN>0 .
$$
The waist including the extended collar satisfies it by construction. On the unsmoothed cap consider any maximizing center $Y$ in the hull at normal $n$. Its height is positive. Its horizontal component dotted with $n_H$ is nonnegative by horizontal central symmetry. This suffices if $n_z>0$. For $n_z\le0$ write $n$ in the direction $(e,\lambda)$ with $e$ a horizontal unit vector. At this azimuth let the rim direction be $(e,\lambda_0)$, with $\lambda_0\le\lambda\le0$, and let its center be $Y^0$. Then $Y_z\ge Y_z^0$ by the two support inequalities for $\lambda>\lambda_0$, with equality of the centers when the directions coincide. Also
$$
 e\cdot Y_H\ge e\cdot Y^0_H-\lambda(Y_z-Y^0_z)\ge e\cdot Y^0_H.
$$
At the rim $Y^0\cdot Pn_0>.19$, so $e\cdot Y_H>.19$. The remaining vertical contribution in the unnormalized direction is bounded below by $-.015(2.1)(1.025)$ from $n_{0,z}>-.894$ up to an arbitrarily small loss. Thus the claim holds strictly for every maximizing center and uniformly by compactness. After support smoothing it still holds. Indeed any limit of the positions minus $rn$ is a maximizing center by passage to the support inequalities and uniform support convergence.

All maps $X_s=X+sN$ for $|s|\le .291$ are immersions by the shape bounds. They satisfy $X_s\cdot PN>0$ as well. Project them onto the unit sphere along trajectories of $\exp(\tau P)$, each nonzero point lying on exactly one such trajectory and meeting the sphere once. This projection on the closed material sphere is a local diffeomorphism because $PX_s$ is transverse, hence a global diffeomorphism by compactness and simple connectivity. At a fixed projected direction the trajectory parameter is strictly increasing in $s$, with derivative $1/(PX_s\cdot N)$ by differentiating and taking the normal component. Consequently the normal cylinder is injective. Every nearest point projects along a normal, proving reach at least $.291$. These strict tests allow small smooth changes.

## A motion with the same four lengths, area and total mean curvature

Use the analytic initial curvature $\kappa$ just chosen and replace it by
$$
 (1-\varepsilon t)\kappa+\varepsilon t\,\bar\kappa,\qquad 0\le t\le1 ,
$$
where $\varepsilon>0$ is sufficiently small. This keeps the entire intrinsic waist and transition profile. Keep the previous positive cap support off an open collar of the positive ring, and interpolate in the common normal domain by a cutoff to agree exactly with the varied positive band near the ring. This is possible in the regular neighborhoods of the original band since the variation is small in smooth norms. The same bounds with strict margins persist and the spherical disks stay fixed.

Now choose a smooth symmetric bump on each of the two mirror types, in a narrow angular neighborhood of an interior point of its normal arc. Avoid the other type, the join and the pole. For a unit coefficient the length change is exactly the integral of the bump along that arc. Normalize to one on each reflected copy. Thus two small coefficients restore the two original lengths identically, preserving both mirrors. All choices on the bottom are reflections.

Two more bump functions supported away from the mirrors can fix the two remaining scalar integrals independently. For a support variation $\varphi$ compactly inside a positive cap, with $R_h=\nabla^2h+h\sigma$, the variations in area and integrated mean curvature (half the trace convention) are
$$
 \int \operatorname{tr}(R_h)\varphi\,d\omega,\qquad \int\varphi\,d\omega .
$$
Indeed area density is $\det R_h$, the cofactor of $R_h$ is divergence free by Codazzi, and mean-curvature density in normal coordinates is $\operatorname{tr}(R_h)/2$. The two weight functions are independent even away from mirrors. The retained collar with $K=.001$ has $\operatorname{tr}(R_h)\ge2/\sqrt{.001}$, whereas near the pole the trace is $.584$. Use neighborhoods near those values outside smaller protected collars and a smaller fixed polar disk, and include all symmetry copies. Choose the mirror bumps disjoint from these neighborhoods. The two-by-two derivative in these last coefficients is invertible. The implicit function theorem restores the full-sphere values by small continuous choices without changing the mirror lengths. Since the sphere consists of eight congruent sectors at each time, their areas also stay fixed.

## A common area form and the metric on all mirror curves

This last parametrization step states precisely which tensors have been matched. Write $p$ for the common waist-to-pole length and $l_0$ for the upper join in the positive band. In **unshifted** labels keep the mirrors at multiples of $\mathcal L$ in $u$. On $l_0\le l\le p$ choose a smooth positive profile $J_*(l)$ in the interior, equal to $J$ on a short initial collar and to
$$
 \frac{2\pi}{4\mathcal L}\,r\sin((p-l)/r)
$$
near the pole. Prescribe $\mathcal L\int_{l_0}^p J_*\,dl$ to be the actual area of one quarter of the upper cap. This is possible by taking the end collars sufficiently short and interpolating with an arbitrarily small positive interior value, then adding a nonnegative interior function. The reference metric is $dl^2+J_*^2du^2$, continued by the waist and reflection.

Parametrize the join and the round pole using their actual intrinsic collars. On every mirror use arclength $l$ from the waist. This matches on the overlaps and determines the angular directions at the pole by the fourfold spacing of the tangent rays. Extend to a smooth parametrization of each cap respecting the two reflections. For detail, one may first use a thin Fermi tube on each remaining compact mirror segment, with transverse coordinate equal to signed intrinsic distance in the reference metric and the same signed distance on the actual cap. On overlaps with the prescribed ends the two maps coincide since the end maps are local isometries matching the geodesic and side. The resulting boundary data on each remaining sector bound disks. Round the corners inside the prescribed neighborhoods and extend the collar diffeomorphism over the disk. This elementary disk extension uses smooth planar disk coordinates, straightening the collar to a product by its inward flow and extending an increasing circle diffeomorphism by interpolation of its angular lift to a rotation near the center. Here the physical sector is explicitly a sector in the normal sphere north of a smooth graph, so radial rescaling in polar angle away from the pole gives disk coordinates. At later times the prescribed maps are close to their initial maps and can also be extended by cutting off their small coordinate changes in fixed collars. Thus the construction can be continuous in smooth norms.

In each mirror tube the two area densities in these coordinates agree on the line, even where they differ nearby. Match them on a smaller tube by a change of transverse variable, integrating the densities from the line at fixed longitudinal coordinate. The derivative of this change is the identity on the line. It is the identity map on the protected end overlaps and respects the reflection. Cut off the transverse displacement on a slightly larger tube. This gives a diffeomorphism for sufficiently thin tubes as the displacement vanishes to second order. It preserves all three already matched metric components on each line.

The area error left on one sector is compactly supported in its interior with integral zero. A compactly supported divergence correction suffices. In oriented plane coordinates on the interior, write the two densities as $\rho_0,\rho_1$ and put $f=\rho_0-\rho_1$, $g(y)=\int f(x,y)\,dx$. For a smooth compactly supported $\chi$ with integral one, use
$$
 V_1=\int_{-\infty}^x(f(s,y)-\chi(s)g(y))\,ds,\qquad
 V_2=\chi(x)\int_{-\infty}^y g(s)\,ds .
$$
Choose the plane coordinates onto $\mathbb R^2$ so this compact support stays inside the open sector away from the protected ends, taking a slightly shorter protected collar if needed. The flow for $0\le\tau\le1$ with velocity $V/((1-\tau)\rho_0+\tau\rho_1)$ pulls the varying density back to $\rho_0$ since $\operatorname{div}V=f$. Use the same reflected changes on the other sectors. All compact supports and tube widths may be taken uniformly in the small motion.

Finally precompose by $u\mapsto u+t\mathcal L$ on the whole reference sphere. This is a smooth rotation at the poles and an isometry of the reference metric. Hence the area form is fixed globally, the two open polar disks and the full continued waist are exactly matched, and all three Gram entries agree along each current physical mirror. This does not assert equality away from these sets.

## The two witnesses

The opposite central waist points at $u=0,2\mathcal L$ start at distance $2b_y$ up to arbitrarily small approximation error. At $t=1$ they have distance $2b_x$ up to arbitrarily small changes. Half of the difference is $>.882$ and bounds the registered maximum displacement from below for either orthogonal sign. This exceeds $.3D_0$.

For the unmarked comparison, the negative locus is exactly the central annulus up to the two zero circles. Here $J'$ has the sign of $l$ off zero. The waist is its only closed geodesic as an image. Indeed at any positive maximum of $l$ on a unit geodesic one would have $l''=J'/J>0$, and the negative minimum is excluded in the same way. A congruence of the two closed images must carry this unique geodesic to the other waist. Its maximal plane curvature has strictly decreased at $t=1$ since $\kappa$ was nonconstant. There is no such congruence. Compactness after bounding translations gives strictly positive unmarked distance.

The remaining metric problem concerns the physical shapes in the open sectors of the two transition annuli. Equality on the four mirrors does not imply an intrinsic circle action or the positive-disk compatibility conditions on the rest of the cap.
