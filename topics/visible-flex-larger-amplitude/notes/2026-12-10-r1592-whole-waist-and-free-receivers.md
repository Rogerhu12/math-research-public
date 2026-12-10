# Whole-waist test and two physical finite-amplitude receiver designs

The lower-bound input to [R1592](../results/R1592-whole-waist-and-collar-exclusions-for-twelve-physical-metrics.md) is [companion.py](../scripts/r1592/companion.py), WAIST_LABEL 0 through 5, one [R1585](2026-12-10-r1585-physical-polar-responses.md) and one [R1589](2026-12-10-r1589-coupled-physical-budgets.md) directed output per word. It consumes the two physical boxes directly, with no new root selection. Python 3.12, python-flint 0.8.0. Other computations below use Python 3.12, numpy 2.2.6 and scipy 1.15.3. Original data outside the repository are listed by selector at the end; ZIP inputs are specified directly in the scripts. Repacking regenerated numerical inputs requires updating the container identities.

## Finite amplitude, all meridians free

The proof concerns fixed metrics only. For a new design use the actual saved R1589 two-control *nonlinear* states, not the six new directed roots. Solve the full Gauss-Codazzi system using the inverse curvature mass chart. The independently adjustable coordinates are all but two meridian controls, the second and fourth Fourier coefficients of the waist radius of curvature; solve implicitly for the remaining shape, pole and two meridian unknowns. The code restricts the differential of its cost to the linearized solution space by a sparse solve. It minimizes the larger of $\log(CD/9.90)$ and $\log(.202D/\Delta)$, with $\Delta$ the developed waist semiaxis gap, and uses a Newton correction at the candidate design. Each accepted change of meridian changes the physical metric. These are static receiver tests and are not frames of an isometry. Even a successful static receiver would need genuine image variation.

The diameter in this search uses **developed physical points** of both full mirror meridians. At a mirror, the meridional and angular directions are principal. In the curvature mass variables $p,y$ the signed meridional curvature on the mirror is $\lambda\chi p$ because $y=0$. From its waist semiaxis $a$ develop
$$
 \beta'=\lambda\chi p,\quad X'=-\sin\beta,\quad Z'=\cos\beta,\qquad
 (\beta,X,Z)(0)=(0,a,0)
$$
in arclength toward the pole. In an exact closed solution twice the largest radial norm on either axis is a lower bound for the full diameter by central symmetry, not an upper bound. In the finite solve even the exact closing condition needs an independent check. The polar integration uses the square root of the terminal coordinate to avoid evaluating singular heights.

[physical.py](../scripts/r1592/physical.py) uses METRIC_DESIGN 0 through 5. Starting from the furthest converged .255-ratio degree-8 state with $W\le .70$, search at angular orders 8,12,17 with 72,42,20 iteration caps. Evaluate the **last** state of each level in [develop.py](../scripts/r1592/develop.py), PHYSICAL_GEODESICS 0 through 5. This independent polar development starts at the north pole with one Cartesian frame, on 160/224/320 azimuths. It transports the full orthonormal frame and position, including the mixed coefficient. For the meridional derivative use the transported unit tangent, and for the angular derivative use Fourier differentiation of the developed position divided by the physical radius. At the pole use the transported Cartesian limit. The seam diagnostic bounds the sampled deviation of the waist from its mean height and the horizontal part of its meridional tangent. No seam correction was put into this test.

The marked proxy is the largest quarter-phase displacement after axial quarter-turn compensation divided by twice the largest sampled norm. For exact embedded labeled mirror doubles see [R1409](../results/R1409-the-exact-whole-surface-material-quarter-turn.md). Here neither the symmetry completion nor the full isometric embedding is assumed exact. $C$ is the off-grid shape estimate, not a certified curvature of an exact closed surface.

