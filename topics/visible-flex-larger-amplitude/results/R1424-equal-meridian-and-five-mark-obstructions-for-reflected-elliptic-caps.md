# R1424. Equal-meridian and five-mark obstructions for reflected elliptic caps

The following two statements concern a closed radial-metric sphere with the two material meridian mirrors realized by vertical Euclidean mirrors and an orthogonal plane reflection exchanging its hemispheres. The first excludes one complete cap input even if its continuation has arbitrarily many changes of curvature sign. The second covers the entire R1421 elliptic-cap family and excludes paying the20% displacement requirement using the specified pole and four axial marks alone. Other material witnesses, including both hemispheres, and closures without this waist reflection remain open.

## 1. The a=17/10, y=13/30 input

Fix the R1421 cap with $K_0=1$, $a=17/10$ and $y=13/30$. Consider a regular closed embedded radial-metric sphere extending this cap in its given material chart. Assume the two labeled meridian mirrors act as the corresponding physical vertical mirrors and the two hemispheres are related by reflection in an orthogonal waist plane. Then this sphere cannot have reach at least $D/10$, where $D$ is its diameter. There is no assumption on the sign or number of sign changes of the curvature beyond the cap.

Write $z_W$ for the waist height, $x,z_0$ for the radius and height of the short-axis rim and $Y,z_1$ for those of the long-axis rim. Put $d=z_1-z_0>0$, $H=z_0-z_W$, and $\tau=D/10$. The pole has normal $+e_z$. Its vertical line meets the embedded sphere only at the two poles: every point on the line is fixed by both meridian reflections, whose common fixed material set consists of the poles. The segment between their transverse intersections lies inside. This puts the given pole above the waist plane. Every interior point of its hemisphere has $z>z_W$ by injectivity and reflection. Each of the two cap-to-waist meridians has the same remaining length $L$ because the metric is radial. On the short one put $(x',z')=(\cos\theta,-\sin\theta)$ in proper length, with $\theta_0\in(\pi/2,\pi)$ at the cap. The meridian is a geodesic in its mirror plane, so $|\theta'|\le1/\tau$ from the focal curvature bound. Its terminal tangent points vertically downward by transverse mirror doubling and the choice of hemisphere.

### The short meridian stays downward

Tube injectivity for $|e|<\tau$ implies that $F+e\nu$ is embedded and is equivariant for the same mirrors. No north interior material point on an offset lands on the horizontal mirror, and varying $e$ preserves its side. Thus $z-z_W\ge\tau|\cos\theta|$ all along the short meridian. At the long-axis rim take the limiting inner ball of radius $\tau$ and its image under central symmetry about $(0,0,z_W)$. Their diametral span gives
$$
 (Y-\tau N_y)^2+(z_1-z_W-\tau N_z)^2\le16\tau^2 .
$$
This follows first for interior tangent balls of radii below $\tau$ and then by a limit. The diameter of the enclosed solid equals its boundary diameter. The cap curvature bounds $\tau\le\tau_*=1/C_{\rm cap}$. Hence
$$
 H/\tau\le N_z-d/\tau+\sqrt{16-(Y/\tau-N_y)^2}\le B_*,
$$
where $B_*$ is the expression at $\tau_*$. Here $Y/\tau_*-N_y>0$, so the expression is increasing where its square root exists. A negative radicand already contradicts the ball condition. The accompanying integer program checks $B_*<1.6320$ and $B_*<2\pm c_0$, with $c_0=\cos\theta_0$.

If the short meridian first met $\theta=0$ or $\theta=\pi$, its vertical drop up to that time would be at least $\tau(1-c_0)$ or $\tau(1+c_0)$, respectively: integrate $\sin\theta\ge \tau\sin\theta\,|\theta'|$ up to first contact. At contact the remaining height above the mirror is at least $\tau$. Both alternatives violate the strict bounds for $H/\tau$. Therefore $\theta\in(0,\pi)$ throughout, the terminal angle is exactly $\pi/2$, and $H=\int_0^L\sin\theta\,ds$.

### Length remaining after vertical drop

