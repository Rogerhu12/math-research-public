# R2474. A one sided position test for reach and both displacements with material drift

**A tube and amplitude test independent of material drift.** Let $P_t$ denote the R2151 physical movie. At each time let $Y_t$ be a $C^2$ immersion of the material sphere with the same three reflection symmetries, continuous in spatial $C^2$. Suppose that for every time
$$
 \sup_{p}\operatorname{dist}(Y_t(p),P_t(M))\le .00032,\qquad
 \max|\kappa_i(Y_t)|\le 3.0236 .
$$
Then $Y_t$ is embedded throughout, with
$$
 D(Y_0)<3.30719,\qquad
 \operatorname{reach}(Y_t)\ge .33072>.1D(Y_0),\qquad
 \delta_{\rm mat}>.6630145,\qquad \delta_E>.0647145 .
$$
The first assumption may instead be tested at any intrinsic .005-net of $Y_t$ with bound .00024. Any comparison labels on $P_t$ can be used to bound those distances from above. No control of the tangent maps at the same material label, length distortion against $P_t$, or even reverse image distance is required. The embedding and reach conclusions do not use reflection symmetry.

**From positions to planes.** Suppress time, put $r=.3308,\ e=.00032,\ K=3.0236$. By R2245 the signed distance $d$ to $P$ is $C^2$ at distance below $r$. Indeed the normal coordinates have invertible derivative there by the curvature bound and are one-to-one by the tube property. Their position inverse is $C^1$, and the distance gradient is the projected unit normal. On the tube of radius $a<r$ the Hessian norm is at most $1/(r-a)$, by the parallel curvature formula $\kappa/(1\pm d\kappa)$.

Along an intrinsic unit-speed geodesic of $Y$, $f=d\circ Y$ therefore has $|f''|\le K+1/(r-a)$ whenever the immersion lies in that tube. The induced metric is $C^1$. Local geodesics exist from the continuous geodesic equation and extend in both directions on the compact unit tangent bundle, with uniqueness unnecessary here. In the net version first use distance alone to obtain $a=.00524$. At a maximum of $|f|$ the differential vanishes. A minimizing segment from that point to a net point gives
$$
 \max |f|\le .00024+\tfrac12(3.0236+1/(.3308-.00524))(.005)^2<.00032 .
$$

Now $|f''|<6.051$ on the whole surface. Subtract the Taylor bounds at equal positive and negative geodesic distances $h$ to get $|f'(0)|\le e/h+6.051 h/2$. Optimizing yields $\sin^2\theta\le 2e(6.051)<.003873$, where $\theta$ is the acute angle between the planes at $y=Y(p)$ and $x=\pi_P(y)$. Projection thus has rank two everywhere. By compactness the projection from the material sphere is a covering of $P(M)$ and hence a diffeomorphism since the target is simply connected. In particular $Y$ is injective and the reverse image distance is also at most $e$. Orient its normal $m$ toward agreement with the base normal $n$ at $x$. Then $|m-n|^2=2(1-\sqrt{1-\sin^2\theta})<.0623^2$.

**No loss of the weighted support gate.** Use $W=\operatorname{diag}(1,1,.12)$. R2159 records $n\cdot Wx-r n\cdot Wn>.11476$ and R2371 gives $|x|<1.805447$. Keeping the two linear changes together gives
$$
 |W(x-2rn)|^2\le (x-2rn)\cdot W(x-2rn)
 <1.805447^2-4r(.11476)<1.764^2 .
$$
Writing $u=m-n$, expand the new surplus exactly as the old one plus
$$
 m\cdot W(y-x)+u\cdot W(x-2rn)-r u\cdot Wu .
$$
It exceeds $.11476-e-.0623(1.764)-r(.0623)^2>0$. The R2155 weighted normal-flow criterion now gives reach at least $\min(r,1/K)>.33072$. Equivalently, on each offset of signed magnitude below that minimum the normal remains transverse to $Wz$. Projection along this flow to the unit sphere is a local diffeomorphism, hence a global one by compactness and simple connectivity. The offset intersections with each flow line move strictly monotonically by that transversality, so the open normal segments are disjoint.

**The two comparisons.** The initial diameter increases by at most $2e$ from R2194. At each endpoint projection commutes with both mirrors fixing the first Cartesian axis. The two waist labels fixed jointly by these reflections therefore map onto the corresponding pair of the old sphere, possibly interchanged. Each chord length changes by at most $2e$, so the R2151 half-chord difference loses at most $2e$. The two-sided Hausdorff comparison likewise costs at most $2e$ in the quotient image distance. This proves the stated bounds.

This test lets the R2386 and R2434 candidates exceed the old 80-microunit material screen, even under a nontrivial change of labels. Their sampled displacements alone do not prove the tube hypotheses. In a refinement the entire first form must still be compared using the actual fixed material labels of that refinement.
