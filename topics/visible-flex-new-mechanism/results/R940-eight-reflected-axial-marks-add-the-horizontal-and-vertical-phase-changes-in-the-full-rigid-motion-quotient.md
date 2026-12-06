# Eight reflected axial marks combine the horizontal and vertical phase changes in the full rigid-motion quotient

For the reflection-double continuation of the new radial-metric disk, the axial marked lower bound is stronger than the vertical height swap alone. With a horizontal reflection plane and the same plane-relative pole height at the two endpoint phases, the eight marked points have an **exact** all-\(O(3)\), all-translation minimax displacement
\[
                 \sqrt{(A-B)^2+(z_A-z_B)^2}.
\tag{1}
\]
The horizontal and vertical changes therefore contribute together. The same quantity remains a lower bound if the horizontal reflection plane is allowed a different height at the two endpoint phases. This is a bound from the actual eight labels, independent of the remaining connecting surface and independent of whether its metric has yet been constructed.

## The eight true reflected labels

Place the reflection plane at height zero separately at each endpoint; translations are included in the quotient. Suppose the first endpoint has four upper labels
\[
 (\pm A,0,h_A),\qquad (0,\pm B,h_B),\qquad h_A,h_B>0
\]
and their reflections across that plane. At the second endpoint, the conjugated quarter-phase gives the corresponding upper labels
\[
 (\pm B,0,h_B),\qquad (0,\pm A,h_A)
\]
and their corresponding lower reflections. Here \(A,B>0\), and \(h_A-h_B=z_A-z_B\) is the actual axial height difference of the chosen disk, including its physical scale.

For the d025 disks these are the \(u=0,\pi/2,\pi,3\pi/2\) labels on a chosen circle and their mirror copies. The exact half-turn symmetry of the two-harmonic input gives the opposite positions at each height. The counterrotation at a quarter-phase puts the swapped radial points back on the same labelled horizontal axes. No unlabelled point matching is substituted for this correspondence.

Let these initial and terminal vectors be \(p_i,q_i\), \(1\le i\le8\). Both averages vanish. Their mean cross-covariance is
\[
 C=\frac18\sum_i p_iq_i^T
   =\operatorname{diag}(AB/2,\ AB/2,\ h_Ah_B).
\]
For every orthogonal \(Q\), including improper orthogonal maps, and every translation \(b\),
\[
 \frac18\sum_i|Qp_i+b-q_i|^2
 =\frac18\sum_i(|p_i|^2+|q_i|^2)-2\operatorname{tr}(QC)+|b|^2 .
\]
All diagonal entries of \(C\) are positive and \(Q_{jj}\le1\), so \(\operatorname{tr}(QC)\le\operatorname{tr}C\). The mean squared error is at least \((A-B)^2+(h_A-h_B)^2\). Its maximum pointwise error is no smaller than its mean squared error. Conversely \(Q=I,b=0\) gives exactly that same error at every one of the eight labels. This proves (1) and its sharpness for the eight-point subset. A complete surface containing the labels has quotient displacement at least (1); no upper bound on its additional labels is asserted.

## Different horizontal endpoint planes

Write the two heights relative to the first plane as \(d_0+z_A,d_0+z_B\), and relative to the second as \(d_1+z_B,d_1+z_A\). Assume all four upper heights are positive. The horizontal cross-covariances are still \(AB/2\), and the vertical cross-covariance is
\[
 \frac{(d_0+z_A)(d_1+z_B)+(d_0+z_B)(d_1+z_A)}2>0.
\]
The same calculation gives
\[
 \delta_{\rm marks}^2\ge
       (A-B)^2+(z_A-z_B)^2+(d_1-d_0)^2.
\tag{2}
\]
In particular the lower bound (1) does not require freezing the reflection plane height while constructing a common-metric family. Equality in (2) is not claimed when \(d_0\ne d_1\).

## An exact lower-bound formula for tilted reflection planes

For any actual finite set of labelled endpoint positions, put
\[
 \bar p=\frac1n\sum p_i,\quad\bar q=\frac1n\sum q_i,\qquad
 C=\frac1n\sum(p_i-\bar p)(q_i-\bar q)^T,
\]
and \(S_p=n^{-1}\sum|p_i-\bar p|^2,\ S_q=n^{-1}\sum|q_i-\bar q|^2\). Then
\[
 \inf_{Q\in O(3),\,b}\max_i|Qp_i+b-q_i|
 \ \ge\ \sqrt{S_p+S_q-2\|C\|_*},
\tag{3}
\]
where \(\|C\|_*\) is the sum of the three singular values. To verify it, minimize the mean squared error first in \(b\), and write an orthogonal singular-value decomposition of \(C\). Its maximal trace against an orthogonal matrix is exactly the sum of those singular values. The maximum squared error dominates the minimized mean.

Formula (3) can screen actual tilted reflection doubles without sampling the rigid-motion group. A rigorous numerical use still requires directed enclosures for the positions and the singular-value expression. Formula (1) is already exact symbolically because of the displayed symmetry; no numerical rigid registration is involved.

## Relation to the new physical disk data

The [new nonminimal radial disks](R940-seven-radial-metric-disks-with-angular-mean-curvature-cross-from-negative-to-positive-curvature-and-two-scaled-cuts-have-complete-normal-strips.md) have retained whole physical fields in run 47655265447, artifact 15989847976. On the stored unscaled outer d025 circle, the approximate axis values after the negative vertical reflection are
\[
 (A,z_A)\simeq(1.16774140,.39484814),\qquad
 (B,z_B)\simeq(.66831381,-.84127360).
\]
They give approximately \(1.33320099\) in (1), compared with approximately \(1.23612174\) for the vertical height difference alone. On the stored inner positive cut, (1) is approximately \(1.31569071\). These decimals describe the retained numerical field. Independently, the existing directed run 47655433487 / job146100648260, on this same outer circle, encloses A in [1.167712395473779,1.1677914435502657], B in [.6682921251524363,.6683264238641189], the unreflected x-axis height in [-.39487868264533166,-.39483029141238013], and the unreflected y-axis height in [.8412413746018311,.8413285516909167]. Thus A−B>.49938597 and the absolute height difference is >1.23607166. Squaring these positive rational decimals proves that the exact outer-circle eight-mark bound is **greater than 1.33313**. This reuses the original directed axes; no disk or radial integration is repeated.

The gain matters when selecting a reflection plane and a rolling radius together: the diameter need not be restricted to the earlier stationary-lid choice of ten physical units if the same reflected object satisfies reach at least one tenth of its own diameter and has the stronger marked ratio. A pure radial phase double still has congruent unlabelled images. Genuine unlabelled motion requires the actual nonrotational common-metric continuation or another separately established mechanism; no such motion follows from (1) alone.
