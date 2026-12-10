# Full height, actual waist contrast and common spatial metric

Use Python 3.12, NumPy 2.2.6, SciPy 1.15.3, OPENBLAS_NUM_THREADS=2 and OMP_NUM_THREADS=4. The geometric witness script also uses python-flint 0.8.0. Run [restore_original_modules.py](../scripts/r1643/restore_original_modules.py) with a new directory to reconstruct all three original modules.

## Full physical designs

Use world.zip as in [R1634](2026-12-10-r1634-signed-turns-and-physical-two-jet-joins.md) and ref.zip containing the original joint.npz of R1634's word 3 in the moving frame. These are artifacts 16438653064 and 16444066607. The byte checks are in the program. Start with its actual $n=27,J=8$ endpoint splines. For each intermediate amplitude interpolate the transferred spline coefficients by amplitude fraction and use that phase's own polar boundary correction. The first version initial.py (run 48630685324) omitted the weight of the lower support penalty and stopped before the first fit. The restored fit.py sets it to $.23$.

Use WHOLE_RISER=0 through 7. Each word changes the whole initial band, the adjacent-reflection band and any indicated intermediate bands. Each keeps a separate vertical shift for each physical cap. The fitted reference metric is the final quarter-symmetric one, with eigenvalue error in its current Cholesky frame. As in R1634 the lower radial support and peak curvature enter through active inequalities.

For the initial sphere impose penalties at a proposed radius $B$ on the norm of every band point and the allowed axial shift computed from $B$ on a dense grid of the original polar cap. Compute the actual waist difference divided by two, including the low modes and original rim lift. Target $.203B$ for that quantity. Use the curvature target $4.94/B$. These are soft terms. Audit both the real contrast and all radii after fitting. A designed threshold cannot be used to certify the resulting motion.

Use three orders $(25,8),(34,10),(43,12)$ for two states, $(16,5),(23,7),(29,9)$ for three or four states and $(12,4),(16,5),(21,6)$ otherwise. Allow 55,48 and 44 damped normal iterations. The number of angular and axial samples at training and audit is as in R1634 at those orders, with a shifted angular audit grid. The independent cap scan in the fit uses 4101 points on $[2,43]$ on each of the two axes. The table shows all poses of the fine audit. The last phase is its own reference, so its near-zero Gram column has no bearing on agreement with other phases.

