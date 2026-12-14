# A single quartic for unequal endpoint speeds on every corrected waist and the same metric

**Proved.** Take the five actual centers $F_0,F_9,F_{18},F_{27},F_{36}$ and one smooth metric $g$ for [all six moving intervals](./R940-six-true-moving-intervals-at-all-five-spheres-share-one-ppm-and-the-entire-tube.md). We may and do choose $g$ invariant under the material mirrors and horizontal exchange. Indeed the collection of strict inequalities for those intervals is invariant, and averaging the comparison tensors preserves every strict inequality.

For **any two** of these centers there is a single degree-at-most-four polynomial of $C^2$ maps of the closed material sphere joining the prescribed endpoints. On one open collar of the entire waist, uniform over the time interval and all ten choices, they are embeddings with relative metric error strictly below one ppm for this same $g$. For $F_0,F_{36}$ degree at least four is necessary even just on the waist and with a free comparison metric. The two disks beyond the collar have no such guarantee.

## Interpolating the directions with unequal prescribed speeds

Here is a pointwise statement independent of the sphere construction. Write two nonzero planar velocities as complex numbers $V_-,V_+$. Suppose the angle between them is at most $\pi/2$, and for a prescribed $C>0$ let
$$
 q_\pm=|V_\pm|^2/C^2,\qquad |q_\pm-1|<10^{-6}.
$$
There is a polynomial $V(x)$ of degree at most four joining them on $[-1,1]$ and satisfying $||V(x)|^2/C^2-1|<10^{-6}$. Its direction traverses the short arc monotonically. Coefficients can be chosen continuously, equivariantly under orthogonal changes of the plane and reversal of the two endpoints.

Use one number $e$ with
$$
  \max(|q_--1|,|q_+-1|,.999\cdot10^{-6})<e<10^{-6},
$$
chosen uniformly over compact sets of input data. Let $c=\cos(\pi/8)$, and put
$$
 a_\pm=\cos\!\left(\tfrac18\arccos((q_\pm-1)/e)\right),\qquad
 A=(a_++a_-)/2,\quad B=(a_+-a_-)/2 .
$$
In particular $c<a_\pm<1$. Define
$$
 Q_*(x)=1+eT_8(Ax+B),\quad
 Q_0(x)=\left(\tfrac{1-x}2\sqrt{q_-}+\tfrac{1+x}2\sqrt{q_+}\right)^2,
 \qquad Q_s=(1-s)Q_0+sQ_*,\quad 0\le s\le1.
$$
Both endpoint values are exact. The full interval lies within the desired bounds since $|Ax+B|\le1$. For $s>0$ the polynomial $Q_s$ is positive on the real line, of degree eight. Take its upper-half-plane factor $P_s$ as in the [sharp angle inequality](./R940-the-sharp-angle-of-a-polynomial-material-tangent-and-a-single-quartic-on-the-actual-waist.md), setting the constant phase by $P_s(-1)=\sqrt{q_-}$. Denote its phase increase from $-1$ to $1$ by $\Psi(s)$.

At $s=0$ take the linear expression in parentheses in $Q_0$. The factors are jointly continuous there. Indeed bounded values at five distinct real points bound all coefficients. Every limit factor of $Q_0$ is linear or constant and its only possible root is real. The phase convention thus fixes it uniquely, with $\Psi(0)=0$. At the other end,
$$
   \Psi(1)=\arg B_r(a_+)+\arg B_r(a_-),\qquad
                2r^8/(1+r^{16})=e,\quad 0<r<1,
$$
using the polynomial and argument branch of the sharp angle inequality. The arguments increase with the real input, by the upper roots, and with $r$ at $c$, by the derivative formula there since $\cos\phi_j\le c$. At $r=.163$ the corresponding error is less than $.997\cdot10^{-6}$ and
$$
   .704<\operatorname{Re}B_{.163}(c)<.706,\qquad
   .708<\operatorname{Im}B_{.163}(c)<.710 .
$$
Substitution in the four factors uses only $.923879<c<.923880$, $.382683<\sin(\pi/8)<.382684$ and $.707106<\sqrt{1/2}<.707107$, or their exact negatives. Hence $\Psi(1)>\pi/2$.

For completeness the phase is strictly increasing with $s>0$. Formula (2) of the sharp inequality gives
$$
 \Psi'(s)=\frac1\pi\int_{\mathbb R}
    \frac{Q_*-Q_0}{(x^2-1)Q_s}\,dx .
