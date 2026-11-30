# R1215. The registered six-packet sphere and its position window under the revised material-displacement criterion

2026-11-30 UTC. This result concerns the fixed R1193 six-packet input and the separate finite carrier of Runs 152 and 153. The topic amendment at commit a6af41f58d0ea9aecc3ccd4c0bc8ac6623cdd6e0 defines
$$
 D=\operatorname{diam}F_0(M),\qquad
 \delta_{\rm mat}=\max_t\min_{A\in E(3)}\ \max_{p\in M}|F_t(p)-AF_0(p)| .
$$
Subtracting the rigid registration once used to hold the grip is admissible at every phase. We obtain $\delta_{\rm mat}<.0120$ for the analytic carrier and $<.0229$ for the real-arithmetic position specified by the actual 12-subdivision, 6-RK-step implementation. These are whole-material and whole-time bounds. A uniformly small correction, including a correction at phase zero, cannot yield the revised goal.

## 1. The analytic carrier

Use the R1193 coordinates before the phase-dependent rigid alignment. The wall and bottom are fixed. At a top material point $(x,y)$ the actual position is $(X,Y,a(X)f_t(Y))$. R1193 (1), (3) and (5) give
$$
 |X-x|<.000076,\qquad |Y-y|<.00114,\qquad |a(X)f_t(Y)|<.00587 .
$$
These bounds hold also at $t=0$, and the passive collars are the identity. Using the relative rigid registration as the comparison transformation gives
$$
 \delta_{\rm mat}\le\sqrt{(.000152)^2+(.00228)^2+(.01174)^2}<.0120 .
 \tag{1}
$$
The fixed-top labels $(\pm.40,-.196)$ are both inside the footprint where the taper vanishes. Their separation is $.8$. Thus $\delta_{\rm mat}/D<.015$. The earlier whole-image movement in the old grip frame concerns a different operation.

## 2. The real formula in the finite carrier

In scripts/resume_20261129 the source files are r1193_axial_packet_native.py (Git 4ea2a6ff8841b4217417e48f5861058e365782c8) and r1193_balanced_packet_sphere.py (03201101f0de3dd719b7c08d88c6515dd8d37a17). The sparse world scripts/resume_20261130/r1193_sparse_cartesian_world.py (0a8ad5f72b5107309c6f8027eb0999e6a59fdf2d) fixes its carrier resolutions at 12 and 6. The following bound uses the actual finite formula with its real coefficients and function evaluations. It does not require an RK error comparison to the analytic flow or identify the finite Hermite prefix with the exact density integral. A directed-rounding proof for all floating-point library operations is outside this statement.

The finite B-polynomial for the pulse integrates the cubic Bernstein speed of R1193; its coefficients $0,0,1,1$ give $3j^2-2j^3$ on the first ramp. The other columns give the constant segments, reversed ramps and signed reflected half. The third cosine constructed as minus the first two enforces the exact zero sum. Thus $|f|<.00587,\ |f'|\le .18,\ |f''|<6.26,\ L_2<.00226$ apply to the source's real pulse. The beta-function taper is the actual polynomial mollification of R1193, so $0\le a\le1$, $|aa'|<4.36$, $|a'|<7.88$, $|a''|<62.01$ on the entire line, including every RK stage.

The independent flow length is $b=f^2/2<.0000173$. The integrator evaluates $V=-aa'/(1+2z(a')^2)$ at $0\le z\le b$. Its magnitude is at most $4.36$, so the positive RK4 weights give $|X-x|<.000076$ over all six steps. For the finite derivative $B$ of the RK position in its final $b$, the auxiliary stages use forcing $V+b sV_z$ and term $b V_X B$ with unit-interval stage coordinate $s$. Here $|V_z|<542$ and $|V_X|<125$ by the taper bounds (the additional term in the latter derivative is bounded by $4b|aa'||a'a''|$). The absolute forcing is below $4.370$ and the linear growth coefficient below $.00217$. Comparison stage by stage with a positive scalar linear equation gives $|B|<4.4$: the positive fourth-order stability polynomial is bounded by the exponential and the corresponding forcing increment by its integral.

Write $\beta_*=a(X)^2/[1+2b(a'(X))^2]$. Its finite $b$ derivative in the source has absolute value less than $163$: the term multiplying $B$ is bounded by $8.72+4b(7.88)(62.01)<8.755$ and the independent term by $2(7.88)^2$. At the nodes the density is $m=\sqrt{1+\beta_* (f')^2}-1$. Hence
$$
 0\le m\le.0162,\qquad
 |m_y|\le[163(.00587)(.18)^3+2(.18)(6.26)]/2<1.13 .
$$
The finite prefix integrates a cubic Hermite interpolant $m_h$ of these nodal values and slopes. The largest panel length is at most $.0615(.466)/12<.0024$. The value-interpolation polynomials are nonnegative and sum to one. The sum of absolute slope weights at a local unit coordinate $j$ is $h j(1-j)\le h/4$. Therefore
$$
 -.00068<m_h<.01688,\qquad \int |m_h|\le .369(.01688)<.00623 .
