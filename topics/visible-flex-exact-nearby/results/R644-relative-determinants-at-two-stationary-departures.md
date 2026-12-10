# A relative determinant obstruction to very short joins of two moving disks

**R644.** Fix a one-sided bending of [R637](R637-variable-torsion-and-one-stationary-side.md), with fixed resonance order $m$ and embedded departure circle. One cannot close its full family by a rigidly placed second copy along *any* sufficiently near essential circle on the moving side. This includes the reversing construction of [R641](R641-a-reversible-cauchy-chart-for-a-moving-rim.md). No graph assumption or curvature bound on the prospective joint is needed. More generally two distinct such fixed models, with possibly different finite orders, cannot be joined sufficiently near both departures even at two fixed pairs of parameter values, if one pair of embeddings differs from the other on the first moving collar.

Here and below a join means that in one fixed material surface the two induced metrics and the two maps agree smoothly enough to give $C^2$ embeddings across the identified rim, after independent rigid placements at the two times. The collars kept are the ones between each departure and its rim. It suffices that the circle is simple, essential in the collar, and regular, with a fixed material identification between the two rims. In the assertion about two fixed times we take the two bending parameters on the first disk to be different. In the assertion about copies of the full family, the second disk can use the same or a different **fixed** reparametrization of the family. The small width may depend on the two models and on the two pairs.

## 1. Relative determinants on the moving side

Measure signed Fermi distance $v$ positively from the departure into the moving side. Use its arclength $s$ and the normal compatible with the ordered coordinates $(s,v)$. Put
$$
 g=dv^2+A^2 ds^2,\quad A(s,0)=1,\quad k(s)=-A_v(s,0),\quad
 II=L\,ds^2+2M\,ds\,dv+N\,dv^2 .
$$
If the chosen side was the negative half in R637, reverse coordinates or normal as needed. The signed geodesic curvature $k$ is always measured toward the chosen side. Along the departure $L=0$, $M\ne0$, and $N$ is fixed. For two distinct parameters, subtract the entries at the first time from those at the second. The expansion of R637 gives
$$
 \Delta N=a(s)v^m+O(v^{m+1}),\qquad \min |a|>0 .
$$
Indeed the first varying far asymptotic slope has order $m$ with nowhere zero coefficient, the near slope varies only at order $m+1$, and $N$ is recovered from the slope difference and $\sqrt{-K}A$. At the original seam the derivative in the far slope is $H^2/(2\tau)$ in the conventions of R637. The coordinate $r$ used there begins with $v/h$ and $h>0$. Reversing the side or the normal can change the coefficient's sign and leaves its nonvanishing intact. Remainders here admit angular differentiation from the smooth one-sided jets of the construction.

In these coordinates the **difference** Codazzi equations are
$$
 (\Delta M)_v=(\Delta N)_s-(A_v/A)\Delta M,\qquad
 (\Delta L)_v=(\Delta M)_s+(A_v/A)\Delta L-(A_s/A)\Delta M+A A_v\Delta N.
$$
Integration from the common initial trace gives
$$
 \Delta M=O(v^{m+1}),\qquad
 \Delta L=-\frac{k(s)a(s)}{m+1}v^{m+1}+O(v^{m+2}).
$$
Consequently the scalar invariant of the two realizations of the **same** material metric is
$$
 \mathcal D=\det(g^{-1}\Delta II)
   =-\frac{k(s)a(s)^2}{m+1}v^{2m+1}+O(v^{2m+2}).                 \tag{1}
$$
Its sign near any fixed point of nonzero $k$ is opposite to the sign of $k$, uniformly over a small arc. This assertion holds pointwise on the surface, regardless of the tangent direction of a cut. It is unchanged by reversing the common choice of normal in both realizations.

## 2. The side information survives arbitrarily wavy cuts

Suppose there were joins with both rims at positive distances bounded by $\epsilon_j\to0$. Subscripts 1 and 2 now index the two disks. Use only the first of the two times for a moment. By removing the overall placement, write the relative placement of the second disk as $x\mapsto U_j x+b_j$ with $U_j$ orthogonal. Translations are bounded by the equality on the rims and compactness of the given collars. Pass to a subsequence with limit $(U,b)$. Projection to departure arclength on each essential circle is onto. Thus the rim sets in space converge in Hausdorff distance to the corresponding departure curves, and
$$
 \gamma_1(s)=U\gamma_2(\sigma(s))+b
$$
for a smooth circle isometry $\sigma$, since the curves are embedded unit-speed curves. They have the same period, and $\sigma'=\eta\in\{1,-1\}$. For every matched pair of points on the $j$-th rims their projected arclengths obey $s_2=\sigma(s_1)+o(1)$ uniformly in circle distance, by uniform continuity of the inverse of the embedded second curve. This gives more than set convergence. Parametrize the first rim so that its projection has degree $+1$. Then the second projection along the same parametrization has degree $\eta$ for all large $j$, by the short-arc homotopy.

Write $n_i$ for the normal given by the local coordinate orientation $(s_i,v_i)$ and $T_i,C_i$ for the unit tangent and positive transverse conormal on each departure. The two oriented normal fields on the joined rim satisfy
$$
 n_1=-\eta\,\det(U_j)\,U_j n_2.
$$
Indeed on each retained annulus the positively oriented outer boundary at increasing $v_i$ goes in the direction of **negative** degree in $s_i$ for orientation $ds_i\wedge dv_i$. With the same traversal of the rim, the conormals pointing out of the two retained pieces are opposite. The relative orientation factor is therefore $-\eta$, with the further determinant for orthogonal transport of cross products. This computation only uses boundary degrees, so no convergence of the rim tangent is necessary. In the limit,
$$
 T_1=\eta\,U T_2\circ\sigma,\quad
 n_1=-\eta\,\det(U)\,U n_2\circ\sigma,\quad
 C_1=n_1\times T_1=-U C_2\circ\sigma.
$$
Twice differentiating the limit curve identity now gives
$$
                         k_1=-k_2\circ\sigma .                 \tag{2}
$$

## 3. Contradiction at a single arc

Even for two isolated pairs of placements, the orientation sign relating the two second forms across the joint is the same at the two times, for large $j$. Indeed $\operatorname{tr}_g II$ on each departure is the nonzero transverse coefficient and has a fixed sign for both times in a sufficiently narrow collar. The ratio of the signs of these traces therefore determines the relative normal sign at either time. This also handles independent improper placements. Subtracting the two matching rules in the *same* material tangent spaces proves equality of $\mathcal D$ on paired points of the rims. If the second parameter does not change, its determinant is identically zero.

Choose an arclength of the first departure where $k_1\ne0$. Each first rim has a point above that arclength. By (2) all matched second points eventually lie over an arc where $k_2$ has the opposite strict sign. Formula (1) gives opposite nonzero determinants if the second parameter changes, and a nonzero determinant against zero otherwise. Either possibility contradicts the matching rule.

The proof also works for sequences of models converging smoothly with the same fixed finite orders, uniform remainders in (1), limiting embedded departure curves, nonvanishing leading amplitudes and transverse curvatures, and some nonzero limiting $k_1$. The width statement has no uniformity as the order tends to infinity. In particular it does not settle the moving joins of [R643](R643-two-resonant-circles-on-a-single-closed-reference.md), where the order tends to infinity as the departure circles approach one another.
