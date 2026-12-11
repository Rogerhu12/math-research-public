# R1834. Differentiating the actual common metric through the whole movie

Both completed physical-step states from R1826 receive 64 new iterations with a coordinate-invariant relative metric objective. Their stored coefficients are read directly. No earlier optimization is repeated.

## The actual mean metric determines the norm

At one material point, first express every actual Gram matrix in the fixed diagonal reference basis,
$$
 X_t=\begin{pmatrix}x_t&y_t\\y_t&z_t\end{pmatrix},\qquad
 x_t=e_t/E_{\rm ref},\quad
 y_t=f_t/\sqrt{E_{\rm ref}G_{\rm ref}},\quad
 z_t=g_t/G_{\rm ref}.
$$
Its actual time mean is
$$
 \bar X=\begin{pmatrix}a&f\\f&c\end{pmatrix},\qquad
 b=f/a,\qquad d=c-f^2/a>0.
$$
The three residuals are
$$
 R_{1,t}=x_t/a-1,\qquad
 R_{2,t}=\sqrt2\,\frac{y_t-bx_t}{\sqrt{ad}},\qquad
 R_{3,t}=\frac{z_t-2by_t+b^2x_t}{d}-1.                    \tag{1}
$$
Their squared Euclidean sum is the squared Frobenius norm of the metric difference in an orthonormal basis for $\bar X$. Equivalently it is
$$
 \operatorname{tr}\left((\bar X^{-1}X_t-I)^2\right).
$$
The scalar is invariant under changing the material-coordinate basis. The initial reference diagonal normalization therefore introduces no preferred norm into (1).

Both $X_t$ and $\bar X$ depend on the movie. Their derivatives are included. For clarity let $r_{2,t}=R_{2,t}/\sqrt2$. With $da=(1,0,0)$,
$$
 db=(-b/a,1/a,0),\qquad dd=(b^2,-2b,1),
$$
the derivatives of the unweighted three residuals with respect to the mean entries are
$$
 B_{1,t}=-x_t\,da/a^2,
$$
$$
 B_{2,t}=-x_t\,db/\sqrt{ad}
       -\tfrac12r_{2,t}(da/a+dd/d),
$$
$$
 B_{3,t}=(-2y_t+2bx_t)\,db/d-(R_{3,t}+1)\,dd/d .
$$
The second row is then multiplied by $\sqrt2$. At fixed mean the derivative matrix is
$$
 A=\begin{pmatrix}
 a^{-1}&0&0\\
 -\sqrt2\,b/\sqrt{ad}&\sqrt2/\sqrt{ad}&0\\
 b^2/d&-2b/d&1/d
 \end{pmatrix}.
$$
If $J_t$ is the derivative of the actual entries and
$\bar J=N^{-1}\sum_tJ_t$, the complete derivative is
$$
                         A J_t+B_t\bar J.                \tag{2}
$$
The implementation retains every cross-time term in the normal equations of (2). It keeps the local spline structure by separately assembling the instantaneous part, its cross terms with the mean and the quadratic mean term.

The all-time geometric penalties are still those of R1826. The curvature penalty weight changes to .10. The actual position and differential trust region is unchanged. The metric term is now correctly normalized even if the designed mean differs substantially from the old reference metric.

## Actual derivative checks and full budgets

The initial small-coefficient objective directional checks have absolute errors
$1.6341212827342133\,10^{-8}$ and
$3.362662925887605\,10^{-8}$.
A separate check at the two actual saved states gives
$3.905777701262991\,10^{-9}$ and
$6.287395887261127\,10^{-8}$.
Both include the derivative of the mean metric.

Each word then completes all 64 new iterations, using 13 training times, 44 angles and three meridian points per cell. Word 0 decreases the new objective from 15.961608714501219 to .6143866227533689. Word 1 decreases it from 11.420415768949448 to .5618182305840895. These objective values belong to the new norm and are not compared numerically to the differently weighted old objective.

## Independent checks against the actual initial metric

The validation is the same independent 49-time, 160-angle, seven-points-per-cell and 44-tail-level check used in R1826. The reported relative errors are
$$
 \sup|e_t-e_0|/e_0,\qquad
 \sup|f_t-f_0|/\sqrt{e_0g_0},\qquad
 \sup|g_t-g_0|/g_0.
$$
Every denominator comes from the actual initial map of that returned state. Thirteen of the 49 time rows are shown. All rows and the geometric diagnostics are retained in the complete output.

### Word 0

