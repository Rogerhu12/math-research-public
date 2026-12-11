# R1869 The cost of an initial path with small intrinsic turning between opposite four-turn mouths

## Statement

Take either the R1777 belt or its period and width variants in R1861, or the numerical variant below with the same terminal panel data. Use the two upper labels
\[
 P=(d,w),\qquad Q=(3d,w)
\]
in flat belt coordinates. Suppose the completed surface carries a fixed material metric and the prescribed terminal belt. Put \(r=D_0/10\), assume terminal reach at least r, and write
\(D=2(d/2+w)\).
The hard unit-curvature patch ensures \(r\le1\) and here \(D>2\pi r\).

For **every** initial unit-speed \(C^2\) path of length L from P to Q with the indicated endpoint tangents
\[
 \dot\gamma(0)=\partial_Y,\qquad
 \dot\gamma(L)=-\partial_Y,
\]
let \(k_g\) be its intrinsic geodesic curvature. The path may pass through any parts of the completed surface. It need not be minimizing or geodesic. No mirror, star shape, polar placement or genus hypothesis is used. A necessary inequality is
\[
 \boxed{\quad L+2\int_0^L\big(\sqrt{1+r^2 k_g^2}-1\big)\,ds
             \ \ge\ D+2\pi r .\quad}                           \tag{1}
\]

In fact the integral need only cover the first and last \(\pi r\) portions when \(L\ge D\). If \(L<D\) the ordinary chord estimate already precludes the proposed motion.

To allow completely arbitrary endpoint tangents, let \(\delta_0,\delta_1\in[0,\pi]\) be their intrinsic angles to the two displayed target tangents. Then one may add
\[
 r\sum_{i=0}^1(\delta_i+\sin\delta_i)
\]
to the left of (1). Thus minimizing a length-plus-turning functional on the initial metric, with or without fixed endpoint directions, gives a test against every terminal completion.

## Proof

Both indicated material derivatives point along the positive x axis in the terminal embedding. The directed chord goes exactly along negative x and has length D. This uses the actual flat panels at \(X=d,3d\), where the sign of k is negative in the terminal pose. For arbitrary endpoint tangents the angular distances from the directed chord are exactly \(\pi-\delta_i\) by the common first form.

The geodesic curvature magnitude of the marked path is unchanged by an exact isometry. This follows from the common metric and its first derivatives, available for spatially \(C^2\) embeddings. Terminal normal curvature has magnitude at most \(1/r\) by reach. Therefore the terminal unit tangent has spherical speed at most
\[
 1/r+p(s),\qquad p(s)=\sqrt{1/r^2+k_g(s)^2}-1/r .
\]

For each of the two disjoint end intervals of length \(\pi r\) let \(p_i\) denote the integral of p there. At distance u from the corresponding endpoint, its tangent makes angle at least
\[
 (\pi-\delta_i-p_i-u/r)_+
\]
with the chord. Its contribution to the projection deficit \(L-D\) is therefore at least
\[
 r(a_i-\sin a_i),\qquad a_i=(\pi-\delta_i-p_i)_+.
\]

The function \(x-\sin x\) is increasing and 2-Lipschitz on \([0,\pi]\). Hence this contribution is at least \(r(\pi-\delta_i-\sin\delta_i-2p_i)\). Adding the two estimates proves the claim.
## A quantitative consequence

For either fixed-end case the inequality also implies
\[
 \begin{split}
 r^2\int k_g^2\,ds&\ge D+2\pi r-L,\\
 2r\int |k_g|\,ds&\ge D+2\pi r-L .
 \end{split}
\]
These follow from \(\sqrt{1+x^2}-1\le\min(x^2/2,|x|)\). Even a short path whose geodesic curvature is small in an integral norm can therefore be incompatible with the intended hard motion.

