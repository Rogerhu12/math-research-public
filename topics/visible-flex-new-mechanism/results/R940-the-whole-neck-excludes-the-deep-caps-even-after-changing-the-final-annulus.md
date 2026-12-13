# The whole neck excludes the two deeply rounded caps even after changing the final annulus

**Proved.** Take the initial sphere in the [two-deep-cap construction](./R940-two-deeply-rounded-rotating-caps-with-over-two-thirds-of-the-area-and-strict-slack-in-every-end-tangent-chord-test.md), with sufficiently small smoothing and bumps as there. Keep just the prescribed final motion of the two boundary circles as marked points. Allow **any** $C^2$ embedded final sphere, with any material correspondence away from these circles. If the final reach is at least $.1D_0$, no common tensor has relative error at most one ppm on both spheres. This uses a constraint on an entire cylinder of labels. The strict slack for every individual end-tangent test in the linked result is consistent with this conclusion.

Use the initial material meridian coordinates with common longitude $\theta$. Put $d=1.145$. The initial profile retains a straight cylindrical neck $-d\le s\le d$ of radius $B\in(1.009,1.011)$, where $s$ is initial height. Indeed the unsmoothed half-length is $1.146$. The two meridian pieces from its ends to the marked circles have length less than $2.489$ each since the limiting length is less than $7.26536/2-d$. The marked positions at the final pose, up to one isometry, are
$$
        E_\pm(\theta)=a e(\theta\pm\alpha)\pm H e_3,\qquad
        e(\theta)=(\cos\theta,\sin\theta,0),
$$
with $\alpha=.91$, $a=2.453+1.002\cos(1.10)$, $H=3.15-1.002\sin(1.10)$. In particular
$$
   a\cos\alpha>1.7844,\qquad a\sin\alpha>2.2954,\qquad H>2.2569.
$$
These roundings follow for example by the alternating series to degree 12 with first omitted term. Opposite points on the untouched rounding give $D_0\ge 2.004+2\sqrt{2.453^2+3.15^2}>9.988$, since the maximizing radial direction on that arc is retained. Thus the prescribed final reach exceeds $.9988$.

Suppose there were a common tensor as stated. Every final length is then within factors $k^{\pm1}$ of its initial value for $k=1.000001001$. In the initial pose any two neck points at the same height and angular gap $2.5$ have intrinsic distance $2.5B$. In the annulus use the lower bound $B$ for the radius. Excursions into either disk cost at least the chord between their endpoints, at least $2a/\pi$ times their smaller angular gap, with $2a/\pi>B$. Equivalently the longitude map to the circle of radius $B$ is length decreasing on the annulus and can be continued along each excursion with no length increase by a shortest arc. For infinitely many excursions the same bound follows by summing the interval lengths, or by applying the argument to a minimizing curve, whose longitude on the closed annulus portions is locally Lipschitz and has the stated speed bound almost everywhere there.

Apply the [whole-circle estimate](./R940-a-quantitative-closed-circle-bound-on-the-axial-velocity-of-a-near-isometric-cylinder.md) to the final position $X$ on the initial cylinder. In the real Hilbert space with norm $\|\cdot\|_2$ for uniform probability on the circle, split $X(s)=c(s)+Y(s)$ into its constant and mean-zero parts. We have
$$
 \|Y(s)\|_2\le Bk,\quad \|Y'(s)\|_2\le.196,\quad
                   |c'(s)|^2+\|Y'(s)\|_2^2\le k^2 .
$$
The first estimate uses the angular mean-zero inequality. Denote averages of the two end values by a subscript $m$ and half upper minus lower differences by a subscript $h$. Put $z=\|Y_h\|_2$. Integration and the parallelogram law give
$$
 0\le z\le .196d<.225,\quad
 |c_h|\le\sqrt{(dk)^2-z^2},\qquad
 \|Y_m\|_2\le\sqrt{(1.011k)^2-z^2}.
$$
In particular the tilt or translation of the final cylinder has not been prescribed.

Each of $X(\pm d)-E_\pm$ has norm at most $2.489k$ pointwise by the meridian bound. Average their squared norms over angle and both signs. Use the orthogonal splitting into constants and mean-zero parts, then into averages and half differences. Discard $|c_m|^2$ and apply the reverse triangle inequality in each of the other three summands. Necessarily
$$
\begin{aligned}
 (2.489k)^2\ \ge\ &
 \left(1.7844-\sqrt{(1.011k)^2-z^2}\right)^2 +(2.2954-z)^2\\
 &+\left(2.2569-\sqrt{(1.145k)^2-z^2}\right)^2 .
\end{aligned}
$$
The right side decreases up to $.225$. Half its derivative is
$$
 z\left(\frac{1.7844}{\sqrt{(1.011k)^2-z^2}}+
 \frac{2.2569}{\sqrt{(1.145k)^2-z^2}}-1\right)-2.2954<0 .
$$
At $.225$ it exceeds $6.210$ by the upper bounds $.98565,1.12268$ for the two square roots. The left side is below $6.196$. This contradiction eliminates the prescribed initial neck and end-circle motion. It leaves open changes to the **initial** annular geometry, in particular removing the long nearly minimal cylindrical core.
