# R2009 A travelling reversal of meridian curvature prevents a smooth closed completion

The R1997 counterturn can be smoothed with an actual reversal that travels along a fixed material arm. For that choice, **no common metric on the closed surface is possible if every time slice is spatially $C^{3,\alpha}$ for some $\alpha>0$**. This includes arbitrarily smooth slices with only strong $C^2$ continuity in time. Neither a transverse sign as in R2005 nor any reach bound is used. The problem permits spatial $C^2$ alone. The argument below does not exclude that regularity or give a numerical tolerance.

## A swept zero

Suppose a continuous family of isometric immersions on a compact boundaryless surface carries a common unit-speed material arc to plane curves in the xz plane. Along the arc the same material transverse unit vector maps to $e_y$ in every realization. Write $L(s,0,p)$ for the signed second form on the s tangent, with continuous orientations and p the phase. Suppose on compact intervals I of arclength and J of phases, both with interior,

1. $|L|+|L_s|$ has a strictly positive lower bound on the arc,
2. at the two phase endpoints the L values have strictly opposite signs throughout I.

For now take uniformly bounded spatial $C^{3,\alpha}$ norms on the compact phase interval, $0<\alpha\le1$. In fact local bounds in a finite fixed smooth atlas suffice. We will prove that a straight extrusion of the arc must continue indefinitely, an impossibility.

Use the material flow of $V=\nabla y_*$, for the y coordinate of one fixed immersion, with flow parameter u starting on I. As in R2005 this flow is complete and its chart retains rank. It has class $C^{2,\alpha}$. In this chart write $L,M,N$ for the ss, su, uu entries of the second form at any phase. These coefficients have uniform $C^{1,\alpha}$ bounds on compact flow rectangles, by the tensor transformation law with only first derivatives of the chart. The metric and its Christoffel symbols are common, with the latter locally bounded. Both M and N vanish initially for extruded strips, which we assume here. It suffices that they vanish on the starting arc. The normal is perpendicular to $e_y$ there.

On a sufficiently short rectangle $I\times[0,T]$ the lower bound in 1 and both strict signs still hold, by the uniform bounds. Put $m=\max |M|$ on this rectangle over all phases. The maximum exists by strong spatial $C^2$ continuity, and m tends to zero with T. The common Gauss equation gives
$$
 LN-M^2=K\det g.
$$
At each material point some phase has $L=0$. Consequently $-m^2\le K\det g\le0$ and $|LN|\le 2m^2$ in every phase.

## A uniform estimate on one short rectangle

Constants C below are independent of T after fixing a preliminary small rectangle. If $m=0$ then $N=0$ since the zeros of L in s are isolated. Otherwise
$$
 |N|\le C m.
$$
Where $|L|\ge m$ this follows directly. Else $|L_s|$ is bounded below, with fixed sign on a uniformly short one-sided interval directed into I by the uniform Hölder estimate. A point with $|L|\ge m$ is available within distance $C m$ and the uniform bound on $N_s$ suffices.

The two Codazzi equations now give
$$
 |L_u-M_s|+|M_u-N_s|\le C m.                                   \tag{1}
$$
Indeed the possibly large coefficients L multiply only $\Gamma^s_{su}$ and $\Gamma^s_{uu}$. For the reference phase, $\nabla V$ is its second form with an index raised times the normal y component. That component starts at zero and has u derivative bounded by $C(|M|+|N|)$ by the Weingarten equation. This gives the required small Christoffel symbols.

Fix a subinterval B of $[0,T]$ of length t, and one arbitrary phase. Let $D(s)=\int_B M(s,u)\,du$ and let $\Delta L$ denote the difference across the endpoints of B. Then
$$
 |D|\le tm,\qquad |D_s-\Delta L|\le Ctm,\qquad
 {\rm Lip}_s(\Delta L)\le Ct^\alpha .
$$
Average the middle estimate over a one-sided interval of length $\sqrt m\,t^{(1-\alpha)/2}$ in I. Using the first and last bounds gives
$$
 |\Delta L|+|D_s|\le C\sqrt m\,t^{(1+\alpha)/2}.                \tag{2}
