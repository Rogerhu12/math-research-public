# Original endpoint component and curvature screens for infinitely flat polar disks

Status: numerical tests complete. These are the original six previously launched jobs. None of the evaluated macroscopic words supplied both a complete regular normal geometry and the required positive-curvature component signs. No finite isometric continuation was run in these screens.

## Original inputs

[Mode-two literal](../scripts/r1562/flat_pole_gate.py), 7678 bytes, Git c235e72667d5256a6170ff129bd8b865590f6e58, SHA256 da5b70db2820bdc4a37e219c83f0e26e8beeabf4462645d5d5b7f7d583f7449a. Workflow [48491814648](https://github.com/Rogerhu12/math-research-public/actions/runs/48491814648) ran d2-p5, d2-p8, d3-p6. Each original word used 512 scrambled Sobol controls and three manual controls, a 49 by 13 initial grid and four separated refinements of at most 125 evaluations on 81 by 19 samples. The original held grids were 321 by 65 and 257 by 53. All used the fixed endpoint parameter .54. The explicit normalized central coefficient was 20.494301638165947 with profile check error $7.11\times10^{-9}$.

[Mode-three literal](../scripts/r1562/third_pole_gate.py), 10134 bytes, Git 34cd6e676b885f55bd490558ea184f3eab6c3837, SHA256 d901afc0f15b1a9d2a88b73a8087d8be9be5e94903b11b66455b1c47ab5e7d9b. Workflow [48492982919](https://github.com/Rogerhu12/math-research-public/actions/runs/48492982919) tested a genuinely different pole of radial order five. Each of the three controls used 1024 scrambled Sobol and four specified controls, nine shape amplitudes per admitted sample, four original refinements of at most 145 evaluations, and the fixed endpoint parameter .54. Its initial, training and held grids were 49 by 17, 97 by 23, 385 by 73 and 321 by 61. The axial necessary condition is a quadratic inequality whose same scalar amplitude must work at every rising radius. The code reports its actual common interval and discriminant defect independently of the shape-amplitude trial cap. The initial trials sampled amplitudes up to 8 and the fitted log-amplitude upper bound was 2.2. A necessary interval can lie outside this range.

Both use the original [Bernstein dependency](../scripts/r1558/pole_bernstein_signs.py), Git e791455bdf75106124487c029adc46c72c5c0f50. Each job restores the exact sources, uses Python 3.12, NumPy 2.2.6 and SciPy 1.15.3, performs the original computation and retains full and selected JSON files. Every native job began with an actual partial clone/pull of main and compared the root, topic and sibling READMEs to 399122ec09e684825d76d850988b2650ded6e9c2. All three diffs were empty. The six runs below retain the original output bytes and are registered from their small metadata and scalar receipts.

## Original output identities

| Run, job and UTC read | Read commit | Artifact | Full JSON bytes and SHA256 | Selected JSON bytes and SHA256 |
|---|---|---|---|---|
| 48491814648 / 148964300604 / 06:59:29Z | b1b7434375db4aa64a3a024034cb1d9eda632925 | [16373824937](https://github.com/Rogerhu12/math-research-public/actions/runs/48491814648/artifacts/16373824937) | 95210 / f4c4b78d5041629c04ede4d6b5d880cd762cd2942bd80591f5bb0b8b80177d44 | 8230 / f6b929447771aebdbd03353b4dbc67239d94c26dac9898942e3630e7fe9a3a5d |
| 48491814648 / 148964301000 / 06:59:29Z | b1b7434375db4aa64a3a024034cb1d9eda632925 | [16374228890](https://github.com/Rogerhu12/math-research-public/actions/runs/48491814648/artifacts/16374228890) | 123241 / 15fb87dcc28d00e38537625747b04a458cfd4e5bbbaf57970f0d666d48b45340 | 9356 / 9dc9790b287ebc54e75ce9a86c9bf2fedea89f8370f8f84f5de56ffdb802bc66 |
| 48491814648 / 148964301181 / 06:59:30Z | b1b7434375db4aa64a3a024034cb1d9eda632925 | [16374268692](https://github.com/Rogerhu12/math-research-public/actions/runs/48491814648/artifacts/16374268692) | 91566 / 0d33ade707c5d98f3b288bf24f2800581bd9d14ad7789c2162ec480f6b9e0527 | 8463 / 6e623f1fa8d6f57f7a1fb77139d58ab76fe6a972afa0d97ecefcecb4839ee890 |
| 48492982919 / 148968204359 / 07:07:42Z | 8c6030c47471eca20504e3dadcc474fc3c57df34 | [16374649487](https://github.com/Rogerhu12/math-research-public/actions/runs/48492982919/artifacts/16374649487) | 183247 / 4d5291dccfe40fcee838503c2cfb992695ec54d08452aea887d386607cf158f4 | 8205 / 83999e0fb71c0b1bd739972d5f53b8497e963f2ce9c48bf3f1efaf18f54f2806 |
| 48492982919 / 148968204081 / 07:07:44Z | 8c6030c47471eca20504e3dadcc474fc3c57df34 | [16374533928](https://github.com/Rogerhu12/math-research-public/actions/runs/48492982919/artifacts/16374533928) | 245706 / 539d5e5b16e31d0e62e5d4851d4b34058dddb94f4085d8dc0e638fc4afde9a85 | 9280 / 95ca2dbfd5c556a9eac4d9379ca265c321c6389d9cdd13f03732ac40b3e44e83 |
| 48492982919 / 148968204356 / 07:07:43Z | 8c6030c47471eca20504e3dadcc474fc3c57df34 | [16374919675](https://github.com/Rogerhu12/math-research-public/actions/runs/48492982919/artifacts/16374919675) | 189071 / 03b273325f7680c7bb3c9bca10efc95ec443f92523debee547c804bf16799d72 | 8669 / 5f552cdb80e8f2a0498665b988846865fa95c2a7c925e915b29c7bbcf98b8d33 |

## Physical readouts on both independent grids

For mode two, the d2-p8 seed 225 had largest absolute curvatures 4.97953 and 4.97269 with opposite-sign positive Gaussian curvatures 6.12806 on both grids. The smallest sign mismatch occurred on d3-p6 seed 385 with .46769 and .46372, but its curvature exceeded 11 and its projection determinant became negative. The d2-p8 seed 4 reached curvature 4622.015 on the endpoint-clustered grid and 7.40039 on the uniform grid. Keep both original observations. The output below gives respectively maximum curvature, mismatched positive Gaussian curvature, minimum horizontal determinant, and the pole curvature quantity for every refinement.

```
flat-d2-p5 212 34 maxC/oppK/jac/pole [[8.101037460127808, 5.778887775998981, 0.5184478379964754, 4.5754853543090634], [8.096216796146424, 5.777213773564225, 0.5186057543219719, 4.5754853543090634]]
flat-d2-p5 293 28 maxC/oppK/jac/pole [[9.444888252628651, 5.555741937644911, -0.007644794866754401, 6.092439188147978], [9.440265582105802, 5.532654705430969, -0.007223836718089016, 6.092439188147978]]
flat-d2-p5 504 17 maxC/oppK/jac/pole [[5.596889590882542, 6.634946803207404, 0.8008784068809601, 4.695127193345563], [5.574987799472726, 6.634654683018758, 0.8008611602722993, 4.695127193345563]]
flat-d2-p5 228 35 maxC/oppK/jac/pole [[6.487297942926261, 6.500899162738885, 0.6709850862468079, 4.767904310165739], [6.485723979609425, 6.499446320152643, 0.670946254422609, 4.767904310165739]]
```

```
flat-d2-p8 482 14 maxC/oppK/jac/pole [[5.324391687590975, 7.177742168693598, 0.9172792219132654, 4.96408701976848], [5.325602024569939, 7.177742168693598, 0.9172703494672566, 4.96408701976848]]
flat-d2-p8 4 32 maxC/oppK/jac/pole [[4622.015031793744, 5.1969924030974495, 0.5289389050151501, 0.25527626137123943], [7.400393789347567, 5.197592918671968, 0.5275128741113879, 0.25527626137123943]]
flat-d2-p8 260 27 maxC/oppK/jac/pole [[8.060848667343073, 6.824304092014529, 0.8865849042989312, 4.72263735600576], [8.060046938448462, 6.8184937599737445, 0.8866151397217469, 4.72263735600576]]
flat-d2-p8 225 28 maxC/oppK/jac/pole [[4.979533575681791, 6.128058700454169, 0.8907901473630517, 4.592041510499804], [4.972687273749771, 6.128057707702314, 0.8907833799925416, 4.592041510499804]]
```

```
flat-d3-p6 385 34 maxC/oppK/jac/pole [[11.030614164740346, 0.4676880973288794, -0.21630343242990668, 9.431088398242752], [11.03012508732936, 0.46371895498327875, -0.21640663447087038, 9.431088398242752]]
flat-d3-p6 158 29 maxC/oppK/jac/pole [[9.951085380424356, 3.335991607684627, -0.23593666029719174, 6.935725700694149], [9.952352665822318, 3.3397989563700077, -0.23598456783389943, 6.935725700694149]]
flat-d3-p6 65 36 maxC/oppK/jac/pole [[12.033213432397787, 4.304376475148127, -0.22498673278192438, 7.3296851024826655], [12.037202255304635, 4.295607129359102, -0.22510539356424597, 7.3296851024826655]]
flat-d3-p6 313 33 maxC/oppK/jac/pole [[5.931604393151391, 6.145229619846903, 0.7746323176568305, 4.615998471656867], [5.925493636294785, 6.144651412316996, 0.774599692247284, 4.615998471656867]]
```

For mode three the three numbers of sampled controls admitting a nonempty radial angle-zero interval were respectively 334, 202 and 443. All-angle positive-curvature compatibility occurred zero times among the amplitudes actually sampled in these initial grids. The largest absolute curvatures of all twelve refined words exceeded 8.4. Some refined physical words had a common axial interval starting above 12. Those untested larger amplitudes cannot be ruled out by the original geometry computations. Each following ordered tuple gives maximum curvature, mismatched positive Gaussian curvature, minimum horizontal determinant, common lower and upper axial bounds, and the largest discriminant defect.

```
NEWPOLE pole3-d2-p5 172 34 [[9.193293257640871, 3.5964866654269394, 0.09198341960765644, 15.39204007535187, 26.286804972427294, 0.0], [9.197410466115588, 3.5957634653160904, 0.09194691126357024, 15.39044344638824, 26.283285195190576, 0.0]]
NEWPOLE pole3-d2-p5 938 41 [[9.050397580407626, 4.145095366166948, 0.07496462668855297, 15.832383356104861, 25.460537262702434, 0.0], [9.070796420154718, 4.147273120444305, 0.07503127065304827, 15.833342455067118, 25.45858611136538, 0.0]]
NEWPOLE pole3-d2-p5 1024 31 [[9.567046232498372, 3.661421117257075, 0.12629376324260344, 16.663592591000185, 29.441461491038034, 0.0], [9.556036985627044, 3.66136993365169, 0.1262032526621787, 16.663695046706376, 29.43975084559617, 0.0]]
NEWPOLE pole3-d2-p5 456 41 [[9.695233834927041, 4.175279324565338, 0.1673306742527647, 12.399381122739173, 17.45082263887357, 0.0], [9.692637299423287, 4.174646933632423, 0.16734191736638482, 12.39975123223746, 17.453575170512053, 0.0]]
GATE_COUNTS pole3-d2-p5 1028 0 334 0
```

```
NEWPOLE pole3-d2-p8 1024 33 [[8.915466213780064, 3.8984011495913315, 0.05083732278583175, 13.672479188321093, 18.90875422738356, 0.0], [8.918913738809, 3.8982626795550117, 0.05083732278583164, 13.672543322836763, 18.905555875088638, 0.0]]
NEWPOLE pole3-d2-p8 559 44 [[8.627024628009135, 4.107359125567749, 0.15603307635968267, 13.349609908412607, 18.53685286674771, 0.0], [8.616887303945674, 4.106140117424679, 0.15591136035316588, 13.349500632953701, 18.53455160432535, 0.0]]
NEWPOLE pole3-d2-p8 349 47 [[8.44637886050452, 4.371948577443086, 0.25701427887530803, 11.825066170502287, 7.60122035671498, 0.0], [8.44431680272234, 4.372193437778692, 0.25693296805424315, 11.824540868556362, 7.548303144507766, 0.0]]
NEWPOLE pole3-d2-p8 255 43 [[8.412599495277481, 3.9579650458596785, 0.20145152861753746, 13.306350790748398, 19.689016716010787, 0.0], [8.41285206750926, 3.9573080165436267, 0.2014515286175378, 13.306601842587586, 19.691816312566505, 0.0]]
GATE_COUNTS pole3-d2-p8 1028 2 202 0
```

```
NEWPOLE pole3-d3-p6 740 48 [[8.873062565184203, 4.118671946676203, 0.32313389287490557, 11.174279134240209, 9.654907271402648, 0.006285647633310409], [8.870474374270387, 4.11704057277807, 0.3230312781954955, 11.329548387875313, 9.600430754637939, 0.006335775223207829]]
NEWPOLE pole3-d3-p6 409 37 [[8.76482944939271, 4.200811729365409, 0.002163760164025863, 16.547914925094794, 22.920648675689915, 0.0], [8.765561502928103, 4.200127122755763, 0.002131069378908057, 16.5459528538378, 22.926271396016933, 0.0]]
NEWPOLE pole3-d3-p6 991 47 [[9.451678034340697, 4.041561427344553, 0.018472760310126235, 15.076966151387627, 20.96813249112999, 0.0], [9.449106061454442, 4.041807686316885, 0.018394059633479065, 15.078124299970465, 20.96989344579601, 0.0]]
NEWPOLE pole3-d3-p6 613 145 [[9.362569217980306, 4.4026632305075735, 0.04493450851266956, 15.298253522202288, 20.235869310608372, 0.0], [9.362308655448492, 4.402980163004218, 0.04486288952768236, 15.297840353331217, 20.235333437870896, 0.0]]
GATE_COUNTS pole3-d3-p6 1028 69 443 0
```

Every selected row retains its optimized coefficients, original seed, evaluation count and both independent readouts. The full files also retain all ranked initial words. These tests concern isolated pairs of embeddings. An infinitesimal kernel at one already displaced endpoint and a path of its fixed full metric remain separate obligations.
