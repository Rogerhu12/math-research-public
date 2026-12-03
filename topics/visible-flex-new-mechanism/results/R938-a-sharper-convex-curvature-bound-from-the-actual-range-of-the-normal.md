# A sharper convex curvature bound from the actual range of the normal

Let $X$ be a regular oriented $C^2$ position, $Y=X+V$ an affine change of that position, $J=dX$, $G=J^\top J$, and
$$
 L=G+J^\top dV+dV^\top J .
$$
The tangent matrices have two columns. At a fixed material point write $P=JG^{-1/2}$ and let $N$ be the old oriented unit normal. For the old Levi-Civita connection set $W_{ij}=Y_{ij}-\Gamma^a_{ij}(G)Y_a$. The [finite position curvature bound](R938-convex-constraints-that-control-the-actual-curvature-and-phase-metric-of-an-affine-position-change.md) uses $\|W(v,v)\|$ and $G_Y\succeq L$. The following bounds allow large tangential changes while retaining convex constraints in the coefficients of $Y$.

## Controlling the direction of the new normal

Define the real matrix $A$, column $b$ and symmetric matrix $S$ by
$$
 dY\,G^{-1/2}=PA+Nb^\top,\qquad
 S=(A+A^\top)/2=(I+G^{-1/2}LG^{-1/2})/2 .
$$
Fix $0<\tau<1$ and put $\zeta=\tau/\sqrt{1-\tau^2}$. Suppose $S\succ0$ and impose
$$
       |b^\top v|\le\zeta\,v^\top S v \qquad (|v|=1).                 \tag{1}
$$
These are affine halfspaces in $Y$. In particular $L\succ0$ implies the required positivity of $S$. The old point has $S=I$, $b=0$. The whole segment from $X$ to $Y$ has positive symmetric part, hence its tangent matrix $A_s$ stays nonsingular with positive determinant. For $q=A^{-\top}b$, the new unit normal with the old orientation is
$$
       N_Y=(N-Pq)/\sqrt{1+|q|^2}.
$$
When $q\ne0$, evaluate (1) at $v=q/|q|$. Then $b^\top v=q^\top Av=|q|v^\top Sv$, so $|q|\le\zeta$. Consequently $N_Y\cdot N\ge\sqrt{1-\tau^2}$ and $|P^\top N_Y|\le\tau$.

Every step satisfying $\|dV\,G^{-1/2}\|_{\rm op}\le\tau$ satisfies (1). Indeed, for each unit $v$, the two components $x=v^\top(A-I)v$ and $y=b^\top v$ satisfy $x^2+y^2\le\tau^2$. The line tangent from $(-1,0)$ to this circle gives $|y|\le\zeta(1+x)$, also following by completing the square. The inclusion is strict. A purely tangent change with $A=I+c\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ and $b=0$ satisfies (1) and has $L=G$ for arbitrary $c$.

Only a scalar auxiliary variable is required to impose the entire angular family (1). It is equivalent to the existence of $\lambda\in\mathbb R$ for which
$$
 \begin{pmatrix}
     \zeta S-\lambda I&-b/2\\
     -b^\top/2&\lambda
 \end{pmatrix}\succeq0 .                                               \tag{2}
$$
Evaluating this matrix on $(v,1)$ and $(-v,1)$ proves one direction. For the converse put $B=\zeta S$ and $d=b/2$. Choose $\lambda\le\lambda_{\min}(B)$ and a unit $v_*$ satisfying $(B-\lambda I)v_*=d$. If $\|(B-\lambda I)^{-1}d\|$ reaches one below the lowest eigenvalue, take that value of $\lambda$. Otherwise $d$ is orthogonal to the lowest eigenspace, and at that eigenvalue add a vector in the kernel to the pseudoinverse solution to obtain unit norm. This includes $d=0$. Completing the square on the unit circle proves that $v_*$ minimizes $v^\top Bv-2d^\top v$. Its minimum is $\lambda-d^\top(B-\lambda I)^\dagger d\ge0$ by (1). The positive semidefinite Schur complement and the range condition give (2).

## Using the cap of possible normals for curvature

For an ambient vector $w$ put $a=|N\cdot w|$ and $b_0=|P^\top w|$. The support function of the two allowed caps of normals is
$$
 H_\tau(w)=
 \begin{cases}
 \sqrt{a^2+b_0^2},& b_0\le\tau\sqrt{a^2+b_0^2},\\
 \sqrt{1-\tau^2}\,a+\tau b_0,& b_0>\tau\sqrt{a^2+b_0^2}.
 \end{cases}                                                          \tag{3}
$$
To see this, maximize $a\sqrt{1-z^2}+b_0z$ over $0\le z\le\tau$. The function $H_\tau$ is convex and 1-Lipschitz as a supremum of linear functionals of unit norm. For $b_0>\tau|w|$ it is strictly below $|w|$. For a nonzero old normal vector $w=a_0N$, it agrees with $|w|$ throughout a neighborhood of $w$.

Under (1) the conditions
$$
         H_\tau(W(v,v))\le k\,v^\top Lv\quad\hbox{for every }v,
          \qquad L\succ0                                                \tag{4}
$$
imply $|\kappa_i(Y)|\le k$ for both actual principal curvatures. Indeed $II_Y(v,v)=N_Y\cdot W(v,v)$ and $G_Y=L+dV^\top dV$. For fixed $v$, (4) is a convex constraint. The curvature bound is exact at the old position and has the correct first variation at each active nonzero curvature ray there. At $w=0$ the support formula itself applies. The earlier common-metric and ordered-phase constraints can be retained. For a joint fractional decrease, any estimate on $L$ that previously used a bound on the full $dV$ must be supplied separately, for example by an affine inequality $L\preceq \mu G$. The weighted normal support proof still uses $|N_Y-N|\le\sqrt{2-2\sqrt{1-\tau^2}}$ from (1).

Here is a uniform all-direction check of (4). For any positive right-hand pencil $M$, whitening $v^\top Mv=1$ expresses $W(v,v)$ in the form $w_0+D(\cos\theta,\sin\theta)$ where $\theta$ is the doubled tangent angle. For $m\ge3$ equally spaced directions $z_j$ around the unit circle,
$$
 \max_j H_\tau(w_0+Dz_j)
 \le \sup_{|z|=1} H_\tau(w_0+Dz)
 \le \max_j H_\tau(w_0+Dz_j)+\|D\|_{\rm op}(1-\cos(\pi/m)).          \tag{5}
$$
For each intermediate point its orthogonal projection onto the adjacent polygon edge lies in the segment and is within $1-\cos(\pi/m)$. Convexity controls the segment, and the Lipschitz bound pays for the distance to the circle. The minimum of (5) and the previous full-norm secular upper bound is still an upper bound. Local subdivision uses the corresponding half-gap in place of $\pi/m$. For affine separation, fix an attained direction and an actual supporting vector from (3), then contract it with the affine tensor $W$. The formulas cover every tangent direction at a given material point. Uniform application over the continuum of material points requires bounds there as well.