Let $\theta_*$ minimize $\sin\theta$ on the short meridian. Set $\beta=|\cos\theta_*|$ and $v=\sqrt{1-\beta^2}$. Since the endpoints have angles $\theta_0,\pi/2$, a minimizing extreme can be taken in $[\theta_0,\pi)$ or $(0,\pi-\theta_0]$. Let $T(\beta)$ be the sum of the angular distances from the two endpoints to that extreme, and let $M(\beta)$ be the sum of the corresponding unsigned integrals of $\sin\theta$. In the right branch $T=2\theta_*-\theta_0-\pi/2,\ M=2\beta+c_0$. In the left branch $T=\theta_0+\pi/2-2\theta_*,\ M=2\beta-c_0$. For either branch $T'=2/v$ and $M'=2$.

Integrating $\sin\theta-v\ge0$ on the paths before and after a visit to the extreme gives
$$
 H-Lv\ \ge\ \tau\{M(\beta)-vT(\beta)\},\qquad H\ge\tau M(\beta).
$$
The first inequality uses the variation bound $ds\ge\tau|d\theta|$ with the nonnegative integrand. It makes no monotonicity assumption on the meridian. Consequently $L/\tau\le T(\beta)+(H/\tau-M(\beta))/v$. For fixed $H$ the right side has derivative $(H/\tau-M(\beta))\beta/v^3\ge0$. The first-turn bounds put the solution $\beta_{\max}$ of $M(\beta_{\max})=H/\tau$ strictly below one. Taking that bound yields $L-H\le\tau(T-M)(\beta_{\max})$. Since $(T-M)'=2/v-2\ge0$, the limiting endpoint $\beta=1$ gives
$$
 L-H\le\tau\max\{3\pi/2-\theta_0-2-c_0,\ \theta_0+\pi/2-2+c_0\}.
$$
To enclose both constants, put $\theta_0=\pi/2+u$. The rational check $0<-c_0<23/48$ and $\sin(1/2)\ge1/2-(1/2)^3/6=23/48$ give $0<u<1/2$. The two displayed entries are $\pi-2\mp(u-\sin u)$, where $0\le u-\sin u<1/48$. The Archimedean bound $\pi<22/7$ gives
$$
 L-H<\tau_*(22/7-2+1/48)<0.234452 .
$$
The long-axis meridian must drop $H+d$ to the same plane in the same length, so $L-H\ge d>0.2948444$. This proves the contradiction.

### Exact calculation

Run `node exact_cap_mirror_length_certificate.js`. The executable uses 96 fractional bits and directed rational arithmetic with integer square roots. For $k=1-y^2$, $A=ay$, $b=y/a$, $W=k-A^2$, $V=k-b^2$, its input functions are
$$
 \tau_*=k^2\sqrt W/a,\quad c_0=1-2A^2/k,\quad
 d=4(V^{3/2}-W^{3/2})/[3(a+a^{-1})],
$$
$$
 Y=2y(1-y^2/3-2b^2/3),\quad N_y=2b\sqrt V/k,\quad N_z=1-2b^2/k .
$$
Its comparisons precede every conversion to decimal for display. The proof applies to this reflected extension. A different, individually designed southern end has no common waist plane in this argument.


## 2. The entire elliptic family for the specified five marks

Use the explicit R1421 cap at any regular centered latitude. Let $\delta_5$ be the rigid-motion minimax of the labeled pole and the four opposite axial rim points under a quarter phase. If the closed radial-metric sphere has both vertical material mirrors, an orthogonal waist reflection exchanging the two hemispheres, and reach at least $D/10$, then $\delta_5<D/5$. In particular, every input with $C_{\rm cap}\delta_5\ge2$ is excluded from this reflected construction. The statement concerns these five witnesses. A different latitude or material orbit can still be used to test the full material displacement. The proof uses the reflected closure hypotheses of the equal-meridian argument.

