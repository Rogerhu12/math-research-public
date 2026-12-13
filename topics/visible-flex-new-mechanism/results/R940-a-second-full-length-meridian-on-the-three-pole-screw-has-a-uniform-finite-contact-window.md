# A finite true contact window at the second material meridian of the three-pole screw

Take \(w_0=4\pi(88/192)=11\pi/6\) on the original moving screw, \(s=0\). Six explicit convex meridian profiles based at this station all have length 8.55. Their interpolation has a common nonzero straight material segment through its anchor. Against the true screw the opposite-center inequalities hold at design radius \(R=.87\) for all \(h\in[-.245,1.557]\), both orders, for every old latitude \(|w-w_0|\le1/256\) and **every point on the complete new meridian**. The proof below handles the actual joint at the prescribed material foot. Global separation away from this joint is a further condition.

## The closed meridian and its common material

In the frame of the actual foot \(P=X(0,w_0)\) let \(N\) be its original outer normal, \(T=X_w\) and \(M=N_w\). Set
\[
 V=(T-.87M)/|T-.87M|,\quad U=V\times N,\quad
 E=V\cos3^\circ+U\sin3^\circ,\quad e=-V\sin3^\circ+U\cos3^\circ .
\]
Work in the \((e,N)\) plane with origin \(C=P-.9N\). The [six integer vertex lists](../scripts/r940_six_explicit_equal_perimeter_convex_profiles_for_the_second_closed_meridian_on_the_three_pole_handle.js) define their exact convex hulls. Multiply each by \((8.55-1.8\pi)\) divided by its exact polygon perimeter. The resulting convex cores \(K_i\) have a common perimeter and contain the two real points \((-.0149,0),(.0149,0)\) on their top support line \(y=0\). This follows by checking the top horizontal edges and the scaling factor in the six finite integer lists. Their vertical widths are each less than .814. The positive rescalings and the interpolation preserve the support line through the same registered anchor. More explicitly, using the weight specified in the vertex-list file, set \(K_h=(1-\lambda)K_i+\lambda K_{i+1}\) on each overlap, and use \(K_i\) off these overlaps.

The [planar support formula](R940-convex-feasibility-for-a-complete-moving-material-meridian-and-a-two-foot-exclusion-on-the-actual-screw.md) shows that \(\partial(K_h+.9B)\) has length exactly 8.55 for every pitch. Register its oriented arclength \(u\) from \(P\). The straight open strip over the closed meridian is \(Y_h(u,v)=C_h(u)+vE_h\) and has the same physical first form \(du^2+dv^2\) for every pitch. Before smoothing this is a \(C^{1,1}\) cylindrical immersion. Its unsigned plane curvature is at most \(1/.9\) and its two parallel curves at radius .87 are the boundaries of \(K_h+.03B\) and \(K_h+1.77B\). The open planar disk inside the meridian lies in the union of its open inner radius-.87 balls. The inradius of \(K_h+.03B\) is at most \((.814+.06)/2<.87\), and between this inner core and the material curve the distance to the core boundary is strictly less than .87. The same conclusions hold for radius .866, with the two small offsets changed accordingly. The common straight segment also permits smoothing elsewhere on the curve relative to the joint. If a perimeter correction is needed after smoothing, a similarity about the origin of the convex cores restores their exact common perimeter before taking the fixed .9 parallel.

## The moving contact calculation

Both orders of the old and new signed normal centers have to be tested. Use \(v=w-w_0\) for the old latitude difference in this proof. Write the vector averages \(A=\int_0^1T(w_0+tv)\,dt\), \(M_1=\int_0^1N_w(w_0+tv)\,dt\), in a common world frame. Then
\[
 G=\frac{(X(w_0+v)-P)\cdot(N(w_0+v)+N(w_0))}{v^2}
  =\int_0^1\!\int_0^1{\rm sgn}(b-t)\,T(w_0+tv)\cdot N_w(w_0+bv)\,db\,dt .
\]
Indeed, in the first integral subtract \(2N(w_0+tv)\) under the pairing with its tangent. This identity includes negative \(v\) by the same rescaling.

Compare the old signed center of order \(\sigma=\pm1\) to the opposite center over the straight line \(P+ze\). Its squared distance minus \(4R^2\), minimized over every real \(z\), is exactly
\[
 v^2\left[|A|^2-R^2|M_1|^2+2\sigma R G
         -\big(e\cdot(A+\sigma R M_1)\big)^2\right].
\]
The [directed calculation](../scripts/r940_certify_a_true_finite_neighborhood_of_the_second_convex_meridian_contact_at_every_pose.js) covers \(|v|\le1/256\), the full closed pitch interval and both orders. Each pitch box uses 32 latitude slices, putting all tangents and normal derivatives into the anchor's actual world frame. The bound on \(2|G|\) is the width of the interval containing \(T(w)\cdot N_w(w')\) for two independent points of the window: the positive and negative halves of the unit square have equal area. There were 2,789 pitch visits, 1,395 accepted leaves and no unresolved pitch. The bracket above exceeds **.04000073**. On the same windows
\[
 |v\, e\cdot(A+\sigma R M_1)|<.002204,\qquad
 |v\, N\cdot(A+\sigma R M_1)|<.000222 .
\]
The projected \(e\)-coordinate therefore lies strictly between \(-.0149\) and \(.0149\), where every true convex core has the same flat support. Both projected old signed centers have positive \(N\)-coordinate in this frame: at \(v=0\) the lesser coordinate is .03. Their planar signed distance to \(K_h\) equals their \(N\)-coordinate exactly. Consequently the minimum over the entire opposite new parallel curve coincides with the line minimum already used. At \(v=0\) the common anchor is the unique point of equality on each opposite meridian. This proves the finite joint assertion without omitting nearby old/remote-new pairs. It does not assert the two-sided radius for the remaining latitudes, polar pieces or a filling disk.