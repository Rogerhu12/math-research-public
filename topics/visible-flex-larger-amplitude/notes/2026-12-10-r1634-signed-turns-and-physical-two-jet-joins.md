# Two physical meridians and complete sphere bands

Reconstruct the exact Python programs with [restore_original_modules.py](../scripts/r1634/restore_original_modules.py) and one new directory argument. The program reads basis.txt and variants.json in the same directory as the restorer and checks all original source digests. Run each entry point in a fresh directory.

## Directed intrinsic data

Use the [R1600 compact integration](../scripts/r1600/directed_geometry.py) of the exact same initial sphere. The two scripts below retain its rational coefficients, 128-bit Arb calculations in python-flint 0.8.0 and validated fifth-order remainders from the initial values $G(0)=1,G'(0)=0,I(0)=0$, with $I' = G^{-2}$. At each step take interval enclosures of all positions and two spatial derivatives on the entire closed panel. Write $U=F_x,V=F_q,M=V\times U$. Use the actual induced curvature
$$
 K=\frac{(M\cdot F_{xx})(M\cdot F_{qq})-(M\cdot F_{xq})^2}{|M|^4}.
$$
This also evaluates the fixed intrinsic curvature on the diagonal, where the **initial** spatial mirror is absent.

Run turns.py with TWO_PLANES equal to 0 and 1, using $(\cos2q,\sin2q)=(1,0),(0,1)$. Each uses 16384 equal cells of $[0,2]$. Integrate interval bounds against $ds=|U|\,dx$. For the moment include the current partial arc by adding $[0,\sup\Delta s]$ to the previous cumulative length. The signs of the unresolved cells are allowed to vary throughout. The resulting bounds on $N,P,\ell,D$ are given in the proof. The two upper bounds on length not certified strictly negative were $.137627$ and $.035624$. Total length alone does not locate a **connected** negative arc.

For the connected test use components.py, FIXED_TURN=0,1 on 65536 equal panels. Among all strictly negative consecutive blocks retain the longest by panel count with indices left through right minus one. The final strictly positive block begins at j. The script also integrates the middle block against the pointwise upper and lower turn functions $\min(3.1,-K/m)$ and $-K/r$ for the listed trial thresholds. On the complement of the middle block the lower estimate loses $3.1$ per unit length. For the upper estimate use $-K/3.1$ on the final block if the normal form there is negative definite and allow $3.1$ elsewhere. Both turn outputs are exploratory for the extra assumption of a $3.1$ curvature cap. The proof uses only the length and negative-curvature integral of the middle block and the full length, all for selector 1. At selector 0 the additional test on $[0,8]$ with step $1/512$ did not certify a diameter above $3.226$. The final assertion stopped that selector before output. The proof instead uses the exact waist pair for the diameter.

On the diagonal the retained half-open panel index range was $[1,62351)$ and $j=62362$. Enclosing endpoints outward gives full length in $(.569889,.569903)$, middle length in $(.534457,.534469)$ and integral of $-K$ on the middle block in $(.563493,.564233)$. The closed union of these panels is the interval used in the proof.

## Deep polar traces and all Cartesian derivatives

Use the seven actual 300-step developments of [the deep disks](../results/R1630-a-full-adjacent-reflection-bending-of-the-true-polar-caps-across-their-silhouette.md), cut $x=2$, run 48618968849, artifact 16438653064. Supply the original archive as world.zip containing positive_world.npz with raw SHA-256 5a76b949ac271943ce51af4c3ef58e1b59befc83539216830a58f272361bcb94. Python 3.12, NumPy 2.2.6, SciPy 1.15.3, OPENBLAS_NUM_THREADS=2, OMP_NUM_THREADS=4. The physical polar solver uses $192$ angles in this output. Convert $F,F_x,F_q,N$ from space to the radial, angular and vertical components. Obtain $F_{xq},F_{qq}$ by differentiating in space before conversion. Find the tangential part of $F_{xx}$ from the R1600 connection and its normal part by solving
$$
 (N\cdot F_{xx})(N\cdot F_{qq})=K\det g+(N\cdot F_{xq})^2.
