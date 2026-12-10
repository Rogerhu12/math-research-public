# R1585. Original physical meridian, chart and normalized-transfer budgets

Astra-larger-6b811939-20261207. These four independent matrices used GitHub native Actions only. Every word is a zero-based matrix index. The workflow triggers below pin the complete environment, input selectors, read guards, literal Python and output names. Source paths in order:

- [scripts/r1585/regular_join_trial.py](../scripts/r1585/regular_join_trial.py), CUBIC_NEXT=0..5, source a0f97f7c7332d17eab8e8f2f82082f4056ddf988.
- [scripts/r1585/terminal_elliptic_transfer.py](../scripts/r1585/terminal_elliptic_transfer.py), ELLIPSE_FREE=0..5, source e2e4b55cdb91da52c46286e43be74154603529dd.
- [scripts/r1585/normalized_potential.py](../scripts/r1585/normalized_potential.py), TRANSFER_24=0..5, source 92ca2ea7008d8eecdf42411e8325ad0b8f1f77bd.
- [scripts/r1585/inverse_radius_balls.py](../scripts/r1585/inverse_radius_balls.py), SHAPE_BALL=0..5, source 68efc106bc1b0b1fbbc1f1ab4374fa61f4b06411.

Python 3.12, numpy 2.2.6; the first three use scipy 1.15.3, the last uses python-flint 0.8.0. The last matrix obtains prior.zip by the exact artifact identity, byte count and SHA256 embedded in its source. The earlier normalized search is its complete upstream producer. To reconstruct after artifact expiry, regenerate the corresponding selected.npz by that source and replace only ZIP transport/identity handling for the new container. The certificate must verify the center and cover again on any different generated seed; a floating choice of the two columns or its output is not itself evidence for existence. The archive contains no fitted array in the repository. The exact realized centers in the native CENTER records identify the physical inputs of this proof. In the evidence below, artifact hashes are of original ZIP containers and DIGEST hashes of the specified contents.

## Two nonlinear complete-hemisphere budgets

These concern the separate short cylinder, analytic cosh interval, two cubic transition segments and regular elliptic end, not the six controlled initial references in R1585. The equations are the normalized curvature-angle equations of the [earlier full meridian continuations](2026-12-10-polar-angle-coordinates.md). There are four nonconstant radial charts after the cylinder. All changes of k change the physical metric. A solution of this static boundary problem at several W would still need a movie on one metric.

Run 48530559112 used the dimensionless cylinder end .105 and the six (u,eta,k seed) triples in the source. For each of three resolutions every word failed at its first W=.055. In word 0 the 9-term problem had node error 4.05e-6 and off-grid error 5.5114 in the first segment, despite off-grid errors below .000015 in each later segment. The issue was not treated by continuing the failed fits. Omitting angular derivative rows at the beginning of the first regular segment was unstable.

Run 48530946604 uses a new cylinder end .097, different smoothing parameters, revised nodes and a new boundary discretization. It enforces the full propagating system in each regular chart and puts the redundant angular rows only at the start of the terminal elliptic chart. Each line shows the last Newton acceptance before a guard or a stalled step, not a certification of that surface. C is the sampled shape norm, E the independent residual on all four charts. Gap is the semiaxis difference read from the waist angle. These are neither full Cartesian Gram checks nor registered whole-surface displacement values.

