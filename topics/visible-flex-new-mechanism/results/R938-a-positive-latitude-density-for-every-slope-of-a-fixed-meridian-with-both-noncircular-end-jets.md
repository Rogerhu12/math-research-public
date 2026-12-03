# A positive latitude density for all slopes of a single meridian

**已证明（条件构造）。**

Consider a genuine cylindrical waist of radius parameter $p_0$ (its circumference is $2\pi p_0$). The waist need not be circular. At its top the outward horizontal normal has longitude $\alpha$ and the material angle is $u_0(\alpha)$. Suppose this is a smooth increasing lift of degree one. At the other end take one of the full noncircular spindle caps [with the same round metric](R938-three-genuinely-different-spatial-polar-caps-on-one-round-metric-and-their-complete-receiving-traces.md). The boundary normal has height $b(\alpha)\in(0,1)$, material angle $u_B(\alpha)$, and $\langle b\rangle=v_B\in(0,1)$. Brackets denote uniform longitude average. Use the same two mirrors, the zero angle on a mirror and the same orientation as in the spindle construction. These data respect each mirror, and $u-\alpha$ is an odd primitive. Write $\sigma(\alpha)=(\partial_s u)_{B,\alpha}$ for the cap's actual derivative at fixed normal longitude, with $s$ increasing toward the pole.

Fix one meridian $p>0$ on the compact bridge, put $v=-p'$, and assume $|v|<1$, $v(0)=v'(0)=0$, $v(B)=v_B$, $v'(B)>0$. For the cap used here $v'(B)=p(B)/S^2>0$. Piecewise smooth $p$ is sufficient when $v,v'$ are continuous, and the endpoint traces refer to the corresponding one-sided jets. A smooth $p$ gives correspondingly smooth fields. There is **no monotonicity assumption on $v$**. For every such $p$, and for the entire compact spindle/waist family whenever these hypotheses hold uniformly, the following map simultaneously realizes the true angular data at both ends:

$$
u_\alpha=j>0,\qquad -1<Y<1,\qquad Y_s=v'j.
\tag{1}
$$

At the ends $u=u_0,u_B$, $u_s=0,\sigma$ and $Y=0,b$ respectively. This gives the *latitude and longitude of the normal*, along with end frame alignment as below. The spatial position seam and the torsion equation are additional equations.

## A density with three pointwise integrals

Introduce an independent scalar $w\in[-1,1]$. At $w=-1,0,v_B,1$ prescribe heights $-1,0,b,1$. Hence the desired integrals on the three consecutive intervals, as functions of $\alpha$, are
$$
q_1=1,\qquad q_2=b,\qquad q_3=1-b .
$$
Each $q_i$ is positive, and its angular mean is the length of its interval. We construct a density $a(w,\alpha)>0$ of angular mean one with exactly these three integrals for all $\alpha$. Its values at the four nodes are
$$
1,\quad u'_0(\alpha),\quad u'_B(\alpha),\quad1 .
$$
Its $w$ derivatives at the nodes are $0,0,\sigma'(\alpha)/v'(B),0$. The prescribed values have mean one, and the slopes have mean zero. The derivatives written with a prime on $u_0,u_B,\sigma$ are longitude derivatives.

Here is an explicit construction, using a single fixed collar half-width $\eta>0$ in $w$. On an interval $[l,r]$ denote the prescribed values and slopes by $a_l,d_l,a_r,d_r$. Set $\chi(z)=1-10z^3+15z^4-6z^5$ on $[0,1]$, extended by one to the left and zero to the right. It has $\int_0^1\chi=1/2$ and $\int_0^1z\chi=1/7$. Set $\chi_l=\chi((w-l)/\eta)$ and $\chi_r=\chi((r-w)/\eta)$. Use
$$
\begin{aligned}
C(\alpha)&=\frac{q-\eta(a_l+a_r)/2-\eta^2(d_l-d_r)/7}{r-l-\eta},\\
a(w,\alpha)&=\chi_l[a_l+(w-l)d_l]
 +\chi_r[a_r+(w-r)d_r]+(1-\chi_l-\chi_r)\,C(\alpha).
\end{aligned}
\tag{2}
$$
Take $\eta$ less than half the shortest interval. If $Q$ and $A$ are the minima of the $q_i$ and the four endpoint densities, $M=\max a_i$ and $G=\max |d_i|$, it suffices also to impose
$$
\eta G<A/2,\qquad \eta M+2\eta^2G/7<Q/2.
\tag{3}
$$
All minima are strictly positive on the compact angle/phase set, including the true hairpin: its positive curvature can be very small without being zero and the lifts are smooth. In particular this is a positive **fixed** width, with no change when an angular grid is refined. Formula (2) is a convex combination of three positive values and has exactly the prescribed integral. Its angular mean is identically one by the mean identities. Its value, first and second $w$ derivatives agree at every node on the two sides (the second derivative is zero there), and at each inner cutoff. A compact smooth switching function with the corresponding two scalar moments gives the smooth variant. Equivalently choose cutoffs constant in a neighborhood of each end when arbitrarily many derivatives must match the affine jets.

