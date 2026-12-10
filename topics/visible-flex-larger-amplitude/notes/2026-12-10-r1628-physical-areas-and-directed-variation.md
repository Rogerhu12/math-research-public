# Total area and its signed variation on the R1607 broad orbit

Use the twenty original binary inputs, including the ramp width. The correct radial primitive is closed over **two** halves. All runs use Python 3.12, NumPy 2.2.6, OPENBLAS_NUM_THREADS=2 and OMP_NUM_THREADS=4. For the numerical screen use SciPy 1.15.3; for the proofs use python-flint 0.8.0 at 128 bits.

Reconstruct the Python programs with [restore_original_modules.py](../scripts/r1628/restore_original_modules.py) and one new output directory argument. The short program checks the original script bytes before writing each entry point. All cited output hashes are of the raw generated files.

## Physical screen

`measure.py`, TORUS_MEASURE=0,1,2 with $(Q,M,f)$ equal to $(120,240,40),(192,480,50),(240,768,50)$; here $f$ is the angular oversampling in frame integration. The spectral meridian primitive, angular differentiation, signed volume integral, integrated area, rescaling and material-frame comparison are on one and the same broad input. The sampled label uses integer indices $(3M/8,\lfloor Q/5\rfloor)$, so the middle word has a slightly shifted witness. No projection from the numerically developed shape to an isometry is assumed. Report areas, signed volumes and the rescaled marker statistic on every frame.

|word|h|area|signed volume|scale|scaled marker|
|---|---|---|---|---|---|
|0|0|24.869144|4.8281284|1.0000000|0.0000000|
|0|0.05|24.704623|4.7956053|1.0033242|0.044869813|
|0|0.1|24.545667|4.7641586|1.0065677|0.088279824|
|0|0.15000000000000002|24.392147|4.7337607|1.0097303|0.13024697|
|0|0.2|24.244006|4.7043998|1.0128106|0.17076928|
|0|0.25|24.101221|4.6760713|1.0158063|0.20983777|
|0|0.30000000000000004|23.963768|4.6487715|1.0187154|0.24744502|
|0|0.35000000000000003|23.831611|4.6224938|1.0215361|0.28359129|
|0|0.4|23.704679|4.5972258|1.0242675|0.31828859|
|0|0.45|23.582867|4.5729478|1.0269094|0.35156321|
|0|0.5|23.466027|4.5496318|1.0294627|0.38345684|
|0|0.55|23.353972|4.5272419|1.0319295|0.41402651|
|0|0.6000000000000001|23.246480|4.5057346|1.0343126|0.44334359|
|0|0.65|23.143293|4.4850596|1.0366158|0.47149202|
|0|0.7000000000000001|23.044133|4.4651613|1.0388438|0.49856593|
|0|0.75|22.948698|4.4459800|1.0410016|0.52466687|
|0|0.8|22.856677|4.4274534|1.0430950|0.54990077|
|0|0.8500000000000001|22.767756|4.4095181|1.0451300|0.57437487|
|0|0.9|22.681623|4.3921113|1.0471125|0.59819478|
|0|0.9500000000000001|22.597974|4.3751718|1.0490487|0.62146165|
|0|1|22.516523|4.3586418|1.0509444|0.64426984|
|1|0|24.869234|4.8281618|1.0000000|0.0000000|
|1|0.0625|24.664457|4.7876770|1.0041427|0.056012819|
|1|0.125|24.468318|4.7488618|1.0081593|0.10971398|
|1|0.1875|24.280623|4.7116750|1.0120484|0.16111678|
|1|0.25|24.101303|4.6761027|1.0158064|0.21020579|
|1|0.3125|23.930315|4.6421376|1.0194290|0.25696656|
|1|0.375|23.767577|4.6097652|1.0229131|0.30140495|
|1|0.4375|23.612925|4.5789560|1.0262574|0.34355879|
|1|0.5|23.466103|4.5496616|1.0294629|0.38350357|
|1|0.5625|23.326756|4.5218137|1.0325332|0.42135322|
|1|0.625|23.194440|4.4953257|1.0354742|0.45725716|
|1|0.6875|23.068635|4.4700953|1.0382938|0.49139430|
|1|0.75|22.948770|4.4460087|1.0410018|0.52396510|
|1|0.8125|22.834241|4.4229451|1.0436092|0.55518235|
|1|0.875|22.724431|4.4007808|1.0461277|0.58526170|
|1|0.9375|22.618739|4.3793942|1.0485690|0.61441242|
|1|1|22.516592|4.3586697|1.0509447|0.64282924|
|2|0|24.869232|4.8281613|1.0000000|0.0000000|
|2|0.125|24.468316|4.7488613|1.0081593|0.10944408|
|2|0.25|24.101301|4.6761021|1.0158064|0.20983865|
|2|0.375|23.767575|4.6097646|1.0229131|0.30112098|
|2|0.5|23.466101|4.5496610|1.0294629|0.38345834|
|2|0.625|23.194437|4.4953251|1.0354742|0.45755994|
|2|0.75|22.948768|4.4460081|1.0410018|0.52466880|
|2|0.875|22.724429|4.4007801|1.0461277|0.58636225|
|2|1|22.516590|4.3586690|1.0509447|0.64427211|

