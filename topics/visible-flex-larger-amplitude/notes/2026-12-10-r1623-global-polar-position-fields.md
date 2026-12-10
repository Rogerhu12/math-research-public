# Whole closed physical fields, including a free polar disk

Start on R1600 with the analytic position $X+\alpha Y$ in its original cylindrical basis. Fix the **full initial metric** $g=I_e$. Unlike the fixed seam two-jet experiment of R1619, the correction is one field on the whole hemisphere, including $x\ge4$. At the equator fix the first two meridian derivatives, allow a free planar waist and charge 30 times the change of half the difference of the two radial intercepts. This penalty limits drift toward the initial solution; the actual drift is reported. Mirror through the equatorial plane. For $\alpha=0$ keep only multiples of four in the cylindrical frame, so the adjacent mirror holds there. For nonzero $\alpha$ use the two axis mirrors. These are separate fits, not a continuous solution.

For horizontal complex index $2j$ in the rotating frame the actual Cartesian frequency is $2j+1$. For vertical cosine index $2j$ it is $2j$. Use, with $t=r/r(4)$, radial functions
$$
 t^{|2j+1|}(1-t^2)^i,\qquad t^{2j}(1-t^2)^i
$$
respectively on the disk ($0\le i\le d$; horizontal $-J\le j\le J$, vertical $0\le j\le J$). These give ordinary polynomials in Cartesian disk coordinates. Compute the last three coefficients of each quintic clamped spline on $[0,4]$ by copying the three meridian jets from the outside. This permits all retained angular modes of the boundary data to respond without adding a soft seam constraint. Every shift of orders transfers the entire physical correction by sampled one-dimensional least squares. The fitting and auditing operators use the actual relative Gram spectral error and current principal curvatures and weighted support as in R1619. The independent audit adds a mesh of step .008 on the last .144 before the seam. These are samples, not enclosures.

[Source](../scripts/r1623/free_pole.py), Python 3.12, NumPy 2.2.6 and SciPy 1.15.3, OPENBLAS_NUM_THREADS=2, OMP_NUM_THREADS=4. FREE_FIELDS=0,1,2; all orders, knots, angular grids, damping parameters and stops are in the source. The initial directional checks differed by less than $4.18\,10^{-9}$. Report all Gram maxima, then the finest wall and disk maxima, waist maximum, signed drift from the nominal $\alpha$, largest absolute curvature, minimum weighted support ratio and worst meridian location.

|word|$\alpha$|Gram orders|wall|disk|waist|drift|curvature|support|$x$|
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
|0|0.332|6.662e-16/6.667e-16/6.700e-16|6.700e-16|6.664e-16|4.441e-16|0.000|2.910|0.6680|1.300|
|0|0.331|0.0001477/0.00009870/0.0001322|0.0001322|0.000001144|0.00005349|4.346e-7|3.026|0.6693|0.1333|
|0|0.32|0.001819/0.001287/0.001382|0.001382|0.00005175|0.001273|0.00002893|3.091|0.6834|0.1667|
|0|0.28|0.008087/0.007645/0.008925|0.008925|0.0003766|0.008925|0.0001598|3.576|0.7204|0.000|
|0|0.24|0.01420/0.01158/0.01334|0.01334|0.0005737|0.004910|0.0001001|3.270|0.7404|0.1333|
|0|0.16|0.02164/0.009881/0.007168|0.007168|0.0004619|0.003008|-0.00007110|3.264|0.8211|0.1333|
|0|0.08|0.01241/0.004683/0.005716|0.005716|0.0002676|0.002956|-0.00004803|3.461|0.8897|0.1667|
|0|0|0.006854/0.002677/0.001168|0.001168|0.00001406|0.0002834|0.000|3.021|0.9581|0.3667|
|1|0|0.007441/0.002671/0.001399|0.001399|0.000005278|0.0004987|0.000|3.049|0.9504|1.500|
|1|0.16|0.02214/0.01012/0.007760|0.007760|0.0006184|0.004148|-0.00001679|3.216|0.8170|1.188|
|1|0.28|0.007830/0.007205/0.008160|0.008160|0.0004050|0.008160|0.0001258|3.278|0.7213|0.000|
|1|0.32|0.001793/0.001276/0.001334|0.001334|0.00005179|0.001334|0.00003022|3.018|0.6834|0.000|
|2|0|0.007160/0.001434/0.001115|0.001115|0.000002854|0.0004179|0.000|3.075|0.9515|0.2941|
|2|0.08|0.006900/0.004777/0.004578|0.004578|0.0003865|0.002053|-0.00007161|3.377|0.8833|0.5588|
|2|0.24|0.01210/0.01012/0.008643|0.008643|0.0006500|0.007361|0.0001873|4.343|0.7511|1.324|

In each case the worst sampled defect is outside the disk. At zero the best finest error improves from about .00178 on the measured jets of R1619 to about .00112. It remains far above tolerance; even more so in the interior of the amplitude range. These observations concern only these solves, not all possible extensions.

Run 48602781097; words in increasing order.

free.json (SHA-256):

- 0: 9eac769a31b277e36e0dd1fa8a23ff1378eb964f60e22d5098116b7633eff830
- 1: 9d35f68990a4b278ff7bca10776c779159e79e7539379bd0e1d6bb2ed6800d32
- 2: 178437decd560e5d40befa74abf4066bda124e312defabf9b9dcd353f89b1d16

free.npz (SHA-256):

- 0: a0c8534547c13529c38149a8c60cf5f9d19d5ea1ad6ca11ca94b92ddcb60b2e7
- 1: 9528534d0ac4cedf2812bb063d862d8513af872d63b146001bf68f38c52615fd
- 2: 264c4aa29c07e0b336fc22aefe0b9adcd39ce01ace549f1ec2ce419a233a06fd