Define
$$
y(w,\alpha)=\int_0^w a(z,\alpha)\,dz,\qquad
j(s,\alpha)=a(v(s),\alpha),\quad Y(s,\alpha)=y(v(s),\alpha).
$$
Strict increase in $w$ between $y(-1)=-1$ and $y(1)=1$ gives (1), even when $v$ visits the same value several times. More quantitatively, if $a\ge m>0$ then $1-|Y|\ge m(1-|v|)$. Let $A=\partial_\alpha^{-1}(j-1)$ and $P=\partial_\alpha^{-1}(Y-v)$, using the mirror-odd periodic primitives. Then $u=\alpha+A$, $P_s=v'A$ and the end conditions on $u_s$ follow by taking this same primitive of $v'a_w$. In particular all **angular** derivatives of the two specified end maps are retained. End $Y_s$ is the physical cap value $v'j_B$ by the genuine cap Gauss equation.

In the normal frame write $r=\sqrt{1-Y^2}$, $\phi=vA-P$, $N=r e_r+Y e_z$, $b_0=-Y e_r+r e_z$, $e=\cos\phi\,e_\alpha+\sin\phi\, b_0$, $f=-\sin\phi\,e_\alpha+\cos\phi\,b_0$. At the waist these are its original frame; at the far side the same $A,P,v$ give the genuine spindle frame by the original spindle equations. This construction does not insert a new isometry of the disk or change its physical scale. An overall disk translation is still free. In particular moving its height preserves every angular endpoint condition in this section.

## Free radial variations and a single aligned physical height

For an unrestricted smooth correction use mirror-odd $D(s,\alpha)$ vanishing, with $D_s$, at both ends and satisfying $\int_0^B v'D\,ds=0$ at every angle. Its contribution to $A$ is $D$, to $P$ is $\int_0^s v'D$, to $j$ is $D_\alpha$ and to $Y$ is $\int_0^s v'D_\alpha$. These fields permit different values of $j$ on two visits to the same slope. For an arbitrary compactly supported test $D_0$, impose the zero moment by subtracting a single compact radial profile $h$ times $\int v'D_0/\int v'h$. Support $h$ in an interval on which $v'$ has a fixed nonzero sign. No angular inversion is required for this removal.

Let $m>0$ and $b_*>0$ be true lower margins for $j$ and $1-|Y|$ of the base on the physical bridge. The convex ray preserves both signs for the entire domain when its length $\lambda$ is less than
$$
\min\!\left(
 \frac{m}{\|(D_0^{\rm corr})_\alpha\|_\infty},
 \frac{b_*}{\|\int_0^s v'(D_0^{\rm corr})_\alpha\,dt\|_\infty}
\right).
$$
A zero denominator gives no restriction. The supremum may be conservatively bounded by coefficient sums and scalar integrals, or checked adaptively with outward intervals. With exact margins a strict finite step is always available. This safe retraction is optional. In a constrained solve the feasible set in these variables is convex; all $j,Y$ inequalities are affine and both end jets and the Gauss transport identity remain exact. Nothing in this argument controls derivatives of $D$ used in the torsion equation.

For a proposed field define, at fixed $\alpha$, $V=f+pA_s e$ and $X_\sharp=X_{\rm waist}+\int_0^B V\,ds$. The $z$ translation of the complete spindle is a single free scalar $H$. With angular probability weight $d\mu$ fixed and positive, minimize the squared **actual whole-rim position** defect to the translated reference rim $X_B^0+H e_z$ under $H_-\le H\le H_+$. Its exact solution is
$$
H=\operatorname{clip}_{[H_-,H_+]}\int(X_\sharp-X_B^0)\cdot e_z\,d\mu .
\tag{4}
$$
Thus the two horizontal components and the nonconstant vertical component cannot be hidden in a pose. For the reflected initial body the known waist and two poles require $H_+\le 5/\kappa_0$ when the thickness target is imposed, with $\kappa_0=(\pi/2-.50375)/.2725$. A stricter cap may be selected to leave clearance. With $D$ defined from the initial diameter, this argument by itself bounds the initial height; extending the same design restriction to other phases is an explicit optional choice. If the waist is translated, heights in this statement are measured from its reflection plane.

One must still solve the remaining scalar torsion
$$
\mathcal T=p\big(r\cos\phi+(Y_\alpha/r)\sin\phi\big)A_s
 -p j^2 v'\sin\phi/r-r\sin\phi+(Y_\alpha/r)\cos\phi
$$
and verify $X_\sharp=X_B^0+H e_z$ in the full circle, along with the required thickness and the full time family. Under (1) the frame and the physical integral use ordinary real square roots and an increasing material angle at every point. Hence a failure of those remaining equations can now be measured in their own variables throughout the domain. The previously returned Gauss seeds all left this domain, and their fallback closed positions did not pass the physical tests. The [official three-state return](../notes/R938-actual-three-spindle-caps-on-one-meridian-and-the-returned-closed-Cartesian-maps.md) supplies one fixed $p$ via its frozen controls; imposing (1) and (4) on it is a new calculation.