$$
This applies also to any shorter time interval.

Take any $s_0\in I$. Set $\delta=\sqrt m\,t^{1/2-\alpha/6}$. In a one-sided s interval of length $\delta$ from $s_0$, choose two points separated by at least $\delta/4$ with $|L|\ge c\delta$ throughout B. Indeed at the first time in B, if $|L(s_0)|$ is bounded away from zero this holds on the entire short interval. Otherwise $|L_s|$ is uniformly bounded below with one sign. Among four equally spaced points including the ends at most one can fail $|L|\ge 2c\delta$ for sufficiently small uniform c. The time drift from (2) is at most $C\delta t^{2\alpha/3}$. This proves the choice after decreasing T.

Let b be the interval between the two chosen points and $A(u)$ the spatial average of M over b. At its ends $|N|\le C m^2/\delta$. Integrating (1) in s gives
$$
 {\rm osc}_B A\le Ct(m+m^2/\delta^2)\le C m t^{\alpha/3}.
$$
Also $D(s_0)/t$ differs from the B-average of A by at most $C\delta\sqrt m\,t^{(\alpha-1)/2}=C m t^{\alpha/3}$ by (2). The same comparison holds for either half of B, using the **same b** and (2) for that half.

Thus the time averages of $M(s_0,\cdot)$ on B and on either half differ by at most $C m t^{\alpha/3}$. On the entire $[0,T]$ the initial spatial average is zero, so its time average at $s_0$ is bounded by $C m T^{\alpha/3}$ as well. Bisect toward an arbitrary time and sum the geometric series. Continuity gives $m\le C_\alpha m T^{\alpha/3}$, impossible for positive m when T is sufficiently small.

## Continuing the extrusion

Now $M=N=0$ everywhere on this small rectangle in every phase. All normals are constant along the flow, and the common vector V is parallel since the reference normal keeps zero y component. Hence $dF_p(V)$ is identically $e_y$. All realizations translate their original curves by $u e_y$, retaining the initial L and its s derivative. At any finite supremum of the times of extrusion the same identities hold on the whole compact top edge. Repeat the small-rectangle argument there, using finite-time bounds in the same flow chart. Arbitrarily long translations contradict compactness.

## Application with no uniform higher norm assumed

In R1997 take the short arm at small $q>0$. At zero $P=\pi/2$ while $j=\beta<\pi/2$. Hence for a small fixed $\delta_0>0$ and $q\in[\delta_0,2\delta_0]$ one has $r=P+q>j$ with a uniform gap larger than $4\delta_0$. Keep these two turns at unit radius and the terminal straight at a fixed length $l_0\ll\delta_0$. Before smoothing the last positive and negative unit turns meet at
$$
 s_*(q)=6.14-l_0-q .
$$
This position is independent of both shooting controls. Convolve the angle with a smooth even nonnegative unit-mass kernel supported on $[-\epsilon,\epsilon]$, positive in its interior, $\epsilon\ll l_0$. In a neighborhood of the swept interval the derivative of the angle changes from $+1$ to $-1$ at this moving station, with one simple zero there. The straight and the other angle breaks stay outside the neighborhood. These are permitted smoothing choices in R1997, including the separate modification of a turning radius away from this time interval. Rotate the frame to put the short arm in the xz plane. The material transverse strip is an actual extrusion, so the initial M and N vanish. In any smaller nondegenerate phase subinterval choose an arclength interval strictly between the two new extreme stations. The two requirements hold there.

Even if the higher norm and exponent are allowed to depend on q, the phase interval is a countable union of sets with exponent $1/n$ and $C^{3,1/n}$ norm at most n in fixed charts, enlarging n as needed. Each set is closed under strong $C^2$ convergence by compactness of the higher derivatives and preservation of the bounds. Baire gives a nondegenerate subinterval with the required uniform bounds. The proof applies on that subinterval. Thus the exact travelling reversal, even on just these short pieces, prevents a common metric in this regularity class. Changing the reversal or the material arm prescription is a distinct problem.
