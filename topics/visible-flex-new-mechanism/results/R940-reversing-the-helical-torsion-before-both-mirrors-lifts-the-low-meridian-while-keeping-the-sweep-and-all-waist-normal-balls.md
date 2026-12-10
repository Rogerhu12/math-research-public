# Reverse the torsion before both mirrors

There are closed space waists with a flat screw strip as in [the four-arc construction](./R940-four-alternating-helices-give-a-smooth-space-waist-with-an-exact-flat-screw-strip-and-a-large-four-mark-displacement.md), now with both mirror meridians starting **upwards**, $V_z>.687$. A shift of $1.354$ gives four labels with alternating height and an opposite image height, $2h>.801$. In particular, for axial pole half-separation $H>.46$ the same labels and poles force maximum material residual above $.801$ under either component of $O(3)$. The strip has empty surface-normal balls of radius $.270$ against all its own points. The increased tilt changes the lower mirror length cost in the [chord argument](./R940-the-two-tilted-axis-meridians-force-the-long-branch-of-the-chord-bound-for-an-alternating-helix.md) to less than $1.57$. This last assertion is an upper bound on the **necessary lower bound** $a_0+r(\theta_0-\sin\theta_0)$, not a constructed meridian.

## A finite rotation at the end of the helix

Use the same diagonal frame $T_0=\cos\beta\,v-\sin\beta\,k,\ N_0=u,\ V_0=\sin\beta\,v+\cos\beta\,k$. In backwards length $t=-s$, first take
$$
 0\le t\le .72,\qquad
 c=1.30/\sqrt{1+\lambda^2},\qquad m=-\lambda c.
$$
For $.72<t\le1$ take $c_1=2.10,m_1=1.26$. All computations in the next paragraph apply to the limiting discontinuous curvature and torsion **before** rounding.

Starting with any frame $T,N,V$, let $w=\sqrt{c^2+m^2},\ p=\sin(wl)/w,\ q=(1-\cos(wl))/w^2,\ g=(l-p)/w^2$. For backwards length $l$ with constant data the new frame is obtained by left multiplication by
$$
 \begin{pmatrix}
 1-c^2q&cp&-cmq\\-cp&\cos(wl)&-mp\\-cmq&mp&1-m^2q
 \end{pmatrix}.
$$
The position decreases by $(l-c^2g)T+cqN-cmgV$. These formulas follow by differentiation with the initial values at zero. Denote the accumulated positive integral of the tangent by $I$, expressed in the initial frame. Write the final tangent as $(A,B,F)$ in that basis. Closure on the first axis requires
$$
 B=1/\sqrt2,\qquad \cos\beta=\sqrt2 A,\qquad \sin\beta=\sqrt2 F.
$$
This gives the spatial tangent $(0,1,0)$. Translate the diagonal point to $D u$ where $D=I_2(1)+I_1(1)\cos\beta+I_3(1)\sin\beta$. The axis point then has second horizontal coordinate zero. Continue by the usual diagonal reversal and vertical-plane reflections.

Write $(a,b,f)$ for the first row of the second rotation. Then
$$
 B=(a-\lambda f)\sin(.936)/\sqrt{1+\lambda^2}+b\cos(.936).
$$
On $[1.888744,1.888745]$ its derivative has the sign of $-f-a\lambda<0$. Indeed $q_1\le .28^2/2$ implies $a>.82$ and $|f|<.11$. At the two endpoints $B-1/\sqrt2$ is respectively in $(0,10^{-6})$ and $(-10^{-6},0)$. This fixes a unique simple root there.

## Bounds for the limit