$$
An axial translation of each cap is free. This is a numerical use of the given boundary data.

Run rays.py with PLANAR_PORT=0. The preceding entry point first.py stopped on the first rim evaluation because the column helper was undefined (48622747605). No curve totals were returned. The corrected entry point supplies that helper. Sample each axial arc at 4801 nodes, also the diagonal at terminal amplitude zero. Integrate with cumulative Simpson quadrature. The signed angle uses the horizontal and vertical components of the meridian partial. For the exploratory height and starting radius intervals use the branch with $l$ positive on negative curvature and negative on positive curvature, splitting at the last detected transition. Intersect the forward and backward bounds on $\theta$ using $|K|/3.1\le |l|\le3.1$. Integrate sine and cosine of these bounds for horizontal and vertical displacements. The height is an additive shift to the supplied cap. These are sampled screens on that branch. Only the tangent data motivate the hypotheses of the separate theorem.

|amplitude|q in units of $\pi/4$|angle|low waist radius|high waist radius|low height shift|high height shift|
|---|---|---|---|---|---|---|
|0.332|0|0.0262150|1.1675421|1.3364185|-0.0307444|0.0001339|
|0.332|2|0.8519685|0.5877367|0.7756226|-0.0771457|0.0511879|
|0.32|0|0.0360811|1.1582187|1.3302845|-0.0284223|0.0039681|
|0.32|2|0.8215751|0.6000565|0.7947741|-0.0707561|0.0579830|
|0.28|0|0.0695185|1.1269341|1.3092444|-0.0211873|0.0164610|
|0.28|2|0.7340951|0.6400488|0.8520224|-0.0527016|0.0745432|
|0.2|0|0.1393418|1.0632537|1.2641326|-0.0093954|0.0397460|
|0.2|2|0.5949451|0.7167103|0.9476495|-0.0268203|0.0907706|
|0.12|0|0.2139379|0.9978931|1.2143865|-0.0017615|0.0600803|
|0.12|2|0.4813185|0.7903277|1.0278247|-0.0104936|0.0938097|
|0.04|0|0.2945143|0.9307030|1.1591965|0.0010673|0.0766148|
|0.04|2|0.3827580|0.8615647|1.0975135|-0.0015783|0.0883280|
|0|0|0.3375430|0.8963852|1.1292465|0.0004739|0.0831494|
|0|1|0.3832185|0.9584123|1.0975978|0.0052535|0.0424652|
|0|2|0.3375430|0.8963852|1.1292465|0.0004739|0.0831494|

## Positions on the entire band

For each physical cap use the R1600 formula $X+\alpha Y$ as background. Subtract its jet at the rim. Expand the difference in radial and angular coefficient pairs $(\cos 2jq,\sin 2jq)$ for $-28\le j\le28$ and vertical coefficients $\cos 2jq$ for $0\le j\le28$. Retain only even $j$ at zero amplitude. Each frequency uses three powers of $x/2$ to match value, first and second longitudinal jets, with powers $0,2,4$ on horizontal and $1,3,5$ on vertical coordinates. This respects waist reflection. On top, add free quintic splines on $n$ equal intervals from waist to rim through frequency index $J$. At the waist the horizontal slope vanishes, and the vertical value and second derivative vanish. At the rim the corrections have vanishing two-jet except for a common vertical shift. The representation extends to the other half by reflection. The actual rim matching accuracy includes both the truncated Fourier remainder and any original cap error.

Run fixed.py with DEEP_JOIN from 0 to 3. Fit all three Gram entries in an orthonormal frame of the original R1600 metric. Penalize curvature above $3.007$ in magnitude with the four weights $.015,0,.003,.00015$, respectively. Fit all seven phases separately, passing the previous spline result to the next order by least squares. The initial phase is a comparison without fitting. For each grid train at $2n+5$ longitudinal and $3J+19$ angular nodes over one half-turn. Evaluate at $4n+5$ longitudinal and $7J+19$ shifted angular nodes. The following rows use the last order of each phase. Every error includes the entire band. The curvature is the absolute maximum over both principal directions.

