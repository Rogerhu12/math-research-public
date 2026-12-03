# A true short negative shoulder consumes the long circular inlet sectors on a closed carrier with its own diameter bound

A compact negative-curvature shoulder transports the entire noncircular waist and its two constant low-curvature arcs past the time when either arc can persist as the original circular solution. The physical position is a full embedded annulus through this event. Two copies and actual closing disks give a marked closed $C^2$ comparison with $D<3.14$, $\delta_{\rm mat}>.946>.3D$ under all of $O(3)$ and translations, and $\delta_E>0$. On both shoulders of length $.30$ and on the marked waist the motion preserves one first form. The unmarked shoulder principal magnitudes are below $3.135$ even at the final section. The closing disks used for the diameter proof have an actual metric which need not be shared by the phase motion, and the required $\operatorname{reach}\ge .1D$ of the complete carrier is open.

## Exact propagation of equality in either rotational comparison

Let the metric be $dt^2+p(t)^2du^2$ with $p(0)=1$, $p'(0)=0$, $p''>0$ for $t>0$. Use $q=\sqrt{p''/p}$ and $\tau=\int_0^t q$. Choose the sign with $l(0,u)=\kappa(u)>0$. For the full periodic immersion let $r=(1+m/q)/(pl)$, $s=(1-m/q)/(pl)$ and let $k_-,k_+$ be the minimum and maximum of its initial waist curvature. Assume $(p^2q)_t>0$, $0\le p'<k_-$, and $p$ agrees on a neighborhood of zero with $1+c_0t^4$ for some $c_0>0$. The singular-inlet construction gives the true position, frame and shape with $(r,s)\to(1/\kappa,1/\kappa)$ uniformly. The positive-time continuation and the equations with $A=(\log(p^2q))_\tau$, $B=pp'q$ apply to this variable profile. Explicitly,
$$
 D_s r=-A(r-s)/2+B r^2s=F(r,s),\qquad
 D_{-r}s=A(r-s)/2+B rs^2=G(r,s),\quad
 D_v=\partial_\tau+v\partial_u .
$$
The cancellation for $(r+s)r_u,(r+s)s_u$ prevents first-derivative blowup on every compact positive interval where $r,s$ stay bounded above and below. [Singular inlet](R938-an-exact-negative-entrance-for-the-full-marked-near-stadium-waist.md) and [full continuation, characteristic derivatives and shape bounds](R938-macroscopic-negative-shoulder-with-an-injective-normal-tube-and-positive-round-disk-area-transport.md)