The [integer interval calculation](../scripts/r940_certify_the_alternating_turning_helix_frame_with_integer_outward_intervals_and_a_continuous_between_grid_estimate.mjs) verifies the signs and the following enclosures. Run it with Node, with no inputs. All endpoints use units $10^{-16}$. Products and reciprocal operations round outside by integer floors and ceilings, square roots use integer bisection. The two nonnegative arguments of sine and cosine are below one, so the truncated series through degrees 23 and 24 require at most $1/25!$ extra, covered by one unit. The exact root lies in the single input interval above. At $t=.677$ the positive height belongs to $(.400770,.400774)$, horizontal radius to $(1.082827,1.082834)$ and the derivative of half the squared position norm with respect to $t$ exceeds $.1$. The initial mirror tangent of the upper meridian has vertical coordinate in $(.687,.689)$, the mirror abscissa in $(1.100,1.102)$ and its height in $(.484,.487)$. The vertical coordinate of its normal is in $(.725,.727)$.

The following inequalities are at $t=j/100$, $0\le j\le100$, for $X=\gamma(-t)$, horizontal projection denoted by subscript $h$, $T$ taken in increasing $s$.
$$
 1.074<|X_h|<1.103,\quad |X|<1.206,\quad X\cdot N>.783,\quad
 \det(X_h,T_h)>.816,\qquad |X-.27N|+.27<1.275.
$$
Both norms of position are 1-Lipschitz. The derivative of the determinant has absolute value at most $1.211\cdot 2.1$, that of support at most $1.211\cdot 2.46$, and the last norm has Lipschitz constant at most $1+.27\cdot 2.46$. These estimates use the unit-speed frame equations on the two pieces. The half grid width $.005$ gives positive support, horizontal radius in $(1.069,1.108)$, projected angular speed above $.65$, and $|X-.27N|+.27<1.284$. The projection makes one turn. Indeed it moves from the diagonal to the prescribed axis with positive angular speed in increasing $s$ and absolute angular travel less than one radian on the half-arc.

## Rounding and contact

Join the two constant pairs by a smooth convex combination centered at $.72$ with total width $\eta$. Decrease $m$ smoothly to zero in the last $\eta$ at the mirror, keeping $c$ constant there. Use cutoff profiles constant near the ends. The fundamental matrices over these rescaled transition intervals depend smoothly on $\eta,\lambda$, even at zero, by the linear differential equation. They are independent of the initial frame orientation. Hence the simple root and the choice of $\beta$ persist. Near the mirror the curve is circular and reflection is smooth. On all transitions
$$
 c+m^2/c\le\max(c_{\rm helix}+m_{\rm helix}^2/c_{\rm helix},2.1+1.26^2/2.1)<2.86
$$
for small enough $\eta$, by convexity and the interval upper bound $2.8$ on the first entry before smoothing. Take the flat strip with $p=m/c$ in the material formula and half-width at most $\eta^2$. Its curvature is eventually below $2.90$, since $\eta^2\max|p'|\to0$.

The [two-sided contact proof](./R940-uniform-rolling-at-radius-point-four-on-the-whole-two-sided-alternating-screw-strip-including-the-axis-transitions.md) applies with different constants. On the limit waist for shorter lengths at most one both chord inequalities hold with curvature bound $2.10$, since the tangent is absolutely continuous. The normal quotient is at most $2.10/(1-2.10^2/12)<3.33$. For larger shorter lengths the chord is at least $2\cdot1.069\sin(.65/2)>.68$ by the projected angular speed. For strip point pairs coalescing in the limit the straight material segment gives limiting upper quotient at most $2.90$. Thus all strip quotients are eventually below $3.5<1/.270$. The axis distance also remains above one.

The angle of the low mirror relative to inward is $\pi-\arcsin(V_z)$, since the horizontal direction there is outward by reflection and the sign at the high axis. The above estimates give the stated cost at $r=.270$. The mark and radius estimates yield $h\sqrt{1+2h^2/|X_h|^2}<.46$, so the [full alignment argument](./R940-the-second-volume-moment-separates-the-two-images-of-a-swept-screw-patch-without-a-rigidity-assumption-on-either-lid.md) applies. The derivative of the squared norm at $.677$ ensures that a slight offset of the bump separates the two images by the same volume argument. The fixed open helical interval survives since $.677<.72$. Thus a symmetric invariant-metric closure with $D_0<2.65$, reach above $.270$ and the stated poles would suffice. The proof gives a regular strip for sufficiently small widths and leaves the actual caps open.
