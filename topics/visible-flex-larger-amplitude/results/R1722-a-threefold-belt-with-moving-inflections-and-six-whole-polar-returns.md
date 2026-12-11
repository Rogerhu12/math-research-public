# R1722. A threefold belt with moving inflections, exact curved corridors and six whole-surface polar tests

## A single full-angle physical waist

For $0\le t\le1$ set $A=.735+.020t$, $B=.027t$. In the horizontal complex plane use the zero-mean primitive with
$$
        \Gamma_t'(u)=i\exp i\big[u-A\sin(3u+\pi t)+B\sin(6u+2\pi t)\big].
$$
The speed is exactly one. Translation of $u$ by $2\pi/3$ multiplies the derivative by $e^{2\pi i/3}$, so the curve closes with the same threefold symmetry. Its signed curvature is
$$
          k_t=1-3A\cos(3u+\pi t)+6B\cos(6u+2\pi t).
$$
It changes sign and $|k_t|\le3.427$. The initial maximum absolute value is $3.205$, and the terminal one is $3.427$. Both the motion of the inflections relative to the material and the change of the actual curve are used.

Here are continuous estimates for this input. For $B=0$ write $J_j=J_j(A)$ for the ordinary Bessel functions, obtained by expanding $\exp(-i A\sin\theta)$. The primitive is
$$
        \sum_{j\in\mathbb Z}
          {(-1)^j J_j\over 1+3j} e^{i((1+3j)u+j\pi t)}.                \tag{1}
$$
For $j\ge0$ the alternating series has terms $(A/2)^{j+2l}/[l!(j+l)!]$, $l=0,1,\ldots$, with decreasing magnitudes and $J_{-j}=(-1)^jJ_j$. We use $J_0>.857,\ 0<J_1<.353$ and
$$
    \sum_{j\ge2}J_j \big((3j-1)^{-1}+(3j+1)^{-1}\big)<.028 .
$$
For the last inequality use $(.378)^j/j!$ and sum from $j=4$ by a geometric bound of ratio $.076$ after the first term of that tail. At $t=0$ one has $J_0<.870$, $J_1<.344$ by retaining through the third term. Hence $|\Gamma_0|<1.156$. For general $B$ the displacement relative to (1) at any label is at most
$$
    |B|\int_u^{u+2\pi/3}|\sin(6v+2\pi t)|\,dv/\sqrt3 <.021
$$
by the threefold symmetry.

At the two endpoint times and $u=0,\pi/3$ the values are positive multiples of $e^{iu}$ by reflection symmetry and the series bounds. Each such label generates a regular triangle. Any ambient rigid registration has maximum material error at least the absolute change of its circumradius. Indeed the centered root mean square norm of three marks changes by no more than the root mean square discrepancy, even after optimizing the translation. Average the radius decrease at $\pi/3$ and the increase at zero. In (1) the even orders drop out and the two first orders give
$$
      \frac34\big[J_1(.735)+J_1(.755)\big].
$$
The total possible loss from orders $|j|\ge3$ in this average is below $.005$ by the same factorial bounds. The final $B$ correction costs below $.021$. Using $J_1(A)\ge A/2-A^3/16$ gives material displacement **above $.49$** in absolute units.

For the signed normal tube take two waist labels of shorter separation $d=2D\le\pi$. When $d\ge\pi/3.427$, project their chord onto the direction $i e^{iu_m}$ at their material midpoint. The term $j=0$ in (1) contributes $2J_0\sin D$ and the combined $j=\pm1$ term has magnitude at most
$$
     2 J_1 |\sin(2D)/2-\sin(4D)/4|
        =2 J_1 \sin(2D)\sin^2 D .
$$
The higher orders cost less than $.056$ and changing the tangent by the $B$ term costs at most $.027d$. The chord is therefore at least
$$
        1.714 x-.706 x^2-.056-.027d,\qquad x=\sin D .
$$
The quadratic part increases up to $x=1$. For $d\le1.2$ use $x>.44$. For $d\ge1.2$ use $x>.56$ and $d\le\pi$. Both bounds exceed $.52$. For $d<\pi/3.427$ the two signed normals of lengths at most $.26$ cannot meet either. Project the chord onto the true tangent at the midpoint. Its projection is at least $2\sin(3.427d/2)/3.427$ by turning speed, while the projected difference of the two normal offsets is at most $2(.26)\sin(3.427d/2)$. This proves simplicity and signed normal injectivity through $.26$, with strict focal margin.

