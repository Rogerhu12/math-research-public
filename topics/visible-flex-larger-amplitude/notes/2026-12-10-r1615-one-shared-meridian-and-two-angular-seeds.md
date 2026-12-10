# Whole position fits with one shared meridian and two angular seeds

Extract the Python sources by running [restore_original_modules.py](../scripts/r1615/restore_original_modules.py) OUTPUT on [basis.py](../scripts/r1615/basis.py) and [variants.json](../scripts/r1615/variants.json). Use fresh output and working directories. Source/selector pairs: joint615.py SHARED_METRIC, restrain.py BOUNDARY_METRIC, six.py PAIR_METRIC, wide.py PAIR_WIDTH, wideRef.py FROZEN_STAGE. All parameters are explicit in the sources; only wideRef requires an external input, identified below.

## Radial controls on the common metric

In [R1613](../results/R1613-turning-the-waist-while-preserving-the-tube-and-the-angular-metric.md) the initial $P,L$ were fixed. Here $B,e$ are still fixed but $P=B t\,p(t^2)$, $t=\tanh x$, with a degree-seven Bernstein polynomial $p$. Elevate $t^2 P_4(t^2)$ of R1600 to degree seven; perturb its first seven control values independently with scales .035, .24, .27, .23, .21, .22, .19. Keep its last value 1. Change $L$ with scale .024. This includes a waist of nonzero Gaussian curvature when the first control leaves zero. Each merit evaluation constructs **one** actual first fundamental form, differentiates all shape fits against it and also charges the initial diameter, curvature and support. The global eight controls and local heading and vertical coefficients are solved together by eliminating the local damped normal equations in each step. Center height and fitted angular speed are as for the R1613 pinned axis fits. The common reference changes between optimization steps; rows at different orders are distinct designs, not a refinement certificate.

Use Python 3.12, numpy 2.2.6, scipy 1.15.3, OPENBLAS_NUM_THREADS=2, OMP_NUM_THREADS=4. Each audited stage lists sampled initial diameter, curvature and weighted support, then nominal parameter, signed half-chord contrast error, physical Gram spectral error, curvature proxy and minimum support on the sampled state. No stage establishes a bound between samples or a negative result for other families.

SHARED_METRIC=0,1,2, run 48590931676. Word 0 completed. Words 1 and 2 encountered a one-sided parameter limit in the first radial order: a forward sensitivity step exceeded 5 while the last accepted point had not. The absent perturbation produced a TypeError before either could write a completed design. The last logged controls at iteration 15 are given literally as the two new starting inputs in the second program. It starts new angular bases and velocities; no unrecorded intermediate coefficients are assumed.

|word|n|J|D|C|support|parameter|pin|Gram|C fit|support fit|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|7|4|3.3016|2.7276|0.66800|0.306|0.000002018|0.004031|2.726|0.6933|
|0|7|4|3.3016|2.7276|0.66800|0.247|0.000005674|0.01251|2.901|0.7482|
|0|7|4|3.3016|2.7276|0.66800|0.172|-0.000003219|0.01065|2.536|0.7900|
|0|7|4|3.3016|2.7276|0.66800|0.086|-0.000001848|0.009513|2.437|0.8724|
|0|7|4|3.3016|2.7276|0.66800|0|2.220e-16|0.004628|2.348|0.9524|
|0|12|6|3.3024|3.0050|0.66800|0.306|0.000003000|0.004308|2.915|0.6952|
|0|12|6|3.3024|3.0050|0.66800|0.247|0.000008120|0.01116|2.877|0.7454|
|0|12|6|3.3024|3.0050|0.66800|0.172|0.000001191|0.01216|2.588|0.7907|
|0|12|6|3.3024|3.0050|0.66800|0.086|-0.000003342|0.007915|2.648|0.8759|
|0|12|6|3.3024|3.0050|0.66800|0|0.000|0.002248|2.374|0.9532|
|0|17|9|3.3024|3.0210|0.66800|0.306|0.000003642|0.003621|3.666|0.7002|
|0|17|9|3.3024|3.0210|0.66800|0.247|0.000003434|0.01045|3.856|0.7305|
|0|17|9|3.3024|3.0210|0.66800|0.172|-0.00007180|0.01746|4.578|0.7903|
|0|17|9|3.3024|3.0210|0.66800|0.086|-0.0001020|0.007150|4.296|0.8861|
|0|17|9|3.3024|3.0210|0.66800|0|0.000|0.001598|2.336|0.9503|

