# A compact material change giving all three metric coefficients on the equator

The new complete position is `c8ce87b208ae5466193e9a4129adaaf08769c79d388c9bd18126022b06a2cffb`. Its parent is the circle-arclength registration `8276ece80c8a261b327422f588128e62e0f22ac16e97819a5427d58a7e100058`, with the same full b11c4e1a material metric. For every physical time and every point of the equator, its two meridian coefficients equal their targets exactly and the remaining relative angular error is below $3.574\times10^{-36}$. Each complete time slice has the same physical image as the 8276 position. The new material registration fixes the six equatorial labels at each time, so their already proved all-isometry displacement lower bound of 0.18573251848 applies exactly.

Use signed chart coordinate $s=x$ on chart 0 and $s=x-1$ on chart 5. Both have the same meridian derivative through their shared equator, with target speed $e_0=1.25(2-.045)=2.44375$ and zero target mixed coefficient. Along the equator write $V=P_s$, $T=P_u$ for the registered parent. Set
$$
a=e_0/|V-(V\cdot T)T/|T|^2|,\qquad b=-a(V\cdot T)/|T|^2.
$$
Then the meridian direction $aV+bT$ has length $e_0$ and is perpendicular to $T$.

The denominator is positive throughout the complete time-circle cylinder. Before the physical scaling and first angular registration, the bare meridian divided by $e_0$ is a vertical unit vector and the bare horizontal longitude has length at least $r>1.4816970305$. These follow from $r_v(1)=0$ and the defining eigenfunction root $p(1)=0$. Rational differentiated quintic de Boor at the equator, followed by cubic Bernstein bounds across the actual 5- and 9-node time overlays, gives perturbations in these two columns at most 0.039671 and 0.334237 respectively, the latter in world length. The derivative of each spatial control with respect to its normalized full-band coordinate is divided by the corresponding whole meridian length, which exceeds 2: each of the two curved halves spans a vertical displacement $1.25(1-.045+2(.045)^2/7)>1$. The meridian length for the original angular-mean metric also dominates this displacement by its defining positive sum of squares. The radial derivatives of the two added vertical gates vanish at the equator. Thus the least singular value in units $(e_0,r)$ exceeds $1-\sqrt{.039671^2+(.334237/r)^2}>.77096$. Multiplication by a positive common scale and the increasing angular registration preserve transversality there.

Here is the actual extension. For $|s|<d=.12$, put $w=(1-(s/d)^2)^3$, $k=sw$, $t=k/(1+512^2s^2)$, and compose
$$
U=u+t b(u),\qquad S=s+k(a(U)-1).
$$
Outside this strip use the identity. All boundary corrections and their two derivatives vanish. The grid evaluator reconstructs the 13-mode world tangent traces of the physically scaled parent and differentiates the true finite arclength primitive; it then applies the complete second-order chain rule to this formula on both charts.

For explicit control of the Jacobian, let $W$ be the unscaled meridian divided by $e_0$, $T_0$ the unscaled world longitude, $m=W\cdot T_0/|T_0|^2$, and $j=p/\bar p$ the direct angular Jacobian of the prior arclength construction. In the original angle $|W|<1.04$, $|W'|<13(.039671)<.516$, $1.47<|T_0|<1.51$, and $|T_0'|<13(1.51)$. Here the Hilbert-space trigonometric Bernstein estimate follows by testing each output vector against its unit direction. The speed bound $|z|<.003894$ gives $.995<j<1.005$, $|j'|<.103$ and $.998<c(h)<1.002$ for the physical scale. Hence $|m|<.708$, $|m'|<30$. Differentiation of the projection of $W$ perpendicular to $T_0$ gives a derivative of norm at most $|W'|+2|W|\,|T_0'|/|T_0|<29$. With the preceding lower singular value, $.95<a<1.31$ and $|a'|<50$ in the original angle. The registered function $b=-e_0amj$ consequently has angular derivative magnitude below 200. In passing to the registered angle multiply by the original inverse derivative $1/j$. At every point of the strip the determinant factors as
$$
(1+t b'(u))\,[1+k'(a(U)-1)].
$$
Since $|t|\le1/1024$ and $k'=(1-y)^2(1-7y)$ with $y=(s/d)^2$, one has $|k'|\le1$, giving a uniform determinant greater than 0.55. Each first triangular map is an increasing degree-one map of a circle. For fixed $U$ the second is increasing between its fixed endpoints. Together they give a global diffeomorphism for every physical time. Its equatorial differential has columns $(a,b)$ and $(0,1)$. This proves the two exact coefficients and preserves the preceding bound for the third.

The 97-angle, 13-time evaluation recorded maximal relative errors in $(E,F,G)$ of $(0.005112385,0.000175304,2.00\times10^{-15})$ on the parent and $(1.78\times10^{-15},2.97\times10^{-17},2.00\times10^{-15})$ on the new position. The sampled minimum material-map determinant was 0.99745356 and a separate central-difference test of the six jets gave discrepancy below $2.93\times10^{-9}$. The off-equator metric and the complete normal-tube and initial-diameter conditions remain to be established. Equality on this single circle does not establish either condition on a neighborhood.

Use `3f95_strong_waist_equator_immersion.py` on the registered 7ea exterior and the two original return control archives. Use `3f95_strong_waist_equator_complete_metric.py` with the f105 wing followed by those same three files. Its `Family` accepts the actual 8276 parent directly.