Run 48613406026; words in increasing order.

area.json (SHA-256):

- 0: cb90dbe4c0e944ee6eede43086b7d7b1bd7332cd888b7a86809f2d490b1d3dbb
- 1: 08b952b7b4a7c702a7f61d5b3bf750517ef9592f5230c43360d0a1da8eb112d0
- 2: 4bf0412d156a38cd8ceb94d5aaffb423f18581e423f70625c4f2821a7a0bbcdd

## Continuous enclosure of the physical root

Use `wall.py`, MEAN_AREA=0. The 17 stored binary centers come from the second screen word above. They enter the proof only as trial centers. Write $F$ for the terminal quaternion $z$ entry minus $1/\sqrt2$, $L=\pi/2$. Every point evaluation uses the R1607 unitary midpoint bound $10L^3/2048^2$. This bound also covers the initial test interval $[.845,1.925]$: the three halved generator bounds $3,6,28$ used there follow on this enlarged range by the same trigonometric sums.

At $h=0$ use 36 intervals of width $.03$ covering the R1607 initial enclosure. The ordered second variation gives $|F_{cc}|\le L^2/4$. In each interval either both endpoint values have the same sign by more than $.03^2 L^2/32$ (the linear interpolation error), or the secant exceeds $.03 L^2/4$ and $F$ is strictly increasing throughout that interval. Thus all possible zeros are increasing crossings. The program checks opposite signs at $1.53086,1.53099$. R1607 placed the selected initial root in this uniqueness range, and the tight bracket lies inside the first pair of new walls. Join the 17 centers linearly and put the two walls at offset $\pm.0025$. Along either wall the speed of the unhalved generator is below $.6+(a+b)(1+|c_2|)+\pi |j|<3.32$, using the checked slope $.6$, and the acceleration at most $\pi^2|j|$, $j$ the jitter coefficient. Thus $|F''|\le 3.32^2 L^2/4+L\pi^2|j|/2<11$ on each smooth piece. Sampling on 128 equal subintervals divisible at all joints costs at most $11/(8\cdot128^2)$ by linear interpolation. Check opposite signs with that loss. For $F_c$ the secant between walls at a node incurs at most
$$
 (L^2/4)(.005+4/128)
$$
throughout the adjacent strip, again by the ordered second variation. This proves that the unique simple branch between the walls is the true one. The affine tests on their centers give the two whole-time root bounds in the text.

The first initial-range test in initial.py (MEAN_AREA=0, run 48617503649) asked for a positive derivative even far from a zero and stopped at that assertion, with no completed output. The argument above needs monotonicity only at possible crossings.

Run 48617823856; words in increasing order.

wall.json (SHA-256):

- 0: 385d0c1a4c701deb1a36c495b3923ddfc2368cefe2caeb1e1cc71948f4d22eac

## Signed variation over all longitudes, meridians and times

`variation.py`, AREA_WALL=$i$, $0\le i<48$. Each word covers the closed time interval $[i/48,(i+1)/48]$. Within it partition a quarter into $Q$ equal intervals. Use normalized segment counts $(3,N/12,N,N/12,3)$, so each true ramp is covered independently. All the $q,h,t$ inputs to each velocity enclosure are intervals. In the notation of the text, on each segment
$$
 V=D\,R_\omega(-\eta\sin\theta,-\sin\theta,\cos\theta),\quad
 V_q=R_\omega(D_q v+Dv_q)+\omega_q JV,
