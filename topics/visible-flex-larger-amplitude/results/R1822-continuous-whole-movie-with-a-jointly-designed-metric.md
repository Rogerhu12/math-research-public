# R1822. A genuinely continuous whole movie with a jointly designed metric

All four specified coupled budgets have returned. The construction is the centrally inverted whole sphere of R1814, including its exact central two-jet gluing and the compactly supported free Cartesian corrections. The three pole translations use the same odd saturating quintic profile. All times share one array of spatial coefficients expanded in a cubic time spline.

## Joint equations and actual position derivatives

The trial movie is
$$
 F(t,p)=F_{\rm base}(t,p)+\sum_{\nu=1}^{n_t} B_\nu(t)\,V_\nu(p).
$$
The $V_\nu$ use all three physical position components, meridian quintics and all angular Fourier modes through order 6 or 8. Their central constraints and pole support are inherited from R1814. The time basis has 5 coefficients for words 0 and 1 and 7 for words 2 and 3. Words 0 and 2 use the linear-waist base, and words 1 and 3 use the rotating-waist base. All four bases have their original explicit polar interpolation. The two resolutions are exploratory searches with a freely designed common metric.

For each training time let $e_t,f_t,g_t$ be the three actual Gram coefficients obtained by differentiating the physical position. Write
$$
 r_t=\left({e_t-E\over E},{f_t-F\over\sqrt{EG}},{g_t-G\over G}\right),
 \qquad
 \bar r={1\over N}\sum_t r_t.
$$
The metric part of the objective is $\sum_t|r_t-\bar r|^2$. The fixed $E,F,G$ in these denominators belong to the original reference metric. The time mean is eliminated exactly and differentiated through every time level. Consequently the normal equations include the cross-time coupling from the shared metric.

The additional sampled penalties control actual principal curvature above 3.08, support below .003 at radius .32, physical radius above 1.595 and a prescribed half-chord clock. The half-chord clock is a search choice. The task requires the final quantitative motion and allows other intermediate clocks.

The coupled metric Jacobian is assembled locally in the value and first-meridian-derivative spline blocks. Curvature adds the second-derivative block. Banded sparse Gauss–Newton uses the actual time couplings. Centered objective directional checks returned absolute discrepancies
$3.7411851394608675\,10^{-9}$,
$1.7988772915700224\,10^{-8}$,
$2.19105054100055\,10^{-8}$ and
$3.753231636594023\,10^{-8}$.

Words 0 and 1 each complete 45 iterations, with 13 training times and 44 angles. Words 2 and 3 each complete 56 iterations, with 17 training times and 60 angles. All use three meridian points per cell. The unscaled coefficient step is capped at 1.8 in this original experiment. R1826 subsequently diagnoses that limiter and continues the two completed coarse states using a geometric step bound.

## Independent validation against the returned initial metric

Each returned movie is independently evaluated at 49 cosine-spaced times, 160 angles, seven meridian points per cell and 44 additional tail levels. The three error columns use the actual initial metric of that same movie,
$$
 {|e_t-e_0|\over e_0},\qquad
 {|f_t-f_0|\over\sqrt{e_0g_0}},\qquad
 {|g_t-g_0|\over g_0}.
$$
The displayed entries are suprema on the independent validation grid. Thirteen of the 49 time rows are printed for each word. The complete 49-row output, relative operator errors, their locations, support, radius, determinant, half-chords and central seam checks are retained in the native artifacts.

### Word 0

