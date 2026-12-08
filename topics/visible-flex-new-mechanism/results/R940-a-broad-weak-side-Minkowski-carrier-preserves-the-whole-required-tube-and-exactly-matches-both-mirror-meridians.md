# A closed broad carrier with equal mirror meridians and a full .94 tube

Use the nominal centrally and mirror-symmetric racetrack \(\Gamma\) with weak radius 300 and its full 6.20 circular seat. Keep the entire cylinder up to \(H=1.081\). Put \(R=.940,\ B=.530,\ \eta=.045,\ d=.08,\ e=.04\). The planar inner footprint \(\Omega\) is bounded by the inward parallel \(\Gamma-Rn\). It is strictly convex: on the nominal strong interval the curvature is bounded by \(1+.16(10/13)^5<1/R\), as follows by differentiating \((1-u)^5(13u-1)\) on \(0\le u\le1\). Elsewhere the original transition and the circular seat have curvature at most one. The new whole core has genuinely larger transverse sections outside that cylinder.

For \(S(z)=10z^3-15z^4+6z^5\) on \([0,1]\), extended by zero and one at the ends, set \(D=1-d/2\) and
\[
 a(0)=1,\quad a_t=-S(t/d)/D,\qquad y(0)=H,\quad y_t=L\,S((1-t)/d)/D,\qquad 0\le t\le1 .
\]
Then \(a(1)=0,\ y(1)=Y=H+L\). Let \(w=w'=0\) at \(y=H\) and \(w''(y)=B S((y-H)/e)\) above it. Extend \(w\) by zero across the central belt and by reflection to the lower cap. For \(E\) the filled horizontal ellipse of semiaxes \((\eta,1)\), take the core sections
\[
 K_y=a(t)\Omega+w(y) E .
\]
The middle section is \(\Omega\) and the top is the filled ellipse \(w(Y)E\). Reflect the lower half and take the exterior parallel surface at distance \(R\). The weak extent of the inner top ellipse is about 1.315, compared with at most .195 in the previously excluded narrow class.

### The full two-sided tube

The sections \(a(t)\Omega\) alone form a convex compact body \(K^0\), since \(a\) is nonnegative and concave as a function of height: \(-a_t/y_t\) is nondecreasing, with its limiting horizontal and vertical support directions included. At a side point \(p=(x,y)\) of \(K\) write \(x=x^0+w(y)v\), where \(v\) supports \(E\) in the horizontal outward direction. If \(N=(\nu,\beta)\) is the outward unit normal of \(K\), then \((\nu,\beta+w'(y)h_E(\nu))\) supports the convex \(K^0\) at \(p^0=(x^0,y)\). This follows from differentiating its horizontal support function at height \(y\), or from its concave one-dimensional supporting plane. For any \(q=(x',y')\in K\), choose the corresponding point in the section of \(K^0\). The support inequality for that point and \(h_E(\nu)\le1\) give
\[
 N\cdot(q-p)\le h_E(\nu)[w(y')-w(y)-w'(y)(y'-y)]\le (B/2)|q-p|^2 .
\]
This includes opposite halves and the filled end plates. At the interiors of the two horizontal plates it holds by the extremal height. At their rims the same result follows by continuity.

The complete core is smooth enough for the support argument at every seam. In normal angle the support at intermediate height is \(a h_\Omega+w h_E\); its planar radius of curvature is positive. The exact side surface near the upper rim has horizontal coordinates \(a(t)b(s)+w(y)v(s)\). At \(t=1\) their two independent derivatives are \(w(Y)v_s\) and \(-b(s)/D\); independence follows from \(n(s)\cdot b(s)>0\). Meanwhile \(Y-y=O((1-t)^4)\). The horizontal chart therefore joins the filled plane with matching derivatives up to order three. At the other end \(1-a=O(t^4)\) and \(w(y)=O((y-H)^5)\), matching the middle cylinder on its genuine vertical tangent chart. The limiting normal cone of the solid is the single outward ray.

The displayed global inequality makes \(p\) the unique nearest core point along its outward normal at every distance \(0<\ell<1/B\). Conversely every nearest point of an exterior point at those distances has this normal. Normal layers of the parallel at distances \(-R<\tau<R\) are exactly the distinct core-distance layers \(R+\tau\in(0,1.88)\subset(0,1/B)\). The lower principal curvature bound \(-B\) keeps each outer layer regular. This gives an embedded closed sphere of reach at least .940. The preserved original cylinder satisfies \(2R>b_{\rm seat}\) and \(R<.943\), so the protected-slab proof transfers this radius to every position of the genuine inward panel.

### Two exact mirror lengths and the same initial diameter

Write \(x_s=A-R,\ z_w=b-R\) for the two core semiaxes at the waist. Along each mirror the core arclength comprises the cylinder, a side integral, and the final straight radius:
\[
 H+\int_0^1\sqrt{(u a_t+v w'(y)y_t)^2+y_t^2}\,dt+v w(Y),
 \qquad (u,v)=(x_s,\eta)\ \text{or}\ (z_w,1).
\]
On the side the height increases all the way to the endplate. Thus the tangent to each complete oriented mirror meridian turns through a net angle \(\pi/2\); the regular outer parallel adds exactly \(R\pi/2\) to both lengths. The formula allows the transverse core coordinate to increase and then return on the endplate.

The seat and nominal strong-angle bounds give \(x_s\in[3.01,3.22]\), \(z_w\in[.074,.10]\). For the longitudinal upper bound, put \(s_0=(\pi-6.20/300-.12(1+1/300))/2\). The strong tangent angle is between \(.92s\) and \(s\) on \([0,s_0]\); hence its contribution to \(A\) lies between \((1-\cos(.92s_0))/.92\) and \(1-\cos s_0\). The last weak circular half contributes at least \(300\sin(3.10/300)\); the full transition plus weak interval contributes at most 3.22. The transverse bounds use the original certified \(1.014<b<1.04\).

A 1024-cell integer interval enclosure gives \(L_w-L_s\in[-.331474,-.139399]\) at \(L=2.10\), and \([.125768,.313892]\) at \(L=2.32\). Continuity supplies at least one actual \(L\) giving exactly equal lengths. On this entire interval the horizontal Cartesian bounds of each section are \(a x_s+\eta w,\ a z_w+w\). Their sum of squares plus \(y^2\) is priced with the same intervals using the upper \(L\), since \(w\) and \(y\) increase in \(L\). The full bare diameter is then at most **9.240847216**, including the two outer offsets. The assembled initial diameter is at most the same number, since the real panel cuts inward. Its required radius is therefore at most .924084722, below the proven whole-frame .940. All arithmetic in the enclosure uses integer endpoints in units of \(10^{-12}\) with outward-rounded division and square roots. [Reproducible certificate](../scripts/r940_certify_the_two_meridian_signs_and_full_diameter_of_the_broad_elliptic_core.mjs).

The physical solver found \(L=2.2472561708087864\), upper mirror lengths 6.52361469935 and 6.52361469937, and transverse core halfwidth 1.3145927062 at the top. A separate check of the six actual Cartesian derivatives gave relative discrepancy at most \(1.42\times10^{-7}\). The sampled core box including the two offsets gave 9.039987674. The uniform bounds above apply to the exact length root. Equality of these two lengths removes the old global obstruction. The whole intrinsic metric and every other meridian remain to be matched.

The initial native run 47979307589 stored the actual fields on its first two meshes. On these meshes the linear Green residuals were .257 and 3.33, and a zero-area face prevented the third solve. Those prices cannot be used to compare metric defects. [Actual first run](https://github.com/Rogerhu12/math-research-public/actions/runs/47979307589) · [Earlier narrow-core obstruction](R940-the-entire-narrow-core-graph-class-has-unequal-intrinsic-mirror-meridians.md).
