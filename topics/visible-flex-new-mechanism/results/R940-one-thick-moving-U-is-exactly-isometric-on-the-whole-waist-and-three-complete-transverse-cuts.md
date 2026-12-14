# One thick moving U is exactly isometric on the whole waist and three complete transverse cuts

There is a $C^2$ movie of genuinely closed embedded spheres with a fixed compact material region $A$ on which **every pose induces exactly the initial metric**. The region contains the entire closed vertical waist, all the way to both top and bottom shoulders, a complete transverse annulus in the main bend, and a whole terminal cap on each leg. The caps include their upper and lower portions and their joining vertical sides. All three pieces intersect the waist in true surface regions. In every pose
$$
 \frac{\operatorname{area}(A)}{\operatorname{area}(X_t)}>.671,\qquad
 D_0<9.943,\qquad \operatorname{reach}(X_t)>.9999 .
$$
Two actual waist marks attain $\delta_{\rm mat}>3.035>.305D_0$ and the unmarked displacement exceeds $1.634$ at that same final time. These claims concern the full moving closed images. The metric in the remaining four disks is free. The [numerical margins](../scripts/r940_exact_waist_and_three_transverse_regions_on_the_tall_closed_U.js) use the closed shape of the [balanced horizontal clock](R940-a-balanced-material-clock-rotates-both-U-bends-and-both-terminal-caps-at-one-rate.md) with a taller vertical waist and a new material assignment. The earlier [two transverse crossings](R940-a-closed-thick-U-carries-both-complete-isometric-transverse-crossings-into-the-turn.md) use different shapes and crossings.

## Shape, orientation and exact clock

In the preceding level construction set $a=2.05,H=4,W=2.25,b=1$, take $h(t)=4-3.96t$ and write $L_-=h,L_+=2H-h$. Use the same regularization $Q_\eta(v)=\int_0^1(-v-\eta u)_+^2\,30u^2(1-u)^2\,du$. The small number $\eta>0$ is chosen once for the complete movie. In $|z|\le W$ the level is the vertical product of a simple closed plane curve $\Gamma_t$ with the height interval. On each side its two straight rails run from $y=0$ to $y=L_j$. The bend join at zero is fixed, and each terminal join is a vertical translate of its initial join. The total perimeter $P_\eta$ of $\Gamma_t$ is consequently independent of time: its only variable contributions are two copies of each $L_j$, whose sum is constant.

Start arclength $s=0$ at the outer endpoint of the left straight rail, directed towards the bend. For $y\le-\eta$ the outer and inner waist arcs are genuine circles about $(0,-\eta/2)$ with radii
$$
 \rho_o=\sqrt{(a+1)^2-\eta^2/28},\qquad
 \rho_i=\sqrt{(a-1)^2-\eta^2/28}.
$$
For $y\ge L_j+\eta$ the waist arc of terminal $j$ has radius $\rho_c=\sqrt{1-\eta^2/28}$ about $(ja,L_j+\eta/2)$. This uses $Q_\eta(v)=(v+\eta/2)^2+\eta^2/28$ on $v\le-\eta$. Use the following **same** arclength shift on the entire waist:
$$
 (s,z)\longmapsto\big(\Gamma_t(s+d(t)),z\big),\qquad
 d(0)=0,\qquad d'=-h'\frac{\rho_o-\rho_i}{\rho_o+\rho_i}.
$$
Its first fundamental form is $ds^2+dz^2$ at every time. On the outer bend the counterclockwise angular velocity is $(d'-h')/\rho_o$. On the oppositely traversed inner bend it is $-(d'+h')/\rho_i$. Both equal $\Omega_B=-2h'/(\rho_o+\rho_i)$. The circle portions of both terminal arcs have the same arclength origin relative to their translating centers at every time. Indeed the total outer length and total inner length each contain $L_++L_-=2H$ once, and the terminal sections are translates. Both terminal arcs therefore rotate at $\Omega_C=d'/\rho_c$ relative to their own centers. The two angular speeds converge to $\omega=3.96/2.05$ with $\eta\to0$. The cancellation between the two bend radii is needed even when the seam regularization is very small.

## Three full regions on the actual closed level

In the bend use the usual counterclockwise polar angle starting at the left ray of the translated center, so $0<\theta<\pi$ is the lower half-plane. Keep **all surface heights and radii** over $.004\le\theta\le1.204$ at initial time, and rotate this entire annulus by $\Omega_Bt$ about the bend axis. Since $.004+1.20+\omega<\pi-.004$, the complete swept annulus stays in $y<-\eta$. Here the defining equation at every height depends only on radius about that axis and $z$. The rigid map is thus on the true surface and agrees pointwise with the waist clock on both its inner and its outer wall.

