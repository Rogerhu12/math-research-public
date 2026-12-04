# A complete nonplanar geodesic supplies a true positive-curvature equatorial band between the quarter-turned rolled disks

**分类**　已证独立几何输入。保留半径 $.46$、极高 $1.035$ 的两张真实卷盘，另给一条完整的同度量正曲率赤道带。三块各自及相互的 $.28$ 法管、宏观材料见证和上界直径相容。上下间隙由同一刚对称交换；只余一张真正的上连接环。原构造的中部双镜线与原 $p$ 在此释放。

Use the two registered disks $X_+,X_-$ from the [quarter-turned rolled construction](R938-a-quarter-turned-rolled-sphere-has-one-closed-bridge-position-and-an-explicit-common-clock-on-both-whole-mirrors.md). Their spatial swap is $S(x,y,z)=(y,x,-z)$ and their material swap is $u\mapsto\pi/2-u$. On the new middle equator take
\[
 \Gamma(\phi)=(a\cos\phi,a\sin\phi,h\cos2\phi),\qquad a=1.22,\quad h=.08.
\]
Set $p_c=(2\pi)^{-1}\int_0^{2\pi}|\Gamma'|\,d\phi$ and $u(\phi)=p_c^{-1}\int_0^\phi |\Gamma'|\,d\phi$. The arclength density is positive, analytic and invariant under quadrant reflections. Thus this is an analytic circle coordinate with the same swap. In particular $1.22\le p_c\le\sqrt{1.22^2+.16^2}<1.231$. The equator is spatially nonplanar. Its height alternates under a material quarter turn; a pure rotation about the vertical does not realize that action.

## The actual all-angle Cauchy data

Let $l=p_cu$, $e=\Gamma_l$, $N=-\Gamma_{ll}/\kappa$, $T=e\times N$, with $\kappa=|\Gamma_{ll}|$. Let $t$ increase towards the southern disk. On $t=0$ prescribe $X=\Gamma,\ X_t=T,\ X_u=p_ce$. For the metric
\[
 g=dt^2+p(t)^2du^2,\qquad p(t)=p_c\cos t,
\]
the equator is geodesic and $K=1$. In the frame $(T,e)$ write $n,m,\ell$ for the radial, mixed and angular entries, using $N=T\times e$. The whole shape matrix at $t=0$ is determined by the ordinary Frenet apparatus:
\[
 \ell=-\kappa,\qquad m=-\tau,\qquad n=-(1+\tau^2)/\kappa .
\]
Indeed the principal normal of the space curve is $-N$ and its binormal is $-T$. Its binormal derivative gives $T_l=-\tau N$, and Gauss gives the remaining entry. More generally at a geodesic latitude of positive curvature $K$ with this orientation, the two principal magnitudes are at most $B$ precisely when $K/B\le\kappa\le B$ and $\tau^2\le(B-\kappa)(\kappa-K/B)$. This follows by checking the two diagonal entries and determinant of $BI+\mathrm{II}$, including the case $\kappa=B$.

