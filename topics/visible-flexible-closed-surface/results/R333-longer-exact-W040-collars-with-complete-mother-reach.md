# R333　W040精确连接延长至11/50及实际双臂母面的全时法管

**Proved.** Retain the true W040 material input, the R319/R321 central height $c=.350$, the phase interval $0\le\eta\le1.15$, and the first $a=4/25$ of the R328 exact solution. Extend each collar to $b=11/50$. Write $f_a=1+10a^4$, $v_a=40a^3$, $\mu_*=\sqrt{120a^2/f_a}$. For $a\le x\le b$ set
$$
f(x)=f_a\cosh(\mu_*(x-a))+(v_a/\mu_*)\sinh(\mu_*(x-a)).
$$
The exact period-$2\pi$ isometric immersion with metric $dx^2+f^2du^2$ continues on this entire interval. On the whole extended collar its principal curvatures have magnitude $<7.36$, its outward support exceeds $.1505$, its horizontal displacement from the W040 inlet is $<.040$, and its height differs from $c+x$ by less than $.008856$. The true exit has $1.02193667606<f(b)<1.02193667607$ and $.34939860744<f'(b)<.34939860746$. The unperforated mother consisting of the central belt and both these finite collars is embedded and has reach $\ge1/8.65>.115$ at every phase, with both exterior boundary circles included. With both genuine R321 arms fitted into the two openings, the whole surface with its two outer boundary circles has all-phase reach at least $.115$. These conclusions do not control a further R329 connector.

## The continuation estimate