|word|angular order|sample D|marked proxy|CD|ss|sq|qq|seam|min support|
|---|---|---|---|---|---|---|---|---|---|
|0|8|3.477026671213528|0.16471089366257152|12.291791617856955|5.859757123971576e-13|0.0001397702341678294|0.0003505319845178434|0.00018181678509660232|0.07804019156724162|
|0|12|3.477734948023319|0.1645284209907111|12.253757002815334|7.523981437884686e-13|0.000016155835474215432|0.00002615729148591761|0.000011297106655114818|0.07870974803159025|
|0|17|3.4765522922975918|0.16442827717678296|12.20337439443337|5.593303598061539e-13|0.0000015846602644113307|0.0000029021169688503434|7.648282214661219e-7|0.07912771375619798|
|1|8|3.5103548376257567|0.16274957150895386|12.445437201332833|7.038813976123492e-14|0.00008678597507610873|0.00024107922005245364|0.00010851789176890333|-0.04717618791857636|
|1|12|3.508889964843842|0.162627730954799|12.373968412765775|2.359556994235845e-12|0.000009893789578755419|0.000018310217588357602|0.000007187149121309563|-0.04723345577151272|
|1|17|3.508640030867939|0.16253665495729425|12.345196422036096|1.1592948823135885e-12|8.474725935224998e-7|9.918793522079028e-7|4.0048210396635003e-7|-0.0477042212678539|
|2|8|3.4993792260431578|0.16662614169251347|12.15825101068156|2.8199664825478976e-13|0.00024247279660648692|0.0017773053054834786|0.00013306436279991816|0.002376214248628661|
|2|12|3.497666941835179|0.16662930827068537|12.078131412245211|1.017519402068956e-12|0.000018202269879485638|0.0001522796312563024|0.000005954194945020593|0.003069975876661246|
|2|17|3.4970592066509867|0.16650151070417146|12.052595120073113|1.1386447340555605e-12|0.000001748413484305816|0.000009385074384193892|2.9246129704856363e-7|0.0023426977481209033|
|3|8|3.449195023643674|0.16717699443848555|12.107525318220928|1.56097357262297e-13|0.00027829833360899905|0.002044324569066447|0.00014246051035478313|0.010347634870201738|
|3|12|3.448301926532202|0.16710204721285601|12.040298380244723|1.3625767181224546e-12|0.00002289203769011207|0.0001983898943933582|0.000008188206379730156|0.010658322938397302|
|3|17|3.447196544227219|0.1670222050294696|12.010872451157493|9.50350909079134e-13|0.0000031044793960122747|0.000024667134221889597|7.267046442605224e-7|0.011352324365600186|
|4|8|3.4683868406517666|0.16499384837445724|12.297910276018948|2.183808689437683e-13|0.00013235322186605804|0.0006210598736264838|0.00007324217079726354|-0.02897378303450293|
|4|12|3.4675420182848664|0.16485352541574053|12.215356849797068|1.4839240947139842e-12|0.000011424153016230454|0.000046473257911405774|0.0000034511005412153455|-0.028825840239096623|
|4|17|3.46635757779723|0.16477534726587478|12.181410371779279|7.860379014346108e-13|0.0000010062280211943596|0.000004901111242405776|2.1425997871749036e-7|-0.029047073551477176|
|5|8|3.471141349975851|0.16501516163124005|12.278037846932467|3.2307490016592055e-13|0.00011008452923169858|0.0005304947737481136|0.0000624337337389886|-0.05801359624257252|
|5|12|3.4705775000932|0.16486407491157282|12.209019305458838|1.5645262863017706e-12|0.000060061173298331536|0.00024081078420468138|0.000013372911673512284|-0.06020977031375896|
|5|17|3.4696792150832687|0.16479438777731986|12.176616856535409|1.0967893260271921e-12|0.0000014525548377502523|0.000014037436434133355|3.7146031546471435e-7|-0.060173129083921806|

The best final proxy, on word 3, is .1670222 with sample $CD=12.0109$; it misses both the twenty-percent target and the necessary curvature ceiling. The smallest sampled support is negative in several designs. One fine row (word 1) has all three sampled errors under one ppm but a nonzero seam, and fails both geometric thresholds. This is not a same-input refinement or an exclusion of other meridians.

## Direct regular representation of the meridian

[regular.py](../scripts/r1592/regular.py), COUPLED_PRICE 0 through 5, instead reads the earlier R1580 curvature-mass states. Write $x=\sin t$ on the quadrant and set
$$
 r=\cos t\left(1+\sum_{j=1}^5 b_j x^{2j}
       +\sum_{j=2}^d w_j(\cos(2jt)-1)/(2j)^2\right),\qquad z=H\sin t .
$$
Here $b_1$ is the implicit scalar, the remaining four original coefficients are inherited from the selected parent shape, and $d=9,11,13,12,14,10$ in word order. The brackets, the physical meridional speed, and the inverse curvature mass must stay positive. The regular square-root cap is now built into one interval. The height and controls $w_j$ are free in the reduced minimax solve. Follow the full polar equations on (meridional degree, angular order) (42,9), (64,15), (92,23) with 80,38,24 iteration caps. This uses the same axial diagnostic, but **not** the same metrics as the preceding search. The field named R in this driver's iteration data repeats the axial height $H$; it is not a fourth Fourier coefficient in this formulation.