Normalize all lengths by the cap rim radius. By relabeling the axes assume $a\ge1$. Set $u=ay/\sqrt k,\ v=y/(a\sqrt k),\ k=1-y^2$. Then $0<v\le u<1$, $c_u=\sqrt{1-u^2}$, $c_v=\sqrt{1-v^2}$, $w=\sqrt{1+uv}$ and $f(x,y)=(x^2+xy+y^2)/(x+y)$. Denote the short and long rim radii by $X,Y$, their heights by $z_0,z_1$, and their positive height difference by $d$. Substitution in the exact cap gives
$$
 X=1-\tfrac23u(u-v),\quad Y=1+\tfrac23v(u-v),\quad
 \delta=Y-X,\quad d=\tfrac23(u-v)f(c_u,c_v),\quad
 b=|z_0+z_1|=\tfrac23[u f(w,c_u)+v f(w,c_v)] .
$$
The long-axis normal has horizontal and vertical components $n_y=2v c_v,\ n_z=1-2v^2$. The short-axis tangent has horizontal component $c=1-2u^2$ and downward component $s_0=2u c_u$. Its angle $\theta_0$ belongs to $(0,\pi)$. The largest principal curvature at that short rim point, in normalized units, is $2u(1+uv)/c_u$.

Suppose $\delta_5\ge D/5$ and put $t=D/10$. Two explicit rigid motions, the in-plane quarter alignment and the alignment with additional vertical reflection and optimized axial translation, give
$$
 2t\le\delta_5\le P=\min\{\sqrt{\delta^2+d^2},g(b,\delta)\},\qquad
 g(b,\delta)=\begin{cases}\delta&b\le\delta,\\(b^2+\delta^2)/(2b)&b>\delta.\end{cases}
$$
Only the upper estimates are used, so no sufficient conditions for the five-mark formula are required. The focal bound gives $t\le c_u/[2u(1+uv)]$. Write $T$ for the smaller of this bound and $P/2$. The long-axis inner ball yields $Y\le t(4+n_y)$, hence $t\ge1/5$. The bounds $f(c_u,c_v)\le3/2$ and $u+v\le2$ give $P\le5(u-v)/3$, hence $u-v\ge6/25$. Also $c_u/(2u)<1/5$ for $u\ge94/100$. Thus the compact region to check is contained in $[.24,.94]\times[0,.70]$.

### The length estimate and the extra horizontal estimate

Let $H=z_0-z_W$, and let $L$ be the common remaining meridian length to the waist. The long-axis point must drop $H+d$, so $L-H\ge d$. For any upper bound $T$ on $t$ use
$$
 H/t\le h(T)=n_z-d/T+\sqrt{16-(Y/T-n_y)_+^2}.
$$
A negative radicand rules out the whole interval. This upper bound is increasing; the positive part keeps it valid when the difference inside changes sign. The offset mirror partitions give $z-z_W\ge t|\cos\theta|$, $x\ge t|\sin\theta|$ on the short meridian, where $(x',z')=(\cos\theta,-\sin\theta)$. For $h(T)<2-|c|$ a first visit to zero or $\pi$ is impossible by the vertical cost and the offset bound. The total-variation estimate of the single-cap proof, valid also for $\theta_0\le\pi/2$ by exchanging the two angular branches, gives
$$
 H/t\ge|c|,\qquad
 (L-H)/t\le A=\pi-2+\arcsin |c|-|c|.
$$
Two elementary upper bounds for the last difference are $\pi/2-1$ and $|c|(1/s_0-1)$, using monotonicity of the derivative of arcsine. These bounds, $t\le T$, and $L-H\ge d$ settle most of the boxes.

The remaining test applies when $c<0$, $h(T)<2-c$, and $d/T>A$. First fix $T_0=.97T$. If no inner ball is feasible there, or $h(T_0)<2+c$, every feasible $t\le T_0$ is already excluded. It suffices to treat $T_0\le t\le T$. Set
$$
 v_0=(2+s_0-X/T_0)/2,\qquad B=\sqrt{1-v_0^2}.