In particular the whole generalized cylinder $(\Gamma_t(u),s)$, $|s|\le .29$, has those same signed normal bounds by comparing the vertical coordinates. Its initial diameter is below $\sqrt{(2.312)^2+.58^2}<2.39$. It keeps the true material metric $ds^2+du^2$ and already has changing image by the curvature extrema. We next change the metric and the physical continuations without losing the strict margins.


## Three spatially localized corridors on both complete sides

Choose small open intervals about $\pi/6+2j\pi/3$ for $j=0,1,2$. At their centers $\cos(3u+\pi t)\le0$ for all the times used here. Thus the normal curvature of the circularly parametrized waist in its horizontal plane has magnitude above $.7$ on the closed intervals if they are sufficiently small. Use the inward planar normal for the cylindrical continuation and call that signed curvature $n_0(u,t)$. Take the same width $2d$ for each interval. On it use $w$ for the displacement from its center and prescribe
$$
 H=1+\delta^2 s^4(.29^2-s^2)^4(d^2-w^2)^6,\qquad g=ds^2+H^2du^2.
$$
Off the three intervals take $H=1$. A single small positive $\delta$ will suffice. On the upper side use $s\ge0$. The polynomial applies across both ends of the transverse interval for the local existence argument. Put $K=-H_{ss}/H=\delta^2 K_*$ and in the orthonormal frame set
$$
              m=\delta M,\qquad l=\delta^2 A_*,
              \qquad A_*=(M^2+K_*)/n.
$$
The complete remaining equations are
$$
   M_s=\delta(A_*)_u/H-2(H_s/H)M,\qquad
   n_s=\delta M_u/H+(H_s/H)(\delta^2 A_*-n).
$$
Initial values are $M=0,n=n_0$. The position is the prescribed waist with vertical unit transverse tangent.

Here is why the analytic interval solution exists through the entire distance $.29$. Subtract $n_0$ and rescale $s=R x$ for a fixed large $R$. The right sides for the two zero-data variables are first order in $u$, affine in their $u$ derivatives and analytic with coefficient bounds tending to zero with $\delta$ on a fixed complex polydisk in $x,u-u_*,M,n-n_0$ at each real $u_*$ in the closed interval. The radii can be chosen independently of $R$ before taking $\delta$ sufficiently small, by compactness, the nonzero initial entry and the polynomial dependence on $s$. Use the scalar majorant of [R1714](R1714-three-nonhelical-transitions-and-the-full-exit-ruling-field.md) with unit coefficient bound and those fixed radii. This gives a fixed positive $x$ width. Choose $R$ to cover $.29$ strictly inside that width, then choose $\delta$. Local initial solutions agree on the overlaps by analytic uniqueness. The argument works uniformly in the phase, and the solutions tend to the unchanged cylinder at $\delta=0$.

At each angular edge $w=\pm d$, $M$ vanishes to order at least five and $n-n_0$ to order at least four in the boundary defining coordinate. Indeed $K_*$ and $H_s$ vanish to order six. If these orders hold in all already known Taylor coefficients in $s$, then $A_*$ vanishes to order six, and one tangential differentiation in the two equations gives the required orders at the next step. Initial data start the induction, and analytic continuation gives the identities along the edge. Thus along the two entire side generators the position and frame integrated in $s$ from the original data are exactly cylindrical. Both true second forms match. This permits joining to the original cylindrical sectors, **including the moving inflection points**, without any approximate period identification.

Reflect the upper side in the waist plane. At $s=0$ the conormal is vertical, $m=l=0$ and the metric derivatives have the cylindrical values. The two-jets therefore agree. The nonzero $\delta$ solution has both curvature signs off the central curve and keeps one full metric on the entire two-sided annulus. Uniform spatial $C^2$ convergence preserves the initial diameter bound $2.39$ and an embedded signed product through $.25$ by compactness and the strict bounds just proved. It also keeps the initial absolute principal curvature maximum below $3.3$ whereas the terminal waist still has a point of curvature $3.427$. Consequently the images are noncongruent. The same six material labels give the displacement above $.49$. This is a complete annulus, and its signed normals do not establish a tube for an unknown closing disk.


## Complete polar return calculations on the same waist and five variants

