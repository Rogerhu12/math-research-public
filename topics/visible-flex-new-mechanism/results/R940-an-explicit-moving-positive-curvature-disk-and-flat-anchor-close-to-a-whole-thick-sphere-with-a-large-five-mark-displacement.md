# An exact moving positive disk and a planar anchor close to a whole thick sphere

There is a continuous family of complete embedded spheres carrying the entire explicit positive-curvature material disk and a further marked lower point. The disk keeps its exact metric at all times. A relative smoothing of the whole surfaces has initial diameter below $4.365$, normal radius above $.439$ at all times, and five-mark displacement above $1.34200576553$, after minimizing over translations and all of $O(3)$. The unresolved condition is the metric of the complementary disk. The convex reference spheres are globally rigid for an exact common metric. The calculation at the end quantifies what a genuinely flexible return must supply.

## The core and its diameter

Use the analytic disk $X_\lambda,N_\lambda$ of the [two positive disks](R940-two-crossed-explicit-positive-curvature-disks-share-one-fixed-metric-and-exceed-the-full-eight-mark-threshold.md) with $H=1/16$, $q=27/500$ and
$$
\lambda(t)=(1-t)/14+16t,\qquad h(t)=3.30-1.15t.
$$
Let $R=89/200$, $a=1/250$, and define the following compact sets and marked point:
$$
A_t=\{X_\lambda(\xi)-RN_\lambda(\xi):|\xi|\le q\},\quad
C_t=\{(v_x,v_y,-h(t)+R):|v|\le a\},\quad
K_t=\operatorname{conv}(A_t\cup C_t),\quad Q_t=-h(t)e_z .
$$
The required physical sphere is the boundary of $K_t+\overline B_R$. Strict separation of $C_t$ below every support plane of $A_t$ at its generating point follows from
$$
N\cdot(A-(0,0,-h+R))-a|N_h|>0.
$$
The reciprocal and direct material-parameter covers close in 45 and 541 boxes, respectively. All $A$ centers also lie more than $.1$ above the horizontal plane of $C_t$. Thus the physical sphere contains the whole lower planar disk $C_t-Re_z$. It contains each actual upper point $X_\lambda$ with its given normal by the within-disk proof below. Since a convex body enlarged by $R$ has a tangent internal $R$-ball at every boundary point and its external projection is unique, this closed $C^{1,1}$ sphere has reach at least $R$. The continuous true diameter of any such offset is $\operatorname{diam}K_t+2R$. A 663-box interval cover bounds its initial value above by $4.363535563$, including the entire lower disk of centers.

## Support on the complete disk, including its rim

For $r=121/250>R$, put $A_r=X-rN$. It suffices to show $N_p\cdot(A_r(p)-A_r(q))\ge0$. A maximizing target distinct from $p$ can occur only on the rim, as proved in the companion paper. Parameterize it by $q_*=q\,n$, and use every incoming chord $p=q_*-\ell v$, with $\ell=2q\cos\psi\,t$, $|\psi|\le\pi/2$, $0\le t\le1$. Reflections and the exchange of axes leave four compact scalar parameters. The normalized cost is continuous down to $\ell=0$. The following identities give the exact two representations used by the directed solver.

