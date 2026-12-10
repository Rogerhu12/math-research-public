# A long common length is needed on the alternating helices

Consider a realization with the [two spatial mirrors and regular upper pole](./R940-a-literal-closed-helical-sphere-with-independent-meridional-speed-and-circumference-and-an-exact-finite-mode-seam-correction.md), with exact invariant diagonal metric, reach at least $.290$, and upper pole height $H\in[.53,.80]$. For sufficiently small smoothing on the [limiting helical branch](./R940-four-alternating-helices-give-a-smooth-space-waist-with-an-exact-flat-screw-strip-and-a-large-four-mark-displacement.md) the meridian length from the **middle waist** to the pole must exceed $2.29$. This is a restriction on the actual length including the half-strip. It does not require an upper bound on the metric coordinate speed and does not exclude longer lids.

Use the two meridians through the axes. They are plane curves by the mirrors and have equal lengths by the metric. They are geodesics by reflection or by the diagonal metric, hence have curvature bounded by $1/r$ for $r=.290$. Their final tangents at the pole point horizontally inwards, as follows either from the pole chart or from the first arrival at the axis in the corresponding half-plane. Their initial directions are $V$ at the waist. In the limit the high meridian starts horizontally inward and the low one horizontally outward. Both start at horizontal radius one.

## The low meridian

For its arclength parameter let $\theta$ be the angle to horizontal inward in $[0,\pi]$. This is $1/r$-Lipschitz. If the initial angle is $\theta_0$ and the initial radius $a_0$, then
$$
 L-a_0=\int_0^L(1-\cos\theta)\,ds\ge r(\theta_0-\sin\theta_0),
$$
by integrating the absolute derivative of $\theta-\sin\theta$. Thus $L>1.90$ for sufficiently small smoothing, since $1+\pi r>1.91$.

## The high meridian

For any unit speed plane curve of length $l$ and curvature bounded by $1/r$, with the same initial and final tangent, its chord $D$ satisfies
$$
 D\ge 4r\sin(l/(4r))\qquad(0\le l<2\pi r)
$$
and the same bound holds up to $4\pi r$ **when the lifted tangent angle has zero net change**. In fact for zero net change translate the interval of angles to $[-A,A]$. Each intermediate angle is traversed at least twice. Equivalently, integrate a nonnegative continuous weight in the angular variable from a minimum to a maximum along either of the two arcs on the parameter circle. The speed bound implies each time integral dominates $r$ times the angular integral. Thus $4rA\le l$. Use weight $\cos\theta-\cos A$ and project the chord onto the middle direction. This gives
$$
 D\ge4r\sin A+(l-4rA)\cos A\ge4r\sin(l/(4r)).
$$
The last expression is the minimum since differentiation in $A$ gives $-(l-4rA)\sin A$. For $l<2\pi r$ nonzero net change is impossible.

For the actual high meridian the net change needs attention. Append a circular arc of radius $r$ turning by the small initial angle. This gives equal end tangent directions, with length increment and chord change bounded by $r$ times that angle in absolute value. If $L\le2.29$, for small enough smoothing we would have $1.90<l<2.30$. The limiting maximum chord is
$$
 \sqrt{1+(.80-\sqrt2/\pi)^2}<1.060.
$$
If the appended curve has zero net turn, the lower bound on that length interval is greater than $1.062$ (the sine is decreasing there). If its net turn is nonzero, project along its chord and integrate $1-\cos\theta$ using angle relative to that direction. At least one full angular period is covered, so
$$
 l-D\ge 2\pi r,\qquad D\le 2.30-2\pi r<.48.
$$
But its chord is at least the initial radius minus the appended arc length and thus exceeds $.99$ for sufficiently small smoothing. Both cases are impossible.

The estimate concerns exact meridians of a realized invariant metric. It cannot be applied directly to an arbitrary approximate metric by assuming the physical lengths are still identical. The two mirror paths remain plane geodesics of the induced metric for an exactly symmetric embedding, so for a prescribed relative tensor tolerance the two lengths may instead be compared using the square roots of the two metric bounds.
