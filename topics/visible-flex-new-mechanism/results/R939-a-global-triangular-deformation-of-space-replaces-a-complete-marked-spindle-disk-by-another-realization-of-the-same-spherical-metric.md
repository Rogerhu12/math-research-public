# Replacing the entire marked polar disk by a global ambient diffeomorphism

A physical spindle cap admits a change of anisotropy which is exact on an open disk, fixes an opposite open half-space and extends to one map on all of space. The parameter is available in addition to the rigid position of each cap. The [existing cap formula](../scripts/r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder.py) supplies its Cartesian two-jet. The [earlier wide-cap change](../scripts/r938_change_the_anisotropy_and_axis_of_the_actual_nonround_wide_polar_disk_and_transport_its_whole_spatial_annulus.py) uses normal feet. Here a triangular extension has a sufficient global injectivity bound independent of the derivatives of the horizontal cutoffs.

## Parameters and the actual cap

Let $0<h_0,h_1\le1$, $S>0$, and choose $\alpha_+>\alpha$ with $\alpha_+<\pi\min(h_0,h_1)/2$. For $|v|,|w|\le\alpha_+$ write

$$E_h(v)=\int_0^v\sqrt{1-h^2\sin^2 s}\,ds,\qquad Y_h(v,w)=(S E_h(v),S h\cos v\sin(w/h), H-S h+S h\cos v\cos(w/h)).$$

The original material disk is obtained by $v=\arcsin(\sin a\cos u)$ and $w=\arctan(\tan a\sin u)$ for $a\le\alpha$. Its intrinsic metric in $(v,w)$ is $S^2(dv^2+\cos^2 v\,dw^2)$ for every $h$. The longitude restriction makes the physical sine coordinate invertible on a larger open disk. Rigid conjugation allows the horizontal spindle axis to have any azimuth.

Take an odd smooth nondecreasing saturation $p(x)$ with $0\le p'\le1$, equal to $x$ on $|x|\le S E_{h_0}(\alpha_+)$, and with range in $[-S E_{h_0}(v_*),S E_{h_0}(v_*)]$ for a fixed $v_*\in(\alpha_+,\pi/2)$. Choose a second odd saturation $k(y)$, likewise with $0\le k'\le1$, equal to $y$ on $|y|\le\sin(\alpha_+/h_0)$. Require $|k|\le\sin\theta_*$ for some $\alpha_+/h_0<\theta_*<\min(\pi/2,\pi h_1/(2h_0))$. Such functions follow by integrating a positive smooth cutoff of the identity derivative; compact flat tails can be used.

Define the following scalar functions of the old ambient horizontal coordinates:

$$\eta=E_{h_0}^{-1}(p(x)/S),\quad y_s=y/(S h_0\cos\eta),\quad \theta=\arcsin k(y_s),\quad \xi=h_0\theta/h_1,$$
$$f=x+S(E_{h_1}(\eta)-E_{h_0}(\eta)),\quad g=y+S\cos\eta(h_1\sin\xi-h_0\sin\theta),$$
$$d=S\cos\eta(h_1\cos\xi-h_0\cos\theta)-S(h_1-h_0).$$

On the true open cap these are, pointwise at the same material point, its new $x$, new $y$, and the change of its $z$. The two triangular derivatives satisfy

$$f_x=1-p'(x)+p'(x)\frac{E_{h_1}'(\eta)}{E_{h_0}'(\eta)}>0,\qquad g_y=1-k'(y_s)+k'(y_s)\frac{\cos\xi}{\cos\theta}>0.$$

For $h$ between the two parameters, put $b=h_0\theta/h$. The derivative in $h$ of $h\cos(h_0\theta/h)$ is $\cos b+b\sin b$. For $|b|<\pi/2$ this belongs to $[1,\pi/2]$. Since $0<\cos\eta\le1$, the derivative of the physical height change has absolute value at most $S$. Therefore $|d|\le S|h_1-h_0|$ everywhere.

## A globally invertible physical extension

Choose a height cutoff $\gamma(z)\in[0,1]$, zero below the fixed lower collar, one throughout a neighborhood of both the old and new material cap disks, with

$$S|h_1-h_0|\,\|\gamma'\|_\infty<1.$$

First set $Z=z+\gamma(z)d(x,y)$. At fixed $(x,y)$ this is strictly increasing, tends to both infinities and fixes the lower half-space. Then at this fixed $Z$ set

$$X=x+\gamma(Z)(f(x)-x),\qquad Y=y+\gamma(Z)(g(x,y)-y).$$

The two horizontal diagonal derivatives at fixed $Z$ are positive by the preceding inequalities. The two one-dimensional maps are proper because their shifts are bounded. For any output one thus solves uniquely for $x$, then $y$, then $z$; the derivative of every scalar inverse is finite locally. The determinant is exactly