|word|order|last iteration|gap|axial D|gap/D|design CD|held C|held GC|
|---|---|---|---|---|---|---|---|---|
|0|9|79|0.4724053187523023|2.8411596461667235|0.1662720077661489|12.027280218006117|4.334903804316171|0.6335795781131951|
|0|15|37|0.47214153847910867|2.8430249538546932|0.16607013520544703|12.041901800724483|4.2835137301268675|0.025595429194855468|
|0|23|23|0.4719769901098876|2.8442287198181893|0.16594199574078475|12.051199099863403|4.243700401134238|0.00030118941110374164|
|1|9|79|0.47287417455367786|2.832133791963602|0.16696745609105573|11.977184485506232|4.335273390820603|0.8335112984271944|
|1|15|37|0.47224022002337906|2.8348886995739164|0.16658157341216137|12.004929817997633|4.279818581908499|0.03301686717930097|
|1|23|23|0.47384407642644744|2.837657868854828|0.1669842166764357|11.980070673092309|4.239152077120006|0.045483779732290675|
|2|9|79|0.4976681839250574|2.9171501233650123|0.17060081342367925|11.722101562275567|4.220987327059461|0.5187546434551417|
|2|15|37|0.4983528031202785|2.9209657399087523|0.17061234108683743|11.72130919475014|4.0928395713939665|0.009288599868182132|
|2|23|23|0.49827203341788395|2.9208847286234074|0.17058942057351098|11.722884865351217|4.052004583604371|0.0002880683785020377|
|3|9|71|0.4733920431348192|2.8318135789614387|0.16716921150877265|11.962729154102632|4.305651398271712|1.3114236717597407|
|3|15|25|0.47210601646337336|2.8332105972971644|0.1666328711722858|12.001233516944623|4.269096030749009|0.08001522303444775|
|3|23|9|0.47223797279387447|2.836121019316355|0.16650839988051958|12.010204872868368|4.25176143158523|0.0005645354174633743|
|4|9|79|0.4730760183721393|2.829330374962928|0.16720423410374546|11.960223646345353|4.298414331827177|1.3522276496195502|
|4|15|37|0.47206498110709116|2.83115660119918|0.1667392686462984|11.993576097153877|4.262903672206434|0.06553992238050493|
|4|23|23|0.4715272757721124|2.8301001935230476|0.16661151320764092|12.002772283369456|4.251238502816603|0.0006709742573102195|
|5|9|79|0.4732947523135098|2.8379147536062086|0.1667755353511174|11.990967366017015|4.354167734969588|0.46358008224836844|
|5|15|37|0.4725731645398803|2.840626182899945|0.16636232088005284|12.020752195689237|4.28392755302878|0.01641546109354841|
|5|23|23|0.4719319856975366|2.8383995410267726|0.16626693278241522|12.027649390937803|4.261463659615686|0.0007712223298588505|

The best final axial fraction is .17059 (word 2); even the design proxy for $CD$ there exceeds 11.72. Its held curvature estimate and the nonzero Gauss-Codazzi errors do not support a thickness or accuracy claim. The minimax score tends to equilibrate its two arguments, so the proximity of separate ratios to one sixth is **not** evidence for a universal ceiling. Neither sequence is a refinement of one fixed input; both change shape before the final held tests.

## Incomplete numerical input and reproducibility

[interrupted.py](../scripts/r1592/interrupted.py), CUBIC_SCALE 0 through 5 on the six R1589 directed boxes, failed at the first polynomial determinant stage: the polynomial convolution name shadowed the vector product. No complete result array was written and no further isolated coefficient run is used. The first diameter attempt ([initial_chords.py](../scripts/r1592/initial_chords.py), WAIST_LABEL 0 through 5) produced no usable paired lower bounds: an invalid lower endpoint reached conversion to an integer. The new independent witnesses above evaluate the product explicitly, use degree 100 and a separate analytic pole formula, and check every witness before selecting a bound.

## Original numerical data outside the repository

Run 48558054828; words in increasing order.

lower.json (SHA-256):