For $k=k_-,k_+$ put
$$
 R_k(t)=(k^2-p'(t)^2)^{-1/2},\qquad
 J_k(t)=\int_0^t R_k(y)q(y)\,dy.
$$
The joint minimum satisfies its lower scalar comparison $r_{\min}'\ge B r_{\min}^3$ in $\tau$, since the $A$ term helps the smaller component; the joint maximum satisfies the opposite upper comparison. Since $B\,d\tau=p'p''\,dt$, it follows that $R_{k_+}\le r,s\le R_{k_-}$. In particular the solution extends under the hypotheses just stated.

For either endpoint $k$ of this bracket the following equality test is exact on the circular material coordinate:
$$
 \big[r(t,u)=R_k(t)\ \text{or}\ s(t,u)=R_k(t)\big]
 \quad\Longleftrightarrow\quad
 \kappa(v)=k\quad\text{for every }v\in[u-J_k(t),u+J_k(t)].
 \tag{1}
$$
On the left both components then equal $R_k$. To prove necessity for the upper comparison, subtract the components from $(R_k,R_k)$. The two nonnegative differences obey diagonal transport equations with their actual speeds $s,-r$. The difference in either right side is an integral of its two partial derivatives along the straight state segment to the constant solution. Both off-diagonal coefficients are strictly positive, since $F_s=A/2+B r^2>0$, $G_r=A/2+B s^2>0$. On every positive-time compact subinterval the diagonal coefficients are bounded. A vanishing component at a point forces both components to vanish along the entire backward characteristic of that component, by its scalar integrating factor and nonnegativity. The characteristic speed there is consequently exactly $R_k$ or $-R_k$. Starting with either component also makes the other vanish at the same point by continuity from below. One may travel backwards along either speed and switch once at any intermediate time. These paths sweep the full earlier interval between the two extremal paths. Pass down to the inlet by uniform continuity. For the lower comparison use $(r-R_k,s-R_k)$, with the same nonnegative system.

For sufficiency, compare with the true constant solution $(R_k,R_k)$ on the shrinking characteristic cone from the given interval. One may use the **constant-state** characteristic speeds for the differences by moving $(s-R_k)r_u$ and $(r-R_k)s_u$ into the zero-order coefficients. The angular derivatives of the true solution are bounded up to this fixed smooth inlet. The rank-one $A$ terms in the two difference equations are $A(-d_1+d_2)/2$ and $A(d_1-d_2)/2$. They cannot increase the maximum of the two absolute components. All remaining comparison coefficients on the compact cone are bounded by an integrable multiple of $B+|r_u|+|s_u|$. Following the two constant-state characteristics in that cone, start at $\tau=\epsilon>0$ and use the scalar supremum Gronwall bound. Its initial supremum tends to zero from the prescribed constant material data. This proves equality in the cone and at its vertex. The argument uses no angular analyticity. Equation (1) identifies survival of the original extremal circular solution, without claiming that every possible spatial symmetry of a later ring has disappeared.

## One marked waist and one short meridian profile

Let the upper base curvature be $H=25/8$, the long-arc curvature $b=17/100$, the half-smoothing-width $\varepsilon=.04$, and the arclength quarter be $L=\pi/2$. Set
$$
 u_0=\frac{(1-b)L}{H-b},\qquad
 \delta=b(L-u_0)=\frac{b(1-1/H)L}{1-b/H}.
$$
On $[0,u_0)$ take $H+.01\cos(\pi u/u_0)$, and on $[u_0,L]$ take $b$. Extend evenly about each axis and with period $\pi$. Convolve in arclength with the same nonnegative even smooth compact probability density as in the [original marked convex carrier](R938-a-thick-closed-comparison-with-two-exact-negative-shoulders-and-waist-curvature-at-least-point-three.md), strictly decreasing away from zero on its support. Each quarter still turns by $L$. Its true integrated unit tangent, starting at $(0,1)$, gives a centered strictly convex closed curve with opposite major and minor axis labels $(\pm A,0),(0,\pm B_0)$. The two circular patches of curvature $b$ have lengths $2(L-u_0-\varepsilon)>2.16>L$. On the rest of each quadrant the smoothed curvature is strictly decreasing. Indeed its derivative there is the negative integral of the difference of the reflected kernel values against the positive derivative measure of the unsmoothed decreasing profile, including its jump at $u_0$. The kernel at the shorter reflected distance is at least the other value and is strictly larger on an interval of positive measure, or at the jump, as long as $0<u<u_0+\varepsilon$. Thus the high maximum occurs only at two antipodal points.

Here are loose rational bounds to check the diameter margin. Without the cosine or the smoothing, the radii are
$$
 A_* = 1/H+(1/b-1/H)\sin\delta,\qquad
 B_* = 1/H+(1/b-1/H)(1-\cos\delta).
$$
The entire unsmoothed oval lies in $A_*B_2$, as follows from the two circle centers and the decreasing radius in the first quadrant. As in the cited waist calculation, smoothing its curvature step changes the integrated tangent by at most $(H-b)\varepsilon^2/2$ on any quarter. The cosine addition has an odd periodic turning primitive of sup norm at most $.01u_0/\pi$ before and after convolution. Hence each half-axis differs from its original value by less than
$$
 e=(H-b)\varepsilon^2/2+.01 L u_0/\pi <.00459 ,
$$
and every centered position differs by less than $2e$. The elementary bounds $3.14<\pi<22/7$ give $.440<u_0<.443$ and $.1918<\delta<.1923$. Taylor bounds give $\sin\delta>.1906$, $\sin\delta<.1913$, $\cos\delta>.9815$. Consequently $A-B_0>(1/b-1/H)(.1906+.9815-1)-2e>.946$, and the complete waist is in $1.395B_2$.

Fix $D_0=3/8$, $\epsilon_0=1/200$. Choose a smooth nonincreasing function $\eta$ equal to one on $[0,1/4]$, positive on $[0,1)$ and zero on $[1,\infty)$; an integrated standard bump on $[1/4,1]$ gives one. Put
$$
 \psi(x)=\frac{\int_0^{\min(x,1)}2v\eta(v)\,dv}{\int_0^1 2v\eta(v)\,dv},
 \qquad p''(t)=D_0\psi(t/\epsilon_0),\qquad p(0)=1,\quad p'(0)=0 .
$$
Near zero this is exactly a quartic $p$. Thereafter $(p^2q)_t=(p^{3/2}\sqrt{p''})_t>0$. On $0\le t\le .35$, $p'\le D_0t<b$ and $p\le1+D_0t^2/2<1.024$. For $t\ge\epsilon_0$ one also has $p'\ge D_0(t-\epsilon_0)$ and $p''=D_0$. At $T=.30$ this gives
$$
 J_b(T)\ \ge\
 \frac{\arcsin(D_0(T-\epsilon_0)/b)}
      {\sqrt{D_0(1+D_0T^2/2)}}>1.13>L-u_0-\varepsilon .
$$
For instance $D_0(T-\epsilon_0)/b>.650$, $\arcsin x\ge x+x^3/6+3x^5/40$, and the denominator is less than $.618$. By (1) neither component at any point of the final circle equals its original low rotational state. The isolated upper maxima likewise have no surviving high extremal sector at any positive time. The maximum principal magnitude on $t\le T$ is bounded by the larger of $3.135/p$ and $p''/\sqrt{b^2-p'^2}$, discussed in the continuation result. The latter is at most $.375/\sqrt{.17^2-(.375\cdot.30)^2}<2.95$. The initial curvature is strictly below $3.135$ after smoothing, by strictness at the isolated maxima.

## Embedded position all the way through the disappearance

Take the upper waist height $h=.01$ and develop the actual frame $e=X_u/p,\ T_m=X_t,\ N=T_m\times e$, so that $T_m(0)=e_z$. It obeys $(T_m)_t=nN$, $e_t=mN$. With the bracket just proved,
$$
 |m|=q|r-s|/(r+s)\le q,\qquad
 |n|=2p''rs/(r+s)\le p''/\sqrt{b^2-p'^2}.
$$
Integrating the turning of $T_m$ gives $(T_m)_z\ge\sqrt{1-(p'/b)^2}$, $|(T_m)_{\rm hor}|\le p'/b$, and $|N_z|\le p'/b$. The latter factor improves the angular tangent's vertical component:
$$
 |e_z\cdot e|\le\int_0^t q\,p'/b\,dt
 \le \sqrt{D_0}\,D_0t^2/(2b).
$$
For $t\le.35$ these inequalities give $(T_m)_z>.635$, $|e_z\cdot e|<.083$. At $.35$ the height above the waist is at least
$$
 .35-\frac{(D_0/b)^2(.35)^3}{3(1+\sqrt{1-(.35D_0/b)^2})}>.306 .
$$
This uses $1-\sqrt{1-x^2}=x^2/(1+\sqrt{1-x^2})$. Each height up to $h+.30$ therefore has exactly one meridian label for every angle. Its material tangent is a positive multiple of $e-\alpha T_m$, $\alpha=(e_z\cdot e)/(e_z\cdot T_m)$, and $|\alpha|<.131$. The true second form in that direction is
$$
 l-2\alpha m+\alpha^2n=
 \frac{2}{p(r+s)}(1-pqr\alpha)(1+pqs\alpha)>0.
$$
Indeed $pq<.620$, $r,s<9.27$, so $|\alpha|pq\max(r,s)<.754$. The horizontal projection of $N$ never vanishes since $(T_m)_z>.635$. Each horizontal section is a periodic regular plane immersion with strictly signed curvature: its acceleration lies in the horizontal plane and has the indicated strictly signed normal component. Its turning number equals that of the true inlet oval by continuity in height. A closed plane immersion of turning number one and strictly positive signed curvature is a simple strictly convex oval. To see this directly, parametrize by its single turn of tangent angle. The projection onto each direction has exactly one maximum and minimum by the tangent sign. Every normal direction thus gives a unique support point and the curve is the boundary of its convex hull. This proves real embeddedness on the complete common height slab. Every point of the full material shoulder $t\le.30$ lies there. At $t=.30$ the elevation is strictly below $h+.30$: $n<0$ for every $t>0$, so no meridian is the constant vertical unit tangent throughout. Compactness leaves an open collar between its last circle and the chosen height cut.

## Closing the comparison without losing the measured diameter

The horizontal position of every point of the height slab differs from its inlet label by at most $\int_0^t p'/b=(p(t)-1)/b<.136$. Its horizontal norm is $<1.531$. At the upper cut $Z=h+.30$, the strictly convex horizontal curves have a smooth support function $h_*(\theta,Z)$ in the exterior horizontal normal angle. It is defined on an open neighborhood of this cut because the development extends to $.35$ and has the preceding strict inequalities there. The planar position is $h_*e_r+\partial_\theta h_*e_\theta$, with positive radius of curvature $h_*+\partial_\theta^2 h_*$. Central symmetry follows from the half-turn symmetry of the inlet, equations and frame development.

Write $h_j=\partial_Z^j h_*$ at the cut, $0\le j\le2$. For an additional height $0\le x\le\zeta$, use support
$$
 h_0+\chi(x/\zeta)(xh_1+x^2h_2/2),
$$
where $\chi$ is one near zero and zero near one, smooth between. This matches both spatial jets, remains strictly convex on every horizontal section and ends in the vertical cylinder over $h_0$; choose $\zeta<.002$ sufficiently small using the finite $C^2$ angular norms of $h_1,h_2$ and the strictly positive minimum radius of curvature of $h_0$. By the same small choice the added planar positions differ from the cut oval by $<.001$. Cap the resulting vertical rim by a very thin smooth convex gauge disk of height $.003$. For specificity, if $K$ is its strictly convex centered plane domain and $P_K$ its gauge, take the upper half of $\{f(P_K(x))+f(|w|/.003)\le f(1)\}$ in coordinates with the final equator at $w=0$. One can take $f(x)=\int_0^x g(y)dy$ with $g$ smooth nondecreasing, positive for $y>0$, flat at zero and equal to one for $y\ge.001$. Thus $f(P_K)$ is smooth at the planar origin and $f'>0$ off zero; the upper graph is regular even at its true pole. The side matches the cylinder through its second spatial jet by the flatness at $w=0$. The disk lies in $K\times[0,.003]$. Reflect the entire construction below the lower end of the cylinder. The joined surface is a genuine closed embedded sphere, with all horizontal norms $<1.532$ and $|Z|<.315$. It follows that
$$
 D\le 2\sqrt{1.532^2+.315^2}<3.13 .
$$

Transport the arclength labels of the waist and both complete true shoulders by the phase $0\le\phi\le\pi/2$. Their common metric is the given $dt^2+p^2du^2$ on each shoulder and the product on the waist. The constant-$t$ endpoint has a buffer inside each topological cap, so the material circle action extends over the remaining disk, standard in polar coordinates near its center, as in the cited carrier. Both long circular cylinder patches have room for this full shift; their vertical rotation axes are distinct since $1/b$ exceeds the minor radius. Place the five arbitrarily small individually identifiable transported marks in those two patches, avoiding the two opposite major-axis labels. The first four determine one ambient Euclidean motion and the fifth contradicts it at the terminal phase, exactly by the [two rigid-patch marking argument](five-transported-marks-on-two-screws-separate-moving-registered-images.md). The unmarked surface has the required $C^{2,1}$ background near and away from the marks (piecewise smooth bounded third derivatives at the artificial seams and the quartic regular inlet). The marks preserve the two unchanged test chords and can be taken small enough to keep $D<3.14$ and embeddedness. Their two chord lengths are $2A$ and $2B_0$, giving the claimed material discrepancy for every Euclidean alignment. The very thin remote convex lid was chosen to prove existence and diameter of a spatial completion; quantitative reach for that lid has not been shown. Replacing it by a common-metric thick polar closure remains a separate problem. [Open-arc uniqueness and the exact nonround polar target](R938-open-arc-uniqueness-and-two-exact-annular-controls-for-the-whole-nonround-polar-rim.md)
