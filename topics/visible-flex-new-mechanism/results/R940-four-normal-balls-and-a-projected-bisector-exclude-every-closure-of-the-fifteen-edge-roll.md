# Four normal balls exclude every closure of the actual fifteen-edge roll

The [fifteen-edge marked disk](./R940-four-negative-curvature-departures-and-one-entire-common-collar-of-the-changing-fifteen-edge-roll.md) with entries 2 and 7 changed admits a common metric on an open collar all around it. There are [closed geometric completions](../computations/20261210-nonradial-rounded-material-polygon-with-a-whole-moving-straight-rim.json) with favorable thickness and both large marked displacements. The remaining common metric question for this input has a negative answer even if the exterior is replaced entirely.

**For a compact connected closed embedded surface respecting the four indicated roll labels and normal data below, with reach at least $.1D_0$ at the initial and middle times, any common relative Gram error must exceed $.22$.** The middle labels use only phase $.43$ and the chord at phase zero. The other two labels give the initial scale. No restriction on the complementary shape, genus, interpolation of the remaining times or choice of common tensor is used. The localizations off the relevant labels, including the small left plane bump and the extra ports, can be retained or changed. In particular allowing [axial tilt](./R940-the-middle-return-must-use-axial-tilt-even-if-all-planar-overhangs-are-allowed.md) cannot fix the contradiction.

## A path test crossing the usual $2R$ chord threshold

Let $S$ be a compact connected closed $C^2$ embedded surface with reach greater than $R$. Take two different points $A,B$ and either unit normal at each. Set $M=(A+B)/2$, $d=|A-B|$. Suppose a point $P$ satisfies the four strict inequalities
$$
 |P-A\pm R N_A|<2R,\qquad |P-B\pm R N_B|<2R.
$$
Write $h$ for the distance of $P$ to the **line** $AB$. If
$$
 L=\sqrt{d^2/4+(R+h)^2}<2R,
$$
then
$$
 \boxed{\quad d_S(A,B)\le4R\arcsin\big(L/(2R)\big).\quad}
$$
This test works in particular for some pairs with $d>2R$.

For each endpoint the two open radius-$R$ tangent balls lie on opposite sides of $S$. Every point $x$ of the segment $AP$ is within $2R$ of both of their centers by convexity. If its distance to $S$ were at least $R$, its open radius-$R$ ball would miss $S$ while meeting both open tangent balls. This contradicts separation of the two sides of the closed embedded surface. Equivalently one can use the single-valued signed side of the surface on each connected component of its complement. The same argument applies on $PB$ using the other two balls. All points of the broken line thus have unique continuous nearest projection onto $S$. The projected path joins $A$ to $B$.

Choose a projected point $Z$ on the perpendicular bisector plane. The distance to the line $AB$ along the broken line is at most $h$, and projection displaces each point by less than $R$. Since $Z$ lies in the bisector plane, $|Z-M|<R+h$. Hence both $|Z-A|$ and $|Z-B|$ are less than $L$. No length estimate for the projected path itself is required.

For completeness, any chord from $A$ of length $s<2R$ has intrinsic distance at most $2R\arcsin(s/(2R))$. The function $f(X)=|X-A|$ restricted to $S$ has tangential gradient of norm at least $\sqrt{1-f^2/(4R^2)}$ on $0<f<2R$ by the two tangent balls at $X$. Follow the unit negative gradient from the endpoint. It continues down to any positive level below $s$ by compactness and the gradient bound. The length down to zero is at most the integral from $0$ to $s$ of $(1-f^2/(4R^2))^{-1/2}$. The limit is $A$. Apply this argument from each of $A,B$ to $Z$ and add. This proves the path test.

At another time, let the corresponding material points have chord $D_*$. The length of any one material path changes by a factor at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$ for common relative error $\epsilon<1$. Thus if $U$ is the upper bound in the box,
$$
 \epsilon\ \ge\ \frac{D_*^2-U^2}{D_*^2+U^2}.