$$
where $v$ is the displayed unrotated vector and $D$ is the segment factor times the turning density. Use
$\dot V_q=\dot\omega_q JV+\dot\omega JV_q$.
For $V,V_q,\dot V,\dot V_q$ advance the four primitives by interval velocity times panel width. The hull of the old and new endpoint enclosures includes every intermediate integral by using the very same box bound for all subintervals. Repeat from the other end for the suffix. In both passes the longitudinal derivative is at fixed normalized segment coordinate.

Project as in the proof, demanding strictly positive speed and longitudinal transverse norm at both $c=1.11$ and $c=c_+(h)$. The four integral columns in each raw row are the sloped-wall derivative, the lower-wall partial derivative, the upper area and the lower area. Only the first three enter the strict tests. All integrals include four quarters. If positivity of the projection denominator is unresolved the angular cell can be bisected twice. On failure of a time enclosure its two children use the next order $(Q,N)$ in $(384,288),(640,480),(992,720)$. The proof uses the union of passing leaves.

Run 48617514227, bands.json SHA-256 by word:

- 0: 2d39584464c94f345dc81d8a840b7d5aeebfd5fa110dc6ecfafd98c2ce3dc4f0
- 1: 3ba9359a52591bb8f30aafdddf53abcb1755fbc38639a3038dee5ff32f489aaf
- 2: 8d0c3348d0ef653117e1d36e70fad55c4914e24c0ac6bc17f2f9eb6abd31262e
- 3: ca8a05c07dbcb7f9deaae19934e1d3d4003df1bf1ff80097c592e24814a2123a
- 4: 7fa27757aa493fff6faeacbe650b801feb85d4298e7381c00833f1ccce1f3512
- 5: 11e5ede338c12f9fc817570fdb6bd57bdcabdcf9b0d317b4ecec757462300aee
- 6: 02984db1bd89ff9bd2ec78ec26cb084d5f27be2d3f9d8d7089120d0cd004015c
- 7: 1014d420555ec47b55f99d812a80ff59c659fc38829402522a731c626b56428b
- 8: cf3ffac929d98727b6f990b879a341deacca2c82e280f299c5f40a1647616a1c
- 9: b1455fcb5cb8d2c7385ea9db37744d7ae78be864be6b117faf919182e7a4424a
- 10: f7cce50efe90478d2288318045f5335b73d7fe1a664134d8ac1550b572cbad7d
- 11: 5296e8237173e51202b00908dc790e2db16fbabb23e39d5017920ec681223ded
- 12: 0f100911991a90b28f5a448c6deeee4f4ae2fad1287618c261c50eb5274f6971
- 13: eee0a296543942fea2827e9a55665df83435094a10b1fce307a1826461f89f61
- 14: 9da3881be4e5928a528c7240f329480ff6cda754c71af8f13306b54fcd3cae57
- 15: 42e28daa8f151d3846d70deef69f55c7c8a28ade4f592353d47883c21feb32df
- 16: bb6c997e385bfa4848c76fa5dcbb56925b17b75679fb30f84cefe14b09462afb
- 17: 3b0117cfe33acf6617f80c5ee2c7288eaa1a6fb46c7e3b10541ab97d7fc7d53a
- 18: eed4d929a71ceecacf58d3d5dcbcf76007242b3918e31b46671e268ace7cd452
- 19: 2a31927c880f46a6ceb1b7192eaa7ae80f78eba349991b7cc66685ecdf5ae8aa
- 20: e15c50d4e2a7a3f324809166f66bc01399bab7af477df36c68a3dc81864bd50b
- 21: f2112a534750ce05a642a66b69015299c860c450d4a3e41328af23214627f5ab
- 22: 071a1d3e67fe0db1c66e6d7c8427fd7ee466190b092034eb3d773149fb89b9b3
- 23: 072ceafa31ea2081beeb84221933bcdc8a0dcdcc4646e5ebcd537fe4cb7c658b
- 24: bb67207333a8be257996d1bb831ab2a5ecbb6e153d7d089bb3276f8af5d1e2ac
- 25: f7a55383bcf145068c0916d7da8ec34373308a3fedc438d3642bdbe61f6b0c4c
- 26: ba924ca414468f319b990dacaf6a07d72868ce4d5ba1c633deadf0253f8b3b8c
- 27: 47197bf99aebc1539c1eacd5838d2535cf7a8d784639662c65a3123e44aef5f2
- 28: d1d25164c7dd692295e46215cf5ee5b41f5cefe2fd9da3231167343e8a0e0b89
- 29: f735326911f6352f9908047aa4d988effcefcf1c69e1eacd13918027fa19fc48
- 30: ae5bc8ca4f61769d41d571dae8f348478432b0338df7b03b5ff6f4779e8ead1c
- 31: 0531ec834bcad5e01f1b01cf88cc41c53cb48f4fdae3a6915a156721a0010430
- 32: 917ab4d1eac1cb24d6f6cde21976fb0b6220fae4ae88859107c6e85af39ee443
- 33: 06889ea7798b5b71757d171343256ac7852ba0f40713349d2fb1d9019c749971
- 34: 4a0717b03f61d9103b0c21cac0b3578a3bf90a71776d6428e4f9b599e87274e8
- 35: e4ac56ca9f6eeddec24be9b3edfd0e230a7f48694afd3b7cf084320e8ef13b5a
- 36: 4b9ccc2ae11882a0c2c2685d9e434397cc05713de1632b9f3c31d47dbf263ce8
- 37: 2a7e02c27dcd989eb656b87d7d51fd36a874e64fe5a1206daac5aa64e625e7a9
- 38: 5b4205e99eae91871d50c9017acb88cb0fa1403c9eda3f61ce47c86d083e74c6
- 39: 97ec406c60c9107bef1dabd366a038e6f9e40d392084c17d3102c06d57d2d730
- 40: 64b918c7dfa9e5bb8471d96432beccdcd7b36892bba5bca8cb37d27a774ec8d1
- 41: 5cac178535351100e4fda4cbd34369d65023e72cd406a417d0c4e83fd01d0899
- 42: 6e4a2cd5986becd8789800841d181571a98fe6051a80a02210f959f581de2acd
- 43: 2fb40aa1e7262303f0a54502f19746dc32d24984da11b54b47233289ae0a7fbe
- 44: c22c7b5b025dbdbcfe84022406194af9f4e1151769e4a655605701fb90de10a0
- 45: f96b3b064dfdd4203f4bd1827a5942b8e05a2e7893be454801e2c547e4466416
- 46: 3f840fc9b467984b56521762925f048a8382cd03b2e3da77c5dcd52f4c391594
- 47: 1ce359a56d1f01c2f1507f8ec053d47690c5278257c327239bd693d3e0852bc4

