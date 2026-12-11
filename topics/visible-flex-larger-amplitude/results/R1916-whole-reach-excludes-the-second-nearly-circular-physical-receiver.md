# Quantitative reach constrains the moving interior chords

**Status: proved for the stated protected configuration.** No placement of a R1900 near-circle at $x=1.6$ can have both the required whole reach and one-ppm meridional strain at either true endpoint phase. Consider the actual R1892 initial polar caps in their specified relative position and the original R1808 waist at each terminal time. Require a closed embedded surface with reach $r\ge .1D_0$ and meridional strains within one ppm of the original mother. For either opposing pair of waist labels, write $c$ for their waist chord, $a$ for its unit direction and $n_i$ for the two actual waist normals. The same labels at a cut $x$ have spatial displacements $p_i$ from their waist points. Put
$$
 s_i=\sqrt{1+10^{-6}}\int_0^x\sqrt{g_{xx}(u,q_i)}\,du,\qquad
 b=\sum_i\left(\frac{s_i^2}{2r}+s_i|n_i\times a|\right).
$$
Then their marked chord $c_x$ obeys
$$
 c-b\le c_x\le\sqrt{c^2+2cb+(s_1+s_2)^2}.
$$
Indeed $|p_i|\le s_i$. Exclusion from the two open radius-$r$ balls tangent at the actual waist point gives $|p_i\cdot n_i|\le |p_i|^2/(2r)$, by passage from smaller radii if necessary. Decompose $a$ along the normal and tangent plane. Thus $|a\cdot(p_1-p_2)|\le b$; projection and expansion of the squared chord give the two bounds. No derivative of the perturbed metric is required.

The four directed sectors of R1912 give an actual initial northern R1876 rim point of radius $>1.6413216$. Its southern central reflection is also on the original R1892 initial surface. Therefore $D_0>3.2826432$ and $r>.32826432$ under the whole reach requirement. This lower bound uses the original cap alignment, before R1912's optional translations. The same R1912 native run integrates the two individual material lengths for both endpoint waists, and bounds the angular factor directly as a cross product of normalized interval vectors. At $x=1.6$ the first endpoint's $q=\pi/2,3\pi/2$ chord must be $<2.094068$. The last endpoint's $q=0,\pi$ chord must be $<2.096717$. The original R1904 near-circle lower bounds at the respective marked pairs exceed $2.176767$ and $2.176768$. The resulting two strict incompatibilities are independent of the oval's rigid placement.

In fact, if $E_\mathrm{new}\le(1+\delta)g_{xx}$ and $\delta\ge10^{-6}$, write $k=\sqrt{(1+\delta)/(1+10^{-6})}$. Replacing $s_i$ by $ks_i$ increases the upper bound's excess in squared length over $c^2$ by at most $k^2$, since the term linear in $s_i$ grows only by $k$. The first endpoint has $c=1.336$; the second has $1.3360<c<1.336153$. For either endpoint the last two bounds imply $\delta>.12$ since
$
 (2.176767)^2-(1.336153)^2>
 1.12\big[(2.096717)^2-(1.3360)^2\big].
$
Thus preserving the required reach would force more than twelve percent positive longitudinal strain somewhere on these material connections. At $x=.8$ the two small-chord upper bounds are $1.518263$ and $1.521071$; at $x=2.4$ both exceed $3.04$, leaving that cut undecided by this test.

For the R1892 waist, $R_w\le L_w/4<1.76$ by centered antipodality. To see the perimeter bound, before the small aligned boost the squared speed is $1+(.996)^2\sin^2q\cos^2q$; the boost of the horizontal component at the waist changes speed by less than $.00003$. The R1912 all-time dot bound then gives $R_c>.7113025/1.76>.404$ on the whole boundary of the finite cap. Its projected convex domain containing the origin contains the horizontal disk of radius $.404$. Every supporting plane of its concave graph is above the disk at height $.92226$. Its unit outward normal has $N_z>0$, so the centered support satisfies $P\cdot N\ge .404|N_{xy}|+.92226N_z\ge .404$ everywhere on the entire cap. This also gives the same $.404$ support after R1912's $.025$ translation by using height $.89726$ instead.

The directed sources and four external outputs are recorded in R1912. A separate full-shoulder original run 48799881075 at `8c233446e7fd6d063c994eacc157600d3aa4e5da`, same workflow path, tried a Cartesian meridian-length projection with two phase seeds and all 20 updates each. At $79\times139\times35$ the actual relative meridian error was below $1.15\,10^{-8}$ in each, with six boundary-jet errors below $4.6\,10^{-12}$. The remaining mixed and angular maxima were $(.8820,.04552)$ and $(.8192,.07859)$; maximum curvatures exceeded $151000$ and $27340$. These candidates fail the full metric and reach tests. Original external ZIP SHA256s are `99ef843c07aec5340c38031a38d293faa8e03a7b7a45a9c9ef3d791a7e1a4e8c` and `bc844ce532b47cb7c4e784bae1f7cc7c80fd45fd8900ceafccd895719e5af825`.

Compared with R1904, the extra information is supplied solely by the measured waist normals and whole-body reach. R1900's local protected surface-normal inequalities do not apply to pairs involving an arbitrary joining point. Its geometric completion therefore remains valid. The normal-ball and one-row conditions here are joint necessities on the completed surface.
