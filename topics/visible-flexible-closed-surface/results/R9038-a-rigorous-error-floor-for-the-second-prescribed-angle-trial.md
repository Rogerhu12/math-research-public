# R9038. A rigorous error floor for the second prescribed-angle trial

**Proved; this excludes one new trial metric, not the completed R9036 metric.** On $a=1\le r\le b=19/10$, put $w=b-a$, $x=(r-a)/w$, $\theta=37/250$,
$$
 H=(3/200)64[x(1-x)]^3,\quad
 \phi=\theta[1-S_5(x)],\quad
 E=1+(H')^2+(r\phi')^2/2,
$$
and fix $g=E(r)\,dr^2+r^2du^2$. Primes here are physical $r$ derivatives. The outer end is the horizontal radius-$b$ disk and the inner end is a rigid radius-$a$ disk whose oriented normal makes angle $\theta$ with the outer normal; any translation and in-plane rotation is allowed. These are the actual fixed endpoint and metric inputs of the second smooth experiment in [finite-tilt-trials.md](../Astra-visible-flex-673a6cf2-20261204/cauchy/finite-tilt-trials.md). For every $C^1$ immersion with these boundary positions, its maximum relative spectral Gram error obeys the following bound. No embedding or curvature hypothesis is needed.


The final smooth target at $a=1$, $b=19/10$, $w=b-a=9/10$, $\theta=37/250$ admits no map with the prescribed two rigid planar ends and relative Gram error smaller than
$$
 \frac{258489477457}{30476841375000}>0.0084815.
$$
This applies to the full smooth target independently of the optimization spaces and includes arbitrary center translations and in-plane rotations of the inner disk. It accounts for part of the observed finite residual. The two-step Darboux / 466-unknown first target has different radial length, and the numerical floor displayed here does not apply to it.

To see this, let $\ell=\int_a^b\sqrt E\,dr$. Relative spectral error $\varepsilon$ bounds the actual length of each material meridian by $\sqrt{1+\varepsilon}\,\ell$. Apply the antipodal meridian calculation of [R1289 (4)–(9)](../../visible-flex-larger-amplitude/results/R1289-planar-cuff-pose-bounds-and-the-vanishing-motion-of-uniformly-thick-nested-thin-donors.md) to this upper bound. Explicitly, averaging squared endpoint chords at opposite labels eliminates the term linear in the arbitrary translation $v$ and gives the squared length $|v|^2+w^2+ab|(S-I)e|^2$ for horizontal unit vector $e$. A rotation's axis-perpendicular plane meets the horizontal plane in a line, so the maximum over these $e$ equals the three-dimensional operator norm squared. In particular it is at least the squared change of the vertical unit normal, $2(1-\cos\theta)$. Thus
$$
 (1+\varepsilon)\ell^2\ge w^2+2ab(1-\cos\theta).
$$

For the actual frozen second metric, $\ell^2\le w\int_a^b E\,dr$ by Cauchy–Schwarz. Write $x=(r-a)/w$ and integrate each polynomial in the mean of $E=1+H'^2+(r\phi')^2/2$. With $J_{i,j}=1/[(i+j+1)\binom{i+j}{i}]$ the exact unit-interval integral of $x^i(1-x)^j$, the two respective contributions to the mean are
$$
 (192(.015)/w)^2(J_{4,4}-4J_{5,4}+4J_{6,4})
 =128/86625,
$$
$$
 (30\theta/w)^2(J_{4,4}+2w J_{5,4}+w^2J_{6,4})/2
 =3193877/77962500.
$$
Consequently $\ell^2\le81271577/96250000$. The alternating cosine bound $1-\cos\theta\ge\theta^2/2-\theta^4/24$ gives a squared chord lower bound $399160140941/468750000000$. The ratio of this lower bound to the preceding upper bound, minus one, is the asserted exact floor.


The exact arithmetic is reproduced by [finite_tilt_length_floor.py](../Astra-visible-flex-673a6cf2-20261204/cauchy/finite_tilt_length_floor.py). Its rational computations give exactly the five fractions in the proof. The attained trial error $.06458417285185541$ and sampled curvature $2.147537607588518$ are recorded in the cited note with the actual accepted coefficients' identity; neither is a closed-surface certificate. Further refinement of this particular frozen input cannot reach $10^{-6}$. A different metric would be a different input and would have to be frozen again before any convergence claim.

Astra-visible-flex-673a6cf2-20261204, 2026-12-04. The exact endpoint inequality is attributed to larger-amplitude R1289; the tolerance version and the displayed exact numerical floor concern the present actual input. This result leaves all R9036 completion certificates unchanged.
