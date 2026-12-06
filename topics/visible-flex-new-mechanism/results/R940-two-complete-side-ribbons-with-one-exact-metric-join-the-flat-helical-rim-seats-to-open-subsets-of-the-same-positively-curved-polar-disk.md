# Two full side ribbons join the flat helical rim seats to the same round polar disk with one common metric

For every \(.02\le\lambda\le1\), keep the two finite-bending translation disks and their rectifying annulus. Use the [positive horizontal meridians of common physical length \(L=6.44\)](R940-two-complete-fixed-length-mirror-meridians-and-one-separated-positively-curved-round-disk-exist-through-the-entire-translation-disk-motion.md). Keep the same radius-two sphere centered at \(O_\lambda=(c_\lambda,0,-1.015)\), with its complete polar disk reduced to aperture .13. Each of the two horizontal side meridians now lies in a two-dimensional ribbon of full width .15. The ribbons are attached in the true original flat open material seats at one end. At the other end their full maps agree with the actual round sphere on open sets. Each phase induces exactly the same intrinsic metric on the two ribbons and the retained polar disk.

## Open material interfaces

The incoming rim beside either side mirror lies in the vertical end leg of the original helical return. There its material transverse tangent is the constant signed world vertical, and its longitudinal tangent is the corresponding horizontal straight director. In the exact native chart the position is affine in these orthonormal material directions. The directed phase partition below places the entire last leg above length .30130164. At width \(W=.15\) the available length from the side mirror to the preceding helix has the additional nonnegative term \(WU_\lambda\). Thus \(|w|\le .075\) is in the genuine flat chart, including a neighborhood of both endpoints of this transverse interval. The first straight part of the prescribed meridian has positive length. The additions agree with this affine plane through the full two-jet on the whole interface and admit a common flat continuation across it.

Write \(C_\lambda(s)\) for the positive or negative side rail at physical arclength \(s\in[0,L]\). Its plane is horizontal. The first part is
\[
Y_\lambda(s,w)=C_\lambda(s)+w e_z,\qquad |w|\le.075 .
\]
Its first form is \(ds^2+dw^2\), and its two principal curvatures up to simultaneous normal sign are \(\kappa_\lambda(s)\) and zero. Their absolute values do not exceed \(1/.997\). The continuously selected durations yield a \(C^2\)-continuous movie on the fixed material product domain.

At \(s=L\) extend the true meridian into the old round sector. Set \(S=2\), \(\Delta=.26\), \(\beta=.26-(s-L)/2\), \(n=(\cos\beta,\pm\sin\beta,0)\) and \(t=2n_s\). Let \(\chi\) be the quintic smooth step on \([L,L+\Delta]\), with values zero and one on the respective outer intervals. Define
\[
 f(w)=\sqrt{4-w^2}-2,\qquad a=2+\chi(s) f(w),\qquad
 Y_\lambda=O_\lambda+a n+w e_z .
\]
The original rail ends with signed curvature \(-1/2\) and the actual spherical meridian tangent; \(\chi,\chi',\chi''\) vanish at the joining station. At the other end \(\chi=1\), and the expression is an exact coordinate chart on the round sphere. At \(\beta=.10\) the minimum axial excess into the aperture-.13 disk is
\(\sqrt{4-.075^2}\cos(.10)-2\cos(.13)>.005484826\). Hence there is positive open overlap on the whole width. The only phase dependence of this transition and its spherical extension is the rigid translation \(O_\lambda\). The first form there is
\[
 I=\operatorname{diag}\big((a/2)^2,1\big)+(a_s,a_w)^\top(a_s,a_w).
\]
Both common forms therefore glue at fixed material coordinates. The curved top and bottom entrance seats have different transverse geometry. The two attached ribbons are the horizontal sides only.

## Curvature, rolling balls and initial size

The Cartesian Hessian on the terminal chart has entries
\[
 Y_{ss}=(a_{ss}-a/4)n+a_s t,\quad
 Y_{sw}=a_{sw}n+(a_w/2)t,\quad Y_{ww}=a_{ww}n .
\]
With \(z=\sqrt{4-.075^2}\), write \(f_0=.075^2/(2+z)\), \(f_1=.075/z\), \(f_2=4/z^3\), \(c_1=15/(8\Delta)\), \(c_2=10/(\sqrt3\,\Delta^2)\). For every unit material direction \(v\), the norm of \(D^2Y[v,v]\) is at most the largest eigenvalue of
\[
 \begin{pmatrix}c_2f_0+1/2+c_1f_0&c_1f_1+f_1/2\\
 c_1f_1+f_1/2&f_2\end{pmatrix}.
\]
It is below .862186121. The lower first-form bound from \((2-f_0)/2\) gives \(\max|\kappa|<.86340028\) on this chart.

For the terminal chart extend the spherical parametrization through the pole to \(\beta=-.13\); retain \(|w|\le.075\) for this test. Project onto the plane of the vertical and the middle meridional tangent. The maximum angle from that tangent is .195 radians. On every parameter segment the projected chord has components \((A\,\delta s+B\,\delta w,\delta w)\) with \(A\ge(2-f_0)\cos(.195)/2-c_1 f_0\sin(.195)\), \(|B|\le f_1\sin(.195)\). Thus the chord norm is at least .9711205466 times the parameter chord. Taylor expansion at either foot annihilates the tangent term against its normal. For \(r=.991\) it gives
\[
 2r\,|N(p)\cdot(Y(q)-Y(p))|
 \le .906000414\,|Y(q)-Y(p)|^2 .
\]
This verifies both ordered signed rolling-ball tests between every pair of points in the entire terminal rectangular chart. On the generalized cylindrical part each signed-center comparison is the corresponding planar one with an added nonnegative squared vertical difference. This also applies between the two opposite product portions. The remaining comparisons between separate pieces of the assembly and between a product portion and the terminal patch still require verification.

For the initial diameter, the new product points differ from their true rail point by at most .075. The terminal points differ from the corresponding old spherical meridian by less than \(\sqrt{.075^2+f_0^2}\). A point beyond the pole is compared to the opposite old spherical meridian. Inserting these displacements separately into the [prior pairwise diameter estimates](R940-removing-the-independent-receiver-gives-an-initial-diameter-below-9-904704-for-the-entire-four-meridian-assembly-and-unmarked-displacement-above-0-57896.md) gives a new-pair maximum below 9.869990. All the other retained pairs satisfy \(D_0\le 9.9047031\). The original hard terminal width still yields \(\delta_E>.5789635721\), and the four original material points still give \(\delta_{\rm mat}>2.982138\). These statements apply to the present components. The portions between the side strips and the other boundary of the helical assembly remain open.

The [six-jet evaluator and directed certificate](../scripts/r940_develop_two_exact_positive_width_common_metric_side_ribbons_from_the_complete_helical_rim_onto_open_sets_of_the_same_round_polar_disk.py) use source 9c9c4ed33b877b42e6bbd89e6b5b48285136e911, configuration 08c9991bfdd82e82e6df8a184370feac82ef3cbf and trigger 0ac6610d61fcf77a8508b90d9a1bc3c12d6b7b71. Run 47700443953, job 146243034007, used 33 directed phase intervals with no unresolved interval. Artifact 16008717183, 2,677 bytes, SHA-256 4599f78d0fb7de9b9b4fcbc10ec030e06d2ce999c0652471ec0aafc35e9195be.
