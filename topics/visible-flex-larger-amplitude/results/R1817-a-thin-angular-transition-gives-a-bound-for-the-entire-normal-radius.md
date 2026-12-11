# R1817 A thin angular transition gives a bound for the entire normal radius

## A quantitative geometric test

Let a closed C2 embedded surface contain P=r0 omega0 with outward unit normal N. Suppose

\[
 |N\cdot\omega_0|\ge c>0.
\]

Let a continuous curve of points Q(s)=r(s) omega(s) on the same surface start at P and satisfy

\[
 |\omega(s)-\omega_0|\le\eta,\qquad 0<r(s)\le R.
\]

If its radial coordinate changes in either direction by at least 2R eta/c, then the reach of the whole surface is at most

\[
 \frac{R\eta}{2}\left(1+\frac2c\right)^2.                 \tag{1}
\]

This test uses one actual normal and positions on one actual surface. It applies independently of a proposed material metric or a sampling scheme.

To prove it, choose an intermediate point with radial change a of absolute value 2R eta/c. The chord is

\[
 Q-P=a\omega_0+r(Q)(\omega(Q)-\omega_0).
\]

Consequently

\[
 |N\cdot(Q-P)|\ge |a|c-R\eta=R\eta,
 \qquad |Q-P|\le |a|+R\eta=R\eta(1+2/c).
\]

Every closed surface of reach at least rho satisfies the ordered normal-chord inequality

\[
 2\rho\,|N(P)\cdot(Q-P)|\le |Q-P|^2.                    \tag{2}
\]

Indeed both open balls of radius rho tangent at P are disjoint from the surface. Expanding the two squared-distance inequalities gives (2), and a limit handles an endpoint value of the reach. Substituting the chord bounds proves (1).

If the start satisfies the stronger support inequality P dot N at least rho and its radius is at most R, one can use c=rho/R.

## Why a second boundary jet can create a real geometric defect

Consider a family of radial graphs depending on an angular smoothing width epsilon. Suppose that two plateau directions are O(epsilon) apart, their point directions remain O(epsilon) apart along the intervening angular interval, and the two radii have distinct finite limits as epsilon tends to zero. Suppose also that the normal at one plateau has a radial component bounded away from zero.

The curve across this interval satisfies the hypotheses of (1) for sufficiently small epsilon. Its entire normal radius tends to zero. This conclusion remains valid if every individual radial graph is smooth and embedded.

It follows that smoothness of a narrow angular interpolation by itself gives no uniform reach bound. The actual spatial variation transmitted into the free surface must also be controlled.

A common way to generate this situation is to extend a second transverse boundary jet without changing its angular scale. If f2(theta) changes by order one across a width epsilon, then a term

\[
 \frac{y^2}{2} f_2(\theta)
\]

has a nonvanishing angular height variation at a fixed positive y. Its angular width is still epsilon. Under the preceding radial and normal hypotheses, (1) applies. For a fixed positive reach target and bounded radial component at the plateau, the unsmoothed radial extent must decrease with epsilon, or the angular transition must widen as the transverse coordinate increases.

This is a property of the resulting physical surface. It does not depend on whether its derivatives are evaluated in material coordinates or in world coordinates.

## The corresponding mechanism in the low world-slope shoulder

The registered R1777 belt has a transition of width epsilon=.0002 between a flat panel and a unit cylindrical turn. Its curvature cutoff phi' changes from zero to one. The true second transverse jet at its upper rim contains this cutoff.

In the R1823 world-slope construction, at fixed world direction theta let p0 and p1 be the two port slopes, let u=(p-p0)/(p1-p0), and write b(u)=u^3(10-15u+6u^2). The outer contribution to the logarithmic radial variable has the form

\[
 (1-b(u))
 \left[w_0+\gamma
 \tanh\left(\frac{d_0u+\frac12d_{00}u^2}{\gamma}\right)\right].
\]

Here d00 is the actual second world-slope boundary jet multiplied by the squared slope gap. Its angular variation includes the original cutoff. The two endpoint positions and first jets have continuous limits at a panel-cylinder interface. The second transverse jet has a nonzero limiting difference whenever the transverse world-slope direction has a component across the curved cylinder direction.

At any fixed interior u where the displayed strictly increasing function distinguishes the two limiting second jets, the two radial values have distinct limits. The inner port terms vary continuously across that shrinking angular interval. Subject to the explicit nonzero radial-normal condition above, the geometric test therefore rules out a uniform positive normal radius for this family as epsilon tends to zero.

This asymptotic statement explains a defect mechanism. A claim about the particular fixed input epsilon=.0002 requires actual positions and a normal bound at that input. No asymptotic estimate is substituted for such a check.

## A certified witness at the fixed input

Native 101 first evaluated 64 ordered pairs on the actual R1823 shoulder. The normals came from analytic differentiation of the flat and cylindrical plateau formulas. Independent position differences at steps 1e-6 and 2e-7 agreed to about 1e-9. Each phase .25, .5, .75 and 1 supplied an actual normal-chord quotient below one.

Native 102 certifies one terminal pair with exact rational interval arithmetic. In this paragraph epsilon=1/5000, t=1, and the first belt sector has k=1, h=0 and c=s=1/sqrt(2). Select the two original turn coordinates

\[
 \nu_P=-\pi/2-\epsilon,\qquad
 \nu_Q=-\pi/2+\epsilon.
\]

The first is strictly in the flat plateau and the second strictly in the unit-cylinder plateau. Their original belt material coordinates satisfy

\[
 X=4.31+\sqrt2\,\nu,\qquad Y=1.04.
\]