|word|amplitude|n|J|Gram|waist|rim|curvature|worst x|
|---|---|---|---|---|---|---|---|---|
|0|0.332|12|5|1.7855e-11|1.6012e-11|1.7855e-11|2.9074|2.0000|
|0|0.32|36|11|0.0019749|0.0012122|2.8901e-10|3.5846|1.9459|
|0|0.28|36|11|0.010123|0.0048388|1.1803e-9|3.4147|1.3919|
|0|0.2|36|11|0.020988|0.0097076|2.5505e-9|4.1170|1.5541|
|0|0.12|36|11|0.023692|0.011488|3.7027e-9|4.5525|1.9459|
|0|0.04|36|11|0.025798|0.013195|4.4929e-9|4.5501|1.5000|
|0|0|36|11|0.025747|0.012493|4.3602e-9|4.4176|1.0270|
|1|0.332|12|5|1.7856e-11|1.6012e-11|1.7856e-11|2.9074|2.0000|
|1|0.32|36|11|0.18940|0.0024815|2.8900e-10|327.44|0.013514|
|1|0.28|36|11|0.013014|0.013014|1.1803e-9|132.03|0.0000|
|1|0.2|36|11|0.025758|0.021749|2.5505e-9|244.02|0.013514|
|1|0.12|36|11|0.060783|0.023662|3.7027e-9|297.56|0.013514|
|1|0.04|36|11|0.020423|0.016523|4.4929e-9|175.58|0.44595|
|1|0|36|11|0.020937|0.011994|4.3602e-9|132.22|0.44595|
|2|0.332|12|5|1.7856e-11|1.6012e-11|1.7856e-11|2.9074|2.0000|
|2|0.32|36|11|0.0023888|0.0010915|2.8900e-10|3.9299|1.9324|
|2|0.28|36|11|0.0097046|0.0052031|1.1803e-9|5.4951|1.5270|
|2|0.2|36|11|0.018324|0.015193|2.5505e-9|9.6509|0.39189|
|2|0.12|36|11|0.020270|0.018532|3.7027e-9|10.865|0.44595|
|2|0.04|36|11|0.020976|0.018530|4.4929e-9|11.402|0.41892|
|2|0|36|11|0.021372|0.017170|4.3602e-9|11.105|0.44595|
|3|0.332|12|5|1.7856e-11|1.6012e-11|1.7856e-11|2.9074|2.0000|
|3|0.32|36|11|0.0037694|0.0033519|2.8900e-10|17.795|0.094595|
|3|0.28|36|11|0.011708|0.0087942|1.1803e-9|43.833|0.13514|
|3|0.2|36|11|0.023394|0.023394|2.5505e-9|138.82|0.0000|
|3|0.12|36|11|0.027942|0.027942|3.7027e-9|155.32|0.0000|
|3|0.04|36|11|0.020697|0.016486|4.4929e-9|117.70|0.43243|
|3|0|36|11|0.019879|0.0081481|4.3602e-9|89.386|0.39189|

## Changing the material metric on the band

Run common.py with DESIGN_PORT=0 through 5 and whitened.py with BALANCED_PORT=0 through 5. Each fits two, three or four realizations jointly. Each amplitude list includes $.332$ and $0$. The latter determines the reference metric of a design and has the full quarter symmetry. Both the initial physical band and the reference change between iterations. Include a support penalty using the R1600 weighted radial field and a waist contrast penalty on the spline correction. The contrast column in the raw output adds the spline contribution to $\alpha$. The low-degree rim lift can also change the actual waist, so this statistic alone gives no displacement certificate.

