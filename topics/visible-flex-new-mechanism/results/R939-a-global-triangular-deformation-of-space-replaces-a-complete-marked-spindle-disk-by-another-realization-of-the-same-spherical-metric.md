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
