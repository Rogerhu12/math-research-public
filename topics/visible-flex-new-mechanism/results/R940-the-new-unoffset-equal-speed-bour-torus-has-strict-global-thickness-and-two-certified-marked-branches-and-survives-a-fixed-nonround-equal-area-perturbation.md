# A closed nonround family with a fixed material area form, a uniform normal tube and marked and unmarked motion

The input is the [unoffset material axis](R940-tubular-surfaces-about-unoffset-material-bour-curves-have-one-exact-axis-speed-and-two-explicit-metric-coefficients-for-nonround-sections.md) selected by the actual physical clearance program. Its pitch goes from the stored binary value \(+0.22803237649620148\) to \(-0.35569058821350036\). Its fixed circular radius is the binary value \(R=0.3185777965029322\). The proof covers the entire closed pitch interval and all circle parameters.

## The continuous curve and its global tube

In cylindrical coordinates let \(f=F+b\sin2u+j\sin4u\), \(d=f'\), \(w=-\sin u-3k\sin3u\), \(m^2=d^2+w^2\). The actual speed \(L^2=m^2+f^2g'^2\) is identical across pitches. For each interval of \(v^2\), directed endpoint signs and a strictly negative second derivative enclose a critical point of \(S=d^2f^2/[m^2(f^2-v^2)]\) near the selected peak. The interval Newton method encloses its position and its value \(S_*\) throughout the slab. With this critical point \(u_*\) the exact polynomial
\[
 S_*m^2(f^2-v^2)-d^2 f^2=\sin^2(u-u_*)Q(u)
\]
has \(Q\) explicitly represented by its Laurent coefficients. The positive interval radicals on the complete material cover certify \(Q>0\) everywhere. Consequently the selected critical point is the unique maximum per half-period and these branches glue across pitch slabs. The signed radical is \(\sin(u-u_*)\sqrt{Q/[S_*m^2(f^2-v^2)]}\). Its antiperiodicity supplies both primitive closures, including at zero pitch. The returned physical curve and its derivatives therefore use the same global phase lift.

With \(S_0=586/1000\) the directed test \(|C'|^6-S_0^2|C'\times C''|^2>0\) used 626,956 rectangles in its subdivision tree. Its 362,630 terminal rectangles cover the full pitch-angle domain. Every speed was positive and no negative or unresolved test remained. The separately integrated initial world boxes give \(D_0<2.622840899897241\) for the whole circular tube, including both offset radii.

A curve of curvature less than \(1/S_0\) has no chord perpendicular to its departure tangent on an arc of length in \((0,\pi S_0)\). Indeed the projection of that chord onto its initial tangent is at least \(S_0\sin(\ell/S_0)>0\) by integrating the tangent-angle bound. On 128 pitch slabs and 768 closed angle intervals the product tests then exclude a critical chord of length at most \(2S_0\) between all other material intervals. The first run eliminated 18,251,018 pairs by the arc-length condition, 19,545,726 by their world chord, 393 by the first tangent and 192 by the second tangent. Of the 37,797,888 pairs, exactly 559 remained. Only those 559 products were subdivided fourfold in each of their three parameters. All 35,776 children had chord strictly longer than \(2S_0=1.172\). No primitive interval was discarded. The same predicates exclude a self-intersection. The first-contact argument for a smooth compact curve's normal disk bundle gives \(\operatorname{reach}(C_v)\ge S_0\). The full circular torus therefore satisfies
\[
 \operatorname{reach}(\partial(C_v+B_R))\ge \min(R,S_0-R)>0.26742220>D_0/10
\]
for every pitch.

## Two orthogonal movement branches

At each endpoint, interval evaluation of the actual periodic primitives, unit tangent and two registered section directors encloses 1,024 material points. The maximal Euclidean errors relative to integer reference points are below 0.000947 at the initial pitch and 0.001344 at the final pitch. Both independent orthogonal branches use nonnegative rational weights supported at these true registered labels. Translation is eliminated by centering the two weighted clouds. For each sign, reflect one coordinate as necessary and let \(K\) be the integer-scaled symmetric Davenport matrix of the resulting cross covariance. Optimizing the unit quaternion gives its largest eigenvalue. After subtracting the chosen squared residual threshold, all four leading principal minors of the corresponding upper test matrix are strictly positive integers. The two point-box errors are subtracted from each weighted root-mean-square displacement by the triangle inequality. Taking the smaller of the two signs and the rigorous diameter upper bound proves
\[
 \delta_{\rm mat}>0.35256034D_0.
\]
A terminal material chord gives a diameter lower bound. Subtract the initial diameter upper bound and halve the difference to obtain
\[
 \delta_E>0.15500969
\]
for unmarked image motion modulo Euclidean congruence.

