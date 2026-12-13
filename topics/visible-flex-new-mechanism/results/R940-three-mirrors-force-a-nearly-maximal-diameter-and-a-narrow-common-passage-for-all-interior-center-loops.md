# Three mirrors force a nearly maximal diameter and a narrow common passage for all interior center loops

**Proved.** Use the hypotheses and notation of the [dihedral torus bound](R940-at-most-three-dihedral-mirrors-on-a-thick-torus-with-orthogonal-unit-longitudes.md). Normalize the rolling radius to one, so the diameter $D$ is at most ten. For the remaining three-mirror case $n=3$ one necessarily has
$$
              D>9.99059,\qquad 5.04249<L\le5\pi/3.                   \tag{1}
$$
Here $2nL$ is the length of every marked longitude. In each of the six spatial sectors, let $b$ be the horizontal unit vector along the bisector. Every loop of interior unit ball centers winding nontrivially around the axis meets
$$
                             c\cdot b>3.9952955 .                    \tag{2}
$$
The whole part of the center set satisfying (2) has transverse diameter less than $.389$ after projection perpendicular to $b$.

On the corresponding midpoint meridian there is an outward contact normal $N$ with
$$
                            -N\cdot b>.9949 .                       \tag{3}
$$
This test uses the unit orthogonal longitude structure. The meridian speed $J$ can vary in both coordinates. It does not exclude all three-mirror examples.

## 1. Two estimates for the same sector

Call the walls of one sector $P_0,P_1$ and take $\delta=\pi/3$. The parameter rectangle $0<x<L$ maps inside the open sector, with endpoints on its two walls, after choosing the starting half-plane. Indeed the fixed sets of all the reflections are precisely the marked meridians $x=jL$, by injectivity. Starting on one half of $P_0$, going to $P_1$ without crossing another wall selects the adjacent sector uniquely. The $2\delta$ rotation and the reflections then give all six sectors.

Use $\nu_i$ for the two inward unit wall normals and $h_i(p)=p\cdot\nu_i$. Thus
$$
            \nu_0+\nu_1=b,\qquad \nu_0\cdot\nu_1=-1/2 .