Write $y=Tp$, $w=Tv$, $G=w\cdot v$, $a_1=y\cdot v$, $b_1=p\cdot v$, $m=2a_1+\ell G$, $u=2b_1+\ell$, $e=1-|p|^2$, $E=1-q^2$, $k=1-cp^TTp$, $\chi=\sqrt{k}$, $z=\sqrt{1-cq_*^TTq_*}$, and $W=-cm/(\chi+z)$. For $B=(X(q_*)-X(p)-\ell DX_pv)/\ell^2$ the exact coordinates are
$$
B_h=-\frac{2}{3H}(uv+p+2mw+2Gy),\qquad
B_z=\frac4{3Hc}\left[W^2(\chi/2+z)-\tfrac32\chi c G\right].
$$
Stereographic coordinates $y/\chi$ give $|N(q_*)-N(p)|^2/\ell^2=4|\chi w-Wy|^2/(eE)$. The normalized cost is $-N(p)\cdot B-2r|\chi w-Wy|^2/(eE)$. Equivalently it is $4\chi/(3He)$ times
$$
u a_1+p^TTp+2m(y\cdot w)+G(e/2+k)
-\frac{(2k-e)W^2}{c}\left(\tfrac12+z/\chi\right)
-\frac{3Hr}{2\chi E}|\chi w-Wy|^2 .
$$
Six initial parameter intervals closed directly. The other two returned eight and eighteen unresolved boxes. Every one was subdivided and recovered, with 78,746,344 new boxes in sixteen disjoint tasks, zero unresolved. All leaves used directed arithmetic, including both four-dimensional endpoints. The geometric inequality is strict away from the diagonal. It implies all within-disk rolling comparisons and persists when the rolling radius decreases from $.484$ to $.445$.

Because each normalized inequality is strictly positive on a compact parameter cover and the cap map is regular there, the support, curvature, anchor and diameter bounds persist on a sufficiently small larger disk $|\xi|\le q+\eta$, uniformly in $t$. Its circle of radius $q$ is therefore in an actual smooth open patch. On the lower planar patch reserve $|v|<a/2$. The [relative positive-reach smoothing](R940-a-complete-positive-reach-initial-skin-can-be-smoothed-relatively-to-its-actual-hard-open-patches-with-arbitrarily-small-geometric-loss.md) can preserve both these hard sets, decrease the tube bound to any number below $.445$ and increase the diameter arbitrarily little. The offset distance functions and their first derivatives vary continuously with $t$ on a uniform tube, by the convex projection formula. After fixed-scale free-region convolution the second derivatives are also continuous in $t$; on the reserved patches the analytic disk and plane give them directly. A moving open cutoff inside the two smooth regions gives the relative version for the family. Local normal graphs over consecutive reference times identify the whole sphere. Inside the upper disk use its original Cartesian labels, extending their boundary identification across a collar. These choices give a continuous $C^2$ family on a single material sphere, without asserting a common metric on its free complement.

## Five marked material points

Use the four axis rim points with weights $.23$ each, and $Q_t$ with weight $.08=w$. Let $(x_i,z_{x,i})$ and $(y_i,z_{y,i})$ be the two signed-axis radii and heights at an endpoint $i=0,1$. Write $\bar z_i=(z_{x,i}+z_{y,i})/2$ and $d_i=(z_{x,i}-z_{y,i})/2$. The centered cross covariance is diagonal. Its two horizontal entries are positive, and its vertical entry
$$
(1-w)\{d_0d_1+w(h_0+\bar z_0)(h_1+\bar z_1)\}
$$
is above $.0275629958663$. Hence the identity realizes the optimal orthogonal alignment. The squared optimal weighted displacement is
$$
(1-w)\left[\frac{(x_0-x_1)^2+(y_0-y_1)^2}{2}+(d_0-d_1)^2\right]
+w(1-w)(h_0+\bar z_0-h_1-\bar z_1)^2 .
$$
Its directed square root is $1.342005765532924447\ldots>.3(4.365)$. The additional point lies inside the preserved planar patch at all times.

## Physical reference field and distances

The three saved spheres use the same 35,586 vertices, 71,168 oriented triangles and complete material labeling. Rings on the free disk run from the native angular labels of the upper rim to the lower pole. All world positions, normals, faces, exact analytic rim six-jets and polar labels are supplied. The free numerical triangulations are inscribed convex-polytope approximations. The preceding geometry and mark bounds are for the continuous body. The central initial graph route between the two compressed-axis rim labels has length $3.453725616$ and their largest tested future chord is $3.452614524$. A 256-angle, 65-time comparison found no violating rim pair in the graph. This finite path diagnostic gives no lower bound for the true shortest paths.

