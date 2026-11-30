# R935. Rounding all the meridians between a large tilted disk and a smaller-diameter stationary shell

This construction specifies the space curves of an entire annulus. Each meridian of the first route is a $C^2$ curve with curvature at most $1/.505$. The analytic family is closed and embedded, has positive image discrepancy, has material discrepancy above $.3D_0$, and has $D_0<5.02$. The normal curvature bound in the meridian direction leaves both the transverse second fundamental form and the global ordered normal balls to be determined. An alternative uses genuine three-dimensional turns so that its middle lines can separate even where the vertical lines of the first route crowd together.

## One complete meridian in each physical bearing

Set $a=.832$, $b=2$, $\theta=1.54$, $h=1.60$, $\rho=.505$ and $e=.0015$. Keep open straight collars of length $e(b-a)$ at both ends; put $a_i=a+e(b-a)<.834$ and $b_o=b-e(b-a)>1.998$. At inner material angle $v$ define
$$
s=-\sin\theta\cos v,\quad d=\sqrt{1-s^2},\quad
E=(\cos\theta\cos v,\sin v)/d .
$$
The initial position at the inner collar end is $(a_i d E,h+a_i s)$. Its outgoing unit tangent is $(dE,s)$. In the vertical plane with horizontal direction $E$, round this tangent clockwise to $(0,-1)$, descend by a nonnegative straight length, then turn from $(0,-1)$ to $(1,0)$ and travel along the horizontal to radius $b_o$ at zero height.

For the ideal unsmoothed circular pieces of radius $\rho$, the first turn has displacement $(\rho(1+s),-\rho d)$, and the second $(\rho,-\rho)$. Consequently the two needed straight lengths are bounded below by
$$
 b_o-2\rho-\sqrt{a_i^2+\rho^2},\qquad h-\rho-\sqrt{a_i^2+\rho^2}.
$$
Both bounds are strict and positive. To join with zero curvature, normalize each turn to $t\in[0,1]$ and set
$$
Q'(t)=\frac{\min(1,t/\epsilon,(1-t)/\epsilon)}{1-\epsilon},\qquad
Q(0)=0,\qquad \epsilon=1/4096.
$$
For signed angle change $\Delta$, use tangent angle $\gamma_0+\Delta Q(t)$ and length $\rho|\Delta|/(1-\epsilon)$. The true spatial curvature is at most $1/\rho$ and vanishes at both ends. At any $t$, the position differs from the circular displacement at the same normalized parameter by at most
$$
 \rho\pi\epsilon(1+\pi)/(1-\epsilon)<.002 .
$$
Indeed $\|Q-t\|_\infty\le\epsilon/(1-\epsilon)$, and the speed changes by the indicated constant factor. Use the true integrated displacements of the two smoothed turns to determine the straight lengths. The two previous bounds decrease by at most $.004$; even the smaller one still exceeds $.007$ since $\sqrt{a_i^2+\rho^2}<.976$. All end positions and unit tangents thus match simultaneously in every bearing. The lower ends of the first turns stay above zero; along this turn the height has at most one interior maximum. The final turn stays at or above zero.

The bearing map $\psi(v)=\arg(\cos\theta\cos v+i\sin v)$ has positive derivative. To use the *original* material angle $p$ at both hard pieces, take
$$
v=\arg(\cos p+i\,k(u)\sin p)
$$
with $k=1$ near $u=0$, $k=\cos\theta$ near $u=1$ and a positive clipped-quintic interpolation. Then $\psi(v)=p$ near the outer collar. If $S(v)$ is the complete ray length including the two original open collars, use arclength
$$
s_{\rm ray}=(b-a)u+[S(v)-(b-a)]S_5((u-e)/(1-2e)).
$$
Its partial derivative in $u$ at fixed $v$ is positive: $S(v)>b-a$ because the nonplanar ray has length greater than its horizontal displacement $b-a d\ge b-a$. The coordinate map factors into two positive one-dimensional changes. It is onto the actual annulus with both original collar traces. Each physical ray has nondecreasing horizontal radius and contains only one vertical straight interval. Distinct bearings are disjoint. The inner planar disk meets each bearing at its first radius, and the unmarked side of the outer body lies below the plane at radii at least $b$. These observations give a closed $C^2$ embedding; the two hard collars remain open, and all time phases assemble by $Q_\beta Y(u,p-\beta)$ on the rotor with the entire exterior fixed. The earlier four distinguishable bottom marks give $0<\delta_E\le .00135$.

## Diameter and material amplitude of this analytic body