Run 48590931676; words in increasing order.

design.json (SHA-256):

- 0: 74bb47a5fb6ef49d469e5e33054c85116dcb42d904e81a33609cfc77fce1545f
- 1: no output
- 2: no output

design.npz (SHA-256):

- 0: f541a6b7b13c4d79d58ff9d4ed4cfe553dd30e7491756855fa9f33cef3ac6f1e
- 1: no output
- 2: no output

BOUNDARY_METRIC=0,1 from those recorded controls, using a soft excess penalty above 5 and a wider trust region:

|word|n|J|D|C|support|parameter|pin|Gram|C fit|support fit|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|9|5|3.2996|2.6282|0.66800|0.31|0.000001342|0.005902|2.713|0.6905|
|0|9|5|3.2996|2.6282|0.66800|0.25|0.000002801|0.02141|3.056|0.7465|
|0|9|5|3.2996|2.6282|0.66800|0.2|-0.000008052|0.02015|2.938|0.7623|
|0|9|5|3.2996|2.6282|0.66800|0.12|0.000006232|0.01409|2.320|0.8412|
|0|9|5|3.2996|2.6282|0.66800|0.05|-0.000001838|0.007297|2.387|0.9060|
|0|9|5|3.2996|2.6282|0.66800|0|4.441e-16|0.004319|2.221|0.9535|
|0|14|7|3.3015|3.0229|0.66800|0.31|0.000001640|0.005869|2.957|0.6908|
|0|14|7|3.3015|3.0229|0.66800|0.25|-8.833e-8|0.01512|3.250|0.7302|
|0|14|7|3.3015|3.0229|0.66800|0.2|0.000002038|0.02087|2.835|0.7649|
|0|14|7|3.3015|3.0229|0.66800|0.12|4.263e-7|0.01400|2.761|0.8489|
|0|14|7|3.3015|3.0229|0.66800|0.05|-0.000001324|0.007109|2.513|0.9074|
|0|14|7|3.3015|3.0229|0.66800|0|1.110e-16|0.002153|2.323|0.9517|
|0|18|10|3.3004|3.0663|0.66800|0.31|0.000001483|0.006322|3.088|0.6939|
|0|18|10|3.3004|3.0663|0.66800|0.25|-3.524e-7|0.01763|3.769|0.7315|
|0|18|10|3.3004|3.0663|0.66800|0.2|-0.000006818|0.02538|4.887|0.7661|
|0|18|10|3.3004|3.0663|0.66800|0.12|-0.000007654|0.01513|4.363|0.8480|
|0|18|10|3.3004|3.0663|0.66800|0.05|-0.000002374|0.007641|3.385|0.9130|
|0|18|10|3.3004|3.0663|0.66800|0|-4.441e-16|0.002272|2.414|0.9461|
|1|10|5|3.3020|3.0799|0.66800|0.295|0.000003081|0.005940|2.871|0.7044|
|1|10|5|3.3020|3.0799|0.66800|0.23|0.000004413|0.01124|2.669|0.7571|
|1|10|5|3.3020|3.0799|0.66800|0.165|-9.420e-7|0.01128|2.539|0.8018|
|1|10|5|3.3020|3.0799|0.66800|0.09|-0.000002382|0.007483|2.434|0.8739|
|1|10|5|3.3020|3.0799|0.66800|0.035|-0.000001327|0.004643|2.395|0.9218|
|1|10|5|3.3020|3.0799|0.66800|0|3.331e-16|0.004104|2.361|0.9582|
|1|14|8|3.3025|3.1179|0.66800|0.295|0.000004001|0.005880|3.038|0.7065|
|1|14|8|3.3025|3.1179|0.66800|0.23|0.000005869|0.01108|3.004|0.7478|
|1|14|8|3.3025|3.1179|0.66800|0.165|0.0001959|0.008817|2.726|0.8163|
|1|14|8|3.3025|3.1179|0.66800|0.09|-0.000001398|0.006762|2.911|0.8802|
|1|14|8|3.3025|3.1179|0.66800|0.035|-0.000001021|0.003055|2.463|0.9220|
|1|14|8|3.3025|3.1179|0.66800|0|3.331e-16|0.001184|2.423|0.9552|
|1|19|10|3.3026|3.1471|0.66800|0.295|0.000007981|0.006499|4.021|0.7056|
|1|19|10|3.3026|3.1471|0.66800|0.23|0.000001251|0.01188|3.743|0.7473|
|1|19|10|3.3026|3.1471|0.66800|0.165|-0.000002307|0.01005|3.468|0.8170|
|1|19|10|3.3026|3.1471|0.66800|0.09|-0.000001827|0.006580|3.721|0.8835|
|1|19|10|3.3026|3.1471|0.66800|0.035|-7.510e-7|0.002805|2.505|0.9253|
|1|19|10|3.3026|3.1471|0.66800|0|-2.220e-16|0.0006524|2.471|0.9547|

