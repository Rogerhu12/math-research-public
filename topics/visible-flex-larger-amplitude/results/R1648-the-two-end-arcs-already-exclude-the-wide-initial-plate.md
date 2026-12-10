# R1648. Two almost separated end arcs already rule out the wide initial plate

Use the broad side strip of [R1638](R1638-a-thick-bent-plate-with-two-developable-faces-and-six-material-marks.md) with $W=.035$ and ellipsoid semiaxes $(.01,1.40,.005)$. Keep the **initial** side metric and compare to an arbitrary second immersion. At the second pose prescribe just the following sets for its two end arcs, up to one rigid motion,
$$
              \{(-D/2,c(v))\},\qquad\{(D/2,c(v))\},
                  \quad 0\le v\le B.
$$
Here $c=(y,z)$ is the initial auxiliary meridian from top to bottom at one side, in arclength. Allow arbitrary regular homeomorphic markings of the two arcs, preserving their top and bottom ends. The restriction on orientation is automatic if the boundary sides of the material rectangle retain their named corners. We can also reverse both meridians by reflecting the common model. There is **no** prescription on the other two edges or on any transverse derivative of the new strip.

**Theorem.** If the lengths of all material paths in this strip compare between the two poses within a factor $K$ in both directions, the following alternatives are impossible.

| lower bound for $D$ | upper bound for $K$ |
|---|---|
| $8.7998$ | $1.000100$ |
| $8.7990$ | $1.000003$ |

In particular both the fully straight midpoint and the curved midpoint of R1638 have the first forbidden separation. Even the latter, with its arbitrarily reshaped intermediate side, requires a change of the initial metric or the end motion. The estimate persists for all sufficiently thin saddle modifications of the initial side in that result. This goes beyond the straight-line equality and the obstruction requiring a definite collar in R1638.

## Data at the actual initial plate

Write $L=4.4$, $A=2L=8.8$, with $u=s-z(v)\theta(s)$. On each longitudinal at fixed $v$ the arclength element is $du$, so the length between ends is $A$. Each end itself has element $dv$. The plane section satisfies
$$
 5.94<B<6,\quad |c'|=1,\quad \int_0^B |c''|=\pi .
$$
Indeed the tangent turns monotonically by a half-turn. The circular and smoothing contributions total at most $1.01\pi$, and the elliptic half-perimeter is at most $2(1.40+.005)$ by bounding length by total variation of the two coordinates. The lower bound follows by using $\pi$ and the horizontal travel of the ellipse.

Now choose the **physical** section $s=L/2$, parametrized on the material strip by
$$
             (u(v),v)=(L/2-z(v)\theta(L/2),v).
$$
Its true length at the initial pose is $B$ because the physical meridian plane at fixed $s$ is unchanged by the bending. Yet its longitudinal arclength labels differ by
$$
       u(B)-u(0)=2h\theta(L/2)>2.1314
$$
using $h>1$ and the smoothed triangle bound in R1638. Only these lengths and the two end arcs will be used.

## The missing transverse length in an arbitrary immersion

Write a second position as $(x(u,v),Y(u,v))$. The two end markings $\phi_\pm$ satisfy $|\phi_\pm(v)-v|\le(K-1)B$ by comparing the initial subarc from the top and its image. Put $m=KA-D$, necessarily nonnegative by a longitudinal comparison. From the available lengths $K(u+L)$ and $K(L-u)$ to the two ends,
$$
              |x(u,v)-Ku|\le m/2.
$$
At the same point the two distances to the ends have sum at most $KA$. Apply the triangle inequality to the vectors with longitudinal components $x+D/2,D/2-x$ and transverse components $Y-c(\phi_-),Y-c(\phi_+)$. This gives
$$
 \left|Y-\frac{c(\phi_-)+c(\phi_+)}2\right|
       \le \frac12\sqrt{(KA)^2-D^2}.
$$
Consequently $|Y-c(v)|\le\delta=(K-1)B+\frac12\sqrt{m(KA+D)}$. In either row of the theorem $m\le.00108$, $\delta<.070$ using $D\le KA$.

Restrict to the physical section chosen above. Its image has longitudinal endpoint difference greater than $2.129$. The transverse length has a much stronger bound than its chord. Writing $Y_*(v)=Y(u(v),v)$, integrate against the known tangent,
$$
 \int_0^B |Y_*'|\,dv\ge \int_0^B c'\cdot Y_*'\,dv
   =B+[c'\cdot(Y_*-c)]_0^B-\int_0^B c''\cdot(Y_*-c)\,dv
   \ge B-(2+\pi)\delta>B-.361.
$$
This bound requires no estimate of derivatives of the **difference**. It accounts for the actual transverse turning, including the nearly flat parts of the meridian. Integrate the two-vector $(x_*',|Y_*'|)$ and use the triangle inequality. The new section length is at most $KB$, so
$$
          (KB)^2>2.129^2+(B-.361)^2.
$$
This is impossible since $(K^2-1)B^2<.008$ while $2.129^2-2(.361)B+.361^2>.32$. This proves both rows.

## Consequences for changing the initial side or the clock

Two induced forms between $(1-\epsilon)g$ and $(1+\epsilon)g$ imply the length factor $\sqrt{(1+\epsilon)/(1-\epsilon)}$. Even $\epsilon=.000099$ fits the first row. The first row leaves room for a further multiplicative change to the initial lengths. In particular take the initial saddle modification of R1638, sufficiently thin that comparison with the old lengths costs at most $1.00001$. The end arcs remain unchanged since the bending is zero in neighborhoods of the ends. For its midpoint clock the actual $D=2X>8.7998$. Length comparison of that initial modification with **any** new mid-side having these end arcs within factor $1.00008$ would give a factor below $1.0001$ relative to the old initial side. This is excluded by the first row.

More generally if the end displacement is prescribed by a bent axis with horizontal end tangents, equal terminal heights, and $D=\int_{-L}^L\cos\alpha(s)\,ds$, the second row requires
$$
                  \frac1A\int_{-L}^L\alpha^2\,ds
                       >\frac{.002}{8.8}.
$$
The used clock with $|\alpha|<.00535$ fails by a wide margin. This is a quantitative condition on the clock even when no part of the interpolating material strip has to follow that bent axis.

The [independent side solves](../notes/2026-12-10-r1648-actual-plate-sides-on-two-through-seven-poses.md) also varied the initial side substantially. The theorem does not apply to arbitrary changes of that metric.
