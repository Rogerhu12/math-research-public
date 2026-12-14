# R3453. Refitting the interior with independent angular harmonics

Keep the R2698 metric and the R3389 motion. In the R3397 notation replace its field $sA$ by $D$ with the same time factor. Use the exact array of [run 49251127774](https://github.com/Rogerhu12/math-research-public/actions/runs/49251127774) artifact 16733178566, whose harmonic count per coordinate is 17. The resulting full-motion price is below $.924710$ ppb. The true peak decreases from that of R3389 by more than $.03723903$ times the interpolation parameter. R3437's shorter version is also available.

**Field.** On $[0,3.2]$ apply R3353's open quintic spline convention on the original shoulder knots. The angular modes are $\cos((2j+1)\phi),\sin((2j+1)\phi),\cos(2j\phi)$, $0\le j<17$. Extend by the reflection $D(-x,\phi)=(D_1,D_2,-D_3)(x,\phi)$. Odd parity here refers to the third Cartesian component. In that component use $c_0=0$ and $c_1=c_2x_1/(x_1+x_2)$ exactly, so the second derivative also vanishes at the waist. In each of the first two components the first two controls agree, with first-component angular column $j=0$ on those rows reset to minus the sum of the higher ones, fixing the marks. The last six rows vanish. Extend by zero on the other chart. The search used seventeen radial control profiles per angular harmonic, pairing shifted cubic splines evenly for the first two components and oddly for the third, with the central odd profile formed by multiplication by $x/.14$. On sampled radial cells it used both endpoints and the midpoint.

**Geometry.** By R3397's local power sums the field has position, first and second derivative bounds $4.913\cdot10^{-12}$, $1.184\cdot10^{-10}$ and $1.255\cdot10^{-8}$. Use R3397's stretch $.19$ on the shoulder and R3157's normal rotation bound $5.3d$ with $d=1.184\cdot10^{-10}$. For Hessian charge $h=1.255\cdot10^{-8}$,
$$
 3.02378(82+d)d+301(5.3d)+h<.0000671.
$$
The R3458 comparison and R2694 support estimates persist, with no change to the disk. The marks are unchanged and the perturbation vanishes at both ends. Thus reach, amplitude, all prescribed positions and neighborhoods, and the previous accurate arcs persist.

**Enclosure.** [Run 49252922828](https://github.com/Rogerhu12/math-research-public/actions/runs/49252922828) uses the R3397 test with the new column, without radial mixing. Relative to the initial differential each knot interval has perturbation norm bounded by $e$, its derivative bound divided by $.22476$. If the original R3361 price plus $J_i=10^9(2.000002+e)e$ is below $.805$ ppb use that sum. Otherwise use R3397's radial, angular and time mesh and the retained node indices 461 through 1488. With $J=1.054$ bounding all $J_i$, the uncut surrogate costs below $1.38+1.321J$. The native, spectral, correction and frame masses are bounded by $1.790,.008,.000693,4.667$ and there are 45 correcting columns of absolute clock sum below $11$. Use R3429 arithmetic where applicable, R3381's $.023$ and $.002$ reserves elsewhere. With the spatial bound $m$ before the time charges use
$$
 1.020\max\{.0034(1.38+1.321J),m+.000201\}+.000201.
$$
The maxima before the final arithmetic allowance, in residue order, are below $.885983910,.919715209,.924709889$. The three residue classes verify all 1125 cells including a $10^{-7}$ ppb allowance for the final arithmetic, giving a maximum below $.924710$. The unchanged pieces are covered by R3429 and R3389. The interpolation variance is at most $2.78\cdot10^{-10}$ ppb by squaring the relative derivative bound. Apply R3397 with R3421's actual lower bound to conclude.

ZIP, field array and verification reports in residue order, SHA-256

    b3098eb4e0b04032590cc5d1675f8950f19880caf4cfab1c956c8b1e441614bd
    dcd633561bc71fb668dfd4031392b61b4a5d5a9f42131119deeef85e3d67eda9
    4e4d05240f496bfe606b2d82331292cc402286c47019ea870f361b75218461dd
    e492c2a13d85e11ac38d8931218db69e8c78299910fa324ac35c810edc65d257
    48df7b48c4131e55280940c6358c6417d31f8ff80e36cd8de0da9d2ca19b9657
