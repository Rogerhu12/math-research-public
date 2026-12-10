# A support test on each nonzero level of vertical translation

Use the [quarter-disk hypotheses](R940-the-vertical-rotation-and-translation-loop-on-a-true-mouth-can-have-no-negative-winding-and-must-cover-the-pole-twice.md) and the [finite weight](R940-the-fifteen-coupled-boundary-areas-share-one-positive-weight-without-a-second-form-derivative-at-the-parabolic-edge.md) for a supported positive disk. Work on the material quarter with $X_1,X_2\ge0$. Write
$$
 f=t_3,\quad G^h=(t_2,-t_1)-h(\omega_1,\omega_2),\quad
 P=X_1N_1+X_2N_2,\quad s_h=N\cdot(X-he_3).
$$
At a regular nonzero level $v$ of the actual oriented rim quarter set
$$
 D(g;v)=-\sum_{f(\phi)=v}\operatorname{sgn}(f'(\phi))\,g(\phi).
$$
Use a piecewise $C^1$ trace and exclude all junction values.

For every such $v$, let $p=-D(\omega_3;v)$ and $g_i(h)=D(G^h_i;v)$. For $h$ between the minimum rim height and the top $T$ on the axis,
$$
 p\ge0,\qquad g_1(h),g_2(h)\ge0.
$$
Further, if the two actual marked intercepts are $(a_1,0,z_1)$ and $(0,a_2,z_2)$ with $a_i>0$,
$$
 \frac{g_1(z_1)}{a_1}+\frac{g_2(z_2)}{a_2}\ \ge\ p. \tag{1}
$$
This is a constraint on five joint, level-dependent numbers, not on just the vertical winding or the total signed areas.

## Proof

The bracket identity on the interior gives the signed Jacobian measures
$$
 J(f,-\omega_3)\,dA=P\,d\mu,\qquad
 J(f,G_i^h)\,dA=X_i s_h\,d\mu.
$$
For example the vectors for $(t_3,t_2^h)$ are $e_3\times(X-he_3)$ and $e_2\times(X-he_3)$; their cross product is $-X_1(X-he_3)$. The sign is reversed once more by $\det D$. All three measures are nonnegative by the mirrors and support against the segment on the axis.

For any of the three second coordinates $g$, the pushforward under $f$ of the displayed Jacobian measure is $D(g;v)\,dv$ off zero. Indeed, the interior degree formula and the null-image argument for the rim used in the finite-weight proof apply unchanged: the extra sides map into the line $f=0$, an area null set even without rectifiability along the mirrors. At almost every nonzero $v$ integrate degree on the line of first coordinate $v$. The jumps as the second coordinate increases are exactly the signs of the first-coordinate velocities. The signed sum of jumps is zero, so the integral is minus the signed sum of jump locations. This establishes the asserted pushforward, with no continuity of a differentiated trace at a parabolic edge required.

Support against each marked point gives $X_i s_{z_i}\ge a_iX_iN_i$. Divide by the respective intercepts, sum, and push forward under the **same** $f$. This proves (1) almost everywhere. Continuity of all crossing sums near every regular value proves all assertions there.

For any positive $D(\omega_i;v)$ we must have $T\le D(G^0_i;v)/D(\omega_i;v)$. One may therefore use any necessary lower bound on $T$ inside the test. Neither the individual intercepts nor their supports need to be equal.
