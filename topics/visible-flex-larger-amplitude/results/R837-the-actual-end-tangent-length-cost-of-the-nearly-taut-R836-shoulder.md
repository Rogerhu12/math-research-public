# R837. The reach-constrained endpoint tangents exclude the particular nearly taut R836 shoulder

For a compact \(C^2\) embedded surface of reach at least \(r\), let \(p,q\) be two marked points, \(a=|q-p|>0\), \(e=(q-p)/a\), and
\[
 z_p=|\nu_p\cdot e|,\quad z_q=|\nu_q\cdot e|,\qquad
 \theta_i=\arcsin z_i .
\]
For any unit-speed minimizing surface geodesic of length \(l\) from \(p\) to \(q\), its ambient curvature is at most \(1/r\). Indeed the geodesic acceleration is normal and the shape-operator norm is bounded by inverse reach. The argument also works at \(C^2\) regularity: a minimizing curve exists for the compact induced \(C^1\) metric, the variational equations give continuous acceleration in a chart, and its ambient acceleration is the normal second-form term.

The initial and final tangents must make angles at least \(\theta_p,\theta_q\) with \(e\), because they lie in the two actual tangent planes. Along a curve with curvature bounded by \(1/r\), its spherical tangent can turn by at most arclength divided by \(r\). Integrating the displacement component along \(e\) gives
\[
 a\le\int_0^l
 \cos\left(\max\{0,\theta_p-s/r,\theta_q-(l-s)/r\}\right)\,ds. \tag{1}
\]
In particular, if \(l\ge r(\theta_p+\theta_q)\), then
\[
 l\ge a+r\big[(\theta_p-\sin\theta_p)+(\theta_q-\sin\theta_q)\big]. \tag{2}
\]
The one-endpoint version only requires \(l\ge r\theta_i\). Any *upper* bound on \(l\) from a true material comparison path can be used. Neither a bound on derivatives of an approximate metric nor a claim that the original path is a geodesic of the new surface is needed. If the two end intervals overlap, (1) remains valid.

## The R836 early lifted edge

Take the actual upper transverse, negative axial shoulder in R836. Its material central point and actual negative cap endpoint have a comparison path of original plain length \(T=.205\pi/2+.000001+.006\). Even on the pre-bent reference and with the full allowed relative Gram tolerance \(10^{-6}\), the true surface distance obeys
\[
 l \le T(1+3\epsilon)\sqrt{1+10^{-6}} < .3281 .
\]
At the early phase when the central material line has been raised to its prescribed mean-height chord \(a_0=.3265\), let \(D\) be the actual horizontal cap half-chord direction. The negative-edge displacement has horizontal magnitude \(d=J-B>.202\) in direction \(D\) and true length \(a\in(a_0-.00025,a_0+.00025)\). The corresponding negative cap normal is horizontal with \(-\nu_q\cdot D>.99\) at this part of the transition. It follows that \(z_q>.61\). The required reach exceeds \(r=.1799\) by the R825 diameter bound. Since \(r\theta_q\le r\pi/2<a\le l\), the single-end version applies and yields
\[
 l>.32625+.1799\,(\arcsin(.61)-.61)>.334 .
\]
Thus the lifted nearly taut shoulder specifically prescribed in R836 cannot be realized even at the allowed relative Gram tolerance. Its actual endpoint chord and both oriented normal-ball tests from R836 are insufficient. For example, a total displacement of the two endpoints below .001 and a negative-cap unit-normal perturbation below .01 still leave an upper bound \(.3281\) incompatible with (1), if the same material metric condition is retained: then \(a>.32525\) and \(z_q>(.202(.99)-.001-.327(.01))/.328>.592\).

## The same specified final circular field

One can also test the actual last phase of this same R836 construction. The negative cap endpoint here is still the straight material endpoint with the same upper length bound. At the last phase R835 gives the plain separation components \(0\le J_m<.124,\ .531<J_n<.672\). Restoring the actual shifts from R836 of at most .00271 in total horizontal separation gives
\[
 .047<d=J-.30\sin(.8)<.128 .
\]
The horizontal cosine factor \(g=-\nu_q\cdot D>.97\) holds on the negative side: the lower cap angle on this real rising lobe differs from zero only by \(b_0\), and the measured comparison bound is \(D\cdot n>.972\). Put \(s_0=\sin(.8),c_0=\cos(.8)\) and \(v=\sqrt{.3265^2-d^2}\). The actual vertical difference \(v'\) from the chosen central edge to this cap differs from \(v\) by less than .00025. Thus \(v'>.2997\), \(a\in(.32625,.32675)\). At the negative edge \(\nu_p=-s_0D+c_0e_z\), and the cap normal remains horizontal. This gives
\[
 z_p=\frac{c_0v'-s_0d}{a}>0,\quad z_q=\frac{gd}{a},\qquad
 z_p+z_q>\frac{.696(.2997)+(.97-.718)(.047)}{.32675}>.673 .
\]
The two angles do not overlap for (2): \(z_p\le c_0<.697\), \(z_q\le.128/.32625<.393\), and \(r(\arcsin(.697)+\arcsin(.393))<.22<a\). Using \(\arcsin z-z\ge z^3/6\) for \(0\le z<1\) and \(z_p^3+z_q^3\ge(z_p+z_q)^3/4\), (2) implies
\[
 l>.32625+.1799(.673)^3/24>.3285 .
\]
The actual available length is below .3281, so the particular final field with constant target chord .3265 is also ruled out. These estimates use the finite prescribed positions and true normals at the same R833 material port. They do not exclude rotating the flat material directions, choosing a different transverse profile or matching a shorter actual edge chord. A succeeding construction must pay the entire shoulder length and endpoint frame together.