$$
In particular $Y+I_h(Y)$, with $I_h$ the integrated cubic, increases strictly on every panel and across their actual joins.

Let $P_r$ denote the known reference prefix of $r$ in the source, $0\le P_r\le L_2$, and let $q$ be its clock, $0\le q\le1$, $q'\le1/.19$. Put $\Delta=I_h(\infty)-a(x)^2L_2/2$. Its negative part is less than $.00068(.369)+.00113<.00139$. The target $R=y+a^2P_r/2+\Delta q$ therefore increases with $y$ at speed exceeding $.99$, and agrees with $Y+I_h(Y)$ at both outer endpoints. The panel selected by the code contains the true inverse of this finite increasing function. At the inverse,
$$
 |Y-y|\le L_2/2+
 \left|\int(q(y)-{\bf1}_{z\le Y})\,m_h(z)\,dz\right|<.00737 .
$$
Even an iterate merely retained in the correct panel after the original 64 updates differs from that solution by less than $.0024$. Thus $|Y_{\rm used}-y|<.00977$ without assuming a final residual threshold for a fixed iteration ceiling. The actual native top sets $(X,Y,z)=(x,y,0)$ off its active rectangle; the bottom and wall are static in the raw frame. The active height remains bounded by $.00587$. We conclude that the frozen finite carrier obeys
$$
 \delta_{\rm mat}\le\sqrt{(.000152)^2+(.01954)^2+(.01174)^2}<.0229,\qquad D\ge.8 .
 \tag{2}
$$
This includes the seams and both physical face poles because they use either the unchanged passive position or the same bounded top formula.

## 3. Two endpoint corrections and a convergent sequence of nodal windows

Let $G_t$ be the registered finite carrier and $F_t$ a corrected word. If $\sup_{p,t}|F_t(p)-G_t(p)|\le e$ on the whole domain, the actual registration and the triangle inequality give
$$
 \delta_{\rm mat}(F)\le .0229+2e,\qquad D(F)\ge.8-2e .
 \tag{3}
$$
The two occurrences of $e$ include the allowed change of the initial field. For $e=.002$ this gives $\delta_{\rm mat}/D<.034$. A necessary capacity of a uniform position window that could contain a successful field is $e\ge(.16-.0229)/2.4>.0571$. This bound is necessary only.

The Run152 driver (Git 5526a6fa6af6ddab836d6734ea86e662ceff88f2) and parameters (207bd7644666a4dd99edb8b244e58ef64fe95ecd) treat $.002$ as a nodal Euclidean-vector envelope; the temporal basis includes a true constant at phase zero. Repairs to the training mesh in Run153 do not change the frozen native formulas above. A bound at finite labels and phases does not establish (3) for an individual fitted field on every material point at every time. A parameter declaration alone also does not demonstrate that a failed iteration satisfied the bound.

There is a strict obstruction to a convergent successor retaining that window on grids that become dense. Suppose $F^{(j)}\to F$ uniformly on the compact material-time product, with $F$ continuous. Suppose also that $|F^{(j)}-G|\le.002$ on $S_j$, and the fill distance of $S_j$ in that product tends to zero. If the evaluated carrier $G$ is continuous, for any $(p,t)$ take $(p_j,t_j)\in S_j$ approaching it. Then
$$
 |F_t(p)-G_t(p)|\le |F_t(p)-F_{t_j}(p_j)|+
 \|F-F^{(j)}\|_\infty+.002+|G_{t_j}(p_j)-G_t(p)|.
$$
Both outer terms vanish in the limit. Bound (3) applies to the entire limiting trajectory. The real formula with the exact inverse of its fixed strictly positive finite prefix is one such continuous carrier.

One may even drop continuity of the approximate inverse and use only the brackets proved above. Let $J$ be the static comparison position, $(x,y,0)$ on the top and the original passive positions on the other charts. Its values agree around the common seams. Before registration (2) gives $\sup|G_t^{\rm raw}-J|<.0115$. Let $p_g$ be the grip-center label used by the code for registration. The actual rotation $O_t$ is the continuous elementary function of the cosine clock in the source. Its translation is $G_0^{\rm raw}(p_g)-O_tG_t^{\rm raw}(p_g)$. Compare to the continuous rigid trajectory $J_t=O_tJ+J(p_g)-O_tJ(p_g)$. The translation difference costs less than $.023$, so $\sup|G_t-J_t|<.0345$ even without regularity of the final bounded inverse iterate. The same dense-set argument with $J_t$ in place of $G_t$ now gives $|F_t-J_t|\le.0365$ everywhere in the limit. Since the $J_t$ are rigid copies of $J$, whose diameter is at least $.8$, this implies
$$
 \frac{\delta_{\rm mat}(F)}{D(F)}\le\frac{.073}{.8-.073}<.101 .
$$
Thus the same dense-window and genuine uniform trajectory convergence cannot attain $.2$ even under this weaker treatment of the finite inverse. Neither this limit result nor (3) attributes a numerical terminal result to an interrupted original job. A later search for the revised material amplitude must give its physical trajectory room to leave this neighborhood, or change its initial carrier.
