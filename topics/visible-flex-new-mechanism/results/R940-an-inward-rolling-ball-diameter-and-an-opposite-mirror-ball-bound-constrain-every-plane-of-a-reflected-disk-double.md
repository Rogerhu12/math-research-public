# A thickness and diameter test for doubling an immersed disk across a plane

Suppose the two copies of an embedded physical disk occupy disjoint material regions of a closed embedded surface and are mirror images across \(n\cdot x=h\), with reflected outward normals. Assume the first copy is in the half-space \(n\cdot x<h\). This is necessary for a mirror double across an equatorial collar. Fix either orientation of the donor normal. For selected points \(X_i\), write \(A_i=X_i-\eta rN_i\) and \(B_i=X_i+\eta rN_i\) for the inward and outward tangent ball centers. The two sides may approach the reach endpoint by a limit.

The interior and exterior rolling balls have disjoint interiors. In particular the distance between \(A_i\) and the reflection of \(B_i\) is at least \(2r\). Its square is \(4r^2(1-(n\cdot N_i)^2)+4(h-n\cdot X_i)^2\). Hence
\[
 h\ge\max_i(n\cdot X_i+r|n\cdot N_i|).
\]
Also the diameter of the whole surface bounds the diameter of its bounded interior. Rolling balls therefore give \(|A_i-M_h A_j|\le D-2r\), including \(i=j\), where \(M_h\) denotes reflection. At \(r=D/10\) this gives \(h\le4r+\min_i n\cdot A_i\).

There is a stronger two-point inequality. Put \(d=A_i-A_j,\;w=2C-A_i-A_j\), where \(C\) is any of the finitely many \(A_i,B_i\). Whenever \(n\cdot w\ge0\),
\[
 (8r)^2\ge |d|^2-(n\cdot d)^2+(n\cdot w)^2.
\]
This follows by splitting the reflected chord into horizontal and vertical components and applying \(h\ge n\cdot C\). To check a whole cone of normals, use integer rays \(p_1,p_2,p_3\) spanning it. Set \(M=(|d|^2-(8r)^2)I+ww^\top-dd^\top\). If all \(p_i\cdot w\ge0\) and the six coefficients \(p_i^\top M p_j>0\) for \(i\le j\), the two-point inequality fails for every direction in that cone. These are finite rational tests when the centers are rational. For certified center error radii \(e_C,e_i,e_j\), raise \(8r\) to \(8r+2e_C+e_i+e_j\) in the nominal matrix. Moving the nominal reflection plane from \(h\) to \(h+e_C\) and replacing the two endpoints gives this error by the triangle inequality.

A single upper test radius \(R\) can cover every smaller possible \(r\). Given a feasible plane at \(r\), move it outward by \(R-r\). It still satisfies the new one-point lower inequality. Each inward center moves at most \(R-r\), and the reflected second center moves at most another \(2(R-r)\) due to the plane shift. Thus the new reflected center distance is at most \(8r+4(R-r)\le 8R\). This applies to the one-point lower test and inward two-center diameter test. It does not assert a larger true reach.

## The saved positive-exit donor

Run 47746755554, job 146390196161, reused the stored 129 by 512 physical grid from run 47743566618. There were no geometry evaluations. For \(\eta=1\), the one-point width check at \(R=4/9\) covered all directions on 32 spherical triangles using floating source positions and normals. For \(\eta=-1\) it left 116 small directional triangles undecided. On a direction near the smallest width, a two-center test on the finer retained samples gave \(h\ge1.2558057\) and \(h\le0.7965049\). At \(r=0.43\), the analogous conflict was \(1.2525795>0.6803943\). These values and the finite cover are diagnostics on the saved floating world points. A full directed proof would use actual point enclosures and cover every remaining direction. The separate obstruction involving the phase change of the donor itself supersedes further mirror pricing for this candidate.

Elapsed scientific time was 5.679 seconds. Source blob 718a95fb1bdf658af844fceee49ca194f0e0dea8, configuration eca684c62150cb1b2e85a615c478e8c3a9280132, workflow head 417790eccf07f30c2e37eb506f17151d77b803e6. The retained archive 16028575956 is 23,674 bytes with SHA-256 29c55ec6b69841c05f303061367cfc496024bb9c7531e2ce2a5b12dec5c069c5.
