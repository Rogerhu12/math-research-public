# R423. A rotation-order condition at the complete physical circular seam

**Proved.** Write $y$ for inward arclength on a genuine positive disk with radial metric $dy^2+a(y)^2d\theta^2$. Suppose the disk closes at a regular pole, has the material half-turn symmetry, and has a classical parabolic rim $a(0)=a_*>0$, $K(0)=0$, $K_y(0)=\kappa>0$, $C(0,\theta)>0$. Assume the true primitive and collar have the regularity of [R413](R413-classical-root-curvature-and-strong-continuity-of-the-complete-mixed-chart.md). Put $Q=q(0,\cdot)$ and write $C=C(0,\cdot)$ in physical material angle, with positive normal on the disk. For every $\alpha$, at every global maximum $\theta$ of $Q(\theta+\alpha)-Q(\theta)$ one has
$$
 C(\theta+\alpha)\ge C(\theta).
$$
At every global minimum the inequality reverses. Consequently any proposed full match $(Q_*,C_*)$ for such a radial positive cap must satisfy these inequalities at every rotation, regardless of the chosen radial metric. When the rotational solution of the same metric exists, its rim value $d_{\rm rot}=\sqrt{1-a_y(0)^2}/a_*$ satisfies $C\ge d_{\rm rot}$ at the global maxima of $Q$ and $C\le d_{\rm rot}$ at its global minima.

## Comparison at the limiting rim

Compare two positive disk primitives $q_1,q_0$ with the same metric, regular pole, and half-turn symmetry. On every common strict subdisk $y\ge\epsilon$, $w=q_1-q_0$ obeys the linear elliptic difference equation (5) of [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md). Its maximum is at most the maximum on $y=\epsilon$ and likewise for its minimum. The difference argument needs only a smooth regular pole and the half-turn there; the axes of the two individual reflections need not coincide. Uniform continuity of $q_i$ up to the rim permits $\epsilon\downarrow0$. Thus at every global boundary maximum of $w(0,\cdot)$, $w(y,\theta)-w(0,\theta)\le0$ for each inward point on the same fixed material ray.

At such an extremum $q_{1,\theta}=q_{0,\theta}$ at the rim, so the two inward mixed entries $B_i=q_{i,\theta}/a_*^2$ have a common value $B_*$. The physical Gauss relation and the primitive identity are
$$
 q_{i,y}=aA_i=a(K+B_i^2)/C_i .
$$
If $B_*\ne0$, the right derivative inequality gives $a_*B_*^2(1/C_1-1/C_0)\le0$ at that angle, hence $C_1\ge C_0$.

If $B_*=0$, fix $1/2<\beta<2/3$. R413 gives Hölder continuity of the complete second form of order $\beta$ on the collar in its material chart. On the fixed ray $B_i(y)=O(y^\beta)$, so $B_i(y)^2=o(y)$. With $K(y)=\kappa y+o(y)$ and $C_i(y)=C_i(0)+o(1)$, integration on that ray gives
$$
 w(y,\theta)-w(0,\theta)
 =\frac{a_*\kappa}{2}\left(\frac1{C_1(0,\theta)}-\frac1{C_0(0,\theta)}\right)y^2+o(y^2).
$$
Its sign yields precisely the same inequality. The $C^{2,\beta}$ estimate can be replaced here by the smooth one-sided jets of [R416](R416-local-smooth-positive-root-jets-on-smooth-primitive-arcs.md) wherever both rim arcs are smooth. Interchanging the solutions proves the minimum statement. In particular this proof also covers nonunique or degenerate extrema.

Take $q_1(y,\theta)=q(y,\theta+\alpha)$ and $q_0(y,\theta)=q(y,\theta)$. Radial symmetry makes both actual disk solutions and preserves the half-turn and all stated regularity. This proves the rotation-order assertion. Taking $q_1=q$ and $q_0=q_{\rm rot}$ in the same comparison proves the rotational bracket.

## Scope of the test

A single rigorously oppositely ordered pair at a correctly identified global extremum would exclude this donor for every positive metric satisfying the hypotheses. The sampled frozen seven-angle $p=0$ donor gave no such pair. Its finite angular scan supplies no proof for all rotations and produces no full seam. The theorem concerns a necessary order between the complete physical rows, including at common zero mixed curvature. It establishes neither sufficiency nor a further vanishing circular moment. 