| t | relative E | relative F | relative G | max absolute principal curvature |
|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 0.0 | 3.330162980066236 |
| 0.017037086855465844 | 0.01998993642941246 | 0.004412192552273026 | 0.012670234054873776 | 3.0488611556699645 |
| 0.06698729810778065 | 0.07585548911097942 | 0.016879064285082866 | 0.04728787317424569 | 3.151691884070745 |
| 0.1464466094067262 | 0.15708123719312025 | 0.035483815358856856 | 0.09458077647087941 | 3.331549237453909 |
| 0.24999999999999994 | 0.2500339018579099 | 0.05752446169100678 | 0.14187811981712817 | 3.57815811532711 |
| 0.37059047744873963 | 0.33633852425126126 | 0.07898000542436442 | 0.17650399842220882 | 3.8481397747506128 |
| 0.49999999999999994 | 0.39204911315558655 | 0.08968649115376376 | 0.1891768608228388 | 3.9416169230958333 |
| 0.6294095225512604 | 0.3363781643748917 | 0.07895842306034892 | 0.17650024801109127 | 3.8482140848239523 |
| 0.7499999999999999 | 0.250075314347909 | 0.05749623631631961 | 0.1418728845754447 | 3.578639352391978 |
| 0.8535533905932737 | 0.15714675841018894 | 0.035455081726680764 | 0.09457856212998064 | 3.331798254398555 |
| 0.9330127018922194 | 0.0759495957917717 | 0.01685576179959646 | 0.04729284089634361 | 3.151832105752244 |
| 0.9829629131445341 | 0.020109992471513048 | 0.004385737249072813 | 0.012682812999022302 | 3.0487486621651305 |
| 1.0 | 0.00020123686099073821 | 5.388278944658514e-05 | 0.00012046039158876099 | 3.3392209310279175 |

### Word 1

| t | relative E | relative F | relative G | max absolute principal curvature |
|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 0.0 | 5.157043059882436 |
| 0.017037086855465844 | 0.024516477739890734 | 0.008808630040689092 | 0.011167898337239265 | 4.7865317196365424 |
| 0.06698729810778065 | 0.09773227508489497 | 0.03370445879109276 | 0.044393899021461423 | 3.966356305568933 |
| 0.1464466094067262 | 0.21321490512203067 | 0.06945437769070079 | 0.09671934813068936 | 4.222626428234509 |
| 0.24999999999999994 | 0.34419279696452004 | 0.10632333810262276 | 0.15867093269932236 | 4.3831753874090165 |
| 0.37059047744873963 | 0.42940520943001054 | 0.13059797143120214 | 0.2109540196005359 | 4.31342649905814 |
| 0.49999999999999994 | 0.42276281070974014 | 0.13199764192445393 | 0.23187918446133202 | 4.2138895483264545 |
| 0.6294095225512604 | 0.42942289691073376 | 0.13054807966384996 | 0.21117559777077707 | 4.354000592072481 |
| 0.7499999999999999 | 0.34417190146658033 | 0.10623258780739044 | 0.15881278248601838 | 4.441485867063957 |
| 0.8535533905932737 | 0.21315917340846968 | 0.06934834559390568 | 0.09697526602602709 | 4.264137940559463 |
| 0.9330127018922194 | 0.09764443922495634 | 0.03359072835511242 | 0.04468108783770984 | 3.912110303849345 |
| 0.9829629131445341 | 0.024442284824992826 | 0.008670506952013095 | 0.011366098263907599 | 4.577961024710925 |
| 1.0 | 0.00038535605885504383 | 0.00031577911914270197 | 0.00019740855882436834 | 4.884190586132169 |

### Word 2

| t | relative E | relative F | relative G | max absolute principal curvature |
|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 0.0 | 3.6981452615749735 |
| 0.017037086855465844 | 0.020130218001210287 | 0.0044236977774709495 | 0.01270592819057698 | 3.145248625457409 |
| 0.06698729810778065 | 0.07634175282792957 | 0.016924802285487116 | 0.04741828637779987 | 3.153722472513648 |
| 0.1464466094067262 | 0.15807628349358854 | 0.035587479070646535 | 0.09483529311997214 | 3.4367905763540847 |
| 0.24999999999999994 | 0.2513038533374952 | 0.05772623642018831 | 0.14225354868768653 | 3.5820005184992643 |
| 0.37059047744873963 | 0.3381796939156179 | 0.07925905104329321 | 0.17696785020465022 | 3.8503453675774626 |
| 0.49999999999999994 | 0.3941271551254218 | 0.09000707867945605 | 0.18967345038462602 | 3.9442345575987146 |
| 0.6294095225512604 | 0.33820327849741 | 0.07927204416592294 | 0.17696822552068925 | 3.850417453345359 |
| 0.7499999999999999 | 0.25124572718932253 | 0.05773146812567239 | 0.14225404146630874 | 3.5823645056227305 |
| 0.8535533905932737 | 0.15801766514074253 | 0.03559024301612316 | 0.09483543972619204 | 3.4584551552060834 |
| 0.9330127018922194 | 0.0763162445432033 | 0.016927972265199147 | 0.04741795292139816 | 3.153748503764521 |
| 0.9829629131445341 | 0.02012032315041842 | 0.004422681782971785 | 0.012704969246380078 | 3.1173768091996985 |
| 1.0 | 6.946721387861925e-06 | 3.111697539488718e-06 | 1.0158798563296928e-05 | 3.664085608000506 |