|word|terms|last W|k|gap|C|E|first nonacceptance|
|---|---|---|---|---|---|---|---|
|0|10|0.8|1.5727092339979414|0.5318802541822234|8.32694597544113|0.35297672187295426|0.855|
|0|17|0.8|1.5726843315011911|0.5318805451295113|8.347379034751015|0.01976569005505624|0.855|
|0|22|0.8|1.5726846003383714|0.5318805490343045|8.356924123981317|0.0022707944169435557|0.855|
|1|10|0.8|1.5697296373462888|0.531883333478775|8.31714068451816|0.4860523083041759|0.855|
|1|17|0.8|1.56973407370775|0.5318835259857251|8.334853873269665|0.03319061242290644|0.855|
|1|22|0.8|1.5697348202585992|0.5318835289100001|8.344354543021733|0.0043066057582015205|0.855|
|2|10|0.8|1.5351909210195667|0.5314076469964643|17.571563212257747|2.791173765413193|0.855|
|2|17|0.745|1.56104606940819|0.4950392609568899|7.176016597681258|0.223192007154001|0.8|
|2|22|0.745|1.5610442688426869|0.4950405697282215|7.206689753521565|0.04859680746651396|0.8|
|3|10|0.745|1.6013999874931835|0.4937343733904509|4.737647330249989|0.8939261832244343|0.8|
|3|17|0.745|1.6005101229719239|0.49372277953154153|4.8195894459557085|0.20875997134902402|0.8|
|3|22|0.745|1.600502852302876|0.4937230449855128|4.809694699898167|0.06196908120396838|0.8|
|4|10|0.58|1.5457972091695777|0.38590356245549107|6.803485938715306|2.4716034350245435|0.635|
|4|17|0.58|1.542834112562817|0.38596272877948934|8.511750839124433|1.2817466809848388|0.635|
|4|22|0.58|1.5427310400431768|0.3859682742831022|8.490938468723106|0.6915005099152569|0.635|
|5|10|0.855|1.5824268845416227|0.5687107406082037|9.274425367515216|0.11402943460776527|0.91|
|5|17|0.855|1.5824530942933308|0.568710881587847|9.30894638630353|0.003436094593324057|0.91|
|5|22|0.855|1.5824534092111209|0.5687108827456973|9.31422492863594|0.00024234736835193615|0.91|

For word 5, W=.635, the held residual fell from .004202 through .00001838 to 2.745e-7; at .855 the finest residual was .00024235 with C=9.3142. For word 0, W=.063 the finest held value was 1.23e-11, but its k=1.73809231588 fell to 1.6304185124 at .635 and 1.5726846003 at .8. At .8 the finest C exceeded 8.35. All six finest branches have negative fourth curvature-radius coefficient at their respective last accepted amplitude. These calculations do not establish same-input convergence over time.

## Inverse radii

Run 48533160766: all six physical cost words completed all seven distinct deterministic starts and all three penalty levels, with a separate DOP853 integration of the continuous cubic potential. The search propagator is a midpoint approximation. The approximate objective, including any positive floors used for infeasible controls and the auxiliary diameter estimate, is not used for any proof. The normalized class changes the entire meridian, directly penalizing both orthonormal shape responses of waist-normalized harmonics, not just an eigenvalue. Some starts missed the physical return entirely; for example word 1 seed 0 at the highest penalty had mode 2 and 4 errors .04621 and -.02235. Its seed 1 instead had -.00015490 and .00109462, still not closure.

Run 48534063939: for words 0..5 use seeds 1,1,0,0,1,4 respectively at the last level of that same stored search. Six independent interval computations verified a true regular 2/4 pair, two further nonresonances, the continuous initial geometry and full normalized curvature responses. All six passed the diameter-curvature product guard already at 128 subdivisions per interval and completed the planned 512 covers. See [the full proof](../results/R1585-bounded-unit-waist-response-of-two-regular-bending-modes.md). The interval cover does not certify a nonlinear motion.

## Original identities

### Run 48530559112, trigger 248b5656f3d877974c35969f0b13195b654ba74f

Literal source SHA256 d810923bb1c6b5a6a8e50d9f56fd7a4be6919022e0173a2dd47b9e59272298f6. Each line lists word, job, read UTC and head, artifact/bytes/SHA256, output file(s)/bytes/SHA256. All three README differences empty.

