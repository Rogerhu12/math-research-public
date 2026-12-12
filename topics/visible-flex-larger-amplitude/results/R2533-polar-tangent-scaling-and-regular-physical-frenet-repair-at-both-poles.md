# R2533. A small polar tangent correction removes the Frenet singularity on the actual two-mirror sphere

**Proved.** Let $Y_t$ be the R2151 material movie, $g=Y_0^*e$, and let $\varepsilon=7.400850\,10^{-9}$, the strict relative metric bound of R2259. On either physical disk use smooth material coordinates $(p_1,p_2)=r(\cos q,\sin q)$ at its pole. The two vertical material mirrors act as coordinate and ambient coordinate reflections, and the two disks are related by the horizontal reflection. The following preprocessing fixes the polar metric exactly and avoids imposing the initial second fundamental form at the pole.

At a pole reflection symmetry forces
$$
 Y_t=(a_t p_1+O(r^3),\ b_t p_2+O(r^3),\
        z_t+\tfrac12(c_t p_1^2+d_t p_2^2)+O(r^3)).
$$
Horizontal quadratic terms and vertical linear terms are forbidden by parity. The remainders in the native first disk piece have radial derivatives through order two of order $O(r^{3-j})$ after any fixed number of angular derivatives. Indeed the native source is a quintic polynomial in $r$ with finite Fourier coefficients, plus disk polynomial corrections (R2151). Constant, linear and quadratic terms are its genuine Cartesian two-jet. Immersion makes $a_t,b_t$ nonzero, with their initial signs fixed by continuity. Choose
$$
 L_t=\operatorname{diag}(a_0/a_t,\ b_0/b_t,\ 1).
$$
R2259 on the two coordinate tangent vectors gives $(1+\varepsilon)^{-1/2}\le (L_t)_{ii}\le (1-\varepsilon)^{-1/2}$. In particular $\|L_t-I\|<3.71\,10^{-9}$. The same factors work at the other pole.

Use $P_t=L_tY_t$ on the disks. If the inner shoulder is to stay fixed, take $P_t=[I+\eta(x)(L_t-I)]Y_t$ there, with a smooth radial cutoff equal to zero through $x=2.14$ and one near and through the disk seam. The initial surface is unchanged. Every ring has a single constant diagonal multiplier, so its actual angular derivatives of every order are obtained by that same multiplication. Consequently
$$
 |\,|P_{t,q}|^2-g_{qq}\,|\le \frac{2\varepsilon}{1-\varepsilon}\,g_{qq}
 <14.801710\,10^{-9}g_{qq}.
$$
This statement concerns the angular component. Where $\eta$ varies the radial derivative has the further explicit term $\eta'(L_t-I)Y_t$.

Write $Q=P_{t,q}/r,\ T=Q/|Q|$, $N=(I-TT^T)Q_q/|(I-TT^T)Q_q|$, and put
$$
 E^\#=|Q|^2-g_{qq}/r^2,\quad D^\#=N\cdot Q_q.
$$
Since the prescribed pole tangent matrix is now exactly $\operatorname{diag}(a_0,b_0)$, the zeroth term of $E^\#$ vanishes. Its linear term is the inner product of a horizontal linear derivative and a vertical quadratic derivative, hence also zero. It follows that $E^\#=O(r^2)$, with $O(r)$ and $O(1)$ first and second radial derivatives and the same bounds after angular differentiation. At $r=0$ the vector $Q$ is the tangent of the nondegenerate initial tangent ellipse. Hence $D^\#>0$ on the entire center circle of the polar blow-up and on a uniform neighborhood for all times.

The physical correction $Z=P_t+r uN$ has exact target speed if and only if
$$
 u=F+a u_q^2+b u^2,\quad
 a=1/(2D^\#),\quad b=a|N_q|^2,\quad F=aE^\# .
$$
These coefficients are regular on the polar cylinder. For sufficiently small $r$ the R2529 inequalities hold uniformly with $P,M=O(r^2)$. The pure angular derivatives of $F$ through order two are $O(r^2)$, $U_p=O(r^2)$, $U_{qp}=O(r^2)$, and $U_{pp}$ stays bounded on that strip. Choose $P$, then $M$, as sufficiently large constant multiples of $r^2$. Differentiating the same graph construction in the radial parameter gives
$$
 u,u_q,u_{qq}=O(r^2),\qquad u_r,u_{rq}=O(r),\qquad u_{rr}=O(1).
$$
For example R2529 bounds $p_r=O(r)$ using $U_{qr}=O(r)$. All coefficients entering the bound for $p_{rr}$ are bounded. The radial derivative of $u=U(r,q,p)$ has the stated order. The correction $H=ruN$ therefore satisfies
$$
 H,H_q,H_{qq}=O(r^3),\quad H_r,H_{rq}=O(r^2),\quad H_{rr}=O(r).
$$
Converting the polar derivatives to Cartesian ones shows that $H,DH,D^2H$ tend respectively to zero with orders $r^3,r^2,r$. Its extension by zero at the pole is $C^2$ and preserves the entire physical two-jet of $P_t$, including its bending. The estimates are uniform in $t$. With the continuous coefficients they give strong spatial $C^2$ time dependence there.

On other rings satisfying R2529, use the unnormalized equation on shoulders and the normalized equation on disks. Near the seam they describe exactly the same small physical height $h=ru$. Uniqueness of the graph obtained from zero (the graph variables transform by $p_h=r p_u$ at fixed radius) identifies the two representations, including both native radial jets. Thus rigorous all-time coverage of the remaining ordinary rings would give a genuine closed $C^2$ sphere of the fixed prescribed angular metric, through both polar singularities. Full equality of the radial and mixed components, and the geometric costs of the full correction, still require separate estimates.