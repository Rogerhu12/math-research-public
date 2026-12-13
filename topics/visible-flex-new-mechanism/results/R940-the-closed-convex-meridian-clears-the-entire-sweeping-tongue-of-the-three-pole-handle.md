# The entire sweeping tongue clears the second closed meridian at every pose

On the three-pole screw take the actual material tongue
\[
 311/384\le w/(4\pi)\le348/384,\qquad 0\le s\le .805 .
\]
At every pitch \(h\in[-.245,1.557]\), every point of this tongue clears every point of the [second complete meridian](R940-a-second-full-length-meridian-on-the-three-pole-screw-has-a-uniform-finite-contact-window.md). More precisely, at \(R=.866\) an inward center of the tongue is more than \(1.7352637379\) from every outward center of the meridian. An outward center of the tongue is more than \(2.4209113698\) from every inward center of the meridian. Both bounds exceed \(2R=1.732\).

At the first pose, the distance between any inward center of the new meridian and any inward center on the whole \(s=0\) old screw **or** the entire swept tongue is less than \(6.54291652\). This bound leaves room beneath the initial inward-center diameter budget. The rest of the screw outside the common tangent window and the topological attachment of a positive-width new band still require their own checks.

## A directed distance calculation for the six profiles

The same frame and the same six integer vertex tables define the convex cores \(K_i\). Their perimeter is the common value \(8.55-1.8\pi\). For times between profiles the core is \(K_t=(1-t)K_i+tK_j\), where \(t\) is the specified piecewise linear clock. The new signed centers in the plane are exactly the boundary of \(K_t+lB\) for \(l=.9\pm R>0\). If \(x\) denotes the planar coordinate of an old center and \(z\) its perpendicular displacement, its distance to all the centers of that sign has minimum
\[
 \sqrt{z^2+\bigl(\operatorname{sd}_{K_t}(x)-l\bigr)^2}.
\]
For any compact convex planar \(K\), its signed distance, negative inside, is \(\max_{|u|=1}(u\cdot x-h_K(u))\). This also proves that moving \(x\) and changing \(K\) in Hausdorff distance each costs at most the size of that change.

For a time cell the code picks one representable coefficient \(m\) inside its interval, encloses every point \((1-m)p_i+m p_j\) from the two vertex tables with directed arithmetic, then rounds its two coordinates to a grid of spacing \(2^{-18}\). It takes the integer convex hull only after computing the maximum individual rounding error. This controls the error of the entire hull in both directions. Each normalized core contains the origin and its complete vertex list is in the disk of radius 1.3. Their support functions therefore take values in \([0,1.3]\). Throughout the time cell the additional Hausdorff allowance is \(1.3|t-m|\).

The old center is enclosed using the true relative meridian table rooted at \(88/192\). Its material displacement \(s\) gives an axial translation \(hs\) and rotation \(\omega s\), both enclosed over the whole cell. The calculation evaluates signed distance to the grid polygon at an integer planar query. Edge signs, endpoint selections, dot products and squared integer lengths are exact. The square roots, line distances and the displacement of the actual query from the integer point are enclosed outward. In the initial upper-bound test the farthest inward-center distance is at most the maximum over planar grid vertices \(v\) of \(\sqrt{z^2+(|x-v|+d_H+.9-R)^2}\), where \(d_H\) is the certified core allowance.

## Reproduction

The [directed checker](../scripts/r940_compare_complete_clocked_convex_profiles_to_the_original_screw_and_the_wide_sweeping_material_tongue.js) takes a clock group from 0 through 23. It first covers the half-open interiors and both endpoints of all 24 clock groups by closed dyadic subintervals. Its material grid has 384 latitudes, eight directed integration subcells per latitude and 16 longitudinal cells across the full .805 tongue. All 37 latitude strips of the tongue and both signed orders are checked in each accepted time interval. The full cover used 144 time visits, 84 accepted intervals and 99,456 spatial/sign checks. The largest subdivision depth was five. The numbers of accepted intervals for consecutive clock groups were

\[
 (1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,3,3,4,4,4,8,8,11,20).
\]

For group zero the checker also evaluates 976 initial cells, comprising the whole original central circle and the full material tongue against the inward side of the new meridian. The preceding numbers refer to these specified subsets of the same moving physical object.