$$(1+\gamma'(z)d)\,[1+\gamma(Z)(f_x-1)]\,[1+\gamma(Z)(g_y-1)]>0.$$

This proves a global orientation-preserving diffeomorphism of the chosen differentiability class. Cutoffs of class $C^2$ suffice for a $C^2$ family. For a quintic smoothstep on a height window of width $L$, $\|\gamma'\|_\infty=15/(8L)$, providing a concrete permissible interval in $h_1$. On each complete true cap both height cutoffs equal one, before and after its move. Hence the new body has the specified exact material cap and its open collar. On a reflected lower half of a sphere the construction may be reflected, with an intervening fixed open slab about the waist. Compactness of a parameter interval and strict uniform margins allow the same two cutoffs throughout a movie. The map preserves embeddedness of every inherited closed embedded body. Its normal tube, curvature and the free bridge's induced metric must still be assessed on the changed body. For a fixed initial frame and unchanged opposed terminal pole heights, its initial diameter and pole-based Hausdorff lower bound are retained.

## Continuing a local cap through the round realization

The construction also allows $h_1>1$ for a genuine local cap. Keep $h_0\le1$ and require $h_{\max}\sin v_*<1$, where $h_{\max}=\max(h_0,h_1)$. Both squared factors $\cos^2\eta$ and $1-h^2\sin^2\eta$ are then strictly positive throughout the saturated longitude and the whole parameter interval. Every displayed derivative and monotonicity proof still applies. With $s=\sin\eta$, $x=\cos^2\eta$, $y=1-h^2s^2$, real evaluation uses the symmetric Carlson integrals $F_h=sR_F(x,y,1)$ and $E_h=F_h-h^2s^3R_D(x,y,1)/3$. Smoothness across $h=1$ follows directly from differentiating the defining finite longitude integrals under their uniform positive lower bound.

For the whole intrinsic disk of radius $\alpha_+$, the spherical-coordinate map $(v,w)\mapsto(v,w/h)$ has operator norm at most $\max(1,1/h)$ between the two unit-sphere metrics. Its image lies in a polar disk of radius $\alpha_+\max(1,1/h)$. Thus the entire physical cap stays above
$$H-S\max\{h_{\min}[1-\cos(\alpha_+/h_{\min})],\ h_{\max}[1-\cos(\alpha_+)]\}.$$
Here $h_{\min}\le 1\le h_{\max}$ when the interval crosses 1. For $h\le1$ the first endpoint bound suffices, since the derivative of $h(1-\cos(\alpha_+/h))$ has sign $1-\cos v-v\sin v<0$ for $0<v<\pi/2$. Choosing the upper plateau below this bound puts both the old and the new entire open disk in that plateau. This extension allows a free body to continue past a round terminal cap, while only requiring real longitudes in the material disk and its fixed neighboring region.

## Displacing the intrinsic pole across spindle latitudes

Start with the round cap $h_0=1$ of radius $S$ centered at $C=(0,0,H-S)$. Rotate its material sphere by angle $t$ about the horizontal $y$ axis through $C$. In the coordinates of this turn the material polar point has latitude $t$; the original cap and an open collar of geodesic radius $a$ lie in the enlarged region of angular radius $a+|t|$ about the original north direction. Choose the elliptic and sine-branch saturations above for this larger region and for the whole chosen range of $h$. Write $d, f-x,g-y$ for the three ungated displacements above, in these rotated coordinates. Use an even $C^3$ cutoff $m(x)$ equal to one for $|x|\le b$, zero for $|x|\ge B$, and satisfying $|m'|\le35/(16(B-b))$. The three updates, in their actual order, are

$$
Z=z+\chi(z)m(x)d,\quad
X=x+\chi(Z)m(x)(f(x)-x),\quad
Y=y+\chi(Z)m(X)(g(x,y)-y).
$$

Rotate the result back about $C$. At a fixed old $x,y$ the first operation is increasing in $z$ under the previously proved margin $1-\|\chi'\|S|h-1|>0$. At fixed $Z$, the second has derivative at least
$$
\min(1,\inf f')-\frac{35\sup|f-x|}{16(B-b)}.
$$
If this is positive it gives the old $x$ from the new $X$. With $Z,X,x$ determined, the third operation is an increasing convex interpolation of $y$ and $g(x,y)$. Each one-dimensional equation differs from the identity by a bounded function and is onto. These successive inverses give the entire space diffeomorphism. Both $\chi$ factors must be one on the old and changed enlarged disks, and both lateral gates must be one there. The respective actual lateral coordinates have bounds $S\sin(a+|t|)$ and $S E_{h_{\min}}(a+|t|)$, since $E_h$ decreases with $h$ on the positive branch. Both must lie below $b$.

For the old round disk $f'\ge\min(1,d_*/\cos v_*)$, where $d_*=\sqrt{1-h_{\max}^2\sin^2v_*}$ and $v_*$ is the saturation latitude. This follows from monotonicity of the squared ratio $(1-h^2\sin^2v)/(1-\sin^2v)$ in $\sin^2v$ and the bound on the derivative of the odd saturation. A uniform displacement bound follows by integration in the shape parameter,
$$
 |f-x|\le S|h-1|\,h_{\max}\,(v_*/2-\sin(2v_*)/4)/d_* .
$$
If this map changes any point then its old rotated coordinates have $z>z_{\rm lo}$ and $|x|<B$. In the original world its height therefore exceeds
$$
 (H-S)(1-\cos t)+z_{\rm lo}\cos t-B|\sin t|.
$$
When $z_{\rm lo}\ge H-S$ the minimum over $|t|\le t_*$ occurs at $t_*$. A positive bound fixes a complete original lower half-space pointwise. The upper deformation and its horizontal reflection can then be applied in either order on the complete body. Each preserves its open half-space by global injectivity. In particular there is no need to assume a diameter bound on far points to obtain this separation.

On the entire hard open disk the new map is exactly the rotated material sphere embedded by the original $Y_h$ and then rigidly rotated back. The hard metric remains $S^2$ times the unit spherical metric in the original material coordinates. At its marked polar point, putting $d=\sqrt{1-h^2\sin^2t}$, the two curvatures in magnitude are $h\cos t/(Sd)$ and $d/(Sh\cos t)$. For fixed $h\ne1$ and $0<|t|<\pi/2$ they distinguish this marked point from the old polar point at $t=0$ (for $h>1$ the first stays strictly above $1/S$, for $h<1$ it stays strictly below). An upper material phase or a rigid post-rotation of the previous marked cap preserves that polar pair. The [implementation](../scripts/r939_tilt_the_true_spherical_material_pole_across_the_latitudes_of_a_nonround_spindle_cap_by_a_globally_supported_three_step_map.py) uses these triangular stages, their physical two-jets and their derivative with respect to $h$. The free annulus still needs its own metric and curvature measurements.

### One uniform box for the actual tilted spindle disks

Use the exact decimal data $S=1.49$, $H=1.796$, $\alpha=.723$, collar width $.009$, $|t|\le.15$, $.91\le h\le1.14$, $b=1.30$, $B=2.17$, and $z_{\rm lo}=.395$, $z_{\rm hi}=1.15$. The enlarged intrinsic angular radius is $.882$. With the midpoint saturation latitude $v_*=(.882+\arcsin(1/1.14))/2$, one has $.975<v_*<.977$, $d_*>.322$, $\cos v_*<.562$ and $\sin(2v_*)>.92$. The derivative bound above gives $\sup|f-x|<1.365|h-1|$. Hence the two triangular derivative bounds are greater than .395 and .09, respectively. Both hard lateral coordinates lie below 1.30: for the potentially larger new one,
$$
 1.49 E_{.91}(.882)
 \le1.49\{.882-(.91^2/2)(.882/2-\sin(1.764)/4)\}<1.20 .
$$
The two enlarged rotated disks stay above the height cutoff since $H-S\max\{.91[1-\cos(.882/.91)],1.14[1-\cos(.882)]\}>1.17$. In the original coordinates the unchanged open lower half-space extends above $.0697$. After rotating back the complete changed hard disk has height greater than
$$
 H-S[1-\cos(.732)]-.14[S+1.365\sin(.15)]>1.17.
$$
These conservative inequalities follow, for instance, by alternating sine and cosine polynomials through degrees 11 and 12 with the first omitted terms. For the inverse sine interval compare $\sin(2v_*-.882)$ with $1/1.14$ at the two proposed endpoints. The new source disc and both stage cutoffs have strict margins throughout the whole box.

Both signed normal distances through $.36$ are injective on every one of these complete disk patches. This can be checked on the enlarged surface of revolution before undoing the last rigid rotation. Allow $|v|\le .882$ and every azimuth once. Put $d=\sqrt{1-h^2\sin^2v}$. At signed distance $s$ its axial position and radial distance about the horizontal spindle axis are
$$
 x_s=S E_h(v)+s h\sin v,\qquad R_s=S h\cos v+s d.
$$
Here $d>.47$, $\cos v>.63$, hence $R_s>0$ and $\partial_v x_s=S d+s h\cos v>0$ for $|s|\le .36$. The admissible $x$ intervals expand at both ends as $s$ increases. At fixed $x$ their radial derivatives satisfy $\partial_s R_s|_x=1/d>0$, using $\partial_v R_s/\partial_v x_s=-h\sin v/d$. This proves injectivity within and across the signed layers on the enlarged band, including the tilted patch. On the hard patch the principal curvature magnitudes are bounded by $1.14/(1.49\cdot .47)<1.63$ and $1/(1.49\cdot .91\cdot .63)<1.18$. The material angular disk stays inside a single spherical chart; the larger comparison uses each physical azimuth modulo $2\pi$.

A subsequent rigid height change of magnitude at most $.16$ leaves the upper hard patch above $1.01$. Thus a hard waist-and-shoulder strip contained in $|z|<.06$ remains disjoint from both signed $.36$ layers of either polar patch, by the physical height gap $>.95$. The same gap covers the reflected lower polar patch. These conclusions apply to the explicitly prescribed hard pieces throughout the parameter box. The connecting annuli still require their own global normal-tube and material metric estimates.
