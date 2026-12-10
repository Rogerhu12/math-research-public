# A second hull for the actual translation of the angular bending

Assume a $C^2$ positively curved cap off its parabolic rim, globally supporting as in the [rotation argument](R940-the-angular-rotation-field-on-a-positive-disk-obeys-a-component-hull-test-and-orders-the-two-mirror-crossings.md). Set $Y=X-P$ for a fixed point with $h=N\cdot Y>0$ on the interior. The following test uses **positions as well as rotation**:
$$
 T_P=X_\phi-\omega\times (X-P),\qquad
 T_P(\text{disk})\subseteq \operatorname{conv}T_P(\text{rim}).                 \tag{1}
$$
It holds also for any subdisk with its own boundary. In the two-mirror application with axis through the origin and north pole normal, $T_P(\text{pole})=e_3\times P$. Every convex combination of rim points is allowed for $P$: each interior supporting plane has strict contact with the cap only at its own point. Strictness follows already by comparing nearby normals at an interior contact with a purported second contact, since the Gauss image there is open. No sign of $N_3$ is required.

## Reciprocal disk

The reciprocal position $Z=N/h$ has normal $n=Y/|Y|$. Write $S=dN/dX$ on $N^\perp$. The map $B=I-ZY^t$ takes $N^\perp$ isomorphically to $Y^\perp$, with inverse ordinary orthogonal projection onto $N^\perp$. On a tangent increment $u=dX$,
$$
 dZ=BSu/h,\qquad dn=(I-nn^t)u/|Y|,\qquad
 dn\cdot dZ=u^t S u/(h|Y|)>0\quad(u\ne0).
$$
Thus $Z$ is locally a regular positive disk. The position is initially only $C^1$ in the original parameters, but in local graph coordinates its normal is $C^1$, hence the graph is $C^2$.

Use the interior regularity of the linked proof: $\omega$ is locally $W^{1,2}$, $d\omega=D\,dX$ is tangential almost everywhere and $D S^{-1}$ is symmetric. The latter also follows by differentiating the support function $N\cdot\omega$ on the unit sphere; its spherical Hessian plus the value times the metric is $d\omega/dN$. Since $dX_\phi=\omega\times dX$,
$$
 dT_P=Y\times d\omega.
$$
It is tangent to $Z$. In the identification by $B$ its trace as a derivative in $Z$ is
$$
 \operatorname{tr}\big[h B^{-1}(Y\times)D S^{-1}\big]
 =h^2\operatorname{tr}\big[(N\times)D S^{-1}\big]=0.
$$
Projection removes the normal cross product of the two tangential factors. Thus $T_P$ is a rotation field on the reciprocal surface in precisely the needed weak sense. In local coordinates $dT_P\times dZ=0$ in alternating notation, so $T_P\times dZ$ is closed and locally has a primitive. Apply the component maximum principle from the linked proof (including its exceptional-normal argument), and the continuity of $T_P$ on the **original** closed disk. No reciprocal extension across a possible zero of $h$ on the rim is needed.

## Boundary test without a chosen polar height

For any fixed unit vector $b$, put $w=\omega-e_3$ and $t=X_\phi-\omega\times X$ on the rim. A necessary inequality involving only those data is
$$
 \min_{P\in\operatorname{conv} X(\partial)}
 \max_{\phi\in\partial}\left[b\cdot t(\phi)+(b\times w(\phi))\cdot P\right]\ge0.
$$
Indeed (1) forces the origin into the hull of $t+w\times P$ for every such $P$. For a discrete check one can restrict $P$ to chords or to any tetrahedron of known rim points, with one linear inequality per sampled angle. A negative finite optimum is not yet a continuous exclusion: its candidate $P$ must be certified using the actual rim data and the maximum over the complete angular period. Neither this test nor the unit-height slice presupposes that a fitted interior already solves the metric.