$$
Only the labels and their supplied spatial positions have to be the same ones in this comparison. The connecting paths may run anywhere on the unknown surface.

A useful refinement is to replace $R+h$ in the definition of $L$ by $\mu+h$, where
$
 \mu=\max_{X=A,B;\ \sigma=\pm1}|P-X+\sigma R N_X|-R<R .
$
Indeed if the distance of $x\in XP$ to $S$ is $\delta$, then the open ball of radius $\delta$ about $x$ cannot meet both tangent balls at $X$. Hence $\delta+R\le\max_{\sigma=\pm1}|x-X+\sigma R N_X|$ when $\delta>0$. The right side is bounded above by $R+\mu$ by convexity on the segment. The same displacement estimate trivially holds for $\delta=0$.

## Four material labels on the roll

Use exactly the planar rotations, the directrix and the [entry and angle estimates of the return band](./R940-every-return-of-the-fifteen-edge-roll-needs-reverse-curvature-and-the-middle-gap-requires-overhang-or-axial-tilt.md). The two initial labels $(2.085,-3.270),(-2.314,3.303)$ have zero axial normal component. The width of their two inner tangent balls implies $D_0\ge6.573+.2D_0$, so $.1D_0\ge.821625$. Take $R=.82$. The other labels in the original material plane are
$$
 R_{-.43}(-4.548,0),\qquad R_{-.43}(3.877,0).
$$
Here $R_{-.43}$ is the planar rotation, unrelated to the scalar radius. Their middle positions are the two ends of the middle row at $y=0$ of the cited calculation. In particular these are interior labels. They are off the optional left bump at every phase. Their initial chord exceeds $4.1100$.

At the middle time work in the $(X,Z)$ plane with origin at the second endpoint $B$. Put $a=-4.548,\ b=3.877,\ \gamma=\pi-\theta(b)/2$. Use the two orthogonal coordinate directions
$$
 (\cos\gamma,-\sin\gamma),\qquad (-\sin\gamma,-\cos\gamma).
$$
With the common directrix choice of normal the components at the first and second endpoints in this frame are
$$
 N_A=(\sin\gamma,\cos\gamma),\qquad N_B=(-\sin\gamma,\cos\gamma).
$$
The true data satisfy
$$
 A\in[1.81129,1.81181]\times[-.13030,-.12976],\qquad
 R\sin\gamma\in[.71548,.71554],\quad R\cos\gamma\in[.40054,.40060].
$$
For example the unsmoothed endpoints in the original left frame are $(.052,0)$ and $(-.94639132,1.51717799)$, with final angle $4.16231993$ within $2\cdot10^{-7}$. Use the [cell recurrence](./R940-four-negative-curvature-departures-and-one-entire-common-collar-of-the-changing-fifteen-edge-roll.md) and its $.00017$ chord perturbation. Neither endpoint angle changes on smoothing. These bounds also give $d<1.817$.

Take the literal point $P=(.898,.146)$ in this frame. Direct interval substitution gives
$$
 |P-A-RN_A|<1.635,\quad |P-A+RN_A|<.707,\quad
 |P-B-RN_B|<1.635,\quad |P-B+RN_B|<.578 .
$$
The allowed threshold is $1.64$. Also $h\le|P-M|<.212$, so $L<1.376$ and
$$
 U<3.28\arcsin(1.376/1.64)<3.266 .
$$
The last inequality follows by comparing the argument with $\sin(3.266/3.28)$ using the alternating sine series through degree 11. The initial chord therefore forces
$$
 \epsilon>\frac{4.11^2-3.266^2}{4.11^2+3.266^2}>.22 .
$$

In this calculation $d>1.815>2R$. Direct application of the short-chord inequality to the two known labels would have given no conclusion. It is the existence of the unknown bisector foot, inferred from the four balls, that turns the comparison into two valid short chords. Changing a chart outside the roll cannot evade it. A new construction can change the middle normal data, open the gap, shorten the chord at the comparison time or change the scale forced by the two initial marks. It must also preserve the independent large-amplitude and reach conditions.
