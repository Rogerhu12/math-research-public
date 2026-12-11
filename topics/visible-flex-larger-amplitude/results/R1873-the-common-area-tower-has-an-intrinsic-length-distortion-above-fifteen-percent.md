# R1873 The common-area tower has an intrinsic length distortion above fifteen percent

## Result

For the actual R1865 sphere family there is an initial material path of length below 7.67 whose terminal endpoints are 8.885 apart. In particular the two metrics have a length ratio above 1.15 somewhere. This holds for arbitrary registration of the free annuli, and even if the entire terminal free geometry is replaced, provided the two specified belt labels remain registered. It needs no terminal reach or symmetry condition.

For a single reference metric with relative spectral error at most \(\epsilon<1\) at both times, every length ratio between the two times is at most
\(\sqrt{(1+\epsilon)/(1-\epsilon)}\).
Thus this example requires
\[
 \epsilon>\frac{1.15^2-1}{1.15^2+1}>.1388.
\]
The fixed area form and the global reach conclusion of R1865 are compatible with a substantial metric error.

A separate comparison below covers longer initial mirror geodesics up to 12.7 when both surfaces have the required reach. It excludes length ratios between \(1/1.001\) and 1.001 even if ordinary chord length alone is inconclusive.

## Initial section and the real footprint

We use the xz section on the upper side through the two labels \(P=(d,w)\), \(Q=(3d,w)\) in the flat coordinates of R1865. Consider the actual geometric section before the material area registration. Its preimage after registration is the desired material path.

The amplitude of the actual tower was chosen by exact area. An upper bound from the independent point enclosure at \(q=.7\) suffices. The R1865 interval run 48756322392, job 149884579339, has integer scale \(10^{11}\). On the BOUND_POINT line for \(q=.7\) the sufficient footprint and shaft intervals are respectively
\[
 [188852100463,188852100464]\,10^{-11},
 \qquad [0,0].
\]

This line uses the exact q point, independently of the wider q intervals checking the shape. The footprint calculation used a gain at least the intended deficit plus .010, with the lower enclosure of the original base area. Monotonicity as proved in R1865 therefore gives for the actual cap
\[
 R<1.889,\qquad S_*=(R-.004)/2.399<.787,\qquad b=0
\]
before the small smoothing. In particular the projected path across the tower is a graph throughout.