Use the [literal calculation](../scripts/r1722-threefold-waist-and-parabolic-poles.py), one selector HIGHER_POWER per design. For this calculation keep the waist and its first two transverse jets exactly as above. Free the rest of the annulus right from that circle. In particular the small mixed-curvature corrections of the existence construction above are not imposed as hard constraints on this different test of the closure. On each hemisphere the opposite end is the rigid paraboloid disk
$$
           (r e^{i(u+\omega t)}, H_0-Cr^2/2),\qquad 0\le r\le a ,
$$
with a vertical reflection throughout the second hemisphere. On the waist replace $A,B$ by $A_0+d t$ and $B_1t+P\sin(\pi t)$. The first selector thus uses the actual analytical input. In the primitive of the product of the two angular exponentials sum orders $-22,\ldots,22$ and $-12,\ldots,12$ respectively by the same Bessel series. The derivative columns use the original exponential directly. With $|A|<.83, |B|\le .11$ the discarded tails in position are below $10^{-23}$ by the factorial estimates. There is never a zero denominator since all the resulting orders are $1+3j$.

|selector|$A_0$|$d$|$B_1$|$P$|$\omega$|$a$|$H_0$|$C$|$L$|$N$|$J$|$T$|penalty|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.735|.020|.027|0.|0.|.33|.95|.60|1.55|11|4|5|.012|
|1|.810|-.022|-.026|.055|.10|.41|1.08|1.20|1.56|13|4|6|.024|
|2|.76|.014|.020|-.070|-.10|.235|.81|1.50|1.75|12|5|7|.001|
|3|.790|.030|-.048|.043|.20|.30|1.04|.20|1.70|14|6|7|.047|
|4|.726|.030|.032|.062|-.16|.38|.86|.85|1.44|12|5|6|.070|
|5|.814|-.041|.015|-.055|.06|.24|.97|.35|1.60|13|6|6|.006|

On $x\in[0,1]$ take $N$ uniform clamped quintic spline cells. Use meridian scale $s=L x$. Fix the first and last three basis rows at all times by inverting the end evaluation matrix through derivative two. At zero these data use the vertical unit tangent and zero second derivative. At one use inward arclength of the paraboloid with its true second derivative. The entire initial surface of the return is optimized along with the moving part. Horizontal complex harmonics have orders $1+3j$ for $|j|\le J$, and the real height uses angular multiples of three through $3J$. Free time coefficients are Chebyshev polynomials of $2t-1$ through $T$.

On $T+4$ times, $3N+1$ transverse positions and $5J+5$ angles per third-turn, minimize all three Gram discrepancies from the weighted time mean, counting the endpoints twice. Weak terms regulate meridian and angular speed, shear, determinant, the side of the reflection plane and squared spatial second derivatives. Four quadratic normal-curvature penalties activate above $3.55$ on the two coordinate directions and the two diagonals. Use three limited-memory BFGS stages with limits $320,660,780$, relative curvature weights $.1,1,1$ and speed regularization $.01,.002,.00015$. The final audit uses $4T+5$ times, $9N+1$ transverse positions and $12J+5$ angles per third-turn. Compare to the actual initial metric by its diagonal entries and their geometric mean. The disks have exact angular rotation and zero metric error. The curvature column measures the free annulus including both endpoints; each paraboloid has maximum absolute curvature $C$. The diameter sample uses 126 angles, 69 transverse levels, 11 cap radii and both hemispheres. Take the larger change of the two marked circumradii.


The largest directional derivative check discrepancy was below $7\cdot10^{-12}$. The following are independent grid evaluations, with a ratio using only the sampled initial diameter.