- 0: 28c7cdd13ee0a2f65d41bcd8b9ac692664cfa7e084664414cd8bd248e32dbfbe
- 1: 16858979604e7d7452efca0b603d1ce402a665004b61c385fe2d7e499565d8d4
- 2: d2841b8405567967c08cf6dfb42d65942d6661a281c5787638ee43a818ade880
- 3: 1c9a22e4cf1b1fed19d421891e333a9cb3e7b2fa120a9a42f11bb5bbc4f687a9
- 4: 0275f790a9b09648056e9f91f0a76ae884ff4d6efb311ed0e1011241afe44201
- 5: 6be9235ec660da43f713cef9628389553398555bca656c7e629f8e537aa89949

Run 48550672418; words in increasing order.

design.json (SHA-256):

- 0: 9e31c0ef5ef4e6c5512fd0dd7cc812bd776d325b2bf19978f0c6bd9d198b1114
- 1: e4bcd3cf239dc882d1b6b237edf98cd26d6dea3226420a81a27b9e8d73b961e4
- 2: 1eb950b95fba86d995897ce5fb09c285e9c200b22b49697565aa8ac0e12494fa
- 3: eae4a397ffbc45af9cad24ca40a22c0197a7dd928d8d0bedac02b174dc4c142b
- 4: db23be8d7e76ce6eb1f6af270d274ed03f4e6cf31850fc6f5e31001db1fec740
- 5: 0c592aec1a39eea5a05f9f50126f73fef5feed37bac4a9cb8acf6c967fcd5da6

design.npz (SHA-256):

- 0: db61873feb7af75a5347c807f3885c0872240d67e3ec41a837043f2075b48cec
- 1: 5ec1b5020b4cf5feb5db9d40d3d1e80e217b8983b65b9f4c9f20ed65e0e47410
- 2: 1a6f398ba613422a11fe3d2943a75d4832ee1d92ac2f1c3ea52da84af0b64b0f
- 3: b4619becb6d9c86faf9c89ccb8915c1a547ca1d8e31fcfd0bf284058f594d617
- 4: 6842e3059f7922e4783baf9b2afe3c22f52d169e83f8392fd9dce28e7fe8cb6b
- 5: 874ed2a1bfc750adfe37a4d6c12b074668c6dd88c4db6228ba97841c1177aab4

Run 48552135342; words in increasing order.

full.json (SHA-256):

- 0: 470a3e2d635dbddb7a7265642d27b1c4a09f7fb57dbdf535ab843457ac054e10
- 1: e24fbb0fe6bc309f108f7c14760021699488724a72098379c8f344247adc3d14
- 2: d35173faf94ceea88b57a228f65cbeb1d2116edadd2650f94a1d18aaeaad1643
- 3: 9987fb3b129af019eee3166108213929246588e9be43a5448276dcf0f0af2c36
- 4: 6e59a2000818f89e2a0afd1033657f2ae61a7ba558a5b33a483969c83bd528ac
- 5: 20a10e7d7b3b2edbb1fb170738a0a450e0aa84be0d5776f4ca9c9bbb448790a3

Run 48551557750; words in increasing order.

design.json (SHA-256):

- 0: 739ac26a4af9d5939e1f7a919dd9e1437af1751103636fe7de5ee132eedf4935
- 1: d8f4ef7015c877771eb73d595eb1d0ed66a56ef9c9fd8afb473c1454fec923d2
- 2: 17b4cc81b6781d7c7ae52bfae0f182c8f818b836afd9ab701978ed47b87e1ed6
- 3: 75b30b6658c02222ee994a8477e5c45b718dbbd764ae58dda83320ff01cb38d4
- 4: df96632367cf530ff920d5a74a1c9a442d42756a323480d30744d12b99b4e809
- 5: 89dd4576a76058d3ec68b01d285d5070ee88571c5632e22983960ea99120f97b

design.npz (SHA-256):

- 0: d7e36bd38269935c322ad2879e055ba99f2ed47023503ff6225469aea88b4bd7
- 1: cb24ed38aeea33ee86b44addbe2c8d6209d6aa2aa3e24460faac417a924c116d
- 2: 5cf0f2a6e3604f6d30c0b8efd6728af625c23b643fc5bb880df2004596ca49bd
- 3: 5422cad69fba1ee54d746d0e362f6722cee03158de1d4f75a6857a90c866f6cf
- 4: 45e17c539783598c16ade828c6ecf527968416062ae678344e5c9d5db7fe93c3
- 5: 6bcfdcead0bd763aab9b507fb445fd5be6aade755d3178629a5aec31926e150e