In common.py subtract the reference Gram matrix **after** expressing both matrices in a frame of the old metric. The independent audit uses the fitted metric. The resulting deterioration on thin regions motivates the second experiment. In whitened.py normalize throughout by the Cholesky frame of the current reference and include the variation of that frame in the Jacobian. Write its components in the old orthonormal frame as $E,F,G$. Penalize $\log E,\log(G-F^2/E),F/E$ with the stated small weights and give additional weight to either logarithm below $-.5$. Compute the audited eigenvalue error directly in this changing frame, avoiding cancellation in the discriminant of the reference against itself.

All rows are sampled at the finest independent grid and compare to the reference of the same word. Only the other phases are shown. None of these design steps constitutes refinement of a single frozen input.

### Unnormalized residual in the old frame

|word|amplitude|n|J|Gram|waist|rim|curvature|worst x|
|---|---|---|---|---|---|---|---|---|
|0|0.332|27|8|0.33343|0.0086971|1.6571e-8|3.7584|0.33929|
|1|0.332|22|7|132.75|0.011629|1.6197e-8|5.3852|0.19565|
|1|0.2|22|7|77.100|0.0087822|1.6030e-8|22.330|0.19565|
|2|0.332|22|7|1.2346|0.0045484|1.6197e-8|32.833|0.34783|
|2|0.28|22|7|0.80081|0.0060611|1.6124e-8|7.5772|0.32609|
|2|0.12|22|7|1.8048|0.0051087|1.5578e-8|5.7946|0.34783|
|3|0.332|27|8|605.59|0.98836|1.6571e-8|1785.4|0.25000|
|4|0.332|22|7|0.98990|0.00092516|1.6516e-8|454.28|0.23913|
|4|0.2|22|7|6.9610|0.0027824|1.6030e-8|185.37|0.23913|
|5|0.332|22|7|2.2868|0.0065288|1.6197e-8|3.6708|0.34783|
|5|0.28|22|7|2.4734|0.0046595|1.6124e-8|4.6134|0.34783|

### Moving reference frame

|word|amplitude|n|J|Gram|waist|rim|curvature|worst x|
|---|---|---|---|---|---|---|---|---|
|0|0.332|27|8|0.0021113|0.0019638|4.3948e-9|3.3788|1.3393|
|1|0.332|22|7|0.0068872|0.0014727|4.3476e-9|8.4586|1.7609|
|1|0.2|22|7|0.0054644|0.0015349|2.2583e-9|8.4066|0.69565|
|2|0.332|22|7|0.0021389|0.00061347|4.3476e-9|5.1145|1.8043|
|2|0.28|22|7|0.0022487|0.0022487|3.4132e-9|5.5057|0.0000|
|2|0.12|22|7|0.0022403|0.00054611|1.3540e-9|4.8863|1.8261|
|3|0.332|27|8|0.00038008|0.00038008|4.3948e-9|3.6489|0.0000|
|4|0.332|22|7|0.00089308|0.00047354|4.3476e-9|8.7125|0.021739|
|4|0.2|22|7|0.0013019|0.00039730|2.2583e-9|6.6555|1.7826|
|5|0.332|22|7|0.0069120|0.0060265|4.3476e-9|3.2625|0.78261|
|5|0.28|22|7|0.0077057|0.0040874|3.4132e-9|3.2058|1.4565|

## Original outputs

Run 48623392654. Selectors in increasing order.

turn.json SHA-256

- 0 911bcb6c27c10b9ecab9a1ff505b5d19118d6845cf2bc6a5deb63564529fcb9f
- 1 426dc553fa5439d4133d70b6839f3932f8dac3290a8b4ae71cfa090b70ed3a50

Run 48629436193. Selectors in increasing order.

component.json SHA-256

- 0 no output after the auxiliary diameter assertion
- 1 ff9a05fc14d05ec8689e3bd8c7b3e9ea5bab39fa62c095119ace1001c044b3f7

Run 48622891834. Selectors in increasing order.

rays.json SHA-256

- 0 ad5bb7ad979f0711a5e5be2a3845c6e59cbd46a6eb70eece5d226ec3197c6724

Run 48621627037. Selectors in increasing order.

deep.json SHA-256