### Word 3

| t | relative E | relative F | relative G | max absolute principal curvature |
|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 0.0 | 3.0179080448985642 |
| 0.017037086855465844 | 0.02471187001733503 | 0.008835230000337722 | 0.011306370133243935 | 3.045986220789158 |
| 0.06698729810778065 | 0.09850974968391231 | 0.03382665589416244 | 0.04485671085844751 | 3.137966954089392 |
| 0.1464466094067262 | 0.2148807193250598 | 0.06972894856104087 | 0.09743837067235102 | 3.3027531482869894 |
| 0.24999999999999994 | 0.34650272817666045 | 0.10676285803201219 | 0.1597707728588889 | 3.5327675736049464 |
| 0.37059047744873963 | 0.4328647602251228 | 0.1313075271372694 | 0.2124770972239642 | 3.772104973248612 |
| 0.49999999999999994 | 0.42545232622519935 | 0.13258499421996073 | 0.23346311161835728 | 3.83494327073074 |
| 0.6294095225512604 | 0.4328922712559787 | 0.13132222942010008 | 0.212563683555011 | 3.7726145089318446 |
| 0.7499999999999999 | 0.3464833244660114 | 0.10674737810869468 | 0.15981181920616935 | 3.533110438481965 |
| 0.8535533905932737 | 0.2148501110309892 | 0.06971906948068046 | 0.09756288608087181 | 3.5738306792384966 |
| 0.9330127018922194 | 0.09848140370007187 | 0.033822458319096166 | 0.0449019364794866 | 3.1380841187606996 |
| 0.9829629131445341 | 0.024714203165389404 | 0.00882078644260555 | 0.011297880565131637 | 3.045701050339091 |
| 1.0 | 8.874447827045884e-05 | 5.362752100611642e-05 | 5.927754354521038e-05 | 3.9230796702129926 |

The fine word 2 at half-time has relative operator error .39412745876802724, support .507991236081066, radius 1.5636599810949394 and half-chord 1.000499808864437. Fine word 3 gives .42545258814146225, .15618956815548485, 1.5689863237521906 and 1.013421829488877 respectively. Neither finer run closes the metric discrepancy. These returned budgets give no error floor theorem and no nonexistence conclusion.

The family representation is continuous in time and uses differentiated physical positions throughout. The required whole common metric and quantitative reach remain unproved. The two spatial resolutions do not constitute refinement of a frozen accepted metric because this experiment still allows that metric to change.

## Source and complete retained states

The run is [48714264961](https://github.com/Rogerhu12/math-research-public/actions/runs/48714264961). Jobs are 149744802348, 149744802703, 149744802810 and 149744802811. The complete source is [r1822-joint-whole-film.py](../scripts/r1822-joint-whole-film.py), with SHA256 796cb7cba7b2e1731357730159270f86d38c5cd3cecd5c82d1b144cfffbc3bb8.

Each artifact is named larger-joint-whole-film-metric-WORD-48714264961 and contains the untracked state joint-intrinsic-film.npz as well as the exact source.

| Word | State bytes | State SHA256 |
|---|---|---|
| 0 | 51720 | 29e6aa0ad209e164a92f7184b0b83a3b5cbb7e8209afcc050092a35f359c7ee8 |
| 1 | 51656 | 8fe22239793bc6f10c57e6f6dac945c3c121d46054f2ece4ab0ddc94acdd39eb |
| 2 | 115317 | e84a2881c92042c4763927e1f9eb61ab11bf0e009515fa7772f9d2eb47887e66 |
| 3 | 115463 | 671e75b62d655328e25a7cfdb046c5351f2152f39d53f72e2cf80cdec1f15bc7 |

Earlier setup attempts stopped before fitting because of a local variable collision and an unsupported sparse-row operation. Both were corrected before this four-budget run. No completed scientific iteration was replayed in those corrections.
