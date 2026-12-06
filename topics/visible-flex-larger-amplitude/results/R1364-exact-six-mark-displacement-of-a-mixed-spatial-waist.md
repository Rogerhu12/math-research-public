# R1364. Exact six-point material displacement for an oval waist with alternating heights

**Proved.** Four cyclic waist marks and two fixed polar marks determine an exact closed-form minimax displacement for a range of heights and axis lengths. This gives a lower bound for the entire material movie using its actual endpoint positions. It also sharpens the conditional witness for the R1352 waist. No closed isometric continuation of that waist is asserted here.

## The six material positions

Fix an orthonormal frame and positive numbers $l,m,a$. After a common spatial translation, suppose the first endpoint has the four waist positions, in their cyclic order,
$$
v_0=(l,0,H),\qquad v_1=(0,m,-H),\qquad
v_2=(-l,0,H),\qquad v_3=(0,-m,-H).
$$
At the second endpoint these four same material labels occupy $v_1,v_2,v_3,v_0$, respectively. Two other material labels are fixed at both endpoints, at $p_+,p_-$ with $p_+-p_-=2a e_3$. Assume
$$
lm\ge 2H^2,\qquad 2a^2\ge (l-m)^2+4H^2.
$$
The maximum matching error over these six labels after any rigid alignment, including a reflection, is at least
$$
   d_0=\sqrt{(l-m)^2+4H^2}.
$$
If the polar midpoint belongs to the $e_3$ axis through the waist center, the minimum of that maximum over the Euclidean group equals $d_0$. On any full surface containing these material labels the material displacement is at least $d_0$, so a diameter bound $D\le5d_0$ suffices for the amplitude condition.

## Proof

Use a rigid alignment $v\mapsto Uv+c$ with $U\in O(3)$, and let $R$ be the positive horizontal quarter-turn about the $e_3$ axis. Put $Q=R^TU$ and $t=Q_{33}=e_3\cdot Ue_3$. The source and target waist quadruples both have mean zero. Their squared residual mean is therefore $|c|^2$ plus its value at $c=0$. Pairing opposite waist marks cancels each cross term between the horizontal and vertical vectors. The mean at $c=0$ equals
$$
(l-m)^2+lm(2-Q_{11}-Q_{22})+2H^2(1+t).
$$
Indeed the two horizontal contributions before averaging the opposite pairs are $|lUe_1-mRe_1|^2$ and $|mUe_2-lRe_2|^2$. The vertical contribution in either pair is $H^2|(U+I)e_3|^2$.

Let $A$ be the upper left $2\times 2$ block of $Q$ and $u=(Q_{31},Q_{32})$. Orthogonality gives $A^TA=I-u^Tu$ and $|u|^2=1-t^2$. Thus the singular values of $A$ are $1$ and $|t|$, including at the endpoints $t=\pm1$. The trace of a real matrix is at most the sum of its singular values, so $Q_{11}+Q_{22}\le 1+|t|$. When $t\ge0$, the mean squared residual is at least
$$
(l-m)^2+4H^2+(lm-2H^2)(1-t)\ \ge\ d_0^2.
$$
One of the four waist residuals attains at least this root-mean-square value.

For $t<0$, half the difference of the two polar residual vectors is $a(U-I)e_3$, independently of the translation and the polar midpoint. At least one polar residual therefore has norm at least $a\sqrt{2(1-t)}>a\sqrt2\ge d_0$. This proves the claimed lower bound for every rigid alignment.

When the two poles are on the axis, take $U=R$, $c=0$. The poles are fixed and all four waist errors have norm $d_0$. This proves sharpness on the six labels.

## Two applications

At the four R1352 physical diagonal marks, take horizontal axes along the first two rays. Here $l=m=(22/25)(1-11/1000-1/2500)=0.869968$, and $H=17/50$. Consequently $lm>2H^2$. With the assumed fixed axial poles of R1352 at $a=1.3$, the exact six-label displacement is $0.68$. This strengthens the earlier conditional lower bound above $0.6578$. It would suffice to bound the completed diameter by $3.4$ for material amplitude alone. R1352's stated closed polar and geometric hypotheses remain separate obligations.

For a design with waist-axis difference $\Delta=|l-m|<D/5$, the sufficient height is
$$
 |H|\ge \tfrac12\sqrt{(D/5)^2-\Delta^2},
$$
provided the two hypotheses of the theorem hold. For example, at the design values $D=2.725$ and $\Delta=0.35997$, the threshold is between $0.20460$ and $0.20461$. This arithmetic does not transfer the diameter or any curvature, metric or tube estimate between physical designs.