Use the earlier side construction, now with $L=1.584$, $d_s=.001$ and $k_s=\pi/(1-d_s)$. Its inward parallel at radius $\rho_s=L/k_s<.504$ is convex; its full residual meridian arc length is $L-\pi\rho_s=Ld_s<.0016$. It lies within $.0016$ of the horizontal radius-$b$ disk at height $-\rho_s$. By the support-plane description of the inward parallel, the whole static exterior, including its actual marks, lies within $.507$ of that disk.

Each ideal first circular arc is centred at horizontal radius $a_i d+\rho s$ in its bearing plane and height $h+a_i s-\rho d$. This signed horizontal radius is allowed to be negative. Its centre has distance $\sqrt{a_i^2+\rho^2}$ from $(0,0,h)$. With the smoothing error all first arcs and the disk belong to the ball of radius $1.484$ about that point. All final turns lie in $0\le z<.507$ and radius $\le b$, as do all horizontal tails. The vertical straights belong to the convex hull of their two endpoints. It is enough to bound pair distances between the upper ball, the lower cylinder just described, and the $.507$-neighbourhood of the static disk, because taking convex hulls does not enlarge diameter. The internal bounds are respectively $2(1.484)$, $\sqrt{4b^2+.507^2}$, and $2b+2(.507)$. The three mixed bounds are
$$
1.484+\sqrt{b^2+h^2},\quad
1.484+.507+\sqrt{b^2+(h+.504)^2},\quad
.507+\sqrt{4b^2+(.507+.504)^2}.
$$
All six are less than $5.02$. Thus $\tau_0=.1D_0<.502<\rho$. The proof gives the desired curvature bound in each true meridian direction. It does not bound the other principal curvature. In particular for the unsmoothed vertical pieces the radius is $a_i d+\rho(1+s)$; its derivative may vanish near $v=\pi-\arctan(a_i/\rho)$, where the bearing derivative is small. The physical sampler includes these bearings, both sides of them and their actual corresponding material labels through the band.

From the proper-rotation and orientation-reversing bounds on the two hard circles, the half-turn discrepancy is at least
$$
\min\left\{\frac{2ab\sin\theta}{\sqrt{a^2+b^2+2ab\cos\theta}},\ b,\ h-z_b\right\}>1.51>.3D_0.
$$
Here $\cos\theta<.032$, $\sin\theta>.999$, and $-z_b> .99$. This rigorous claim concerns the analytic bearing route. The finite interpolant reports its own physical and material observations.

## Two three-dimensional turns with genuine free handles

For a second possible route start at $A$ with tangent $T$ and end at $B$ with tangent $U$. These are the actual inner and outer planar radial labels at the same material angle. Given two positive total handle lengths $s_0,s_1$, define $V=(B-A-s_0T-s_1U)/l$, with $l=|B-A-s_0T-s_1U|$. For a regular pair of unit tangents making an angle $\chi<\pi$, the preceding symmetric angular clock makes its turn displacement a scalar multiple of their sum. That scalar is
$$
 w(\chi)=\frac{\rho\chi}{2(1-\epsilon)\cos(\chi/2)}
 \int_0^1\cos(\chi[Q(t)-1/2])\,dt.
$$
The orthogonal component integrates to zero by reflection. Use this for the $T$-to-$V$ turn and the $V$-to-$U$ turn, obtaining $w_1,w_2$. The three actual straight segments have lengths $s_0-w_1$, $l-w_1-w_2$, $s_1-w_2$. Their combined displacement with the two turns is identically $B-A$. Positive lengths, the two open collar lengths, and regular tangent pairs must hold at every angle for a continuous spatial construction. In this variant the middle directions vary independently of the vertical axis. Numerical fitting tries common periodic Fourier handles, saves their independent margins and any failure and compares the actual resulting whole shell when available. No positive continuous handle assertion or embedding of this second route follows from a finite angular screen.

## A radial budget when the metric is selected

In a rotational metric write $m=(E-F^2/G)^{1/2}$. The radial geodesic outside the inner disk using $p'=-F/G$ has length $\int_0^1 m\,du$. In the exact isometric case with reach at least $\tau$, its spatial curvature is at most $1/\tau$. For a unit projection $e$, the usual end-tangent turning cost is $\tau f(e\cdot T)$ at an endpoint, where $f(x)=\arccos(x)-\sqrt{1-x^2}$. Summing both costs with $e\cdot(B-A)$ is the end-turn necessary lower estimate whenever the two comparison windows fit disjointly in the ray. We build a material with enough radial length for every such projected estimate at a stated design radius $\tau_*$. This step does not construct the geodesic of the selected metric.