$$
There is no endpoint pole. Interpolate the numerator on the simple roots of $R=(x^2-1)U_7(Ax+B)$. The endpoint values vanish and the seven interior nodes $x_i=(\cos(i\pi/8)-B)/A$ have
$$
  \operatorname{sign}R'(x_i)=(-1)^i
      =\operatorname{sign}(Q_*-Q_0)(x_i) .
$$
Thus each Lagrange term gives a positive coefficient times
$$
  \int_{\mathbb R}\frac{U_7(Ax+B)}{(x-x_i)Q_s(x)}\,dx .
$$
On $[-1,1]$ the numerator divided by $Q_s$ vanishes at $x_i$ and has derivative bounded by $.45\cdot8^3$ as in the sharp inequality. Indeed the translated argument stays in $[-1,1]$, $A\le1$, and the same estimate for $Q_s'$ follows from its Chebyshev coefficients. The contribution there exceeds $-.9\cdot8^3$. All exterior contributions are positive. For $x\ge3$ we have $|Ax\pm B-x|\le (1-c)x$ and comparison of the seven root factors gives
$$
 \frac{U_7(Ax\pm B)}{U_7(x)}
    \ge(1-\tfrac32(1-c))^7>.4.
$$
Since $Q_s(\pm x)\le 1+eT_8(x)$ and $U_7(x)/T_8(x)\ge1/x$, the two tails together exceed $.8\log(4/3)/(10^{-6}+1/665857)>90000$, using $T_8(3)=665857$. This proves strict increase.

At the unique $s$ for the unsigned required angle take $V=C(V_-/|V_-|)P_s$, conjugating the factor if the signed angle is negative. At zero angle both choices agree. Continuity follows by uniqueness and compactness of the $s$ interval. The upper roots give monotone rotation, and reversal changes $B$ to $-B$, reflects the scalar polynomials in $x$ and conjugates the upper factor after reflection and constant phase adjustment. This proves the equivariance.

## Verification on the five actual material circles