We use q, h, t, c, S, \(\theta\), \(B'\), \(\rho\) and \(y_0\) as in R1865. Here the upper short direction is the positive or negative x axis globally. The long coordinate is zero, so the foundation has constant rounding radius \(\rho\) all along the changed part of this section. Elementary bounds are
\[
 h>.714,\quad .420<t<.421,\qquad
 .81923<c<.81924,\quad 1.041<S<1.0421,\quad
 \theta=\arccos(.7)<.796 .
\]
The first four follow as in R1849 and the last by the cosine series. At this q the uncapped second argument \(2qcS/t-.022\) of the minimum in R1865 is between 2.8 and 3.2. In particular
\[
 \rho>3.8,\qquad B'\ge 3.4275-S/c-.7126>1.442,
\]
\[
 y_0=B'-(\rho-1)t=B'-1.4cS+.022t>.255.
\]

The hard endpoint radius \(x_i<2.997\) follows from the initial R1849 plate radius below 2.8214 by adding .1575 and .0175. Without the radial tower the exact half-length of this section is
\[
 B'+\theta+\frac{x_i-B'-h}{q}
       -(\rho-1)(2t-\theta)<3.32 .                         \tag{1}
\]
Indeed the radius-one profile has the first three terms, namely the horizontal part, the unit arc and the last sloping segment. Increasing the radius of the arc shortens each tangent by the increment times t and increases the circular length by the increment times \(\theta\). In (1) the coefficient of \(B'\) is negative. An explicit upper comparison is
\(1.442+.796+(2.997-1.442-.714)/.7-2.8(.840-.796)<3.32\).

## A slope estimate for the actual added length

Write r here for horizontal radius, and s for the sine of the tower inclination. On the two circular parts,
\[
 r_i=.004+1.365s,\qquad
 r_o=R-1.034s,\qquad F=\frac{s}{\sqrt{1-s^2}}
\]
with \(0\le s\le S_*\). F is the inward slope magnitude of the tower addition. The foundation slope magnitude G on this axis satisfies
\[
 0\le G\le P(r)=
 \frac{m}{\sqrt{1-m^2}},\qquad
 m=(r-.255)_+/3.8 .
\]
This is the actual circular slope formula with our enclosures for the start and radius. If the foundation continues onto a plane its slope stops increasing, so the inequality persists.

The local increase in speed relative to the horizontal coordinate is bounded by
\[
 \sqrt{1+(G+F)^2}-\sqrt{1+G^2}
  =\int_0^F \psi(G+v)\,dv
  \ \le\ F\psi(P(r)+F/2),\qquad
 \psi(x)=\frac{x}{\sqrt{1+x^2}}.
\]
Here \(\psi\) is increasing and concave for nonnegative arguments. On the inner arc \(P(r_i)+F/2\) increases with s. On the outer arc use \(r_o\le1.889-1.034s\) in this upper bound. The resulting argument is also increasing. The absolute derivative of its first term is bounded by
\[
 \frac{1.034}{3.8}
 \left(1-\left(\frac{1.889-.255}{3.8}\right)^2\right)^{-3/2}
 <.38,
\]
while \(d(F/2)/ds\ge .5\).

The following upper bounds consequently follow by substitution at the right endpoints. In the two slope columns the entries bound \(\psi(P(r)+F/2)\), using the upper radius bound just stated for the outer arc. The final column bounds the drop of \(\sqrt{1-s^2}\) over the interval. Each entry follows from rational squaring of positive numbers.

| s interval | inner | outer | drop |
|---|---:|---:|---:|
| [0,.4] | .29 | .49 | .084 |
| [.4,.6] | .47 | .55 | .117 |
| [.6,.787] | .66 | .66 | .184 |

The integral of \(F\,|dr|\) on either arc equals its radius of curvature times the drop in the last column. Truncated intervals only reduce the bounds. The half-length increase is therefore below
\[
 \begin{split}
 &.084[1.365(.29)+1.034(.49)]\\
 &+.117[1.365(.47)+1.034(.55)]\\
 &+.184[1.365(.66)+1.034(.66)]<.51 .
 \end{split}
\]

The small central saddle graph adds less than .001 in total by its derivative bound in R1865. The smoothing errors can be chosen below .005 in the full length by the uniform radial \(C^1\) convergence. The small area correction is away from this section. We obtain
\[
 L_i<2(3.32+.51)+.006<7.67 .
\]

The terminal marked endpoints have chord \(2(d/2+w)=8.885>1.15(7.67)\). The same material path on any terminal surface must have length at least this chord. This is the first claim. A strict version also persists under small \(C^1\) changes of this initial path with fixed endpoints.

## A longer-path comparison using the end directions

Here use the wider hypothesis of an initial unit-speed geodesic between the same labels, of length below 12.7 and with the R1869 directed endpoint tangents. Assume \(r=D_0/10>.98\), reach at least r at both times and the same two registered hard panels. As before \(r\le1\) by the actual cylindrical patch. Suppose lengths of all tangents between the two phases have ratios between \(1/K\) and K with \(K=1.001\).

The initial geodesic extends for \(.25r\) into the initial flat belt at both ends by the marked Y rulings. The extensions are unit-speed straight segments in both phases, because these labels remain on the panels. The extension is geodesic across each mouth by first variation and the matching tangent. Take its first \(2r\) together with the preceding \(.25r\). Also use the reversed last \(2r\) with the other hard extension. The two free intervals are disjoint since the terminal chord alone forces initial length at least \(8.885/K\).

We give the comparison to track the constants. For a unit-speed geodesic X of interval length \(\ell<\pi r\), any competitor Z on the same surface with its endpoints satisfies
\[
 \int(|Z'|^2-|X'|^2)\ge
 [1-(\ell/\pi r)^2]\int |Z'-X'|^2 .
\]
Expand the difference and integrate by parts. Since \(X''\) is normal and has norm at most \(1/r\), the tangent ball inequalities give \(2|X''\cdot(Z-X)|\le |Z-X|^2/r^2\). Apply the zero-endpoint Wirtinger inequality. This proves short-interval minimality and, for constant comparison speed \(\nu\), the corresponding estimate with \(\nu\ell\) in the bracket.

On either interval of length \(\ell=2.25r\), the initial piece is therefore minimizing. Its terminal labelled path Y has speeds within the stated interval. Let Z be a terminal minimizing geodesic on the same parameter interval at constant speed \(\nu\in[1/K,K]\), the lower bound following by transfer to the initial minimizing interval. Applying the comparison now to the terminal geodesic gives
\[
 \int|Y'-Z'|^2
 \le\frac{(K^2-K^{-2})\ell}{1-(K\ell/\pi r)^2}
 <.0187r .                                                 \tag{2}
\]

At the marked mouth, compare \(Z'\) with the known unit hard velocity T. Averaging (2) over the preceding \(.25r\) and using \(|Z''|\le K^2/r\) gives
\[
 |Z'(0)-T|\le\sqrt{.0187/.25}+.125K^2<.399 .
\]
The angle between these two vectors is below .412 since the difference is smaller than \(\sin(.412)\) and their dot product is positive.

At each end the marked velocity T is exactly opposite the corresponding directed terminal chord. The comparison tangent has angle to that chord at least
\(\pi-.412-\nu s/r\) for \(0\le s\le2r\). This stays positive. Its projected displacement is at most
\[
 r[\sin(.412)-\sin(.412+2\nu)].
\]

The labelled displacement differs by at most \(\sqrt{2(.0187)}r\) by (2). The labelled length over this piece is at least \(2r/K\). Thus each end contributes a projection deficit greater than
\[
 r[2/K+.66-.401-.194]>2.06r,
\]
using \(\sin(.412+2\nu)>.66\) and \(\sin(.412)<.401\). The trigonometric comparisons follow directly from the alternating series through degrees 11 and 13. The whole terminal length must exceed \(8.885+4.12r\), while it is below \(12.7K\), a contradiction.

This last conclusion uses the initial geodesic and two short rigid extensions. The direct 1.15 distortion for the actual tower used neither the terminal minimizing comparison nor a terminal thickness assumption.
