# A rotating long handle on an eccentric stationary shell has a whole unit normal tube and widely separated endpoint diameters

There is a continuous family of embedded $C^2$ spheres with initial diameter $D_0<9.800418$, reach at least $1$ at every time, marked displacement $\delta_{\rm mat}>4.24223$, and unmarked Hausdorff displacement $\delta_E>1.14052$ at the same terminal time, modulo every Euclidean isometry including reflections. The deformation moves a horizontal handle around the axis of a vertical round pipe over an eccentric base. No added feature distinguishes the endpoints: their diameters already differ by more than $2.28104$. The natural material metric changes substantially in the curved pipe. Even keeping only two specified hard material points, any common metric approximating the two endpoint metrics has relative error greater than $0.1645$.

## The complete sphere

Use the smooth quarter turn of [the hard-cap certificate](../scripts/r940_certify_the_whole_hard_diameter_marked_chord_and_every_signed_cross_pair_of_two_long_tilted_polar_handles.py). In unit arclength $s\in[0,L]$ its tangent angle $\theta$ increases from $0$ to $\pi/2$, with $0\le\theta'\le1$ and $\theta'=\theta''=0$ at both ends. Put $A'=\cos\theta$, $B'=\sin\theta$, $A(0)=B(0)=0$ and $A(L)=B(L)=c$. Use the same construction with total turn $\pi$ for the outer shell, with primitives $U,V$ and angle $\omega$. All decimal parameters below are exact rationals:
\[
 (b,s_0,H,l,R_c,R_f,r_n,r_o)=(3.460,1.330,3.250,3.120,2.085,1.019,1.025,1.035).
\]
Put $a=r_n c$, $b_f=a+R_f c$, $z_f=R_f c$, $x_e=R_c c$, $z_e=H-R_c c$. Let $e=(\cos u,\sin u,0)$, and agree that radius around the shell is measured from $(s_0,0,0)$, everywhere else in the base plane from the origin.

* The fixed shell is the surface of revolution of $(b+r_oU,-r_oV)$, together with its flat bottom disk. At height zero adjoin the whole planar region inside its rim of radius $b$ with the central open disk of radius $b_f$ removed. This disk is truly eccentric in the rim, with $b-s_0-b_f>0.04644$.
* The funnel is the surface of revolution of $(b_f-R_f A,R_f B)$. It starts on that hole, ends in a vertical radius-$a$ cylinder, and the cylinder continues from $z_f$ to $z_e$. Its length exceeds $0.08593$.
* The curved pipe has centerline $C=(R_cB,0,z_e+R_c A)$, tangent $T=(\sin\theta,0,\cos\theta)$ and transverse unit vectors $n=(\cos\theta,0,-\sin\theta)$ and $j=(0,1,0)$. Its points are $C+a(n\cos u+j\sin u)$. It starts vertically and ends horizontally at $(x_e,0,H)$.
* The horizontal cap continues cylindrically to axial distance $l-a$, and closes with axial coordinate $x_e+l-a+r_n A$ and radius $a-r_n B$. Its pole is at $(x_e+l,0,H)$. In particular the terminal circular section shrinks to a single regular pole. At the pole the meridional tangent is perpendicular to the axis and the curvature of the profile tends to zero. Writing the axial coordinate as a function of the distance to the axis gives a $C^2$ graph with zero radial derivative and zero Hessian at the pole. The identical statement at the axis of the flat shell bottom is immediate.

All joints match in physical arclength, position, tangent and second derivative; the centerline curvature and its arclength derivative vanish where the pipe joins a straight cylinder. The circles carry their ordinary periodic material parameter. The stationary plate is one planar region with its Euclidean material chart. At time $t\in[0,\pi]$ rotate the curved pipe and horizontal cap bodily about the vertical pipe axis through angle $-t$, and use the section angle $u+t$ on their circles. This assignment is a rotation of the entire upper cap about its own axis followed by the world rotation. On the lower straight pipe and on the funnel the two angular changes cancel identically. The resulting complete material map is continuous in $t$ in $C^2$, including both poles.

## Normal tube at every time