`collect.py` uses gh api with Actions read access and the original workflow archives to check the 48 covers, including the selector and passing inequalities. Equivalently read the 48 generated bands.json files with this script in selector order. Every word passed at the first order with exactly one accepted row.

Run 48618206927; words in increasing order.

closed.json (SHA-256):

- 0: 77a434f71a1275a513a414c0c949480f9b9069493191d3ec48a44e78331b7b06

## Changing the longitudinal speed of the center curve

As a separate physical test, `center.py`, CENTER_SHIFT=0 through 3, integrates a changed curve with tangent vector $(1+u(q,h))T_h(q)$ using a periodic spectral primitive of $uT_h$ with zero mean. This is a change to the spatial realization. With quarter-periodic $u$ the correction closes by the same four orthogonal quarter transforms. It keeps the exact meridian speeds. Even words bisect a scalar $u$ for the original **total** area. Odd words do this independently at each $q$ for the original **slice** area. The brackets are $[-.95,1.5]$, with 46 steps; the reported fit checks the final residual directly. Use $(Q,M,f,n)=(100,224,32,17)$ for words 0 and 1, $(180,416,32,13)$ for 2 and 3 and $n$ equally spaced times. These results are not directed.

Here $e=(E/E_0-1)$ is zero in the continuum and at roundoff on the grids. Write $s=(F-F_0)/\sqrt{\det g_0}$ and $v=\sqrt{\det g/\det g_0}$. The reported Gram statistic is the spectral norm of the matrix with diagonal $0,v^2+s^2-1$ and off-diagonal $s$. The reach column takes the smaller of reciprocal peak absolute curvature and the two directed normal-chord ratios for pairs within $.604$ on a grid subsampled by 4 meridionally and 2 angularly. This truncated screen can test pairs relevant to $.2985$ but values above $.302$ are not precise estimates of global reach. The marker is the orbit data difference in the text, without additional rescaling.