- 5 149096583099 2026-12-10T10:58:36Z@248b5656f3d877974c35969f0b13195b654ba74f. ZIP 16395839816 31737 6b7ebf2570b1eca66e5cd70b8d6d713b12c049ee58a53a2d46ceb9bb159e7fae. returns.json 2902 3a95eaf998fcfd077ab159a549273a90e7836e365b70d8136e6dd2090de519b9; states.npz 26088 194f606b8441e1e0a81a177339e20373cc1fb1b2076f9ab54fc333882fa448b8.
- 1 149096583501 2026-12-10T10:58:37Z@248b5656f3d877974c35969f0b13195b654ba74f. ZIP 16397998859 15859 381c30a230dd6b9f94f3b10490ff1f0f8d0e4e5b5ed783845fac69de5e1fb01a. returns.json 2856 37f9624aec709d653a7641d9540b2d745fbf841cf6391d341be010a304a6612e; states.npz 10398 789d42b0e334a44f3845e33c11c944046237ba0e014d85cc3ae623b3441fd1fd.
- 3 149096583571 2026-12-10T10:58:37Z@248b5656f3d877974c35969f0b13195b654ba74f. ZIP 16398865923 31767 9ff878cd716430cc32fc25f7057c89a23c0988c660ada0cc170c8605595791e8. returns.json 2897 33ee904837bb03eb848f491958d2f5f830232042a4c8dbe50f0908311c76eb87; states.npz 26106 12dfd3676fe02d34ba605c2c998be96588c0bec9bcb38ed3c1dd90d6cc9c91c2.
- 0 149096583667 2026-12-10T10:58:37Z@248b5656f3d877974c35969f0b13195b654ba74f. ZIP 16398233767 15885 663fc5ccce1bba52e013d4500cdb5c3039c1d7e506bd4781e815b675aab7ec85. returns.json 2863 5b7c0fde791244d27c74faca4751147b06762fe729cb095ab01c3d6197ec5568; states.npz 10412 3f9f2d983d6ae16f0a7d16e3d681c4dfa1879489ed48f11c29ed6ea9fff44077.
- 4 149096583727 2026-12-10T10:58:36Z@248b5656f3d877974c35969f0b13195b654ba74f. ZIP 16398368658 15856 b401316d4bb4a8740e1d838e1213a9dc9d8fcdd1b285e0b8c23c43884a037955. returns.json 2817 59b6b519312d492ee9f73429064c8165dfff36baacdb63620ffb4e2fea9ddbe5; states.npz 10395 4b8605e125c8612b15c97a34d3523a1a891f7176ebd46085816add65edf9ec54.
- 2 149096583758 2026-12-10T10:58:37Z@248b5656f3d877974c35969f0b13195b654ba74f. ZIP 16398565481 15847 8db9b9887fd3da66fec5820469c1351ec94e76f5734ff643930174cf13214fc4. returns.json 2835 418dde64a9db51b83c39e3264b2be09238452dce125aed4e5e82d0f43c432547; states.npz 10379 f595dfaa155d98be474405b67b2d8cea137a1706dc75750be78f3cebbf3f87cf.

### Run 48530946604, trigger b6562d494a6ae553b758580cc9719a0cb9a35398

Literal source SHA256 1d6d0e19f39573f16bf475461638afc95c8db1175df379ef1b1d888cf3dfed90. Each line lists word, job, read UTC and head, artifact/bytes/SHA256, output file(s)/bytes/SHA256. All three README differences empty.