At either terminal let $p$ denote the horizontal vector from its translated axis. Choose an initial horizontal unit vector $n$ at counterclockwise argument $(\pi-\Omega_C)/2$ from positive $x$. Keep the whole terminal component cut out on that cap by $p\cdot n\ge.84$. Translate with the center and rotate $n$ and all the retained material by $\Omega_Ct$. At any height $|p|\le\rho_c$ on the rotational cap. Every vector in the retained solid angle deviates from $n$ by at most $\arccos(.84/\rho_c)$. The inequality $2\arccos(.84)+\omega<\pi-.05$ keeps this entire cap in $y>L_j+\eta$ for all sufficiently small $\eta$. In this range the genuine equation depends only on $|p|$ and $z$, including the curved upper and lower faces. The cut is a full planar oval. A small interval of nearby cut values gives complete transverse closed sections with their true widths. In defining each cap one uses the component in its own terminal chart. The intersection with the waist rotates by the arclength clock already prescribed there.

The restrictions define one material motion on a closed sphere. To see the regularity at the edges, extend the waist velocity to nearby horizontal levels by using arclength on their level circles and a smoothly varying time clock. Only levels with horizontal parameter near one are needed for this extension. The metric prescription requires exact arclength only on the waist itself. The smooth velocity of each rigid piece agrees with the waist velocity throughout their waist overlap, and each rigid piece has a larger open rotating neighborhood by the strict angular margins. Use cutoffs equal to one on the three pieces and supported in those neighborhoods. On the waist these cutoffs preserve its prescribed velocity exactly. Blend elsewhere with the velocity of the original closed level movie. All the participating velocities obey the same inhomogeneous normal-velocity equation of the level, so this blend gives a flow onto precisely the prescribed closed images. The $C^4$ seam function gives at least the claimed $C_tC^2$ material motion. Intrinsically each vertical half outside the waist is a disk. The bend sector joins its two different wall arcs across this disk and splits it into two disks. Each retained terminal portion attaches along one boundary arc in the corresponding disk, removing a cap adjacent to that boundary. Hence the free region consists of four disks.

## Area and marked displacement

The ideal limit has planar spine length $l=2H+\pi a$. A planar parallel at radius $d\in(0,1]$ has perimeter $2l+2\pi d$. Each top or bottom shoulder is parameterized by $d=\cos v$, $0<v<\pi/2$, with unit meridian speed. Thus the complete area and the retained area are respectively
$$
 A_{\rm all}=2W(2l+2\pi)+2\pi l+4\pi<261.54,\qquad
 A_{\rm kept}=2W(2l+2\pi)+2\pi a(1.20)+4\pi(1-.84)>175.70 .
$$
The bend contribution uses the full upper and lower transverse semicircles, weighted by $a+\cos v$ around the whole cross section. The last term counts on each terminal the upper and lower spherical cap portions outside the waist, together having unit-sphere zone area $2\pi(1-.84)$. These three additions have disjoint interiors. The limiting quotient exceeds $.6718$. The uniform normal graph estimate and uniform reach from the balanced-level construction give area convergence by nearest projection, including on these transverse cut domains with piecewise smooth boundary. The parameters and all joins vary on a compact time interval. The estimates on position, unit normal and limiting signed tube in that construction are independent of $W,H$ here, since $L_\pm\ge.04$ and $a$ is unchanged. One sufficiently small fixed $\eta$ gives the strict area fraction and the stated uniform reach simultaneously.

In the ideal initial waist take arclength fractions $.475$ and $.045$. Let $P=4H+2\pi(a+1),R_o=a+1$, $s=.475P,v=.045P$. Their initial and final locations are those of the balanced-clock formula, with $d(1)\to\omega$:
$$
 p_0=(R_o,s-H-\pi R_o),\quad q_0=(-R_o,H-v),\qquad
 p_1=(a+\cos A,2H-.04+\sin A),\quad q_1=(-R_o\cos B,-R_o\sin B),
$$
where $A=s+\omega-2H-\pi R_o$ and $B=(v+\omega-.04)/R_o$. Use the same fractions of the true perimeter at $\eta>0$. Their arclength positions converge: away from the joins the arcs are the displayed translated circles, and the remaining coordinate strips have lengths $O(\eta)$ since the tangent crosses the strip transversely. Half the limiting change of chord is $3.0358932\ldots$. The ideal initial diameter is $2+\sqrt{(a+\sqrt{a^2+H^2})^2+4W^2}$. Inserting $2H-.04$ in place of $H$ gives a lower bound for the terminal diameter. The script checks the strict margins; they persist on the same actual regularized surface as the area estimate. The complete four-disk metric and the curvature-compatible realization of its shear remain to be supplied.