## A necessary bending integral on any proposed complementary disk

In the common orthonormal material frame on the hard disk the shape operator equals $-H M_\lambda/e^2$ with
$$
M_\lambda=\frac{T-c(J\xi)(J\xi)^T}{\sqrt d},\qquad \det M_\lambda=1
$$
where $J$ is the planar quarter-turn. For two parameters $a,b>0$, put $m=a/b+b/a$. Direct expansion gives
$$
\operatorname{tr}(\operatorname{adj}M_a\,M_b)
=\frac{m e-2ab\,\xi_x^2-2\xi_y^2/(ab)}{\sqrt{d_a d_b}}
\ \ge\ m.
$$
Indeed $\sqrt{d_a d_b}\le(d_a+d_b)/2$. After subtracting $m(d_a+d_b)/2$ from the numerator, the coefficient of $\xi_x^2$ is $(a^2-b^2)^2/(2ab)$ and the other coefficient is obtained by replacing both parameters by their reciprocals. For $a=1/14$, $b=16$, this gives $m=224+1/224$ at every material point.

With common origin $-.85e_z$, each hard support is at least $.85$ at both endpoints. To see this, write $u=\sqrt d$, $v=.85$ and $\alpha=4/(3Hc)$. Then $h=\alpha u(2/e-1)+(v-\alpha)(2u^2/e-1)$. Replacing $1/e$ by $1$ only decreases $h$, since the coefficient $2u[\alpha+(v-\alpha)u]$ is positive. The remainder $h-v$ at $e=1$ factors as $(1-u)[\alpha(2u+1)-2v(u+1)]\ge0$ for $u>1/2$ and $2\alpha>3v$. Since $dA=4e^2d\xi/H^2$, we obtain
$$
\int_{\mathrm{hard}}(h_0+h_1)\det(S_0-S_1)\,dA
 \le -4(1.7)(224+1/224-2)\pi(27/500)^2<-13.82954 .
$$
A closed common-metric realization must compensate this by the [closed support-weighted bending identity](R940-every-isometric-high-cap-must-supply-a-negative-support-weighted-bending-integral-to-the-complete-stadium-collar.md). If both entire supports stay positive, positive-curvature points with the same determinant contribute nonpositively, since their curvature signs cannot switch continuously along the movie. A point initially flat in both directions contributes zero. Compensation must use negative curvature or initially rank-one developables whose signed bending changes. A small smooth compactly supported saddle can be inserted in the unused flat lower patch, while preserving all five marks and the strict diameter and tube margins. Its insertion by itself does not meet this integral requirement. This is the reason to redesign a broad return before fixing an initial metric for an isometry solve.

Native run `47858642188` and trigger `a472541b33a21953c194811b00b0e52cb0960b1b` reproduce the complete enclosure and fields. The remaining-support solver is `02547730142f88d62d780378d6f623991d515c18`, blob `1c50ff63f4f9f91e32f99ea8586d5e917b9dcc04`. The anchor/diameter solver is `8b101c5496b479dbcfc02ddf5f06b6569756e2ff`, blob `3781ceeb28f6814875643962a16db10c0fb7320b`. The whole-sphere field is `58698e782b174ef202c7d822eef37140aa158b79`, blob `d6ec02930bfe1b75234fe4c938263e1870164713`. The three full material artifacts are `16077911631` (3159248 bytes, SHA-256 `0f530faac8c29946e124c9902a3fbdb44257153f56bbca5108d06767da9edd0d`), `16077850585` (2428443 bytes, `332c4ff16dabf9782033efeb3a1871567b8d52ffe7cd63747ee42a449ea1272f`), and `16076539793` (2412115 bytes, `b183d27af6c96901d8386ebc572df0b99645d9c1c84dfcafb82249c5a6ca0f44`).