$$
Only boxes with $0<v_0<1$ and $h(T)+c<2B$ use this test. A first visit to angle zero already contradicts $H/t<2-c$. If $\pi$ were reached after an earlier visit to $\pi/2$, the vertical drop before the hit plus the offset height at the hit would require $H/t\ge2-c$. With no such earlier visit, $x$ therefore decreases until $\pi$, losing at least $t s_0$ by the curvature bound. Between that hit and the next visit to either vertical tangent angle $\pi/2$ or $3\pi/2$, it loses at least another $t$, and the point at this vertical tangent must have $x\ge t$. Such a visit occurs because the final tangent is vertical. This would require $X/t\ge 2+s_0$, a contradiction. Hence angles stay in $(0,\pi)$ and $H=\int\sin\theta\,ds$.

For a right-hand angle $\theta_*\in[\theta_0,\pi)$ minimizing the sine, write $\beta=-\cos\theta_*$. If the short curve first reaches $\pi/2$ before visiting $\theta_*$, its total vertical cost including the return from $\theta_*$ to $\pi/2$ gives $H/t\ge2\beta-c$. Therefore $\beta<B$ in that case. Otherwise $x$ falls before this extreme and during its first return to $\pi/2$. The loss is at least $t(s_0+1-2\sin\theta_*)$; on return the radius is at least $t$. This gives $\sin\theta_*\ge v_0$, whence again $\beta\le B$.

For the right-hand branch of the single-cap length proof $M(\beta)=2\beta+c$ and $T_a(\beta)$ is the total angular distance to the extreme from the two endpoints. Its bound
$$
 (L-H)/t\le (T_a-M)(\beta)+(H/t-M(\beta))(1/\sqrt{1-\beta^2}-1)
$$
increases with $\beta$ up to $M(\beta)=H/t$. Stop either there or at $B$. Using $T_a-M\le A$ gives
$$
 (L-H)/t\le A+(h(T)-2B-c)_+(1/v_0-1).
$$
The left-hand branch has $M=2\beta-c$; since $h(T)<2-c$, the unrestricted bound $A$ already applies there.

### Complete directed check

Run `node exact_cap_family_length_certificate.js`. All endpoints, integer square roots, products and quotients in the physical and length comparisons are 60-bit directed intervals. The routine starts from the closed rectangle above, discards boxes with $u-v<6/25$, and otherwise tests the diameter and length inequalities. It uses $\pi<22/7$. The reflection-price function $g$ is nondecreasing in each nonnegative input, so upper endpoints give a safe upper bound even for boxes meeting $b=\delta$. The cap-height formulas are in the stable divided-difference form $f$. Before evaluating the enhanced horizontal test the code keeps only the lower endpoint of $v_0$, which enlarges its upper bound on $\beta$. The code splits an undecided box across its longest side and checks both closed children. The default run settles 469 boxes, depth at most 19, with 235 terminal boxes. Calling `certificate(36,14)` forces an independent finer partition at the start and settles 32845 boxes, still reaching depth at most 19. Every leaf gives a strict contradiction; consequently the boundary case $\delta_5=D/5$ is excluded as well. The formula also covers equal eigenvalues directly, for which $\delta_5=0$.


## 3. Complete independent checks

The pure sources are `computations/reverse_6b811939/circle_front/exact_cap_mirror_length_certificate.js` and `exact_cap_family_length_certificate.js` in the same directory. They have no external imports. Root read both full proofs and kernels and independently executed the96-bit single-word kernel and both declared60-bit whole-family budgets. The single-word result has τmax≈.20147260702928077, H/τmax<1.631974914, L−H<.234451755 and rim height difference>.2948444838. Its comparisons occur before any decimal conversion.

The family default covers469 closed boxes, with terminal classifications[2,13,32,120,68],235 leaves and maximum depth19. The separate `certificate(36,14)` covers32845 boxes, classifications[8001,4713,2516,1147,46],16423 leaves and maximum depth19. Both return strict:true with no unresolved box. No angular samples are substituted for the directed inequalities. The horizontal-offset test is essential in the narrow region where the vertical height test alone remains inconclusive.

Neither conclusion is a general rigidity theorem or an exclusion of all mirrored large-displacement bodies. In particular, replacing the five marks by a larger material set requires a new minimax bound and a new whole-surface check.