For each of the corresponding world azimuths, take the actual shoulder point whose world slope is

\[
 p=p_0+\frac3{200}(p_1-p_0).
\]

Thus both points use the same physical shoulder formula and the same fixed epsilon. The free normalized slope is 3/200 at each point.

At this terminal phase the disk parameters are a=2/9 and b=-1/8. The only quadrature constants inherited from the small belt transition are enclosed by

\[
 .99999998\le M\le1.00000002,\qquad
 .999999995\le I_s\le1.
\]

Indeed the transition angle lies between pi/2-epsilon/2 and pi/2. Consequently cos(angle) lies between zero and epsilon/2, and sin(angle) lies between cos(epsilon/2) and one. These elementary bounds give the displayed intervals from the definitions of M and Is. The disk height is H=1.22+M-1.

The following decimal intervals are rounded outward from the returned exact dyadic intervals.

| Component | Lower endpoint | Upper endpoint |
|---|---:|---:|
| P_x | 2.0216828969 | 2.0216829243 |
| P_y | -2.1588878071 | -2.1588877779 |
| P_z | 1.0000277669 | 1.0000278213 |
| Q_x | 2.0120705889 | 2.0120705938 |
| Q_y | -2.1480412447 | -2.1480412395 |
| Q_z | .9950106527 | .9950106566 |
| N_x(P) | -.00000498940 | -.00000495227 |
| N_y(P) | -.00120838821 | -.00120821794 |
| N_z(P) | .99999901856 | .99999952142 |

For d=Q-P, the exact computation encloses the ordered normal-chord quotient by

\[
 .02338017041417
 <
 \frac{|d|^2}{2|N(P)\cdot d|}
 \le
 \frac{14819251401845163747802862079}
      {633825300114114700748351602688}
 < .023381.                                             \tag{3}
\]

The first decimal is a deliberately lowered endpoint. The fraction is the exact returned upper endpoint. It follows from (2) that every closed completion containing these two actual shoulder patches has reach less than .023381. In particular, the original world-slope shoulder does not meet the near-unit tube target. This is a fixed-input conclusion.

It also excludes the normalized reach requirement for this input. The initial hard belt contains the two opposite points at X=0 and X=2d, Y=0, whose distance is 2A. The exact panel formula gives A=d/2-h^2 c S+sqrt(2)Mch, with d=6.54, h,c at most one, S at most pi/2+.0001 and Mch nonnegative. Hence A>1.699 and D0>3.398. The required .1D0 is therefore greater than .3398, well above (3).

The certificate differentiates the same position function used for the points. It uses a first-order interval chain rule in the free slope fraction and the horizontal coordinate on the flat port. The disk azimuth is determined by a strictly monotone horizontal-angle equation. Interval bisection retains its root, and implicit differentiation gives its transverse derivative. The normal is the normalized cross product of these two actual spatial derivatives.

All arithmetic is outward-rounded onto multiples of 2^-100 using integer operations. Square roots use integer square-root bounds. Trigonometric functions, exponentials and logarithms use finite series with explicit remainder bounds. The disk primitive uses the convergent binomial series for the integral of sqrt(1-d x^2). No floating-point position or normal is an input to the certified inequality. Decimal values printed beside the rational intervals are for inspection.

This certificate is independent of the unresolved interior-cutoff curvature estimate in R1813. It only uses normals on analytic plateaus.

## Requirements for a corrective extension

A correction should preserve the complete physical two-jets while controlling the spatial second derivatives throughout the free annulus. One possible mechanism is angular smoothing whose scale grows with distance from the port, combined with exact retention of the port jets. A fixed low angular sampling grid can miss the narrow original transition and gives no uniform derivative estimate.

For the four-turn input the transition locations are explicit in original belt coordinates. At a given Y they satisfy

\[
 X=(j+\tfrac12)d+\frac{\pm u_0+sY}{c}
\]

at the start of each cutoff, with the other end obtained by replacing u0 by S. These locations can be converted to actual world directions before evaluating the shoulder. They give a direct way to test the transmitted transition without relying on an incidental uniform angular grid.

The positive results for the hard unit balls in R1805 and R1831 remain unchanged. The free shoulder geometry and its common metric remain separate tasks.

## Native records and exact source recovery

Native 101 used trigger 57813bdf0a27ce1a652d3b9aa5500886c243c1a8, run 48732407748 and job 149804664804. Its 64 records are in artifact 16495865235, spatial-plateau-chords-101, whose ZIP SHA256 is efe94bd864edc794c2cb350b68fafb7711697c7f0ac0ed3478e259ce4d8432ed. The actual native pull was 2026-12-11T06:57:52Z at 9d207c9e957bb06877c6163f6bee9079574ddd80.

Native 102 used trigger 3542dc6cb922e6178188a411fc9a29bf2066075b, run 48733932061 and job 149809625722. Artifact 16494793473, spatial-certified-chord-102, includes the exact rational intervals and the complete 10079-byte certificate. Its ZIP SHA256 is bb0ca28705175b32668144add617c086695bcbcf4c5c26bc58f06a25fa49a5df. The actual native pull was 2026-12-11T07:09:00Z at 01c0c92e60733bab110d6412b0713a3b0d2790ae.

Both native pulls checked the root, topic and definition README differences and found all three governing blobs unchanged. No optimization was performed in either run.

The source manifests notes/r1817-plateau-sources.json and notes/r1817-interval-source.json recover the literal programs and their exact imports through scripts/r1813/restore_cpp_workflow_sources.py. Each file is checked against its Git blob hash and length. The full source bodies remain tracked in the immutable workflows and in the native artifacts.