Write $h\in[-1,1]$ for the oriented exterior normal offset. The shell profile becomes $(b+r_oU+h\sin\omega,-r_oV+h\cos\omega)$. Its height is decreasing away from the upper rim apart from the endpoint tangencies, because its derivative is $-(r_o+h\omega')\sin\omega$. Its radial coordinate is positive throughout the curved side, and its bottom and upper rims join horizontal planar copies. The planar region at the top is translated to height $h$.

The funnel offset has meridian $(b_f-R_f A+h\sin\theta,R_f B+h\cos\theta)$. Its tangent is proportional to $(-\cos\theta,\sin\theta)$ with strictly positive factor $R_f-h\theta'$. Its radius decreases to $a+h>0$ and its height increases from $h$ to $z_f$. The vertical round pipe at this offset has radius $a+h$. The curved pipe offset has the same centerline and transverse radius $a+h$. For each bearing its meridian derivative has positive factor $R_c-(a+h)\theta'\cos u$, since $R_c-a>1.04016$. Every bearing stays above $z_e$ and on the side $x\le x_e$ in the rotating frame.

For explicit injectivity of the curved pipe, in the centerline plane consider signed transverse distance $w\in[-a-1,a+1]$. The points have coordinates
\[
 x=R_c B+w\cos\theta,\qquad z=z_e+R_c A-w\sin\theta.
\]
For fixed $w$, $z$ increases strictly in the open quarter from $z_e$ to $H-w$. At fixed interior $z$, the admissible $w$ form an interval. Implicit differentiation gives $\partial x/\partial w|_z=1/\cos\theta>0$. This also separates the edges at horizontal and vertical tangency by continuity and strict monotonicity in the interior. The remaining transverse coordinate is the actual $y$, hence this planar injectivity gives a one-sheeted pipe for the entire offset circle.

On the upper cap one has $x\ge x_e$ in that same frame. Its signed radius before the pole is positive. In fact the true radius $r_n[c-B(s)]\ge r_n\cos\theta(s)$, by integrating $\sin\theta\,\theta'\le\sin\theta$ to the pole. Its axial coordinate along the nose increases with positive factor $r_n+h\theta'$ times $\cos\theta$. Its lowest possible height satisfies $H-a-1>z_f+0.16644$. These height bounds separate the cap from the funnel, plate and shell, and the $x$ bound separates it from the curved pipe. The shell lies at heights $\le h$, the funnel at $[h,z_f]$, the vertical pipe at $[z_f,z_e]$, and the curved pipe at heights $\ge z_e$. The common rim at each consecutive equality is the intended seam. For the vertical straight pipe versus the upper cap the additional axial bound suffices: its largest rotating-frame $x$ is $a+h<x_e$. All inequalities apply under the full world yaw because the shell remains below the upper parts.

These descriptions give one embedded closed offset at each $h$. Its outward unit normal is the original $N$, by regularity of these parallel sheets and continuity from $h=0$. As $h$ increases the normal speed is $1$. Any two sufficiently nearby offsets are therefore strictly nested by the tubular neighborhood theorem applied to the first compact embedded offset and positivity of this speed; finite subdivision gives strict nesting for any two distinct offsets. The normal exponential map on the open unit strip is one-to-one. Any Euclidean nearest point at distance less than one is normal to the original compact surface, so its foot is unique. This proves reach at least $1$ at every time. It also verifies injectivity of the entire material sphere for each phase.

## Directed size, marked motion and the hard-pair obstruction

The [directed verifier](../scripts/r940_enclose_the_entire_initial_diameter_and_the_true_marked_and_unmarked_motion_of_a_long_handle_with_a_fixed_eccentric_base_plate.py) encloses every section, its full azimuth and every direction of the initial diameter. Each generating ring is of the form $(c_x,c_z)+(a_x,a_z)\cos u$ in the centerline plane, with $y=a_y\sin u$. Its support in direction $w$ is exactly
\[
 c_x w_x+c_z w_z+\sqrt{(a_x w_x+a_z w_z)^2+(a_y w_y)^2}.
\]
The stationary planar domains lie in the convex hull of their actual outside circles. Straight cylinders attain a maximum at an end. Meridional spacing includes the off-center radius times the centerline turn. A nearest sampled direction to an actual diameter vector gives the multiplicative remainder $1/\cos(3\pi/(4m))$ at grid size $m=56$. Integer dot products, square roots checked by squaring, Arb quadrature, and explicit rounding and station budgets give $D_0<9.800418$. Hence the unit tube exceeds $0.1D_0$.

Two actual corresponding hard points yield an endpoint chord difference larger than $8.48446$ and a possibly different endpoint chord exceeds $12.08146$. The first implies $\delta_{\rm mat}>4.24223$ after any rigid motion. The second and the initial diameter bound imply $\delta_E>(12.08146-9.800418)/2>1.14052$, without identifying any material point in a Hausdorff comparison.

In the curved pipe alone, the natural exact metrics have $G_{uu}=a^2$, $G_{su}=0$ and $G_{ss}=R_c^2(1-a\theta'\cos(u+t)/R_c)^2$ in the original unit-turn parameter. Its worst half-turn squared stretch is $((R_c+a)/(R_c-a))^2$, approximately $9.05395$.

There is a stronger obstruction to repairing the free bridge at this fixed initial surface and prescribed terminal hard mouths. Take the original material point on the *right* static outer rim $(s_0+b,0,0)$ and the *lower* original upper mouth point $(x_e,0,H-a)$. Their actual initial path goes straight across the plate, through one funnel meridian, up the vertical pipe, and along the inner bearing of the curved pipe to that mouth. Its length is
\[
 U=s_0+b-b_f+R_f L+z_e-z_f+R_c L-a\pi/2<6.147299.
\]
At the half-turn the upper circle center is $(-x_e,0,H)$. Every possible axial phase gives distance at least
\[
 d=\sqrt{(s_0+b+x_e)^2+(H-a)^2}>7.257937.
\]
The whole terminal circle lies in the vertical plane perpendicular to that horizontal axis. Thus even if this upper point is free to move anywhere on its unchanged terminal circle, the obstruction remains. A common positive tensor with relative error $\epsilon$ in both endpoint pullbacks would require $d\le U\sqrt{(1+\epsilon)/(1-\epsilon)}$, giving $\epsilon>0.1645$. This last bound uses only the two hard locations and the actual initial path.

Run 47595923131, job 145912767453, artifact 15965041756, 437413 bytes, SHA256 `e3ab36ec0b4280be360941a4ca029060a4cda31ab40e8383bac2b16fd4e736f2`, records all eighteen new parameter sets and three terminal axis registrations per set. The proof above applies to the displayed exact rational set. The distinct endpoint diameters and real rolling tube do not close the common-metric condition.
