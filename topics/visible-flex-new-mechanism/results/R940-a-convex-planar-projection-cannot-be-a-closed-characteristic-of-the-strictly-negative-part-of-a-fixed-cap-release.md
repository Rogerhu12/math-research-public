# A strictly convex planar projection excludes a closed negative-curvature characteristic at the fixed cap

For the [fixed spherical cap and moving saddle](R940-a-fixed-spherical-cap-and-one-moving-saddle-on-a-thick-sphere-pass-the-full-hard-material-test-through-two-separating-latitudes.md), a proposed transition may attempt to keep one side fixed and release the other across a single closed asymptotic curve in a strictly negatively curved collar. Such a curve cannot project to a strictly convex regular planar Jordan curve with nonzero planar curvature. This rules out, in particular, an everywhere strictly negative characteristic seam modeled on a projected round or elliptic latitude.

This is a special case of a published result, not an additional rigidity claim for general caps. Ghomi and Raffaelli prove a stronger restriction on projections without inflections and on their rotation indices, and explicitly state the convex-projection consequence in the introduction to [Topology of closed asymptotic curves on negatively curved surfaces, Theorem 1.4](https://doi.org/10.1007/s12220-025-02200-3).

For a smooth proposed seam the following calculation lets one check the hypothesis directly. Parametrize its planar projection by its increasing tangent angle $\theta$, with planar unit tangent $e=(\cos\theta,\sin\theta)$, curvature radius $\rho>0$, and support function $h$ about an interior origin. Thus $\rho=h+h''$, $h>0$. Write $w=dz/ds_{\mathrm{plane}}$, so that the spatial derivative is $\rho(e,w)$. The scalar triple product of the first three derivatives equals $\rho^3(w''+w)$. The closed spatial curve therefore satisfies
$$
 \int_0^{2\pi}h(w''+w)\,d\theta
 =\int_0^{2\pi}\rho w\,d\theta=0 .
$$
Its space curvature is everywhere positive because of the strictly convex projection. If it were an asymptotic curve in $K<0$, its Frenet binormal would coincide up to sign with the surface normal. The Darboux equations then give $\tau^2=-K>0$, so its torsion would have one strict sign around the whole curve. This contradicts the integral. The calculation assumes the derivatives in the formula exist; the cited result gives its own precise surface regularity assumptions.

The restriction permits a seam with planar or parabolic sectors, or a more general characteristic arrangement with nonconvex projected geometry. It gives no inference about a metric known only within a $C^0$ spectral tolerance. In particular, a flat open portion of an annulus can bend along straight projected strips that end on its free boundary. The remaining global requirements are a true closed tube and a single material metric across that boundary.
