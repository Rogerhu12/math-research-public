# A full circumferential crossing on the closed torus with fixed material area

**Proved with finite enclosures.** In the [motion with an orthogonal switch](R940-switching-between-perpendicular-bending-directions-on-the-same-material-rectangle-of-the-closed-torus.md) replace the initial rise, the diagonal face and the shoulder widths. One can put **the entire outer circumference through a vertical height $.238$** on a single exact flat metric. This extends around all corners of the moving solid for every time, including when the shoulder switch changes which direction bends.

Together with the through arms and the fixed inner regions the common full metric now covers area **above $94.91$**. The two moving curvature signs still each have area above $3.7$ with $K>.38$ and $K<-.38$ respectively. The whole smooth embedded torus, including the remaining eight disks, has a fixed material area form,
$$
 D_0<9.996,\quad\operatorname{reach}\ge1.0005,\quad
 \delta_{\rm mat}>3.003,\quad \delta_{\rm E}>1.046.
$$
The two eigenvalues of the metric relative to the initial one in the free disks are reciprocal. The needed estimate close to one is still open.

## Changing the physical cross sections

Use the notation of the [curved diagonal family](R940-a-full-curved-face-parameter-on-a-closed-rolling-torus-with-the-wide-material-crossings.md) with the [switched plane](R940-switching-between-perpendicular-bending-directions-on-the-same-material-rectangle-of-the-closed-torus.md#a-physical-change-allowing-a-flat-switch). Keep $s=1.001,\ C=2.012,\ H=2.12,\ A=2.0142,\ P=5.55$. Use the new onset $b_0=.12$. Change the $x$ row and oblique diagonal to
$$
 h_x=\max(b_0,.015+.62t),\qquad
 m=\min(.435+5t,.83,1.22-.7t),\qquad
 m x+y\le c+d(z-b_0)_+^2
$$
in absolute coordinates. All coefficients that use $m$, the rise angle or the crest are recomputed. In particular $u=a_y-(a_x+a_y-P)(1+m+\sqrt{1+m^2})/2$ and $c=ma_x+u$. Keep the switch fraction $\min(1,\max(0,(t-.82)/.03))$ from the original plane to $x+.60y\le a_x+.60u$.

Linearly interpolate the two bounds on $d$ in the table.
$$
\begin{array}{c|rr}
t&d_-&d_+\\ \hline
0&-.255&-.22\\
.002&-.285&-.225\\
.006&-.305&-.24\\
.012&-.31&-.24\\
.025&-.31&-.24\\
.079&-.263&-.18\\
.18&-.26&-.18\\
.25&-.245&-.16\\
.40&-.205&-.125\\
.55&-.145&-.08\\
.70&-.065&.005\\
.80&-.005&.085\\
.82&.01&.10\\
.90&.08&.155\\
.95&.14&.19\\
1&.20&.229
\end{array}
$$

The new axial half-width on the $x$ arms as a function of distance $j$ from the fixed shoulder is
$$
 W_x=\max(.009,\min(1.575,1.780-.47j,3.79-2.39j,3.58-2.43j)).
$$
Use the same $W_y$, stationary polygon and inner hole as in the [transverse shoulder replacement](R940-a-whole-short-distance-chart-replaces-the-obstructed-transverse-shoulder-and-the-exact-metric-exceeds-89-square-units.md). Keep the complete $1$ by $.8$ rectangle of the switch at each $x$ tip. The waist belt is now all $|z|\le.119$. Indeed the sections of the core are identical for $|z|\le b_0$, including at the oblique vertex where three planes may meet. The horizontal outward normals there generate the whole product cylinder up to that height by the rolling estimates below. Arclength from an axial tip and height give the same flat metric, of circumference $4(P+s\pi/2)$, through every phase. This chart agrees with the four through arms throughout their enlarged overlaps. On each of the $x$ rectangles both descriptions use the same signed station and waist arclength. The waist and arm smoothings still agree because both use straight axial pieces near the enlarged intersections, or use exactly the same smoothed waist profile in the late extruded rectangle.

## The diagonal rolling test

The increased positive coefficient of the diagonal uses a sharper height-dependent estimate. Set $l=(z-b_0)_+$, $F=\sqrt{1+m^2}$ and $Q=\sqrt{F^2+(2dl)^2}$. At a point $p$ on that face with $d>0$, the outward normal in the positive octant is $N_D=(m,1,-2dl)/Q$. The Taylor bound on the defining inequality gives, for every solid point $q$,
$$
 4s N_D\cdot(q-p)\le \lambda_p |q-p|^2,\qquad
 \lambda_p=4sd/Q.
$$
This uses the true normal length at the foot and the global derivative Lipschitz constant two of $(|z|-b_0)_+^2$. For $d\le0$ use zero by convexity. With only supporting plane normals added, horizontal components are nonnegative, giving a bound by one on the normalized sum whenever $F\ge4sd$.

With an axial curved rise normal of angle $-v$ and the diagonal, the sufficient test $N_i\cdot N_D\ge\lambda_p$ for $d>0$ is now just
$$
 a_*\cos v+2dl\sin v\ \ge\ 4sd,\qquad
 a_*=m\ \text{on }x,\quad a_*=1\ \text{on }y . \tag{1}
$$
The negative-$d$ case requires the same left side to be nonnegative. As before, on $x$ either sign test can be replaced by exclusion of the simultaneous contact. For $d>0$ the tested exclusion for the original plane still implies the exclusion for the switched plane because the second plane contributes a strictly positive term when $v>0$. At $v=0$ on the end of the straight rise the same term is positive for the switching times since $h_x>b_0$. All other rise combinations, crest cones and axial support estimates are those of the curved diagonal proof, using the same $\lambda_p$ at that point in all combinations.

On the straight $y$ rise (1) reduces to $1\ge4sd$. On the straight $x$ rise with positive $d$ before $.85$, one has $d<.14$, $m\ge.625$, hence $m>4sd$ as required. From $.85$ on, diagonal contact there requires $l=0$ by the switched plane. Thus $J=h_x-z\ge.422$ and $\beta_x<.41$ by the angle bound at $.8$ and monotonicity. In this case use the smaller axial bound
$$
 \mu_*=\frac{1}{1+(J/C)\cot(\beta_x/2)}<.51
$$
of the preceding curved diagonal proof. Then $m\ge.52>.51(4s)(.229)$, so $N_x\cdot N_D\ge\mu_*\lambda_p$. This suffices by squaring the norm of each positive combination. Straight rises with nonpositive $d$ need just the nonnegative horizontal dot product. The signed inequalities therefore apply to the entire active cone.

For the widths, heights and separation use the original finite tests with onset $b_0$ and the displayed parameters. The switched-plane check over the shoulder uses that the new $W_x$ is at most its previous value. The early switch rectangle tests bound the diagonal loss conservatively by $\min(0,d)(Z')^2$, so the proof applies with the later onset. The two-parameter family again admits the smoothings, material identifications and arm replacements of the preceding construction, with positive buffers on all the specified charts.

## The shoulder bends and the amount covered

The $x$ flat slope has left shoulder distance below $.50$ and right distance above $1.45$ by the checks below. Use the [compensated two-curvature construction](R940-positive-and-negative-moving-Gaussian-curvature-on-the-wide-shoulders-of-the-smooth-closed-rolling-torus.md) on $[.502,1.445+\Delta]$, with the following changes. The first zone runs from $.505$ to $1.325$, the compensation zone from $1.335$ to $1.435$. Use $\epsilon=.82/n$ with $n$ divisible by $164$, so the second period $4\epsilon$ fits exactly $5n/164$ times. The shortening equation is
$$
 .82D(\lambda)+.10D(b_t)=.82D(1)=\Delta,\qquad \lambda=.55+.40t .
$$
The solution still has $0<b_t<3$ for large $n$ by $D(3)/D(1)\to9>8.2$. Move the fixed station adjustment cutoff to $[1.437,1.442]$. Use transverse start $.012$, end $1.53$, period $1.518/n$, and the same amplitudes $.85,.46$. The two transverse transition intervals in the longitudinal coordinate have width $.0001$ just outside the first zone. The density, curvature and endpoint calculations are unchanged. The compensation curvature bound remains $.85(3/4)$, and all fixed cutoff terms still tend to zero in the stated derivative bounds.

Choose the periodic profile with plateaus of total length greater than $.499$ for each sign. By integration of piecewise affine widths,
$$
 \int_{.505}^{1.325}\big(\min(1.53,W_x(j))-.012\big)\,dj>.93490.
$$
The new linear constraint $3.58-2.43j$ is stronger than $3.79-2.39j$ throughout. The breakpoints inside this integral are $.25/.47$ and $1.80/1.96$. On the four patches and both signs of transverse distance the limiting area for each prescribed curvature sign exceeds
$$
 8(.93490)\cdot 2(.499)^2>3.72.
$$
Thus the $3.7$ strict bound and the original factor changes of both principal curvatures remain valid on the same exact metric.

For the entire common metric area count use
$$
 \int_0^{4.04+s\pi/2} W_x(j)\,dj>1.80314
$$
by the breakpoints $.205/.47,\ 1.80/1.96,\ 3.571/2.43$. The $y$ integral stays above $1.73514$. Before smoothing and bending, sum the same fixed wall and rounded shoulder areas, fixed flat parts, arms, remaining waist, and the extra parts of the switching rectangles. This gives
$$
 54.2488+5.43298+8(1.80314+1.73514)
 +8(.119)(5.55+s\pi/2-.009-1.082)
 +8(.50-.119)(.40-.009)>94.9216 .
$$
The two transition strips on all four patches cost at most $4(2)(.0001)(3.15)<.00253$. For sufficiently small fixed smoothing widths and sufficiently high fixed frequency the bound $94.91$ therefore persists, leaving room for the small insets of the exact charts used to fix the area form.

Every straight segment in the developed belt, contained there and shorter than $\pi(1.0005)$, gives the actual unique shortest geodesic on the full closed torus by the earlier energy comparison. Thus the whole circumference carries a common family of true pair distances across the larger height, including segments across the moving corner arcs.

## Finite enclosure and fixing area

Run [the full checker](../scripts/r940_enclose_the_wider_complete_circumferential_belt_and_both_area_boundaries_of_the_closed_torus.js) at `d457125905e69a7676a8f1bb65dd6da9f0ca65b5` with no arguments under Node. It imports [the area module](../scripts/r940_enclose_the_area_on_both_physical_edges_of_the_moving_rolling_torus.js) at `6b54bce8ab750048dd6fd6df3944d61327f1b237`. The SHA-256 of the single V8 JSON output line with LF was `baf9a5d0df9b2f0be53fd1d6798b84551c5e4b761efc36b6e925e68af0c450d0`.

The rolling test uses the same 5692 time cells and $58\,644\,676$ joint width cells as the curved diagonal family. In (1) the positive term uses the lower interval of $d$, lower shifted height and lower sine, with the upper $d$ on the right. The exclusion test uses the original coefficient and the modified height in its quadratic term. The slope test bounds the shoulder distances of the two ends of the straight slope by
$$
 s(\pi/2-\phi_x),\qquad
 L_x-h_x-C\beta_x+s(\pi/2-\phi_x)
$$
using the same angle brackets as in the width tests. The initial polygon enclosure uses 32768 height cells with onset $b_0$. The switch and rectangle checks use 8192 time cells as before. The following lower bounds are rounded down.

| Test | Strict margin above |
|---|---:|
| Initial core radius below $3.996$ | $.0009800$ |
| Waist tips | $.00449$ |
| Simultaneous rises | $.4040$ |
| Opposite slope and rise in either order | $.07627,\ .14099$ |
| Diagonal against supporting planes | $.21020$ |
| Nonpositive and positive diagonal tests or exclusion | $.06766,\ .0008549$ |
| Left slope end below $.50$, right beyond $1.45$ | $.05818,\ .02041$ |
| Full widths $x,y$ | $.001250,\ .002850$ |
| Early rectangle against diagonal, original plane, switched endpoint plane | $.01571,\ .00798,\ .00942$ |
| Switched endpoint plane at width $.010$ on crest | $.001344$ |
| $Z_y-Z_x$ when switching applies | $.65425$ |

For the width and initial tests the same binary64 and trigonometric enclosures apply, with the new maximum in $h_x$ evaluated on the two endpoints since it is monotone. The shortest table interval remains $.002$. All changes in (1) and the linear widths use fewer than 20 additional operations on magnitudes below ten, with arithmetic error below $10^{-11}$ on the padded endpoints. This is within the $10^{-8}$ guard. The full area calculation uses the four-line integral and interval errors of the [material area proof](R940-a-fixed-area-form-at-every-material-point-of-the-closed-large-motion-torus.md) at the actual onset $b_0$ with the switched coefficient interpolation. The updated lower determinant bounds $m>.433,\ 1-k_*m>.58$ still give $1/(m(1-k_*m))<4$ in the width derivative estimate.

On the two boundaries of the parameter region, 7875 accepted intervals and $2\,134\,886$ height panels, of which $615\,822$ were evaluated directly for multiple possible line lists, give
$$
 I(t,d_-(t))<31.050888<31.051<31.051100<I(t,d_+(t)).
$$
The earlier crossing argument therefore works with target $31.051$. In particular one first fixes the common smoothing and the high but finite bending frequency, then finds a polygonal crossing and exactly corrects total area on eight reflected free crest patches. The old center of the free patch still has shoulder distance above $1.8$, and the axial width and new plane tests still leave it free. The enlarged waist is disjoint from it. The same compactly supported area transport in each remaining disk fixes every material area element. This does not change physical images or the two marked axial tips. The initial size and final chord estimates from the previous motion continue to give both displacement bounds.