Write $T_i=(a_i,b_i)=\partial_\theta F_i$ on the first horizontal quadrant. The [interval source](https://github.com/Rogerhu12/math-research-public/blob/12f79984856e97e3118ddbd9f1a4df2a3e5f6310/topics/visible-flex-new-mechanism/scripts/r940_the_corrected_sixteen_layer_waist_turns_and_a_material_witness_at_one_eighth_of_a_revolution.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/12f79984856e97e3118ddbd9f1a4df2a3e5f6310/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) use the original two geometry files of the six intervals and the original operators at 5e520b72d99c135b98a11bd85e537f3fa5f49e06. For the initial analytic part the velocity is
$$
 C_0(-\sin\alpha,\cos\alpha),\qquad
 \alpha=\theta+\sum_{k\ge1}w_k\sin(2k\theta)/(2k)
$$
with the stored coefficients, $C_0$ the original perimeter scale multiplied by the exponential of the log-scale control. Here $C_0$ need not equal $\sqrt{g_{\theta\theta}}$.

For each of the sixteen actual corrections take its positive radial knots $h,k$ nearest zero in increasing order. At the equator the cubic spline weights on the first three rows are $h/(2(h+k)),k/(h+k),h/(2(h+k))$ by the symmetric knot recurrence. The outer two rows agree by reflection. Take the resulting angular coefficients and their forward first and second differences $f_l,H_l$. On span $l$ of the $m$-span angular grid the velocity increment is
$$
  \frac{2m}\pi\left(f_{l+1}-\tfrac12(1-p)^2 H_l+\tfrac12 p^2 H_{l+1}\right),
  \qquad p=2m\theta/\pi-l.
$$
All increments are in physical units. The true exchanged tangent is $(-b_i,-a_i)$ evaluated at the reflected angle.

The common angular partition combines 4096 equal spans with all the true angular knots and has 5340 spans. Arb at 184 bits encloses these functions directly, with dyadic file entries taken exactly. For all ten pairs on the quadrant, [run 49264817658](https://github.com/Rogerhu12/math-research-public/actions/runs/49264817658) gives
$$
 T_i\cdot T_j>.4044,\qquad b_i-a_i>1.006,\qquad a_i<.001,\quad b_i>-.001 .
$$
For each span let $m_l$ be the smallest of the five lower endpoints for $b_i$. On spans through number 1363 inclusive, starting at zero, $m_l>.436$. From the end of that span onward the successive partial sums of $m_l$ times the span lengths all exceed $.30704$. Thus the integral of the piecewise constant lower bound is greater than $.30704$ everywhere after that cut, including between adjacent cuts. The result for $-a_i$ follows by exchange from the opposite end. Archive 16739618949 SHA-256 f633031d22981cb55381c9caa6fbec3b14e298277c99b0175a413f7239769e4b, waist-signs.json SHA-256 ec916828d6455dedaa83016cdd125d0ed58db47c578cfca6c232a8353527d2c0.

In addition at $\theta=\pi/4$ for $F_0,F_{36}$, the normalized dot product $-2a_0b_0/(a_0^2+b_0^2)$ is between $.39934693$ and $.39934694$. This follows from [the same formula evaluated at the central label](https://github.com/Rogerhu12/math-research-public/blob/6fce600a0ef4747d6757bb6556804943183dfe79/topics/visible-flex-new-mechanism/scripts/r940_the_corrected_sixteen_layer_waist_turns_and_a_material_witness_at_one_eighth_of_a_revolution.py) in [run 49264550906](https://github.com/Rogerhu12/math-research-public/actions/runs/49264550906), archive 16740590080 SHA-256 c859abdd3dee4d33afbe0e8f229330446977779b337f94fbc7b31dbb56dedd70, waist-signs.json SHA-256 d08cec2324c81cdc03ec700f7f0710ef01f0547377a56fc508c70a3d227ef708. The angular gap therefore exceeds $.726$ radians, whereas the free-metric cubic bound in the sharp inequality is strictly below $.726$ at one ppm, including for nonplanar intermediate tangents.

## The actual polynomial maps

Take $C=\sqrt{g_{\theta\theta}}$ along the waist. The strict inequalities on the five full surfaces allow a single $e$ as above. The construction gives a continuous angular velocity field of degree at most four in time. Half-turn antisymmetry gives zero integral and hence a centered closed primitive. Reflection symmetries hold throughout. Its first quadrant is embedded. Indeed any intermediate velocity has direction on the short arc between its two endpoint directions, so $b-a>0$. The ratio of any two speeds at a label is within $2\cdot10^{-6}$ of one. For any fixed linear functional on the plane, a unit direction on that arc minimizes the functional at an endpoint unless the opposite direction to the functional is on the arc. For $b$ and $-a$ that exception is excluded by $b-a>0$. Consequently on each span
$$
  b\ge (1-2\cdot10^{-6})m_l-4\cdot10^{-9} ,
$$
using $m_l>-.001$ when negative. This gives $b>0$ before the cut and $y>.307$ thereafter, with the corresponding $x$ estimate from the other end. The open quadrant lies strictly inside the open first quadrant in space and is a graph over $y-x$. The four reflected arcs thus form an embedding.

To obtain $C^2$ positions keep both endpoint fields exact. Subtract their straight time interpolation from the constructed tangent and divide by $1-x^2$, now using $x$ as time. Uniformly approximate the three continuous angular coefficient functions of this quadratic by trigonometric polynomials. Average over the mirror symmetries including the half-turn, restore the factor and the straight interpolation, then take the centered primitive. Equivariance and therefore closure are exact. Compactness and strict slack preserve the one-ppm inequality, the positive projection and the two coordinate estimates with slightly reduced margins. The endpoint position fields are $C^2$, so the new waist positions $W_x$ are $C^2$ in material longitude.

Let $L_x$ be the straight interpolation of the entire two endpoint maps. With $v$ the unsigned radial coordinate from waist to pole, set
$$
    X_x=L_x+(1-10v^3+15v^4-6v^5)(W_x-L_x|_{v=0}).
$$
The multiplier has zero first and second derivatives at the waist, and vanishes to order three at the poles. This gives $C^2$ maps on the sphere preserving the complete endpoint maps. The transverse first derivative on the waist is the straight interpolation of the two positive vertical speeds in signed latitude. Positivity follows from the height test for the endpoint embeddings. Their allowed speed interval is convex and $g_{\theta v}=0$ on the waist by reflection. The full two-dimensional inequality is therefore strict there. By compactness it holds on a common positive-width collar. The restricted maps are embeddings on a possibly narrower collar. Otherwise pairs of coincident points limiting to waist points at some limiting time would either contradict waist injectivity or uniform local injectivity near a rank-two point. This proves the claim with no estimate for either remaining disk.