## A single nonround family on the entire time interval

The inequalities just proved are strict and uniform. For example choose \(r=0.264\), between the certified \(D_0/10\) and the circular normal-tube bound. The real centered support perturbation
\(h_v(u,\theta)=R[1+a(v)(-1-0.12\cos u)\cos2\theta]\) has constant mean \(R\). The [area excess equation](R940-tubular-surfaces-about-unoffset-material-bour-curves-have-one-exact-axis-speed-and-two-explicit-metric-coefficients-for-nonround-sections.md) has a positive uniformly nondegenerate quadratic coefficient. Thus every sufficiently small fixed positive total-area excess gives a smooth family of positive amplitudes, one at every pitch, tending to zero uniformly in the spatial \(C^2\) norm. Choose one such excess once for the whole family.

To make the openness of the physical tube explicit, a centered strictly convex section containing its origin is a radial graph on the normal circle bundle. Write \(A=|P|\) for its radial height and \(c\) for the normal's dot product with \(P/A\). On the reference circles \(A=R,c=1\). On the compact family of sufficiently small perturbations \(\min(A,S_0-A)c>r\) and the true surface shape operator has norm less than \(1/r\), by strictness and spatial \(C^2\) convergence. The [two offset-layer inequalities](R940-the-entire-bour-spine-has-uniform-reach-and-a-small-normal-tilt-controls-both-global-offset-layers-of-the-return.md) make every offset through \([-r,r]\) a one-sheeted radial graph and each ray intersects these graphs in strictly increasing order. The diameter stays below \(10r=2.64\) and the finite marked and unmarked inequalities persist. For instance one can choose the single excess sufficiently small that \(\delta_{\rm mat}>0.34D_0\) and \(\delta_E>0.15\) for this nonround family; here \(D_0\) is the actual initial diameter after the perturbation.

The [marked area registration](R940-equal-area-nonround-bour-tori-admit-a-single-material-area-form-with-all-signed-motion-witnesses-fixed-and-arbitrary-convex-section-asymmetry.md) now makes the area form identical at every material point for every time. It fixes all the selected orthogonal movement marks and leaves the physical tori unchanged. This proves exact equality of the metric determinants in the resulting single registration. The two remaining components of the full common metric are open. The substantially larger 13-phase nonround numerical input with area excess 0.0004377433061746 is priced separately and does not inherit the continuous perturbation certificate.

## Reproducible computations

The initial interval code is fcf72283ddd78ab24741662e1e9ae7115ab08c32, blob 37d04858007890009979ad1008ea4f7b84759f05, with driver c3d01e8faf841611ca5938c802ed6ef37b6f7c30, blob b7661cf83739a07888707adcd17388a8a6690dde. [Run 48028716535](https://github.com/Rogerhu12/math-research-public/actions/runs/48028716535), job 147347896759, saved the 559 exact unresolved parent products, parameters, initial diameter bound and grouped counts. Artifact 16152852014 has 4872 bytes and SHA256 `7db4ab26529eb1b96217c90f925b7c87ed83252846acf3dcbebc19f04b7d3866`.

The continuation and endpoint determinant sources are a9715e70b156368a0d6c15026a53eefa39f91ee6, blob 141dfbf12d091869c47460b120e7d6a28b072936, and 5c1504ec36edf035c5d76b7ff2c663da8344b07f, blob 8dcfc1baae4ba8149729234a073889c951475a2e. The first manifest stopped at a missing witness-module dependency before any pair checks. [Run 48031776937](https://github.com/Rogerhu12/math-research-public/actions/runs/48031776937), job 147358337888, read the original archive, verified its hash and continued only the saved 559 boxes. Artifact 16154357465 has 115272 bytes and SHA256 `1902fc46c8dfefc6ee9a86949f17390cc35f4ec207edbf06ec758b6b1756c7e4`. It includes the interval endpoint positions, both signed integer witnesses with all minor values and the exact rational movement bounds.

The later [intrinsic normal-holonomy estimate](R940-the-normal-holonomy-of-the-certified-closed-bour-axis-forces-more-than-265-ppm-of-metric-distortion-under-every-continuous-material-registration.md) gives a 265.228 ppm lower bound on the common-metric defect of this circular family under arbitrary continuous material registration. A sufficiently small neighborhood of this same family in the physical first derivatives also misses the one-ppm threshold. The thickness, marked displacement and common area form estimates above remain valid for their stated objects.