| t | relative E | relative F | relative G | max absolute principal curvature |
|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 0.0 | 3.4065037264274842 |
| 0.017037086855465844 | 0.007115013530071135 | 0.003305561387794251 | 0.003245627053737438 | 3.4231424267668826 |
| 0.06698729810778065 | 0.021595913270896112 | 0.009390435853775678 | 0.00965733916437168 | 3.4615883952558177 |
| 0.1464466094067262 | 0.028052747122601064 | 0.011374645192837414 | 0.013011707612119255 | 3.45027340184305 |
| 0.24999999999999994 | 0.020927755679445777 | 0.01044698595580585 | 0.011227927483527845 | 3.4978139620891806 |
| 0.37059047744873963 | 0.02316304705409153 | 0.008139023066291202 | 0.009525975313627675 | 3.3528158623805444 |
| 0.49999999999999994 | 0.02577490177922775 | 0.011366177626252742 | 0.009566416586028099 | 3.4451883849758684 |
| 0.6294095225512604 | 0.030268295997465833 | 0.011761675479759601 | 0.009676795569533233 | 3.4516225621325485 |
| 0.7499999999999999 | 0.01625622766163854 | 0.008044681584405756 | 0.011390093293010242 | 3.3762675296245934 |
| 0.8535533905932737 | 0.017907646115731927 | 0.009912740010299629 | 0.012270908019207006 | 3.3472238992321115 |
| 0.9330127018922194 | 0.018937046498331847 | 0.014683119838995902 | 0.011570327221307103 | 3.2342043848865254 |
| 0.9829629131445341 | 0.022276974857623342 | 0.01976571727607915 | 0.010810891829061602 | 3.2811867566887853 |
| 1.0 | 0.02722393626954594 | 0.02198143029312469 | 0.013099227285047952 | 3.48711286024567 |

### Word 1

| t | relative E | relative F | relative G | max absolute principal curvature |
|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 0.0 | 3.2509203016235597 |
| 0.017037086855465844 | 0.0069977274330488585 | 0.0034316105882129756 | 0.002819580755055887 | 3.158218584269204 |
| 0.06698729810778065 | 0.021120689754936573 | 0.009688253788450975 | 0.008149045982360069 | 3.261760567912913 |
| 0.1464466094067262 | 0.027220767790830335 | 0.010961157132928686 | 0.010578232172448783 | 3.214194517578335 |
| 0.24999999999999994 | 0.016324731036227443 | 0.010801592235431902 | 0.009681653199192673 | 3.182746211469004 |
| 0.37059047744873963 | 0.02094218661843862 | 0.009913069752446846 | 0.010839192059495325 | 3.2050207310292236 |
| 0.49999999999999994 | 0.02151686509327801 | 0.01182056493495809 | 0.00920009404732762 | 3.5802980513142817 |
| 0.6294095225512604 | 0.02910347423139259 | 0.010448858925500074 | 0.009939175874336759 | 3.334192189062988 |
| 0.7499999999999999 | 0.014353010427028159 | 0.00846406545457151 | 0.009818557474347327 | 3.226423017902296 |
| 0.8535533905932737 | 0.016561331864650423 | 0.010037139296878642 | 0.011381003643615184 | 3.3443042129685585 |
| 0.9330127018922194 | 0.01860138829431704 | 0.014668096626847524 | 0.012431090402071748 | 3.37014329663257 |
| 0.9829629131445341 | 0.020315962002443726 | 0.01986505841357035 | 0.011313214469488214 | 3.467841334679801 |
| 1.0 | 0.026055014819007856 | 0.022138953012790598 | 0.012584667497591628 | 3.571136172961073 |

At half-time word 0 has relative operator error .02584682829297582, support .3533985728381746 and radius 1.602081555835812. Word 1 has relative operator error .02237197436806513, support .3508984846832461 and radius 1.6070541416152286. Their half-chords are .9995964379710799 and .9996633544439687.

At the final time word 0 has relative operator error .02722484747308871 and word 1 has .026093375247239647. The initial radius readings are 1.6125835079076676 and 1.6113446827962525. Curvature readings remain above the intended threshold.

The proper metric normalization materially improves the actual relative Gram error. The results still miss the required one-part-per-million preliminary accuracy, the curvature and radius sufficient conditions, and the frozen-input refinement requirement. The time mean is a design variable in these runs. It has not yet become an accepted single fixed metric for final refinement.

The next continuation removes the chosen intermediate radius bound and intermediate half-chord clock. These had been additional search restrictions. The initial whole diameter, endpoint material amplitude and every-time reach remain genuine conditions.

## Source, original return and retained state

The completed native run is [48717772488](https://github.com/Rogerhu12/math-research-public/actions/runs/48717772488). Its source is [r1834-actual-common-metric-film.py](../scripts/r1834-actual-common-metric-film.py), SHA256 bf9822c1854dd0d8ab0988aaadab98c36d2fe94b98c0607f17aabe3fc0cc2737.

The artifacts are named larger-actual-common-metric-film-WORD-48717772488. Each contains the exact source and the untracked full state actual-common-metric-film.npz.

| Word | State bytes | State SHA256 |
|---|---|---|
| 0 | 53645 | 4757402f661856d2ad4641ebd41bf46a5f98af8edc3e91d318ed3be5227c0173 |
| 1 | 53662 | 73559d2a02b14dae9916866ebb033f2cd7df5c286100e0d84a33521c7ab99088 |

The first launch of this source stopped before any fitting because two required base artifacts were missing. The subsequent launch supplied those verified artifacts and executed the original unpaid budgets. Both retained original base states are those of R1826.
