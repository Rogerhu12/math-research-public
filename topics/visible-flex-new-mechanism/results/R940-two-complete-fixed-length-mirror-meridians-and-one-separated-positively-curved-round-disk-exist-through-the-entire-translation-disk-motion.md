# Two complete fixed-length mirror meridians and a separated round core throughout the motion

Keep the two original translation disks, the receiver of radius \(1.15\), and the complete rectifying strip of width \(0.15\). For every \(.02\le\lambda\le1\), let the new spherical disk have radius \(S=2\), center \((c_\lambda,0,-1.015)\), and directions within \(\alpha=.26\) radians of the positive axial pole. Its boundary lies in \(x=c_\lambda+2\cos\alpha\) at transverse radius \(2\sin\alpha\). The final center schedule and heading tables are supplied in the [registered configuration](../computations/registered-complete-spherical-sector-and-the-corrected-continuous-mirror-lengths-20261206.json).

There exist continuously varying, spatially \(C^2\) positive meridians of lengths \(7.8\) and \(6.44\) from the top and side mirror points of the true outer rim to this same spherical disk. Each agrees with the incoming normal section and the outgoing sphere in position, tangent and signed curvature. Both are strictly increasing in \(x\), have \(|\kappa|\le1/.997\), and satisfy \(R-.991\cos\gamma>0\) everywhere. Mirroring these same curves gives the opposite meridians. The entire solid-angle sector on the sphere participates, with its fixed spherical metric and Gaussian curvature \(1/4\).

## Exact duration equations and continuity

For each mirror take the true starting position \((x_0,y_0)\) and angle \(g\) of its meridian. Traverse five constant-heading dwells with headings \(g,a,(a+b)/2,b,\alpha-\pi/2+w/(2S)\), interleaved by smooth turns; \(w=.008\). A signed change \(h\) has plateau curvature \(\operatorname{clip}(h/w,-1/.997,1/.997)\), two ramps of length \(w\), and a middle segment of length \((.997|h|-w)_+\). Each ramp's curvature rises or falls by the quintic \(10t^3-15t^4+6t^5\). After the final dwell a length-\(w\) ramp reaches curvature \(-1/S\) and heading \(\alpha-\pi/2\). The rule is continuous even for zero turning angle.

Let \(d_i\) be the durations. The three exact equations use columns \((1,\cos g_i,\sin g_i)\). Subtract the integrated turn lengths and displacements from the prescribed length and the displacement to the actual sphere boundary. Strict positivity of the dwells and of \(R-r\cos\gamma\) throughout each turn is certified by interval arithmetic. The derivative of the latter quantity along physical arclength is \((1+r\kappa)\sin\gamma\), which permits the minimum test on each monotonicity segment. At fixed phase these clearance constraints are affine in all dwell lengths.

One certificate fixes two spare durations and interval-solves the remaining three. A second uses a candidate midpoint \(z\) and fixed dyadic approximate right inverse \(L\). The actual durations
\[
 d=z+L(AL)^{-1}(b-Az)
\]
satisfy all three equations exactly when the verified \(3\times3\) matrix \(AL\) is invertible. Positive margins extend each successful local solution to a relative neighborhood in phase. The pieces of the heading and center schedules agree at their shared knots. A partition of unity then gives one continuous choice of true durations, since the equations and all required positive inequalities are affine in them. Normalized arclength parametrizations vary continuously in spatial \(C^2\), including when the plateau length vanishes.

The first phase partition covered \(24843/25600\) of phase length on the top and \(28779/51200\) on the side, out of \(49/50\) on each. The numerical midpoint test lost its positive-duration solution in the original top schedule around \(\lambda=.565\). In the final input both centers move by \(+.08\) at the \(.56,.57\) nodes, with linear interpolation and zero change outside \([.55,.58]\); the remaining headings and hard pieces are unchanged. Every previously accepted phase interval affected by that change was discarded and checked again. The last run covered 28 top cells and 32 side cells. All unresolved and queued counts are zero. In particular the certificate spans all real phases, including those between the 99 prescribed nodes.

For a single positive meridian its planar normal offset \((x-d\sin\gamma,y+d\cos\gamma)\) has strictly positive axial derivative \((1-d\kappa)\cos\gamma\) for \(|d|<.991\). At fixed axial coordinate the admissible \(d\)'s form an interval, and the vertical derivative is \(1/\cos\gamma>0\). This gives an injective planar normal map. Positivity of \(R-.991\cos\gamma\) separates the opposite reflected offset charts. Assertions about other material angles of a joining surface require its actual off-mirror geometry.

## Entire spherical disk and original assembly

Every point of the sphere sector is on the positive side of \(c+S\cos\alpha\), at transverse radius at most \(S\sin\alpha\). Thus the squared distance from an old point \(P\) is at least
\[
 (c+S\cos\alpha-P_x)_+^2+
 \big(\sqrt{P_y^2+(P_z+1.015)^2}-S\sin\alpha\big)_+^2 .
\]
For each of the three moving return pieces, 98 entire parameter boxes cover the full phase, transverse and longitudinal ranges. After subtracting \((2\cdot.991)^2\), their strict lower margins are \(5.59608,4.50419,10.74120\), respectively. The two original disks and their hard sleeve satisfy a direct axial bound: \(x\le3.65\) since \(|A_x|\le3.3\), the height contribution in the rotated side chart is bounded by \(.004/.02\), and the strip width is \(.15\); the original receiver has \(x\le1.15\). The new core is separated from all these points by more than \(2r\). Hence both orders of both signed radius-\(.991\) ball tests hold between the complete spherical disk and each old component. The small spherical disk itself inherits both ordered balls from the radius-two sphere.

At \(\lambda=1\) its maximum distances to the original disk, hard sleeve, and receiver are below \(9.59203,8.34290,9.79363\). The maxima for the three return pieces are below \(7.12285,8.17467,5.68981\). The old diameter upper bound \(9.9047031\) therefore still holds after adjoining the whole spherical sector. These last diameter and three-dimensional ball statements concern the old assembly together with the new sector. Cross-comparisons involving the intervening meridians and the remaining two-dimensional bridge have their own geometric requirements.

## Reproduction

- First partition, source 5fb25ff723d54f23b21a0dcf4a948ef986d50d10, configuration 669c64cf93cc14eae7add12a1a8fb5d0986ce617, run 47692609212, job 146218295087, artifact 16005437442, 135,004 bytes, SHA-256 4c8001ee21914e9e16369c5f7e7c5af209766920ae31e0348152258662d4d22f.
- Conditioned unresolved cells, source fd60de16ce7290ccca3d7c25dab756e882498d1d, configuration dfaaa4fc48c775ba5e8a694c1fe049c42c06717e, run 47692990198, job 146219498857, artifact 16005308083, 92,352 bytes, SHA-256 2f9fd05d114d5c41f0d3ae439dddafbfd017bbd3c5502ad512cca75bc6593e90.
- [Final core and two meridians](../scripts/r940_close_the_only_top_meridian_transition_by_a_local_common_core_translation_and_check_the_whole_positive_spherical_disk_against_the_true_previous_surface.py), source e7de6c9c264d8512d88effdb523b166900cc2743, configuration 249135796dc0f86bccd2ccee88236723320c92ad, trigger ce10cf1618939c0b4f31afc128cba8971bf81af2. Run 47693586732, job 146221385208, artifact 16006202230, 6,394 bytes, SHA-256 6f8b7fb7fe5f9a65a73f229c73975dc0d726801c107331a4ef1d9eb684a377c5.
