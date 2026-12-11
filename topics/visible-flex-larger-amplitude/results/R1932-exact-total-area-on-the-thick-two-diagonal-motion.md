# Exact total area on the thick closed two-diagonal motion

**Status: proved on the whole sphere.** The R1876 disks and a fixed R1820 waist belong to one strong spatial $C^2$ movie with constant total area, $D_0<3.294$, marked displacement $\ge.664$, distinct endpoint images and reach $\ge.331$ throughout. Both diagonal entries stay within one ppm of their initial values, preserving all protected labels. The free mixed entry remains open.

On the fixed northern R1920 shoulder put $Y=X+\lambda T(x)e_z$, $u=x/3.2$, $T=10u^3-15u^4+6u^5$. Translate the whole northern cap by $\lambda e_z$ and use central reflection on the south. Let $A(t,\lambda)$ be the northern shoulder area before the R1924 seam adjustment. Directed enclosures on the full parameter range are
$$
 7.78682850<A(0,0)<7.79378264,\quad
 A(t,-.018)<7.67746555,\quad A(t,.018)>7.83768828.
$$
For $|\lambda|\le.018$ the whole shoulder shape norm is below $2.86141$, its area density exceeds $.2507$ and its inward weighted support $W(Y-.331N)\cdot N$ exceeds $.0785$, with $W=\operatorname{diag}(1.5,1.5,1)$. The whole translated cap loses at most $.018$ from the R1920 weighted support.

Eight blocks cover $48\times16$ spatial cells, 768 angles and 128 cosine-time intervals. Use $U=Y_x,V=Y_q$. For trilinear interpolation the cross-product error from interpolating the columns separately is at most $w_Uw_V/4$, where $w$ is the Euclidean norm of component widths. This follows from Cauchy–Schwarz for the centered vectors and the component variance bound. Column errors $e_U,e_V$ add $L_Ve_U+L_Ue_V+e_Ue_V$, with $L$ bounding each interpolated column norm. The phase-vertex trapezoidal mean of cross norms exceeds the norm of their convex mean by at most $w_\times^2/(8m)$, using the Hessian of the norm and a verified convex-hull lower norm $m>.12$. Integrate the spatial vertex weights and take linear time hulls. Structural pose slabs have width $.006$.

The varying true disk area costs less than $.00021$. In the R1876 polar orthonormal material basis its proved absolute Gram bounds are below $4\,10^{-7}$ entrywise: the reported ratios were obtained by dividing the absolute upper bounds by the certified initial length products using $.6215589$ and $1.1828908$. The initial projection differential has symmetric part $>.370 I$. Thus every relative metric eigenvalue differs from one by less than $8\,10^{-7}/.370^2<6\,10^{-6}$, also bounding the area ratio error in dimension two. Initially the concave graph and its convex subgraph down to $.92226$ lie in $B(0,1.646)$ by R1892 and R1916. Monotonicity of convex boundary area bounds the disk area by $4\pi(1.646)^2<35$.

Make $T$ constant in arbitrarily short collars by endpoint cutoffs; its first two derivatives vanish at each end, so the cost tends to zero in $C^2$. Do the R1924 seam adjustment inside these flat collars before adding the ramp. Smooth free spline knots by an arbitrarily small relative $C^2$ change. In the seam proof the first lift costs less than $4\,10^{-7}$ per jet and the remaining collar change tends to zero in $C^1$. These expenses change the area by less than $.001$ (use $|U|<.64, |V|<2.317$ on the rectangle of measure $6.4\pi$). The strictly opposite area walls persist after including the disks. On the shrinking seam the cap or waist Hessian interpolation has the same limiting bound as R1924 since $T$ is flat there. Consequently the whole family retains $|S|<3.018$ and strictly positive inward weighted support. R1924's offset proof gives the global reach.

On two smooth free northern patches and their reflections add tiny terminal normal graphs with radial factor $|y|^{65/2}$ and a smooth cutoff equal to one near the center. Switch them on continuously from zero. The initial image is smooth except possibly at its two poles. At each of the four terminal centers the first nonsmooth power is transverse even after translating by the smooth ramp: its column change has norm below $.011$ against least singular value $>.104$ on the free bulk. Tangent-plane graph inversion retains a nonzero normal coefficient at all four centers. The terminal image has at least four non-$C^{33}$ points against at most two initially. Compactness of rigid comparisons gives positive image discrepancy.

For the corrected movie each time's total area is convex in $\lambda$: only one column varies, affinely, and each disk translates rigidly. The initial target lies strictly between the endpoint values, so exactly one root lies between them; convexity gives positive slope there from the left secant. The root varies continuously and is zero initially. The initial diameter and waist witness follow from R1924. R1928’s two arclength inversions use fewer than 32 derivatives. Apply them after selecting the root, preserving the physical images and areas.

Source at the R1920 workflow path, `baa6d8036a090453bc674fecf5a9dcdafab2bba6`, run 48815390938. Section 0 to 7 and combined ZIP SHA256:
a48abe55f45ec06c7577b3105eaff3a68704afc98fc58e9b6f2d147b6ea172a4
64ac353a5c21c7b95abf7a5629aa913594e16597e012d04bfd769ee62f8fc96b
0f71ef3019579bfb73b2ce18c3f8e04bce0583b553448b968f108eecf5f48aca
76c8b258467dc9c8ca22543e863d9e8dc35125c6fadc21869fafb7ec4ebd5ca5
e455a9765fa3bd817d4578811610c47a33c69ce5a08b76789b842a0f2d431862
8337f077650be37615407649503d651c4fb55d7e7c5ea41350a284e079aa9b61
f98e1e19ce65e4987b4f162c901bd5fa7df3aafbe9bedbb2c2bd2dadeccf19b5
233036a400eb1704d1ec7b833a42e5324565043c256a013ed3fab473fcacefcf
b8e9dc8392ede98700bd723788dd202504830a7f8cb2488c5ba4b323142dd740