|word|h|min u|max u|area|relative fit|marker|Gram|curvature|tube screen|
|---|---|---|---|---|---|---|---|---|---|
|0|0|2.77383e-14|2.77383e-14|24.8693|1.73195e-14|0.00000|0.00000|3.29005|0.303946|
|0|0.0625|0.0131340|0.0131340|24.8693|1.11022e-14|0.0591697|0.131712|3.24724|0.307954|
|0|0.125|0.0257054|0.0257054|24.8693|2.22045e-15|0.116177|0.271516|3.21755|0.310795|
|0|0.1875|0.0377288|0.0377288|24.8693|4.21885e-15|0.170985|0.418500|3.20251|0.312255|
|0|0.25|0.0492103|0.0492103|24.8693|1.46549e-14|0.223532|0.571647|3.19058|0.313423|
|0|0.3125|0.0601541|0.0601541|24.8693|7.54952e-15|0.273759|0.729887|3.18275|0.314193|
|0|0.375|0.0705671|0.0705671|24.8693|1.46549e-14|0.321635|0.892148|3.17463|0.314997|
|0|0.4375|0.0804604|0.0804604|24.8693|2.44249e-15|0.367167|1.05742|3.16804|0.315653|
|0|0.5|0.0898515|0.0898515|24.8693|1.93179e-14|0.410404|1.22481|3.16331|0.316124|
|0|0.5625|0.0987638|0.0987638|24.8693|2.07612e-14|0.451439|1.39361|3.15780|0.316676|
|0|0.625|0.107226|0.107226|24.8693|1.02141e-14|0.490402|1.56331|3.15161|0.317298|
|0|0.6875|0.115273|0.115273|24.8693|1.42109e-14|0.527458|1.73369|3.14545|0.317920|
|0|0.75|0.122941|0.122941|24.8693|1.21014e-14|0.562794|1.90544|3.14913|0.317548|
|0|0.8125|0.130269|0.130269|24.8693|1.73195e-14|0.596611|2.09471|3.15354|0.317104|
|0|0.875|0.137297|0.137297|24.8693|4.55191e-15|0.629115|2.28846|3.16186|0.316270|
|0|0.9375|0.144066|0.144066|24.8693|1.85407e-14|0.660509|2.48715|3.17256|0.315202|
|0|1|0.150611|0.150611|24.8693|4.88498e-15|0.690980|2.69138|3.18504|0.313968|
|1|0|2.77383e-14|2.77383e-14|24.8693|2.30926e-14|0.00000|0.00000|3.29005|0.303946|
|1|0.0625|-0.0383632|0.0634899|24.8693|2.19824e-14|0.0634034|0.131011|3.27584|0.305265|
|1|0.125|-0.0770200|0.126109|24.8693|2.19824e-14|0.123842|0.268120|3.26837|0.305963|
|1|0.1875|-0.115699|0.187556|24.8693|2.79776e-14|0.181339|0.410288|3.26159|0.306599|
|1|0.25|-0.154159|0.247546|24.8693|2.59792e-14|0.235900|0.556372|3.25545|0.307177|
|1|0.3125|-0.192187|0.305831|24.8693|1.65423e-14|0.287544|0.705194|3.26271|0.306494|
|1|0.375|-0.229608|0.362206|24.8693|2.44249e-14|0.336313|0.855606|3.28091|0.304793|
|1|0.4375|-0.266283|0.416812|24.8693|1.99840e-14|0.382285|1.00741|3.29984|0.303045|
|1|0.5|-0.302118|0.470897|24.8693|2.78666e-14|0.425569|1.16360|3.31944|0.301256|
|1|0.5625|-0.337066|0.523429|24.8693|2.46470e-14|0.466308|1.32091|3.44506|0.290271|
|1|0.625|-0.371124|0.574458|24.8693|2.25375e-14|0.504669|1.47900|3.72165|0.268698|
|1|0.6875|-0.404342|0.624079|24.8693|2.28706e-14|0.540842|1.63772|4.04551|0.247187|
|1|0.75|-0.436813|0.672429|24.8693|1.99840e-14|0.575028|1.79712|4.40366|0.227084|
|1|0.8125|-0.468674|0.719683|24.8693|2.52021e-14|0.607437|1.95742|4.80595|0.208075|
|1|0.875|-0.502694|0.766045|24.8693|2.10942e-14|0.638279|2.11903|5.26761|0.189840|
|1|0.9375|-0.537671|0.811742|24.8693|2.06501e-14|0.667759|2.28254|5.80889|0.172150|
|1|1|-0.572804|0.857014|24.8693|2.45359e-14|0.696072|2.44864|6.45816|0.154843|
|2|0|2.77383e-14|2.77383e-14|24.8692|1.75415e-14|0.00000|0.00000|3.30082|0.302955|
|2|0.08333333333333333|0.0173859|0.0173859|24.8692|1.23235e-14|0.0784136|0.177038|3.23630|0.308995|
|2|0.16666666666666666|0.0337813|0.0337813|24.8692|1.26565e-14|0.152965|0.368065|3.20718|0.311801|
|2|0.25|0.0492101|0.0492101|24.8692|1.79856e-14|0.223532|0.571032|3.19152|0.313330|
|2|0.3333333333333333|0.0636834|0.0636834|24.8692|2.14273e-14|0.289980|0.783686|3.18019|0.314446|
|2|0.41666666666666663|0.0772191|0.0772191|24.8692|7.10543e-15|0.352249|1.00378|3.17082|0.315376|
|2|0.5|0.0898512|0.0898512|24.8692|2.15383e-14|0.410405|1.22926|3.16337|0.316119|
|2|0.5833333333333333|0.101633|0.101633|24.8692|1.49880e-14|0.464650|1.45855|3.15584|0.316873|
|2|0.6666666666666666|0.112634|0.112634|24.8692|9.32587e-15|0.515308|1.69066|3.14873|0.317589|
|2|0.75|0.122940|0.122940|24.8692|1.57652e-14|0.562795|1.92578|3.14944|0.317516|
|2|0.8333333333333333|0.132643|0.132643|24.8692|1.21014e-14|0.607583|2.17683|3.15735|0.316721|
|2|0.9166666666666666|0.141836|0.141836|24.8692|2.10942e-14|0.650157|2.43515|3.16923|0.315534|
|2|1|0.150610|0.150610|24.8692|1.99840e-14|0.690981|2.70229|3.18516|0.313956|
|3|0|2.77383e-14|2.77383e-14|24.8692|2.37588e-14|0.00000|0.00000|3.30082|0.302955|
|3|0.08333333333333333|-0.0514193|0.0845218|24.8692|2.77556e-14|0.0838774|0.176188|3.27353|0.305480|
|3|0.16666666666666666|-0.103110|0.167434|24.8692|2.53131e-14|0.162500|0.362903|3.26375|0.306396|
|3|0.25|-0.154380|0.248149|24.8692|2.79776e-14|0.235901|0.557877|3.25544|0.307178|
|3|0.3333333333333333|-0.204645|0.326152|24.8692|2.45359e-14|0.304117|0.758679|3.26694|0.306096|
|3|0.41666666666666663|-0.253447|0.401057|24.8692|2.30926e-14|0.367267|0.962959|3.29152|0.303811|
|3|0.5|-0.301687|0.472642|24.8692|2.32037e-14|0.425570|1.16868|3.31867|0.301325|
|3|0.5833333333333333|-0.348716|0.540875|24.8692|2.43139e-14|0.479351|1.37430|3.53713|0.282715|
|3|0.6666666666666666|-0.394422|0.607681|24.8692|2.55351e-14|0.529016|1.58464|3.93741|0.253974|
|3|0.75|-0.438953|0.672422|24.8692|2.73115e-14|0.575029|1.79700|4.40030|0.227257|
|3|0.8333333333333333|-0.482695|0.735218|24.8692|2.30926e-14|0.617883|2.01098|4.95633|0.201762|
|3|0.9166666666666666|-0.528512|0.796561|24.8692|2.28706e-14|0.658073|2.22763|5.62560|0.177759|
|3|1|-0.574464|0.857361|24.8692|2.57572e-14|0.696073|2.44979|6.46396|0.154704|

Run 48617533394; words in increasing order.

center.json (SHA-256):

- 0: 9f1e450334d7da32196b5a7ffa7526e894d7a46b20a779394519cb410d822ed0
- 1: a9df3174f3d537312467737483518a0c2b1e9a7468cdd82694803ea4b24f359a
- 2: 84c4b37539967815cfe1566bf956365d40120448e38228f26dbc845682be64e5
- 3: ffc01dab2fbf0e17e0f98e44ed5d71340b82dbc39cbf17fb88cd806ab4b89a5f