|selector|max $E$|max $F$|max $G$|worst terminal|peak curvature|min determinant|min height off waist|sample $D_0$|mark|mark ratio|focal ratio|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.20999596661562211|0.042046488922545325|0.04566114162315334|0.09290949805124768|5.3379060669921525|0.10889999999999994|0.015567562271599713|2.443793456297161|0.5288107880367773|0.21638931337431114|0.07665925165044692|
|1|0.18636073000562323|0.035761398618420856|0.051210471807079785|0.13027408342245808|7.9197181364945965|0.16809999999999992|0.013253522785533888|2.467258874572753|0.5603724101452103|0.2271234753354563|0.05117708614306186|
|2|0.1950056939474689|0.09434247356041743|0.0978132316832899|0.09434247356041743|9.223244038846346|0.05522499999999998|0.016097657098046367|2.424015180094942|0.5410173522388295|0.22319057928409483|0.04472815301203796|
|3|0.11613754669337112|0.0379633798344343|0.05410060937511442|0.09894175234548566|5.933581772517655|0.08999999999999994|0.013411252661902278|2.679672200861399|0.5776842256048311|0.2155801838072323|0.06289286765883784|
|4|0.2875226503523899|0.12124360428088775|0.24338190080226568|0.24338190080226568|12.649685588626006|0.10012820787947646|0.013241294761154362|2.3657519570497576|0.5293294650928385|0.22374681484061662|0.03341573828450626|
|5|0.23006946530751574|0.03122703711296377|0.05461833244523661|0.13703521717599035|6.192590094566858|0.057599999999999936|0.013584359766488776|2.4923139014056606|0.5722298968060359|0.22959784338694225|0.06479252819562058|

The [six original jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48691750636) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-threaded BLAS. The untracked output three-arm-film.npz contains the free coefficients, knots, stage histories, control index, audit times, per-time errors, curvature and determinant results, minimum heights, sampled initial diameter and marked radii.

|selector|job|stage evaluation counts|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149668638774|332/689/810|15918|2e2acd99f66da3044871fff2ae1c651947c4ba85429b4294d5eba255658cb5ed|
|1|149668638724|330/684/809|21127|c43777e83b6d22a88bd6115f2cc8c246e17df05ee417b21a9f018a96c8c6a447|
|2|149668638573|329/681/804|26113|092b5f515c01d97a8fd390a0a370aad95fdd0537001634041ecbd0b4924c7daf|
|3|149668638337|330/684/803|34936|4290da4eb64d43bb711e56c4868bdb99742f56c985a44356064e4f878cc3437a|
|4|149668638799|335/679/797|23395|2f5affebaebcd7dc617bb3b748f8b4a16a285c47016af69bd0fd28dfdd0832a7|
|5|149668638754|330/683/813|28840|a04f843e0680171d2eb4daa49ca573b33958b85f8f6e652bc146b6e9309498f1|

Even the smallest sampled maximum, $.11613$ to $.11614$ on selector 3, is a large transverse speed defect, and all six focal ratios are below $.077$. Their sampled denominator does not certify the normalized material target. These calculations yield no accepted whole film.

## Why the clamped finite angular return cannot solve the exact two-end problem

There is an obstruction even if all free radial rows can vary independently at the two times and one asks only for the angular Gram entry. Consider the mathematical input with the exact primitive. Until the last support endpoint of the three clamped waist basis rows, the horizontal angular derivative has the form
$$
         \chi(x)\,i z\exp R_t(z)+P_t(x,z),\qquad z=e^{iu}.
$$
Here $\chi$ is the sum of those rows' basis functions, strictly positive until $x_*=3/N$ and vanishing at $x_*$. Indeed at the waist the horizontal first and second transverse derivatives are zero, so all three horizontal positional rows equal the primitive. The remainder $P_t$ is a Laurent polynomial, as is the vertical derivative. The Laurent polynomial $R_t$ is $i$ times the two sine terms in the tangent angle. It is imaginary on the real circle.

In the difference of squared angular speeds at $t=0,1$ the pure exponential terms of squared modulus $\chi^2$ cancel. The mixed terms have the four exponents $\pm R_0,\pm R_1$ and Laurent coefficients proportional to $P_t$ or its conjugate on that circle. The remaining terms have exponent zero. These five exponents already have distinct positive-power parts, since only the terminal exponent has a nonzero order-six term and the initial order-three term is nonzero. Their exponentials are independent over Laurent polynomials. Indeed an identity extends to the punctured complex plane. On a generic ray to infinity every pair of real parts separates by a positive power of radius. After division by the largest exponential its coefficient would decay faster than every inverse power on that ray, impossible unless zero. Repeat with the remaining terms.

Thus $P_0=P_1=0$ for every $x$ with $\chi>0$ on this interval. At $x_*$ the horizontal derivative vanishes identically by continuity. The remaining vertical periodic function has a zero derivative somewhere on that circle. This contradicts immersion. The obstruction uses the finite angular remainder outside the prescribed rows. It does not exclude increasing angular complexity or other physical continuations, including the exact mixed-curvature belt above.