Run 48591743377; words in increasing order.

restrained.json (SHA-256):

- 0: 39131e34a6cc0fc82ba0f7d8a925ca9bf7b3e214d59adb0332a7a9856939f81c
- 1: 98790ee0f190111ce6fd9dedc1ee1f574f4e716fc8916719d198254ef6e5c6b4

restrained.npz (SHA-256):

- 0: a0fcc4d2ab4097fbc434b626c5c0046fb14a05155bc5b8019da3073c6776ebec
- 1: bd1fedbd45b1427e006797694f2c83a512f9f919a3ce65e1bd79bdeee2fe5c33


## Paired second and sixth modes

For PAIR_METRIC=0 through 5 take the degree-seven polynomial in the first experiment, now using .02, .225, .42, .37, .36, .4, .34, and vary $L,e_2,e_6$ from .2415,.332,0 at scales .022,.015,.011. Use the actual second-plus-sixth equations in [R1615](../results/R1615-two-angular-kernels-with-a-macroscopic-quarter-shift-and-a-tube-test.md). Integrate the regularized right solution $f$ back from $f=1,f'=0$ at 10 for search and 19 for the actual position inputs. Match $f'(0)/\sqrt{f(0)^2+f'(0)^2}$ to zero. The search tries signed control targets for $e_6$ and charges initial curvature, support, actual diameter and half-chord ratio. Retain the normalized residual explicitly below: these rounded physical controls are not exact resonances. Thus the even reflection need not even be smooth at the waist for a numerical word. The analytic step proof makes no claim about these different smooth polynomial profiles.

Keeping the new input fixed in each word, feed the two real derivatives $X_x,X_q$ of the full initial map to R1613's angular solver. Scale both oscillatory contributions in the seed by the indicated fraction; take heading and vertical angular speed from the scaled columns while fixing the original full angular length element. The angular corrections are independent. Target the fraction times $2(e_2+e_6)$ in the signed waist half-chord difference. The terminal word uses multiples of four. Orders (8,5),(14,8),(19,10). Ratios use twice the actual amplitude sum divided by the sampled full initial diameter. The second table gives the three Gram peaks, then signed mark mismatch and curvature and support proxies on the finest fit.

|word|e2|e6|waist residual|D|C|support|ratio|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.3330437|0.00253526|2.036e-8|3.37030|3.15831|0.663993|0.199139|
|1|0.3333759|0.00136615|1.094e-8|3.36051|3.22533|0.665109|0.199221|
|2|0.3323647|0.00324682|2.198e-8|3.37099|3.16084|0.663759|0.199118|
|3|0.3363588|-0.000485269|2.137e-8|3.37432|3.15896|0.664126|0.199076|
|4|0.3333634|0.00222039|2.368e-8|3.37038|3.15816|0.664065|0.199137|
|5|0.3341973|0.00143085|2.086e-8|3.37101|3.15805|0.664193|0.199126|

|word|scale|Gram peaks|pin|curvature|support|
|---:|---:|---|---:|---:|---:|
|0|1|1.587e-15/1.255e-15/1.613e-15|-3.331e-16|3.097|0.6640|
|0|0.86|0.006631/0.005968/0.006791|0.000005221|6.589|0.7159|
|0|0.66|0.008200/0.009192/0.008938|1.148e-7|3.845|0.7714|
|0|0.44|0.01052/0.008494/0.007583|-0.000001351|4.507|0.8383|
|0|0.22|0.007248/0.006399/0.006107|-0.000001473|5.136|0.8970|
|0|0|0.005382/0.001766/0.0009679|-1.110e-16|2.712|0.9527|
|1|1|1.387e-15/1.512e-15/1.600e-15|-5.551e-16|3.086|0.6651|
|1|0.86|0.01302/0.01615/0.01164|-0.000004384|4.353|0.7047|
|1|0.66|0.02007/0.02297/0.02400|0.000001695|5.049|0.7553|
|1|0.44|0.02181/0.02288/0.02254|-0.000003386|4.437|0.8189|
|1|0.22|0.01724/0.01191/0.01092|0.00001117|3.958|0.8868|
|1|0|0.01125/0.002587/0.0009647|-4.441e-16|2.749|0.9533|
|2|1|1.259e-15/1.430e-15/1.574e-15|-7.772e-16|3.095|0.6638|
|2|0.86|0.006422/0.005390/0.006506|0.000004125|6.100|0.7149|
|2|0.66|0.008249/0.008990/0.008652|2.589e-7|3.939|0.7715|
|2|0.44|0.01018/0.009000/0.007718|-0.000001026|4.323|0.8384|
|2|0.22|0.007163/0.006392/0.006638|-0.000001547|5.074|0.8963|
|2|0|0.005900/0.002121/0.001160|-4.441e-16|2.725|0.9518|
|3|1|1.310e-15/1.498e-15/1.716e-15|-4.441e-16|3.104|0.6641|
|3|0.86|0.006848/0.007565/0.006136|4.097e-7|5.179|0.7074|
|3|0.66|0.008930/0.01128/0.01003|-4.782e-7|3.955|0.7719|
|3|0.44|0.01070/0.008385/0.007269|-0.000002199|6.005|0.8374|
|3|0.22|0.005515/0.005394/0.004875|-0.000001526|5.028|0.8992|
|3|0|0.003773/0.0006340/0.0002988|-3.331e-16|2.730|0.9579|
|4|1|1.530e-15/1.749e-15/1.351e-15|-4.441e-16|3.098|0.6641|
|4|0.86|0.01189/0.01520/0.01401|-0.00001065|6.038|0.7041|
|4|0.66|0.01409/0.01232/0.01153|1.235e-7|4.188|0.7690|
|4|0.44|0.01512/0.02326/0.02411|-0.000002119|5.268|0.8182|
|4|0.22|0.008684/0.008659/0.008454|-0.000001001|5.652|0.8966|
|4|0|0.005766/0.001684/0.0008605|-4.441e-16|2.715|0.9527|
|5|1|1.668e-15/1.622e-15/1.597e-15|-2.220e-16|3.099|0.6642|
|5|0.86|0.006542/0.005963/0.007039|0.000002014|6.603|0.7178|
|5|0.66|0.008134/0.009915/0.009221|-4.160e-8|3.853|0.7721|
|5|0.44|0.01002/0.008304/0.007497|-0.000001414|4.816|0.8382|
|5|0.22|0.006128/0.006035/0.005731|-0.000001290|5.276|0.8974|
|5|0|0.004460/0.001442/0.0006768|-4.441e-16|2.719|0.9543|

Run 48594078538; words in increasing order.

pair.json (SHA-256):

- 0: 34b37e3f4a1edc77e7a3626307c3634d1976bf6ccd7c3a2d9a2bcae3d0e7fd03
- 1: ef419798a9ac84e029f5a2f5355fd1b8c5255b8089ba857b354affba4c8bb16f
- 2: ff486c83824fb25ccfbff76506b6c8145c69b8e290498717eef128ebe45dc76d
- 3: ac7d970eddd103d1eef462e3a5515f822804c3f33c8163abcdf01d9f59ff855c
- 4: a23634c45417f1301b63bb8742466fbdc9c60765d380c5b3d83a3d1be39f55fa
- 5: 54d374b6d6bfd5611216a6b777ff81df55d8bbfddcca93c84b09998f56af828a

wings.json (SHA-256):

- 0: cf0c3c9c365ac703b36dfc51a1dbe4838068b7789cb2d61213403ef9af1d7edb
- 1: 3250bea3d7bfa5443e5f553e231a2ca737fbdd20416f07e901e55ee9bef893fc
- 2: 56406a7a2ff69c592a8a285df3229928e01dfcf317e92c66d99cac49bb7e8fd8
- 3: 78b2a074c28e7bd34d972c03250bf6fd4ed7c40b42c8fa6ae0e3dd11947f3805
- 4: 57fb6527512046aeea904ece416e2715ca5ddd2e41efefd0fb35a0c37f98d82b
- 5: 1159d4c42e248ff97adecde545ad7a9108b59031b8d2f1cf277fc6ae218291af

wings.npz (SHA-256):

- 0: eee44bdaaf93a98cd40550529cd981ab14ea9236b0eebfb968c383417ee6bea5
- 1: 12a2854d60494f12feb205c5af9f569676a0e620bdd9243dbc5b9bd405456233
- 2: 550a62a30a8c75e664f26fdf718e661980a85b58b851ca8304515904d3e376c9
- 3: 1b37a1b5e23d7d194ea8e5a8423a79f31aa7952f6563ba3c83bfbd23d4ac0cf5
- 4: 816d5b54a9e7280245871d7bc4b8a3531c18d47686ee3d73f7bb2ed775c7789e
- 5: e1c90762f7402fbb5a1c6f884e98ae4092480a66706ec91accc00593c214b4bb


## Width and curvature freedom

All six fits above hit the first control bound 7. PAIR_WIDTH=0,1,2,3 uses their original controls in order 2,3,1,0 as starting points; they are literal inputs. Extend the first control bound, allow $t=\tanh((1+.042p_{10})x)$, and add the shifted Chebyshev terms of degrees 8,9 with scales .006,.007 minus their values at argument one. Charge curvature times diameter and the two chord inequalities on the same initial position, with additional penalties at the worst locations. The complete meridian requires the full vector p, not just the seven-degree K field of the return. The new orders are (9,5),(15,8),(20,11).

|word|e2|e6|waist residual|D|C|support|ratio|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.3428017|0.00236544|4.940e-10|3.42509|2.93294|0.654133|0.201552|
|1|0.3446961|0.000460866|2.742e-9|3.42460|2.94088|0.654656|0.201575|
|2|0.3434586|0.00104630|3.337e-9|3.42568|2.97809|0.655191|0.201131|
|3|0.3445418|0.00128590|2.255e-9|3.42641|2.91555|0.653770|0.201860|

|word|scale|Gram peaks|pin|curvature|support|
|---:|---:|---|---:|---:|---:|
|0|1|1.566e-15/1.354e-15/1.987e-15|-2.220e-16|2.902|0.6541|
|0|0.83|0.007804/0.007721/0.007671|0.000003156|6.861|0.7152|
|0|0.6|0.01013/0.009297/0.008723|-7.941e-7|4.310|0.7843|
|0|0.42|0.01067/0.008998/0.007552|-0.000001370|4.877|0.8395|
|0|0.23|0.007054/0.007230/0.007141|-0.000001444|5.077|0.8841|
|0|0|0.004688/0.001834/0.001026|-1.110e-16|2.565|0.9488|
|1|1|1.267e-15/1.500e-15/1.677e-15|-1.110e-16|2.906|0.6547|
|1|0.83|0.01529/0.01517/0.01401|-0.000007214|5.137|0.7076|
|1|0.6|0.01129/0.01258/0.01302|-0.000001369|4.360|0.7817|
|1|0.42|0.01198/0.01006/0.01061|-0.000001316|5.786|0.8371|
|1|0.23|0.007748/0.007362/0.007514|-8.487e-7|5.486|0.8911|
|1|0|0.003536/0.001090/0.0005440|0.000|2.554|0.9514|
|2|1|1.482e-15/1.882e-15/1.904e-15|0.000|2.892|0.6552|
|2|0.83|0.008991/0.007866/0.007972|0.000001195|4.769|0.7183|
|2|0.6|0.01126/0.01002/0.009726|-5.005e-7|4.142|0.7864|
|2|0.42|0.01097/0.01271/0.01079|0.000008863|4.332|0.8202|
|2|0.23|0.008060/0.005881/0.006819|-0.000003359|4.336|0.8808|
|2|0|0.006197/0.001501/0.0008748|-2.220e-16|2.487|0.9513|
|3|1|1.429e-15/1.588e-15/1.988e-15|6.661e-16|2.898|0.6538|
|3|0.83|0.007967/0.008173/0.008473|0.000003121|6.361|0.7152|
|3|0.6|0.01042/0.009669/0.008883|-0.000001017|4.432|0.7837|
|3|0.42|0.01090/0.009051/0.007433|-0.000001573|5.187|0.8389|
|3|0.23|0.006802/0.006751/0.006655|-0.000001430|5.244|0.8916|
|3|0|0.004234/0.001419/0.0007690|-1.110e-16|2.544|0.9500|

Run 48594932998; words in increasing order.

wide.json (SHA-256):

- 0: 79dd0d158a7930421882fe6d225f671d7035ec22c1713a9286bf2c5cec239ca8
- 1: 93ec419538d620ad3aecaedc92af475126190c8d0abb94c34a84ce397a2c3642
- 2: 5e2be13c1fff7eafaf7d80f643cab01f499b882ea66874fece16f8e250897244
- 3: 61197d65298c751ec0b282c6c6dcaddebef32b0b8f49eb5b806579def90dece6

body.json (SHA-256):

- 0: 68b8dc85acc5f88bbaec02d3609f995b9f44011998751aebc71b0a749d783b06
- 1: 41da4b6ff7359f151e1c3dd94a852366c91a3cb714b8c098b3f073a85c7c69f4
- 2: c32d42c2019f1b00cd8e2cc420c4934238afc6091a3e3588b030963ca8b72635
- 3: 674723f5a5013a8661f2753546cb69218ebe4d00d94474d06951334747a3fe1b

body.npz (SHA-256):

- 0: a54345e35e1f5c8295f7229205264db9c98f5acba8073f299b6e775a6c6293c4
- 1: 21c21ae0582817adf40b631d731f1aaeffd8a1b9c35718502365df714483d313
- 2: 1482af2c363787e87a846bff3bbacdd5927b536606940a38e09b7cddd60bb9d3
- 3: a29a2b55c18a8a5b2fce0e8465e6da08662410af3c3e2b24792b2bf5aa6afac3


## Same input from the last width word

Use parent.zip from the preceding word 3, run 48594932998 artifact 16428336651 with the wide.json and body.npz digests above. FROZEN_STAGE=0 uses the same p and two-dimensional position searches from 60 starts per quantity. The largest $2|Y|$ found is 3.426410975518123 at $(x,q)=(3.935997379802653,0)$ and largest absolute initial curvature 2.917185114622184 near $(.231606812,\pi/2)$. These are numerical extrema, not upper bounds.

FROZEN_STAGE=1 through 5 use that unchanged p and the earlier position coefficients at the indicated fixed states, continuing with (25,13),(32,16),(40,19). There is no metric change in this table. All reported errors are from the other mesh. Monotone or sufficient convergence is not established.

|word|scale|Gram peaks|pin|curvature|support|
|---:|---:|---|---:|---:|---:|
|1|0.83|0.008409/0.006920/0.007072|0.000002573|9.773|0.7154|
|2|0.6|0.008089/0.006325/0.005641|-7.155e-8|6.475|0.7841|
|3|0.42|0.007089/0.006159/0.006028|-0.000001523|7.670|0.8413|
|4|0.23|0.005645/0.004978/0.004550|-8.591e-7|6.582|0.8953|
|5|0|0.0004125/0.0001355/0.0001167|3.331e-16|2.689|0.9499|

Run 48595920494; words in increasing order.

maxima.json (SHA-256):

- 0: b1ec41b7fcae69e5e4d685c440b1846ca66f8e2a3730b4c827bd0ee0937cb2e5

ref.json (SHA-256):

- 1: 7477b0300c01dd60c750b9f9c1ec0ed64e0cb7a8dfeb2ec587492f6169f4e375
- 2: 8ceb52796d300a98cd72d16893bcee08530f7c5ff750d3da8942b4cd2a44671a
- 3: e9429b94783e81c4647464399b48c6e8a74d6590f2a499649fe5bbcccb659ec6
- 4: 305332d95745b545f8f90c9f15d8a6aa870ab4047c5d83e95692503dd1fc9291
- 5: 688476b43ba01a2eaf6eb8352eb71d96cbee79a91375428160e46cdf18bdd235

ref.npz (SHA-256):

- 1: 3ca8ef25d8ac506e0c524044cd9bb48f63e3bf6001f41ada3509b12aa7cd7fa7
- 2: b127f7a0bb7b5bd61e62f708712f8865c815e8ece0edda0ccbb5a8e2bec1f473
- 3: b663b0a0d84365ef005e8296aa05fd8ee0a77498d5d521d9f1e3c1a73754897d
- 4: 058fc0b236d1c9cee34a8cf690667bbed99d98997ca593291d938061c7713545
- 5: 755b3834874a9902f7df82b68edf771b4a24b1361b5cba485402d3dfc920dadf

