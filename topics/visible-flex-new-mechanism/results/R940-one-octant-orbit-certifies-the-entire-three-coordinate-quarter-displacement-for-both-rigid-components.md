# An exact three-coordinate quarter displacement in the positive octants

Let $X(y,\phi)=(x,y_2,z)$ be a reflected static cap in a material circle action of period $2\pi$. Assume the usual coordinate mirrors in both vertical planes, and reflection of the other disk in the waist. Use one phase pair, zero and $\pi/2$, applying the same fixed spatial counterrotation about the vertical axis to the latter. At a first-quadrant mark $0\le\phi\le\pi/2$ the two positions to compare are
$$
 p=X(y,\phi),\qquad
 q=(y_2(y,\pi/2-\phi),x(y,\pi/2-\phi),z(y,\pi/2-\phi)).
$$
The simultaneous mirror orbit of this pair consists of $(Dp,Dq)$ for all eight diagonal sign matrices $D$. This identity follows by conjugating the two horizontal reflections by the quarter turn; no point between the two phases is used.

For any orthogonal $Q$ and translation $b$, the mean of the eight squared discrepancies is
$$
 |p|^2+|q|^2+|b|^2-2\sum_{i=1}^3 Q_{ii}p_i q_i .
$$
Suppose $p_i q_i\ge0$ for all $i$. Then the maximum distance over these marks is at least $|p-q|$ in **both** components of the rigid group. For the proper component this is sharp on this orbit, by the identity. For the improper one, $\operatorname{tr}Q\le1$ gives the stronger squared lower bound $|p-q|^2+4\min_i p_iq_i$. A single coordinate sign reversal in a minimizing coordinate attains it on this orbit. The formulas are valid with zero coordinates and repeated marks by counting repetitions.

Consequently the full optimal proper discrepancy on a bare symmetric carrier equals the maximum of this three-coordinate norm if one maximizing orbit satisfies the sign condition. This uses the same identity alignment as an upper bound on **all** points. It is enough for the lower bound on the moving dented surface that the selected orbit misses the modified patches at the two tested phases. No symmetry of the dented surface is needed. More generally if all sixteen marked positions are perturbed by at most $\sigma$ from the ideal orbit the two lower bounds in distance lose at most $2\sigma$ by the triangle inequality, uniformly over $Q,b$.

At $\phi=0$ the available proper discrepancy is already
$$
 \sqrt{(x(y,0)-y_2(y,\pi/2))^2+(z(y,0)-z(y,\pi/2))^2}.
$$
Thus the horizontal intercept change and the reflected-height diagnostic are not competing choices at the same latitude. At a nonaxial material angle all three components contribute. For any proposed amplitude $d$ one may impose a smooth linear sufficient condition $e\cdot(p-q)\ge d$ with $|e|=1$ and a selected material orbit. Updating $e$ to the normalized current discrepancy after an accepted step keeps the current candidate feasible. For paired marks with the wrong coordinate signs one still has the universal lower bound $\||p|_{\rm coord}-|q|_{\rm coord}\|$ from the same average, where the absolute values are componentwise.