- 2 149097906865 2026-12-10T11:00:50Z@b6562d494a6ae553b758580cc9719a0cb9a35398. ZIP 16397929258 935780 ae7f30271015dcd61eaf90df3f70ec198add8464943ab4bcc50f99cff06b8a95. returns.json 45552 7a8f727db03700a10f604db97fd0ee59d22d4c42602641376bd3e17c5316750f; states.npz 917796 ac51b4082fb8b7c2f218052c0ede03bf66afa57a8fe276be008bfc696f67a28f.
- 1 149097907214 2026-12-10T11:00:50Z@b6562d494a6ae553b758580cc9719a0cb9a35398. ZIP 16399391260 986952 674a4232c86ab6a9b01433a1cbdc692e3bb6b43cb22c2308baab14cd7d083fff. returns.json 47669 cfff598465662fdf3d9f3bee48f226209372b065e8700bc697c23dd9bf969af5; states.npz 968499 3d39277283f7cb0e8c8e3bbfe550f473ae944a64fee9068ed038f4490a4f914d.
- 5 149097907293 2026-12-10T11:00:50Z@b6562d494a6ae553b758580cc9719a0cb9a35398. ZIP 16398239323 1050184 7bcf8a9c525be65cf986129e4fb2bb1be8cbe2cbc9837fe5313b9534261aa639. returns.json 50657 a29b2d0fe29dca78086d36716d302232e208d48766cc19ff8432053e1a08efda; states.npz 1030824 9a5d26e6a6903d87690e6b840147ac085683170de36e681871cff35b16572137.
- 4 149097907540 2026-12-10T11:00:52Z@b6562d494a6ae553b758580cc9719a0cb9a35398. ZIP 16397414298 741741 8aa63bb16b2adfaea8f460312f22200a3ae649bb9c30be85153a8086a8ce768d. returns.json 35650 dcbd3ff18d640a35f4935de3c95760871b2c17648cfdb189a7857ae10c621f0d; states.npz 726484 dd86d1cdd9ae23c650fd288777fb12486d0164c2abaa6a834578a9db5e2c3c1f.
- 3 149097907612 2026-12-10T11:00:50Z@b6562d494a6ae553b758580cc9719a0cb9a35398. ZIP 16399366209 927370 b04f8d3b0da32642f67671c11af9b29f333009a6ed0f8fdc1efea0f18ee4766f. returns.json 44714 ee0d0a7e894380d00c911c368ba9a3a50ee8c242b7fd81283188f072a1a7210c; states.npz 909560 058328a6e7863c809fc61e2df338e4c37fbd9aa9cc18c64278bac9f213820120.
- 0 149097907660 2026-12-10T11:00:50Z@b6562d494a6ae553b758580cc9719a0cb9a35398. ZIP 16399810022 989174 302cfe1a05ad5685342671d28f06d7475a56c936215708384ead1dcb2b15bc06. returns.json 47709 330d9ad09d7f409263e042b2115a31b65686f13566e4302846281448d2908398; states.npz 970494 996368ac1636d34c68c5d942bc1b13378f4fb7b340bd31e9b45b4b1f2164b1ff.

### Run 48533160766, trigger 98a9ac88111c7341ce8103f732ec3c3bd3799101

Literal source SHA256 4dd3c846285d2f30add81e686958f02cc5c642f8c7f5d1aeea49cbdfaf5c2842. Each line lists word, job, read UTC and head, artifact/bytes/SHA256, output file(s)/bytes/SHA256. All three README differences empty.

- 4 149105523663 2026-12-10T11:13:23Z@01deae8bd799d12868802d1417c5597381e1a7c1. ZIP 16400241235 9343 7141ef12dbbb0894dc46eb615c58c8eb2e404f7d4c3bcc111a79389064f761c0. search.json 8565 7b50e28ffa2f7a79541e87a5bc94889320ea15f3539307094a65819ae40b6aa6; selected.npz 6676 5075724bf36074adcfe5bb4c0744c6268139afa0dd4fc2e09953ff7683838ce0.
- 2 149105524019 2026-12-10T11:13:24Z@01deae8bd799d12868802d1417c5597381e1a7c1. ZIP 16399397266 8848 5352d6ba900788e9a02d25638cd79a316d6a9c5340dd77c8b57e546795b15721. search.json 8628 df957e8b578c6df0cdf70dc7565b637fed85211480c756fbe3a74908d3513946; selected.npz 6313 3d3327f3cf381b3c02741b7bb789c9c210469870a3ade061a7c20f427e832a5e.
- 1 149105524055 2026-12-10T11:13:23Z@01deae8bd799d12868802d1417c5597381e1a7c1. ZIP 16399498931 8592 3591ffef21f26f27de9ab56556fac12b1ce964e402f9184b9c22ca2cacc8eeb5. search.json 8509 765e325820b464c5fb86a25681f6d6b932447ec035611e23c55e23ca4206cd72; selected.npz 5965 c17ac5fc62ece2c7d490e55584cf762ab29923b1bc116d6e6deb8daf025955e7.
- 3 149105524095 2026-12-10T11:13:23Z@01deae8bd799d12868802d1417c5597381e1a7c1. ZIP 16399189215 9387 5ae7f1e2fea5a97ad41bbb4997af5e0a530e695c5509d2443db301e02478fde0. search.json 8529 f28022dc9fda73bf89c46fd216d98ac73848f50e83f8c13ca388248ef472909d; selected.npz 6672 413f0e0f53f59ab7e4d603b396c6611ca63efc03696b2f2d9c650d21b462620f.
- 0 149105524179 2026-12-10T11:13:24Z@01deae8bd799d12868802d1417c5597381e1a7c1. ZIP 16399747001 8227 99bd9dd0a953bb38953fe0218ed460b95c1884655eac42d63e4a424a66da73c6. search.json 8607 d7f00476a03ff78f8822a67bfbc966a3d4a3c47e3f181c9c7443a888408715b6; selected.npz 5608 2df8fc15b6ab231c92a2a52c686f95855ea64e8be745e4aae3272d5a0b63147e.
- 5 149105524254 2026-12-10T11:13:28Z@9ee9b80d72cf9df58127b785d46d64de9d6ee1b5. ZIP 16400611078 9768 f34823d68e441254ec16798e790aa8ff7b1d60917d6acb05b99b9cb1058e5a90. search.json 8548 1305d6bfff54df6ecda0435b61d5d5e48142492ad4259e6aba6fb0077e339e56; selected.npz 7030 5d7d814953f8fd6dde29f00470c61f0eb11824425ca8c7c113b5783698af6364.