For \(d=6.855,\ w=1.015,\ r>.98\), a length below 12.7 requires
\[
 \int k_g^2\,ds>2.3,\qquad \int |k_g|\,ds>1.15 .
\]
No choice of the terminal free shapes changes these bounds. They persist with a strict margin under sufficiently small \(C^2\) changes of the initial embedding along a fixed path with the endpoint registration retained. This last observation uses continuity of the initial length and geodesic curvature of that regular material path.

For a symmetric initial example one may take the upper arc of the xz mirror through the two marked mouths whenever it follows the two stated endpoint directions. Its acceleration lies in the normal line, so \(k_g=0\). Formula (1) then requires length at least \(D+2\pi r\) for the *actual* arc. No intrinsic minimality of the arc is needed.

For an asymmetric initial example the path can first be chosen by any geometric or variational construction. All tests above use only its ordinary length and intrinsic turning in the initial metric. In particular they do not assume that its terminal image stays in a plane. The lower bound for a single path gives an obstruction if that path is available. Its absence is no sufficiency claim for closing the remaining metric.

## Pairing upper and lower routes removes any height choice

Assume now \(d=6.855,\ w=1.015\), and the remaining constants and initial phase of R1777. Take the indicated positive-to-negative x path on the upper mouth pair. Also take a positive-to-negative y path on the lower pair with \(X=2d,0\), \(Y=-w\) and the downward and upward belt directions \(-\partial_Y,\partial_Y\). The hard J map takes the upper ordered data to the lower ordered data, including all tangents. The unknown free surfaces and the chosen paths need not be related by J.

The initial upper endpoints have positions \((\pm x_i,0,z_i)\) and the lower endpoints have positions \((0,\pm x_i,-z_i)\), with
\[
 x_i<3.02,\qquad z_i>.98 .
\]
These follow from R1849 by adding \((6.855-6.54)/2+.7(1.04-1.015)\) to its initial horizontal coordinate and subtracting \(\sqrt{.51}(1.04-1.015)\) from its height. At the terminal time the two horizontal radii are \(x_f=d/2+w=4.4425\). Thus each chord has length \(2x_f\).

Let \(z^+\) be the maximum height on the upper chosen path and \(z^-\) the minimum on the lower path. Use the following nonnegative quantity V, where TV denotes ordinary total variation of a coordinate along the given path.

\[
 \begin{split}
 V={}&(\mathrm{TV}_+ x-2x_i)+\mathrm{TV}_+ y+
        [\mathrm{TV}_+ z-2(z^+-z_i)]\\
   &+(\mathrm{TV}_- y-2x_i)+\mathrm{TV}_- x+
        [\mathrm{TV}_- z-2(-z_i-z^-)] .
 \end{split}
\]

The sum of the two lengths is at most the sum of all these coordinate variations before subtraction. Because \(z^+-z^-\le D_0=10r\), the sum is at most
\(4x_i+20r-4z_i+V\).
Apply (1) twice to obtain
\[
 V+2\int_{\rm two\ paths}
       (\sqrt{1+r^2 k_g^2}-1)\,ds
 \ \ge\ 4(x_f-x_i+z_i)-(20-4\pi)r\ >2.17 .
\]
The last comparison uses only \(r\le1\). The same angular endpoint corrections apply to nonregistered path directions.

In particular a planar initial upper geodesic in the xz plane and lower geodesic in the yz plane cannot both have monotone horizontal coordinates and one rise and fall of the upper height and one fall and rise of the lower height. These conditions give \(V=0\), and both turning integrals vanish. This argument does not impose a common polar height, global reflection, J symmetry, or monotone polar angle. The two geodesics can lie on unequal shoulders. It also quantifies the combined variation and intrinsic bending needed when using general paths.

For the original \(d=6.54,w=1.04\), substitute \(x_i<2.8214,\ z_i>1.0158,\ x_f=4.31\). The same right side exceeds 2.58. Increasing only d as in R1861 adds the same amount to the initial and final radii and preserves this last difference.