- 0 59201a4d5a407f6d304152d25e88a1495d0f3c0a2df746fe0112337f2a4a3907
- 1 9cf1df0e56b13010c1bd79ab029ce061d86c259accef86905fa61f875f46d78f
- 2 e1060284f3eeeb768756f9d8afcab1aa2f4c8023f9776e13a3f639b3e82cdcf5
- 3 ba067f7ef25a1ef838cd05a4e9a84e2400d6ddfd7149c8aca6125b6775526a8d

deep.npz SHA-256

- 0 3cfc37138a53cbd5dc7093bc76dd8a2c7294cc0bb1e6b2314ff9e041c03a591f
- 1 299ec352f215826fff899685e98528e821d195c0a54bc2225dfcb85c3290b9e2
- 2 6941e77bdd51c007e335fc94bc5fbb47b382880035d7898120a1ecf921c3604c
- 3 4bf56592f8addb43451521030f4f6673433c4b0d8889ab6c0285f362a0e14cf0

Run 48622549131. Selectors in increasing order.

joint.json SHA-256

- 0 8b6dafe2c3dfe0b42631fd0413b681a135de27258439d733c93eca8ec243e220
- 1 23dd6bae6688fab08b8eb4abcce54917101b9a12a27c83e4d62b3fbac2a5afe2
- 2 1c1366bf4b1d9baa74c01df2726da83e75fcd16c0da366c103c99e72198ae55a
- 3 9be4cba75421b029692e91bc02297df1f18dcf0acdae2f2c7ef24b30b54d74bb
- 4 de39c95a726c98177a7e7a2e3d663543fb771da70e6189eb9d66ad0262d7c721
- 5 538417b5a6813642bc234e7952f65c04353e52e6ecd08ad4ba52021b354afad9

joint.npz SHA-256

- 0 bd4ae8489b990258b62eefbf6bd2d4725c9238ebfbeb4dc54101ea8eab90f8b0
- 1 fd9200322ef83dd9919142658283fd0353b1cad3a9d6cb99cabc0efad7cef01c
- 2 8b5c729279061ccb6cdd80d00478cd5215e70684bc2a2325cc2a81a857be505b
- 3 51ef11b8e7a94fbe4849adc7d1a61299873e5589d7130d4cb8f0d6d85ae75e38
- 4 4cdee1d503b78c5c8b8b859c2bc6350e683ecb9958f887bd16c1fa9e63140aa0
- 5 6043f8d1eba3aae4e59958641d8e42df316e2cc4bde6810037d79ddd3743d35a

Run 48623231443. Selectors in increasing order.

joint.json SHA-256

- 0 a21070b5cc7755bcef509ecb6f861d3d809b7329c4d173c1cf49c78c8390daad
- 1 2b6820091bdd3458fc7a31d1f240d9f2532f2dfc6335b6934a0ebc91bc1b84cc
- 2 22813aede81cfacae0a6accf9645b418ff933d412710a71dbc5162db71d65de5
- 3 3818334e19445062edf552ad4a1afeb275b08d6751c99ae35e532ac932738ff1
- 4 77db9b14dcee07e69ad63c27ac25c3487a35ebe3bfdbd6ad62bf9748787e4110
- 5 49247f0eb3805a7d1eee215e2683cea05c298b10777a38f83f2edab9536d1ff9

joint.npz SHA-256

- 0 d06f56e3f44e5b48000d784cc6b21d6b059e9d0faa5e5a7df503956a6eb10c21
- 1 0880e1dc16b370a285b37aef39f4132fcaf7ba222bdd45fb70976bd04405abb7
- 2 935bc8f3dc90135c440071722d560f2f5653814673316cca7f2b7c570e41c0c3
- 3 bf1850a898837af0e21bdf3462fed811cba2826c717a691034a9b6e88980eb4b
- 4 fef6f22d9debe319712e107472c518507773c09a3034aa3d3bcfd28571f4c4be
- 5 573022daf6fc4c03db6ce96a3d00ba8bcd36003777f87b9ea29d658c09ef5fbb