|word|B|phase|n|J|Gram|curvature|shift|half contrast|band radius|initial cap radius|
|---|---|---|---|---|---|---|---|---|---|---|
|0|1.64|0.332|43|12|0.007715237|7.129455|0.1710848|0.3326213|1.546977|1.731758|
|0|1.64|0|43|12|2.294282e-16|8.329639|0.2171597|0|1.390194||
|1|1.666|0.332|43|12|0.00378122|6.748593|0.1475836|0.3379745|1.535501|1.71442|
|1|1.666|0|43|12|6.661338e-16|7.056597|0.1967922|0|1.379778||
|2|1.615|0.332|29|9|0.01506789|4.672419|0.1568452|0.3274226|1.539969|1.721224|
|2|1.615|0.2|29|9|0.01256314|4.17736|0.1924837|0.1949051|1.488104||
|2|1.615|0|29|9|2.242115e-16|4.070817|0.2058377|0|1.384372||
|3|1.64|0.332|29|9|0.01407562|5.16181|0.1504195|0.3329097|1.53685|1.716498|
|3|1.64|0.28|29|9|0.005029593|4.588796|0.1679975|0.2802196|1.518405||
|3|1.64|0.12|29|9|0.01108509|4.228434|0.1970607|0.1229198|1.446956||
|3|1.64|0|29|9|2.304585e-16|3.950065|0.2029369|0|1.382893||
|4|1.66|0.332|21|6|0.01300434|4.423613|0.09732784|0.3377834|1.511824|1.678168|
|4|1.66|0.32|21|6|0.006775604|4.497353|0.1018546|0.3354078|1.507739||
|4|1.66|0.28|21|6|0.004620253|4.099955|0.1136347|0.2963407|1.492455||
|4|1.66|0.2|21|6|0.008499277|3.999275|0.132014|0.2121974|1.458745||
|4|1.66|0.12|21|6|0.00987592|4.257269|0.1446224|0.1268379|1.421308||
|4|1.66|0.04|21|6|0.00466455|4.792414|0.1515706|0.04221618|1.380125||
|4|1.66|0|21|6|2.593145e-16|3.894991|0.1524896|0|1.357899||
|5|1.63|0.332|21|6|0.01762434|3.939873|0.1340007|0.3316119|1.528924|1.704509|
|5|1.63|0.28|21|6|0.00872303|4.038595|0.1524278|0.2814985|1.510789||
|5|1.63|0.2|21|6|0.009931475|3.977391|0.1703905|0.2071217|1.477138||
|5|1.63|0.12|21|6|0.009782113|4.240515|0.182084|0.1238878|1.439468||
|5|1.63|0|21|6|2.247391e-16|3.931194|0.1882398|0|1.375469||
|6|1.655|0.332|21|6|0.01296921|3.656018|0.06552028|0.3361573|1.497561|1.655835|
|6|1.655|0.32|21|6|0.009805643|3.595161|0.06907998|0.3307519|1.492997||
|6|1.655|0.28|21|6|0.006243793|3.761783|0.08021852|0.2924248|1.477295||
|6|1.655|0.2|21|6|0.0156336|3.598785|0.09833048|0.2099737|1.443248||
|6|1.655|0.12|21|6|0.01543507|3.537306|0.1111681|0.1232689|1.405737||
|6|1.655|0.04|21|6|0.007169004|3.503316|0.1183276|0.03878464|1.364497||
|6|1.655|0|21|6|2.550443e-16|3.421438|0.1192721|0|1.342222||
|7|1.645|0.332|29|9|0.01284037|4.511463|0.1495936|0.3337732|1.53645|1.715892|
|7|1.645|0.2|29|9|0.008936754|4.697014|0.1848068|0.2049071|1.484276||
|7|1.645|0|29|9|2.316147e-16|4.820936|0.2016021|0|1.382214||

## A fixed mathematical surface for each initial test

The verification uses the **exact original polar disks**. Thus the unshifted rim lift for the initial amplitude is zero. Discard only the roundoff-level numerical initial lift and take the ODE background to be the true R1600 solution everywhere. Keep the actual last-order free controls of word $w$ in p2 from run 48631019983. These coefficients specify a distinct initial surface for each word. No further optimization, smoothing of the shape, dilation or resetting to the target radius is performed.

Use verify.py with RIGID_CAP=0 and gh access to the eight original archives, or use local archives with matching raw joint.npz digests. Recover the effective initial controls by increasing signed horizontal frequency index $-J$ through $J$, followed by vertical indices $0$ through $J$. Compute the first three coefficients at the waist using the same end-condition null space as in the solve. To state exact reflection conditions with binary data, take the first horizontal control equal to the second, and on vertical modes take the first equal to zero and the third equal to three times the second. These are exactly the first derivative condition and the value and second derivative conditions on the open uniform quintic knot vector. Use the other coefficients as read. The last three controls vanish except for the constant vertical shift in mode zero. Take the vertical third-control triple in exact arithmetic. The floating triple in the verifier can only affect the first three spans, disjoint from every selected curvature witness, and has zero weight in the waist value. Treat the other resulting binary numbers as exact reals, on exact rational knots. This convention supplies true matching second jets under reflection and at the cap. The result is about these specified inputs.

A preliminary floating scan uses a proxy for the angular jet. In locate the final component of k uses cosine in place of sine. This can underselect the peak. Every reported witness is independently evaluated with the true sine in basevec. The scan on $x=i/128$, $q=j\pi/512$ selects a single trial point of each band and another on the true cap. A separate radius witness can be chosen independently. For each witness use 128-bit Arb with the directed R1600 march of step $1/4096$ from the original initial values. Pass the interval enclosure of the state at the exact rational node to the spatial formulas. Compute the free spline jets using rational Cox–de Boor recursion with the two standard derivative recurrences. The Cartesian angular derivative multiplies horizontal frequency by $2j+1$ in the moving frame and vertical frequency by $2j$.

