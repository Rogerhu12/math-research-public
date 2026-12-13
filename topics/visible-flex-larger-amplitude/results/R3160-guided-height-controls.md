# R3160. A polynomial guide reduces coupled height constraints to independent scalar prices

Keep the full R3116 motion on one of its 392 original closed intervals. In an initial orthonormal frame put
$$
 R=G-D(V),\qquad B=-2T
$$
with the notation of R3136. Take $V$ of degree at most twelve with the tangent budgets enforced on its controls. Then $R$ has degree at most twelve and $B$ at most eighteen. The following reduction permits exact multiplication for a main height proposal, with **no feasibility requirement on the proposal itself**. The residual height can still be eliminated by scalar interval tests one time control at a time.

## Guided controls

At each material box pick any polynomial $q$ of degree at most twelve. Do not impose height or pair bounds on $q$. For $k=0,\ldots,30$ form the two degree-thirty coefficients
$$
 Q_k=[q]_k,\qquad Z_k=[R+Bq]_k.
$$
Use a closed convex enclosure $\mathcal B$ of $B(t)$ over the interval and box. At each control find a nonempty interval $[l_k,u_k]\subset[-d,d]$ such that
$$
 \big\|Z_k+(h-Q_k)S\big\|_{\rm op}\le 9.899\cdot 10^{-12},
 \qquad S\in\mathcal B,\quad h=l_k,u_k. \tag{1}
$$
Impose the single-box constraints of R3112 and the simultaneous chord-hull constraints of R3136, independently for each $k$. At the initial time enforce zero in the height interval and zero tangent control. Use spatial enclosures throughout the box.

To see sufficiency, at a real time take the degree-thirty Bernstein averages of the two endpoints, the gradients and the pair vectors. The constraints survive by convexity since the simultaneous chord hull covers that time. For either averaged height $H$, the average in (1) with the same $S=B(t)$ is exactly
$$
 R(t)+B(t)q(t)+(H-q(t))B(t)=R(t)+B(t)H.
$$
The directional bounds hold at both averaged endpoints. The R3136 selection, smoothing and inverse-label construction applies as there. If all intervals pass, this gives the same marked motion conclusion below $.01$ ppb. The expensive height support tests never have to solve a joint degree-thirty optimization.

For a fixed guide and tangent field take the largest interval passing (1) at each control. Enlarging a feasible interval only improves the R3112 and R3136 feasibility inequalities. With the convex hull of the nineteen slope matrices use the R3108 calculation at all nineteen, shifting the height variable by $Q_k$ and intersecting the results. Alternatively take a symmetric matrix $M$ and $\gamma\ge\max_j\|B_j-M\|_{\rm op}$ and use
$$
 \|Z_k+(h-Q_k)M\|_{\rm op}+\gamma |h-Q_k|.
$$
The extra price now responds to the **residual** from the guide. For a joint optimization in $V,q,l,u$ the displayed tests are convex as well. The exact coefficients of $B$ are fixed.

The guide family includes two limiting constructions. Setting $q=0$ allows elevation of independent control solutions with the same slope and chord enclosures. Taking $q$ equal to an actual polynomial height with feasible singleton elevated controls removes the slope reserve entirely. For instance, in scalar algebra on $[0,1]$ take $B(t)=1+t$, $R(t)=-(1+t)t$, guide $q(t)=t$ and singleton heights $k/30$. This passes the exact zero-error test for any enclosure containing the slopes. With zero guide the final control alone cannot have zero error against both slopes 1 and 2. This example only concerns the time coupling.

## A finite separation test for all reflected chords

In the following numerical units write the height and the slope times height in nanounits and ppb, respectively, and write $v_i=p_i/b$. Single-box tests now require
$$
 |v_i|\le1,\qquad L_i=l_i+|v_i|^2/8\le30,\qquad
 U_i=u_i-|v_i|^2/8\ge-30.
$$
At fixed labels use the seven degree-six Bernstein positions $P_{ai}$, $0\le a\le6$, with $X_i=P_{0i}$. For reflection sign matrix $\sigma$ the pair requires
$$
 L_i-U_j\le C_0\left(\operatorname{dist}\left(0,
 \operatorname{conv}_a\left\{P_{ai}-\sigma P_{aj}
       +.0025(v_i+\sigma v_j)\right\}\right)\right),
$$
where $C_0(r)=10000r^2$ up to $.005$ and $100r-.25$ thereafter. This is exactly the translated-hull version of R3136 (1).

Use two spatial point clouds
$$
 A_i=X_i+.0025 v_i,\qquad B_j=X_j-.0025 v_j,\qquad
 r_i=\max_a |P_{ai}-X_i|.
$$
For an orbit use componentwise absolute values in the initial search, taking Euclidean norms only for distances. Any possible violation has $L_i>U_j$ and must have
$$
 \big\||A_i|_{\rm comp}-|B_j|_{\rm comp}\big\|
 \le C_0^{-1}(L_i-U_j)+r_i+r_j .
$$
Indeed the left side is the smallest distance between the two reflected point clouds and each hull lies in a ball about the corresponding difference. Query initially with $\min_j U_j$ and $\max_j r_j$, then apply the individual test and the unfurled test for all signs. This incorporates the gradient shift before the search, without adding both absolute gradient lengths to every radius.

For a given hull with vertices $h_a$ take a convex combination $y$ and a unit vector $e$. Then
$$
 \max(0,\min_a e\cdot h_a)\le\operatorname{dist}(0,\operatorname{conv}\{h_a\})\le |y|.
$$
One can use $e=y/|y|$ for $y\ne0$ and update $y$ by the nearest point on the segment toward the minimizing vertex. A passing comparison at the **lower** distance is sufficient. Each fixed convex combination at the **upper** distance already gives a valid necessary inequality even if the distance bounds are far apart. To linearize the latter take $w=y/\max(.005,|y|)$. The left side minus the cost has gradient blocks
$$
 (v_i-w)/4,\qquad (v_j-\sigma w)/4 .
$$
This function is convex by R3112 or by subtracting the quadratic with the maximal cost Hessian. Its affine tangent therefore gives a necessary cut. If the labels coincide the two blocks must be added in the same variable. Repricing after solving these finite linear programs avoids assuming stationarity of the chosen combination. A search limit without a passing comparison can be inconclusive.

[Measured prices for the 19–20 interval](../notes/2026-12-13-guided-height-controls.md) show the cost of the extra height constraints on the tested controls.