Indeed, for the inner circle the worst contribution is at most $a+\pi\tau_*$. Write $c$ for the inner centre at height $h$ and $p_c$ for its horizontal part. On the outer circle the function $b x+\tau_* f(x)$ of $x=e\cdot U$ is convex, so its maximum is at either endpoint of $[-|e_{xy}|,|e_{xy}|]$. The positive endpoint and $-e\cdot c$ together are bounded by $\sqrt{(b+|p_c|)^2+h^2}+\tau_* f(0)$. For the negative endpoint the same bound holds if $b\ge\tau_*(\pi-f(0))$, by convexity on $[-1,0]$. Therefore
$$
 B=a+\tau_*(3\pi/2-1)+\sqrt{(b+\sqrt{|p_c|^2+10^{-12}})^2+h^2}
$$
bounds all these necessary lower estimates from above. In the new material the positive $C^2$-clamped interior weight $w$ has integral $1$: on $t=(u-e)/(1-2e)$ it is $S_5(t/\epsilon_w)S_5((1-t)/\epsilon_w)/[(1-2e)(1-\epsilon_w)]$ with $0<\epsilon_w<1/2$. Put $m_f=b-a+w(B-(b-a))$. From the named positive angular quadrature of the physical Gram obtain $E_0,F,G$ and $m_0=\sqrt{E_0-F^2/G}$. Use
$$
m=\tfrac12[m_0+m_f+\sqrt{(m_0-m_f)^2+(10^{-5}w)^2}],\qquad
M_{uu}=m^2+F^2/G .
$$
The other two coefficients remain $F,G$. The complete metric equals the true planar metric on the hard collars and pays $\int m\ge B$. Later finite spatial changes use the same frozen descriptor, including its actual controls, table parameters and selected route. They pay their own shared-label chord, cross-phase registration, curvature and ordered-ball measurements. $\tau_*$ is a design radius. Modified shapes must use their actual initial diameter in the geometric gates.

The numeric representative uses composite Gauss primitives, a periodic angular Fourier representation and one shared piecewise quintic radial interpolation. Endpoint traces use their explicit planar values; separate material labels compare positions against direct curve integration. This gives one finite $C^2$ field on the interior. Floating boundary discrepancies and the distinction between that field and the analytic proofs remain recorded. The subsequent solver changes XYZ on the whole annulus and the disk pose, co-designs the radial metric and then refines on that fixed material.

## A transverse ordered pair on the uncorrected bearing route

There is a common open vertical cylinder band at height $z=.56$. Its lower boundary is below $.507$, since it is the start of the second rounded turn. Its upper boundary at every bearing is above $1.60-\sqrt{a_i^2+\rho^2}-.002>.62$, from the endpoint of the first turn. In this band a horizontal section has points $P(v)=(r(v)E(v),.56)$, where
$$
|r(v)-a_i d(v)-\rho(1+s(v))|<.002.
$$
This bound uses the actual smooth angular clock. The section is regular because $r>0$ and $E$ advances strictly. Vertical translation is its other surface tangent.

On $I=[\pi/2,5\pi/6]$, the radius at $2\pi/3$ exceeds $1.46$: use $d\ge\sqrt{3}/2$ and $s>.499$. At $\pi/2$ the radius $r_0$ belongs to $(1.33,1.35)$. At $5\pi/6$, $d^2=1/4+3\cos^2\theta/4<.502^2$ and $s\le\sqrt3/2$, hence $r<1.38$. Take a point of maximum radius $r_*$ on $I$. It lies in the interior, $r'(v_*)=0$, and $r_*<\rho+\sqrt{a_i^2+\rho^2}+.002<1.49$. The horizontal unit vector $E_*=E(v_*)$ is a true surface normal. Set $\Delta=r_*-r_0\in(.11,.16)$. The two physical bearings make an angle $|\gamma|\le\arctan(\sqrt3\cos\theta)<.056$.

The two vertical-cylinder labels $P_*=P(v_*)$ and $P_0=P(\pi/2)$ now impose the following necessary upper bound on any rolling radius:
$$
\frac{|P_*-P_0|^2}{2E_*\cdot(P_*-P_0)}
\le \frac{\Delta^2+r_*r_0\gamma^2}{2\Delta}
<.08+\frac{1.49\cdot1.35\cdot .056^2}{2\cdot .11}<.12.
$$
Indeed the numerator is $\Delta^2+2r_*r_0(1-\cos\gamma)$, and the signed half-denominator is $\Delta+r_0(1-\cos\gamma)$. The open ball of any larger radius on the $-E_*$ side intersects this same annulus. Since the stationary circle of radius two gives $D_0\ge4$, the analytic bearing seed fails the required reach. The meridian-direction bound, embedding, and material-discrepancy estimate above all still hold. This pair depends on a common vertical band. The moving middle directions, subsequent Cartesian corrections, and other realizations of the selected rotational metric require their own ordered pairs.