With $M=F_q\times F_x$, project the three second derivatives onto $M/|M|$ and call the results $l,m,n$. Using the first form $E,F,G$ in that order, compute
$$
 H=\frac{Gl-2Fm+En}{2|M|^2},\qquad K=\frac{ln-m^2}{|M|^2}.
$$
The lower curvature bound uses $|H|+\sqrt{H^2-K}$ with the lower discriminant clipped at zero. This verification uses pointwise lower bounds only, so neither completeness of the scan nor an error estimate for the optimizer enters the conclusion.

In the following table the band witness is $(x/128,q\pi/512)$, the cap radius uses $i/128$ with positive sign, $C$ and $R$ are lower bounds, and the final column bounds the contrast divided by the whole diameter from above.

|word|x|q|i|d (approx.)|C|R|CR|contrast ratio|
|---|---|---|---|---|---|---|---|---|
|0|250|172|448|.171085|2.06725|1.73175|3.57998|.19208|
|1|250|216|444|.147584|1.32846|1.71441|2.27753|.19714|
|2|245|183|446|.156845|3.40144|1.72122|5.85464|.19023|
|3|245|184|445|.150419|3.40429|1.71649|5.84347|.19395|
|4|242|185|437|.097328|3.30393|1.67816|5.54456|.20129|
|5|241|181|443|.134001|3.33274|1.70450|5.68069|.19455|
|6|219|197|433|.065520|2.65165|1.65583|4.39070|.20302|
|7|246|183|445|.149594|3.20751|1.71589|5.50374|.19452|

The WALLS record uses only the original disks. In particular at $.19$ the product lower witness gives $4.99170$, at $.20$ it gives $5.01322$, and at $.24$ it gives $5.10046$. Only strict violations are used.

## Original outputs

Run 48631019983. Selectors in increasing order.

joint.json SHA-256

- 0 1531019a105648568a3a0065059afa3a1ea749f278ff54aab5e1190b0f2b3b8e
- 1 3987a513d727d1fcc34782aab80c487b92006a8116b2e3239948856da31a1ed4
- 2 8a02c7e132a366cc5ccd064a07e9988d92ce6747f1ea572e9f13249fd01c3071
- 3 20216b51f575e0aa6fe03a6196c8dfd7a9dd938b5fe0a7616ed3ba322934e61c
- 4 2638bd67417d0a9779c5abb3d2c1a8a35014beb87bfba4a239bdd637c231e331
- 5 6a6f5a468dc585cf174b30cdc653879de774c87b3caa2f72b890b166cd96d5fa
- 6 afcf4e32a9172e05c56a8366725d19a15dc720466dbef9efd36fb4cea1cbb4bb
- 7 d87c4eafb3d120fc7c14f81bb0a1954409def2807efe706cea39592147906b1e

joint.npz SHA-256

- 0 e14df44da442e27e66c64ef9f8f8045ae0441c91256ee98796726473a2a3506c
- 1 4be86aeda9a6858aeeec341676479ecd70c60a71ab769e772650f32561b1ad10
- 2 ff6c9022fbccbe1598e7b33fd4b945f5b687c5f4536ec02b02b04ec2b76f6a16
- 3 3189b1027a5be694aa19a6f4162e8efe051b5f21aea76579252e52eff139e9c5
- 4 c8da93343cd07dcfa93ec678aaa2bd364263d083303afe5a1783a5861e1180bc
- 5 70475f8f992d0284f5b836646325afe33e03c76102e238038e13667ebc8ba3a4
- 6 172bf8dc793dbc5e29b7bbb999ec6ce653b510e5d45eb3db427a548627a84e83
- 7 da4c6604bc5fb74b22c0d852048f8975b52743fbf3ccb1e548eacefefb48b381

Run 48641273353. Selectors in increasing order.

frozen.json SHA-256

- 0 55632085cd7e4f998180eba89da94d33bcd50381f2ceddd6c3ab82074c5f37d1