Use $w_+,w_-,n,m,l$ as in R328. Let $M$ be the largest characteristic value, $m_0=.1934960$ the positive lower bound and $M_0=1.82$ the inlet upper bound. Throughout the old part $\mu$ increases; on the new part $f''/f=\mu_*^2$ is constant. Thus the cooperative source preserves $w_\pm\ge m_0$. The R328 scalar inequality $M'\le (f'/f)M(1+\mu^2 M^2)$ implies
$$
(f^2/M^2)'\ge-2 f'f''.
$$
The upper envelope is therefore $M(x)\le f(x)/\sqrt{M_0^{-2}-f'(x)^2}$ while the denominator is positive. It remains positive through $b$ and gives $M<2.4100$. The R328 weighted angular derivative equation has bounded coefficients away from the original degenerate inlet, now with $d=0$ on the added segment. It bounds the first angular derivatives of both invariants. The differentiated equations then bound the second angular derivatives by a linear inequality with bounded coefficients. The classical periodic solution hence continues from its R328 traces across to $b$. Although $\mu'$ can jump at $a$, the functions $f,f',f''$ and the values of the invariants agree there. The original Codazzi equations give matching radial jets for $m,n$, and the Gauss equation gives continuous $l$. Reconstruction from the true R328 frame, using its periodic compatibility, yields a single $C^2$ map; symmetry and the phase rule carry over.

Put $Q=(w_++w_-)/2$ and $H=2w_+w_-/(w_++w_-)$. The shape operator has determinant $-\mu^2$ and trace $Q^{-1}-\mu^2 H$. Since $m_0\le Q,H\le M$, its two eigenvalues are between $-\mu^2M$ and $1/m_0$. Indeed its trace lies between $1/M-\mu^2M$ and $1/m_0-\mu^2m_0$, and each root of $z^2-Tz-\mu^2=0$ increases with $T$ (use continuity at $\mu=0$). Thus $|\kappa|\le\max(1/m_0,\mu_*^2 M(b))<7.36$.

## Support through the longer bend

The first radial frame direction turns from vertical through an angle at most $\int |l|\le\int f''/\sqrt{M_0^{-2}-f'^2}=\arcsin(M_0 f')$. Thus its horizontal component is at most $M_0 f'$ and horizontal displacement is at most $d_r=M_0(f(b)-1)<.039925$. The unit horizontal inlet tangent $T_0$ turns to the second frame direction by angle at most $I=(M(b)-m_0)/(M(b)+m_0)\cdot[\sqrt{120}\,a^2/2+\mu_*(b-a)]$ since $|m|\le\mu(M-m_0)/(M+m_0)$. For the outward unit normal $\nu$, $|\nu\cdot T_0|\le n_t=\sin I<.207104$ and $|\nu_z|\le n_v=M_0 f'(b)<.635906$. The component along the inlet outward normal $N_0$ is positive by continuity and at least $\sqrt{1-n_t^2-n_v^2}$.

Let $h=\gamma\cdot N_0$ in the W040 normal angle $v$. Then $h'=\gamma\cdot T_0$, $h''=r-h$. The R328 bounds $.7819<h\le1.277$ and $m_0<r<1.82$ give $|h''|<1.085$. On $[0,.536]$, $h=1/.63+(A-1/.63)\cos v$, so $h\ge A>.9029$ and $|h'|<.36$. At $U=\pi/3$ the derivative vanishes. On $[.536,U]$ bound $|h'|$ by the smaller of $.36+1.085(v-.536)$ and $1.085(U-v)$; a common bound is $p=(.36+1.085(U-.536))/2<.457325$. Thus the full W040 curve has $|h'|\le p$ and $h\ge h_*=1.10495830-p(U-.536)>.87117$, using its high-axis value at $U$ and the inner arc lower bound. Decomposition of the actual position along $N_0,T_0,e_z$ now gives
$$
X\cdot\nu\ \ge h_*\sqrt{1-n_t^2-n_v^2}-p n_t-(.350001+b)n_v-d_r>.1505.
$$
The two spatial confinement inequalities of R321 also hold: horizontal norm $<1.277+.040$, absolute height $<.571$, so origin norm $<1.436$ and $(2.194+1.317)^2+(.233+.571)^2<3.830^2$. To bound the height deficit, use $1-\sqrt{1-y^2}\le y^2/(1+\sqrt{1-n_v^2})$ for $0\le y\le n_v$. On the original interval $\int f'^2=a v_a^2/7$; on the new one $f'$ is convex and bounded by its chord, giving $\int_a^b f'^2\le(b-a)(v_a^2+v_af'(b)+f'(b)^2)/3$. The resulting maximal height deficit $d_z$ is $<.008856$.

## All short physical chords and the boundary circles

Use the normal-cone short-geodesic criterion. If a unit-speed surface geodesic of length $L<\pi/K$ has ambient curvature $\le K$, its chord has magnitude at least $2\sin(KL/2)/K$ by projection on its arclength-midpoint tangent. The chord angle to its initial tangent $T$ is at most $KL/2$. Indeed integrate its tangent dot each unit vector making angle $\pi/2+KL/2$ with $T$; the integrand is bounded above by $\cos(\pi/2+KL/2-Kt)$, whose integral vanishes. These supporting half-spaces give the claimed cone. For every unit proximal normal $N$, including outward boundary conormals and their normal-cone combinations, $N\cdot T\le0$. Hence $2N\cdot(q-p)\le K|q-p|^2$. This implies uniqueness of the closest point at distances $<1/K$, and positive chord for distinct joined points.

Fix a chord with $|q-p|\le.232$, and write $d$ for the horizontal chord of the corresponding points of the original bare curve. Choose the arc with the smaller total turn. Projection along its central tangent in normal angle gives $2\sin(\theta/2)\le5.169d$ by the lower bound on curvature radius. Thus its arc length is at most $d/\sqrt{1-(5.169d/2)^2}<\pi/5.169$ even at the largest $d=.232+2d_r$. Applying the midpoint-tangent estimate for this bare arc sharpens the arc-length bound to $B(d)d$, where $B(d)=\arcsin(5.169d/2)/(5.169d/2)$ increases on this range.

Two central points already satisfy the R319/R321 normal-ball bounds (the source radius $.115$ there; for the stronger unperforated bound $1/8.65$ one may use the following direct argument). Both horizontal offsets are at most $\delta=.020164$. In material coordinates $(u,h)$ with $h=z$ centrally, the central metric is at most $1.12^2(du^2+dh^2)$: in the modified graphs $|H_x|<.18$, $|H_z|<.404$, $|x_u|\le1$, so the largest Gram-row sum is at most $1+.404^2+.18(.404)<1.12^2$. The off-window flat coordinate metric satisfies the same. The collar metric also satisfies this bound taking $|h|=c+x$. The straight lifted segment for two central points has length $\le1.12B(.232+2\delta)(.232+2\delta)<.345<\pi/8.65$. A complete intrinsic extension by strictly increasing warp beyond each exterior rim supplies a minimizing geodesic; on a putative exterior excursion its outward coordinate solves $x''=ff' u'^2\ge0$, ruling out such an excursion.

For two collar points the two sides cannot differ, by the height gap. For one side use the auxiliary complete warped cylinder continuing with $f=1$ for $x<0$ and an increasing warp beyond $b$. A minimizing geodesic cannot exit beyond $b$ by convexity. It cannot enter $x<0$ and return, since $x$ is affine on every such excursion. Thus the physical geodesic lies in the collar and sees curvature $<7.36$. The material straight path has length at most
$$
f(b) B(.232+2d_r)\,.232+
\sqrt{d_z^2+[2d_r f(b) B(.232+2d_r)]^2}<.372<\pi/7.36,
$$
by $|\Delta h|\le|\Delta z|+d_z$ and the bare-arc bound. This applies to any duplicate-point test also.

For a central point and a collar point of depth $x\le.17$, replace $2d_r$ in the last angular estimate by $e=\delta+M_0(f(.17)-1)$. The global metric estimate bounds the straight length by $1.12[B(.232+e)\,.232+\sqrt{d_z^2+B(.232+e)^2 e^2}]<.332$. For $x\ge.17$ one already has $|\Delta z|\ge.17-d_z$, hence the actual horizontal part of the short chord is at most $d_h=\sqrt{.232^2-(.17-d_z)^2}$. Set $e=\delta+d_r$. Now the same bound with $B(d_h+e)$ in both places gives length $<.351$. In either case the minimizing geodesic in the complete extension stays in the unperforated mother, so its curvature is bounded by $8.65$ and its length is $<\pi/8.65$. For chords $>.232>2/8.65$ the cone inequality follows immediately from Cauchy–Schwarz. These estimates prove the asserted embedding and reach without passing a finite-position curvature bound to the analytic field. Bounds use coordinate rotations or material translations on the two full phase copies and hence hold for every phase.

## The actual two arms

Apply the R331 §4 closest-point argument with $r=.115$. On the true arms or in their original central belt, R321 already excludes a pair of nearest points at distance less than $r$. If an arm point and a new collar point share a nearest center of radius $d<r$, the center lies on an ordinary unit normal of the arm. The closed ball of radius $d$ about this center, except for its arm tangency point, lies strictly in the corresponding open arm tangent ball of radius $r$. Those open $r$-balls stay in $|z|<.348$ by R310/R319. All collar points of positive depth have $|z|\ge c>.348$, which excludes that alternative. Finally, two retained mother points, at least one in a collar, obey the unperforated normal-cone inequality already proved. At an outer boundary the old outward conormal remains the actual one; the arm seams have a common tangent plane. These cases exhaust the possible pairs and give the stated $.115$ for the surface with the actual arms. The arm sweep also has no intersections with new collar points by the same height separation; all earlier seams and the full central pair were embedded. The central held witnesses and shape estimates of R321 continue to apply to this finite mother since the new points satisfy its diameter budget.

Scalar enclosures are reproducible with `python scripts/3f95_short_extended_bounds.py`. The independent finite field can be generated by `python scripts/3f95_short_extended_collar.py state.npz --angles 3072 --cells 55 --steps 36`; on 117 radial levels and 1051 angles its relative error was $.000003323113$, $|\kappa|<5.949593$ sampled and its outlet heights satisfy $.5637398<z<.5698908$. Its R329 bridge uses this actual new outlet separately.

## 身份与范围

本条的精确输入是R321真W040曲线、R328在0≤x≤4/25的精确周期解和本文明确的分段f；有限3072场仅为该新问题的数值近似。根已独立执行48位有向标量检查，包括两中央点、同侧连接点及两类混合短弦。原相位与真实双臂保持；自由口仍在x=11/50，不将本条记作闭曲面完成。