Here
\[
 |\Gamma'\times\Gamma''|^2=a^2(a^2+16h^2\cos^2(2\phi)+4h^2\sin^2(2\phi)),\qquad
 \tau=6a^2h\sin(2\phi)/|\Gamma'\times\Gamma''|^2 .
\]
Use $\Gamma'''+\Gamma'=6h\sin(2\phi)e_z$. Consequently
\[
 a/(a^2+4h^2)\le\kappa\le \sqrt{a^2+16h^2}/a^2<.849,qquad |\tau|<.323 .
\]
The larger absolute principal curvature is at most the larger absolute row sum, below $1.70$. Also $T_z=-a^2/|\Gamma'\times\Gamma''|<-.966$. The height strictly decreases across this circle in the meridional direction. Since the equator has nonconstant height and nonzero curvature, these data do not impose a planar circular middle.

There is an actual analytic periodic embedding on a whole positive-width band with these data. With $v=p'$, solve
\[
 (p\ell)_t=m_u+v n,\qquad (p^2m)_t=p n_u,\qquad n=(1+m^2)/\ell .
\]
The right hand sides are analytic functions of $t,u,\ell,m$ and their first angular derivatives in a neighborhood of the whole initial circle since $\ell<-.80$. The noncharacteristic analytic Cauchy theorem yields a solution on a neighborhood of each initial point. Uniqueness on overlaps, compactness and periodic initial data give a common interval $|t|<\delta$ and one periodic solution. Integrate the Gauss–Weingarten system with the full registered curve and frame. Gauss and Codazzi give a flat connection. Its period around the initial circle is the identity because that whole closed curve and its frame were the actual Frenet data. All nearby periods are conjugate to it, so both frame and position descend. Uniqueness also gives the two vertical mirrors and $X(-t,\pi/2-u)=S X(t,u)$. These statements concern a genuine band of positive width. No numerical lower bound on its analytic continuation time is used.

## A tube on the entire band, including all different normal distances

For two initial circle labels with shortest spatial azimuth difference at least $.5$, their horizontal chord is at least $2a\sin(.25)>.60$. For a shorter arc its spatial arclength $d$ is at most $.5\sqrt{a^2+4h^2}<.616$. If $D$ is its spatial chord, each endpoint's normal projection satisfies $|\Pi^\perp D|\le .849d^2/2$ by integration of the tangent difference; its projection on the initial tangent is at least $d\cos(.849d)$. Therefore $|D|^2/(2|\Pi^\perp D|)\ge\cos^2(.849\cdot.616)/.849>.87$. For the longer pairs the quotient is at least $|D|/2>.30$. In particular all normal fibers of the curve of closed radius $.28$ are disjoint, by the ordered two-ball criterion. This includes the designated surface normals $N$.

For the band consider $(t,u,d)\mapsto X(t,u)+dN(t,u)$, $|d|\le .28$. Its full three-dimensional differential is invertible at all $t=0$ by the principal-curvature bound. If injectivity failed in every smaller band, select two coincident-image triples with both meridional coordinates tending to zero. A subsequence gives two initial triples. The previous paragraph makes them the same triple. The ordinary inverse theorem on a neighborhood of that triple then forbids the original coincidences. Choose a smaller closed interval inside this uniform neighborhood. This proves the entire signed surface tube on the band, including unequal distance parameters and points on either side of the equator.

For an upper donor point let $x=|r\cos u|$ be its rolling coordinate. Its horizontal radius is at most $\sqrt{.468^2+1-x^2}$ and height is $H-d(x)$. The vertical difference to the equator is at least $H-d(x)-.08>0$. On $x\le.65$ this is above $.57$ since $d(x)\le .000035+.46[1-\cos((.65-.006)/.46)]$. On each of $[.65,.75],[.75,.825],[.825,.90]$ use the horizontal lower bound $1.22-\sqrt{.468^2+1-x_{\rm left}^2}$ and the vertical lower bound just derived at $x_{\rm right}$. Squaring and adding gives respectively more than $.32,.32,.33$, each above $.56^2$. For $x\ge.90$ the horizontal bound alone exceeds $.58$. The same estimates hold for the lower donor by the swap. Thus every disk-to-equator chord exceeds $.56$ uniformly. The donor disks themselves have mutual vertical separation above $.6356$ and individual $.28$ signed material tubes by the rolled disk construction. Compactness allows slightly shorter genuine disk extensions and a positive-width equatorial band while keeping the three $.28$ tubes pairwise disjoint.

## Closing the physical graph and fixing a whole reference

Each center-to-donor distance is at most $\sqrt{(1.22+\sqrt{1+.468^2})^2+(1.035+.08)^2}<2.59$. The two disks have all pair chords below $2.70$ by the [hard-subset comparison](R938-the-hard-subsets-of-the-quarter-turned-rolled-sphere-fit-a-common-convex-body-of-diameter-below-2-73.md); within the equator the diameter is below $2.45$. The three slightly extended hard pieces therefore fit the interior of a symmetric smooth convex body of diameter below $2.73$ by the same support construction. Near the equator the physical angular map is increasing, since it is the identity in $\phi$ at $t=0$. The derivative of physical height at fixed azimuth on the equator is also strictly negative: the azimuth correction has magnitude at most $|T_\phi|/a\le 2h/a^2$, from $T=-\Gamma'\times\Gamma''/|\Gamma'\times\Gamma''|$, and $|z_\phi|\le 2h$. This loses less than $.018$ from the already negative bound. On the upper polar rim the old height is at least $.3178$, whereas on the equator it is at most $.08$. The two true edge graphs are strictly ordered, and this persists on short real collars.

Consequently the upper annulus admits an embedded geometric continuation in this convex body with both true hard edges. At fixed azimuth join their heights by a decreasing interpolation: keep the exact donor speeds on small end collars and add a positive interior density, scaled at each azimuth to achieve the actual height difference. Take the actual disk radius on any initial zero-speed planar strip, then interpolate its positive ratio to the convex body horizontal exit and the central radius ratio. Interpolate the two increasing material-angle lifts as in the previously proved construction. The lower continuation is its $S$ image. To keep the two new ring interiors disjoint, use the same material equatorial height graph $z_0(\phi)=h\cos2\phi$ on the full body: the upper graph is strictly above it except on the equator and the reflected lower graph is strictly below it. This gives one complete embedded geometric sphere with the same macro witness $.938>.3(2.73)$ and with a rigidly transported marker available in the original polar disk. Its free rings still need the target signed tube. The geometric continuation need not be an exact isometry.

An explicit positive definite complete reference can be chosen without requiring a positive-$K$ start from either hard disk. Give each upper free meridian length $d=1.76$ from rim to equator, write $s\in[0,d]$, $t=s-d$, and set
\[
 F_l=1+s+.001(s-.01)_+^4,\quad F_r=p_c\cos(s-d),\quad
 W=Q_5((s-.58)/1.16),\quad p=(1-W)F_l+WF_r ,
\]
where $Q_5(x)=10x^3-15x^4+6x^5$ on $[0,1]$ and equals $0,1$ outside. Continue by the swap. This is one complete $C^2$ metric, including both genuine polar disk collars and the actual central band after shortening it to $|t|<.02$. There is strictly negative $K$ on $.01<s\le .58$. It therefore permits the two mirror turns to have opposite signs there. For $.58\le s\le1.16$ use $W\le1/2$, $F_r> .46$ and $F_l\ge1.58$ to get $p>1$; for later $s$, $F_r\ge1.22\cos(.6)>1$. The interpolation has $|p''/p|<11.4<(1/.28)^2$. Indeed on the transition $|F_r-F_l|<1.56$ using convexity of $F_l-F_r$ and the endpoint bounds; $|F_r'-F_l'|<1.022$, $|F_l''|<.037$, $|F_r''|<1.231$, $|W'|<1.617$, $|W''|<4.30$. Outside the transition the two analytic outer bounds suffice. This checks the scalar curvature ceiling. It does not furnish the two true bounded-curvature mirror arcs or an isometry of the remaining upper annulus. Other schedules can retain all three hard regions.

There is a geometric restriction on any further use of the decreasing-height seed at these placements. On the upper short mirror its initial horizontal tangent component is $w_0=\cos(497/230)$; at the equator $w_1=4h/\sqrt{a^2+16h^2}$. Its height descends by $H-d(1)-h<.241$. Write the arclength tangent in outward/downward coordinates as $(\sin\theta,\cos\theta)$, and suppose the whole mirror remains height-monotone. If $|\theta'|\le4$, the height drop over each endpoint segment of length $(\pi/2-|\theta_i|)/4$ is at least $(1-|w_i|)/4$. These two segments are disjoint for $d=1.76$ (or $1.4$). The two endpoint bounds add to more than $.296$. The hard long-axis endpoints of the two different disks give an actual chord $\sqrt{2+4H^2}>2.50$, hence a target-thick solution must have $|\theta'|<4$ on its geodesic mirror. Thus an admissible spatial upper bridge at these heights must release monotonicity of its short mirror; the initial embedded height graph provides a geometric completion only. The true central band and its signed tube are independent of this order constraint.

For comparison, a superficially simpler earlier clock with $d=1.4$, $F_l=1+s$ and $W=Q_5((s-.01)/1.38)$ makes $K>0$ much too early. On $.01<s\le .47$ let $x=(s-.01)/1.38<1/3$. Here $W''/W'\ge2.17$, $F_l-F_r>.55$, $2(F_r'-1)<.47$, and $F_r''<0$, so $p''<0$. Along a nonzero ruling of the true flat rolled disk (choose $a=1/2$ and increasing $b$), the straight generator and its nonzero normal curvature persist right through the concentric flat collar $1\le r\le1.01$, as in the previously proved flat ruling continuation. Hence the full connected first positive-curvature annulus has negative definite second form for the chosen normal. On the short mirror $\theta'<0$ there. Even if the first $.01$ of flat bridge is free, $|\theta'|<4$ keeps its heading within $.04$ of $\theta_0$. On $.01\le s\le.46$ the angle is then between $\theta_0-4(.46)>-2.44$ and $\theta_0+.04<-.54$, so its horizontal speed is at most $-.51$. Even allowing unit horizontal speed on the rest, the full displacement is at most $.01-.51(.45)+.94<.73$, while the actual required shift $a-c(1)$ exceeds $.828$. That early-positive reference is thereby excluded under the stated geometric and hard-disk hypotheses. This exclusion does not transfer to the later switch of the displayed $d=1.76$ reference.