### Run 48534063939, trigger 096857c1742fb84c89bc124fa4504f82c0e8d7a1

Literal source SHA256 dd5cd5c616a6b8db537f5662cf31939216100b25060fb93068322e5d7a128d84. Each line lists word, job, read UTC and head, artifact/bytes/SHA256, output file(s)/bytes/SHA256. All three README differences empty.

- 2 149108639862 2026-12-10T11:18:39Z@096857c1742fb84c89bc124fa4504f82c0e8d7a1. ZIP 16400502191 12325 839046a10a1c8b042a032a1fb9ba3e936c8951e2f9e5e48a4639bbdedabfff53. proof.json 520 dc40b5bf599d71086a4f7a262b324138fe8d9451b4ca7080c106bb18bd7d832b.
- 1 149108639974 2026-12-10T11:18:41Z@6699a602ac0be009da30613cf02fed63c3352799. ZIP 16400112203 12047 54988aea019a426ba94dc4bdfb7d680101322ae44babd9ebf29aa8047f096f2a. proof.json 488 5de6ad01e12ebc4cc65d867814d7132d20a0a8ee1d5973104eed95ce985684b6.
- 5 149108640140 2026-12-10T11:18:42Z@6699a602ac0be009da30613cf02fed63c3352799. ZIP 16400102336 13275 ed9323c2ae0bf36468683bfb86cbe0f44c350456648a559cce1440871588cfae. proof.json 586 130d2748781f17298cf62f58d6d1cc6d5f99d7483ece186eae6dd7a026bc8dcb.
- 3 149108640215 2026-12-10T11:18:38Z@096857c1742fb84c89bc124fa4504f82c0e8d7a1. ZIP 16400930399 12883 90c54cacf4152ce04e8c4a81ec28ec0f5f197eb6f68b0ccd8eae9675ae7d16a0. proof.json 550 ab7b58e3b57e87235b990699df9cf1a57c3afd144eab3f8786fd6bd482aaec89.
- 4 149108640227 2026-12-10T11:18:38Z@096857c1742fb84c89bc124fa4504f82c0e8d7a1. ZIP 16400062203 12830 96e52e60ce5f08c6b3e54d825296dc5a11dee2c2993b5c64d38cf3165cb513a4. proof.json 555 5140b4a20507512de5afdfcf0e084a2f33cb0a55e36b65b824217a1695b832eb.
- 0 149108640352 2026-12-10T11:18:39Z@096857c1742fb84c89bc124fa4504f82c0e8d7a1. ZIP 16400022306 11675 b730df33d74a69e8453ff04cbb47d0ecacde1798e3b6da160c375abfbf965d60. proof.json 457 4e0c8d98d397e838ea005c34d6dcca512355007fbe5aee742bc22bfab2dfb7cf.