$$
The plane perpendicular to $b$ through the axis is also a mirror. Every interior unit center $c$ has $c\cdot b\le4$ by comparing its ball to its reflection. In fact for any two centers $c,c'$ with positive $b$ components one has
$$
 \big((c+c')\cdot b\big)^2+|\operatorname{pr}_{b^\perp}(c-c')|^2\le64. \tag{4}
$$
This gives the transverse diameter assertion of (2).

The supporting height $H=\max_S p\cdot b$ satisfies
$$
                              L\ge H+\pi/3-1.                       \tag{5}
$$
A supporting point can be chosen in this sector by reflection into it. Explicitly, reflecting any point with a negative $h_i$ in that wall strictly increases its $b$ component, and a supporting point cannot be on either wall since its normal $b$ would have to be tangent to that plane. Travel from the supporting point on its longitude in each direction to the corresponding wall. The terminal tangent is $-\nu_i$ by mirror symmetry, and the initial tangent makes angle at least $\pi/6$ with that direction since it is perpendicular to $b$. Hence the length of this portion is at least $\pi/6$. Its loss of projection onto $-\nu_i$ is at least $\pi/6-1/2$ by the unit turning bound. Add the two projections and losses to get (5).

We will use $L>\pi$. In the notation of the previous proof, if $A<2$ then (5) of that proof applies, but even at the endpoint $A=2$ its right side $\pi$ is smaller than $3\sin(\pi/3)+\pi/3$, and the difference gets worse at smaller $A$. Thus $A\ge2$ and (4) of the previous proof gives $L>\pi$.

## 2. Sweeping from any interior center loop to the exterior offset

Take any $x$ with $m=\min(x,L-x)\ge\pi/2$. At all points $p$ of its meridian $M_x$ both $h_i(p)\ge1$, since the intrinsic distance to the reflected point is at least $\pi$ and the short-chord comparison applies. We claim that for every loop of interior unit centers winding nontrivially about the axis, there are a center $c$ on that loop and $p\in M_x$ with
$$
          d=p+N(p),\qquad c=d+t b,\quad t\ge2,\qquad y=d\cdot b\le2.
                                                                      \tag{6}
$$
Such loops exist by moving a longitude along the inward normal through unit distance.

For each center in each open sector, move horizontally along the negative sector bisector to its first wall, then along that wall to the axis at the same height. On walls take a stationary first step. These paths depend continuously on the center, using two equal parameter intervals with linear interpolation on each. The two possible first wall hits agree if reached simultaneously on the axis. The signed distance to $S$ along the resulting parameter cylinder starts at most $-1$ and ends at least $1$. Indeed a point on the axis cannot have distance less than one since its unique nearest point would be fixed by the rotation.

For each $0<\lambda<1$ the level of signed distance $\lambda$ projects to meet $M_x$. To see this, approximate the signed distance on the parameter cylinder by piecewise linear functions with the two strict endpoint inequalities relative to $\lambda$ and with no vertices on the level. Some level polygon has nonzero degree around the parameter cylinder as in the preceding proof. Its spatial image winds nontrivially about the axis, by homotopy back to the initial center loop before the paths hit the axis. For sufficiently accurate approximation its nearest projection to $S$ has the same winding, since the joining segments have length less than one and the axis has distance at least one. A loop on $S$ with that winding must meet $M_x$. Take a limit of the meeting parameters to obtain the assertion at the exact level.

The meeting location is $p+\lambda N(p)$ for some $p\in M_x$. It lies strictly inside the specified sector because $h_i(p)\ge1$. Thus it is on the first step of the sweep in that sector. Passing to a limit as $\lambda$ tends to one gives (6) by compactness and separation of opposite centers. In particular (5) and the entire interior unit ball at $c$ give
$$
                           L\ge y+2+\pi/3 .                         \tag{7}
$$

## 3. Mirror clearance improves along a descending geodesic

Write $U=-N(p)$, $z_i=U\cdot\nu_i$, $E=m-\pi/2$ and
$$
 w=(\pi/3-E)_+,\qquad
 f(z)=2\cos\big((\arccos|z|-E)_+/2\big)-|z|-z .
$$
For both walls,
$$
                   h_i(d)\ge f(z_i),\qquad
                   y\ge f(z_0)+f(z_1).                             \tag{8}
$$
Indeed take the unit geodesic starting at $p$ along the steepest surface descent of $h_i$, choosing any direction when the gradient vanishes. Put $\alpha=\arccos|z_i|$. Its initial downward speed is $\sin\alpha$. Up to time $t\le\alpha$ its displacement in the downward direction is at least $\cos(\alpha-t)-\cos\alpha$ by the turning bound. Throughout, the intrinsic distance to the reflected partner is at least $2(m-t)$. Thus the height is at least $\sin(\min(m-t,\pi/2))$ by short-chord comparison and continuity. Use $t=\alpha$ if $\alpha\le E$, and $t=(\alpha+E)/2$ otherwise. Subtracting $z_i$ from the resulting lower bound on $h_i(p)$ proves (8).

We next prove
$$
                              y\ge 2-w^2/2 .                        \tag{9}
$$
If both $z_i$ are nonpositive then the sum in (8) is at least $2\sqrt2$. If $z_0\ge0\ge z_1$, put $\sigma=\arccos z_0$. The two wall normals make angle $2\pi/3$, so $-z_1\ge\cos(\pi/3+\sigma)$. Using $2\cos(v/2)\ge2-v^2/4$ gives
$$
   f(z_0)\ge 2-2\cos\sigma-\sigma^2/4\ge .56\sigma^2,\qquad
   f(z_1)\ge 2-(\sigma+w)^2/4 .
$$
Here $2(1-\cos\sigma)\ge8\sigma^2/\pi^2$ on $[0,\pi/2]$. Adding and using $.31\sigma^2-.5\sigma w+.25w^2\ge0$ suffices. Interchanging the walls gives the other mixed case.

When both $z_i$ are positive, let $r$ be the length of the horizontal projection of $U$ and $a$ its signed angular departure from $b$, so $|a|\le\pi/6$ and
$$
                             z_i=r\cos(\pi/3\pm a).
$$
On $0<z<1$ the function $f$ has derivative at most $-1.29$. In fact writing $\alpha=\arccos z$, the positive correction to $-2$ is bounded by $\sin(\alpha/2)/\sin\alpha\le1/\sqrt2$. First set $r=1$, then restore the loss from $r<1$ to obtain
$$
\begin{aligned}
 y&\ge4-2\cos a-\tfrac14\big((w+a)^2+(w-a)^2\big)
                         +1.29(1-r)\cos a\\
  &\ge 2-w^2/2+.47a^2+1.29(1-r)\cos a .                             \tag{10}
\end{aligned}
$$
The last step uses $2(1-\cos a)\ge a^2-a^4/12$. This proves (9).

## 4. Narrowing the dimensions and selecting the normal

At $x=L/2$ the number $w$ equals $(5\pi/6-L/2)_+$. Combining (7) and (9) yields
$$
             w\le2\pi/3-2+w^2/4,\qquad w<.097 ,
$$
where the last inequality uses $0\le w\le\pi/3$. Thus $y>1.9952955$, proving (2) by (6), the lower length bound by (7), and the diameter bound by comparing with the reflected ball in (4).

The mixed sign case is now impossible. Indeed the mixed case estimates in Section 3 and $y\le2$ imply $.31\sigma^2\le.5\sigma w+.25w^2$, hence $\sigma<.20$. We get
$$
                h_0(d)\le(\sigma+w)^2/4<.023,\qquad
                U\cdot b\ge\cos(\pi/3+\sigma)>.316 .
$$
The segment from $d$ to $c$ meets $S$ at some $q=d+v b$ with $1\le v\le t-1<1.005$, since the two unit balls are on opposite sides. Then $h_0(q)<.526$ and
$$
                |q-p|^2=1+v^2-2v\, U\cdot b<1.174^2 .
$$
Consequently the intrinsic distance from $p$ to $q$ is less than $1.26$. The reflected partner of $q$ has intrinsic distance from $q$ at least $L-2(1.26)>2.52$, requiring $h_0(q)\ge\sin(1.26)>.95$. This contradiction excludes both mixed cases. By (10),
$$
          .94(1-U\cdot b)\le .47a^2+1.29(1-r)\cos a
                          \le w^2/2<.004705 .
$$
This gives (3).

Finally if $L>5\pi/3$, take any $x$ in the nontrivial interval $[5\pi/6,L-5\pi/6]$. Here $w=0$, and each preceding argument applies unchanged, with $2m$ replacing $L$ in the short-chord test for $q$. Hence $U=b$, $y=2$, $t=2$ and $c\cdot b=4$. By (4) every such $c$ is the very same point. So $p=c-b$ belongs to every one of these disjoint meridians, a contradiction. This proves (1).

For the decimal comparisons it suffices to use $3.14159<\pi<3.14160$ and the alternating Taylor bounds through degrees $11,12$ on $[0,1.5]$, testing inverse sines by monotonicity.
