# Twenty-three further physical steps on the actual chiral cap

The actual continuation starts from the previous 24-step state `5e97f8534cd26f750818ee164c2105050030f6a552c9f38f19b7664fcb478f61`, keeping the single-position shoulder `6047883fbb4a351256aacd25f6f429eca1841bfe4a18a35b98bded1aa2ecc91b` and original body `63ec1ad346fa6e698728ba3aca266441604c005b64d1c3ec1f2403fa9928c8a3`. It does not repeat the preceding 14 or 24 physical optimization steps.

Source `r940_continue_the_attained_chiral_cap_by_retaining_true_between_grid_physical_extrema.py`, blob **74be9fc1063bc39b1466c3b75726b5aa83c1c50a**, searches on the actual position two-jet and retains every newly located material address for subsequent true constraint derivatives. The initial search raises the previously sampled focal maximum to **1.29929853855**, at (t,u)=(pi/4,1.85525292034), confirming why only transferring the old grid bound would have been invalid.

## Actual optimization outcome

The run accepts eight geometry steps followed by fifteen metric steps. The latter compare both complete generalized metric eigenvalues against the angular mean of the actual full Gram matrix. The dependence of that comparison matrix on every physical coefficient is included.

| Actual stage | Working metric peak | Guard metric peak | Located focal ratio at radius .284 |
| --- | ---: | ---: | ---: |
| Restored 24-step parent | .404825336359 | .405737261578 | 1.29929853855 |
| After eight new geometry steps | .493873273594 | .494922344011 | .971858545491 |
| After all 23 new steps | .325447934774 | .325843861277 | .975785063892 |
| Independent final grid and extrema search | **.326118624014** | — | **.980872732367** |

Geometry repair temporarily increases metric error. The final working RMS is .108389119281, compared with .112862553006 initially. The independent 239-by-494 metric grid has RMS .108392017055 and generalized spectrum [.674092797161,1.326118624014]. None is close to one ppm.

The search at acceptance of the final step finds focal .974984567738, below the implementation's .975 reserve. Subsequent rejected-candidate searches add more addresses; repricing the unchanged accepted endpoint then gives .975785063892. The final independent search uses 466,504 actual material addresses and finds .980872732367 at
(t,u)=(.948352714774465,3.049346583433544), equivalently y=.583022226988659.
It also gives centered diameter bound 2.83899494429 and weighted inner support .0106487463311. The last working bank contains 11,255 retained off-grid addresses, and the independent bank another 109.

These finite geometric diagnostics lie below the actual local focal threshold 1, although above the extra .975 search reserve. No whole-domain curvature maximum, global normal tube, or fixed-g family follows from the finite searches. The ideal Gauss–Codazzi shoulder's geometry certificate must not be substituted for the finite 6047883f position. That position currently has its own complete Gram certificate; its actual second jet still has to enter any whole physical proof.

The actual derivative checks are 7.433e-9 for the full metric, 1.942e-9 for physical constraints, and 1.060e-9 for the dense-bank derivative. The next attempted step accepts no candidate in the specified finite trust/line-search list. This is not a no-go result.

## Actual saved continuation object

Final member **actual-final-dense-physical-spectral-cap.npz**, 3,684 bytes:
`2e7b42d1f840cd83f41448782c699876dcb2958ec6c8fe678da4f4bd5d694534`.
It is also `dense-accepted-0074.npz`. Restoration exposed an output-name collision: the independent scan was passed the working-grid configuration and overwrote `retained-extrema-173-1090.npz`. Thus the working bank's 11,255 addresses were counted during the run but were **not persisted**; no `retained-extrema-257-1438.npz` exists. The surviving file contains the independent bank's actual 109 addresses, 4,459 bytes, SHA-256 `a62a50500c0a77a37b45bc4bad6000986e807d5f801448b7efc56d011df79138`. Its last-priced coefficients and original parent are checked against the actual returned state. The artifact also preserves `whole-dense-physical-contact-exchange.json`, including the actual worst focal address from every saved trial. The continuation restores only these real saved addresses and trial maxima. Subsequent work and independent banks use their own grid identity in their filenames.

The first attempted nested run **48452080447/J148830580515** failed while restoring the nonexistent second contact member and executed **zero scientific continuation**. Source **b1e8281c0cca5328a1dca38f537a70626bd4efc7** corrects restoration and output naming, preserving the actual 2e7b42d1 surface and all 23 accepted steps. This paragraph supersedes the earlier persistence claim, including its historical HANDOFF copy.

Native run **48442688105**, job **148798221730**, trigger `e8a6e6756c419453e527f7168456bda671c3770a`; configuration blob `e98a3593e95a80d16129cb7a73e7035f147844f2`. Wall time **2929.070652889 seconds**.
Artifact **16356062153**, 424,913 bytes, ZIP SHA-256
`2c2ce22f0da0fbd09e250c5dfcaca0271ff7b566948dabce74457c9cc452aba4`.
All actual candidates, progress, the surviving independent addresses and the recorded trial maxima remain in native output, not in git. The overwritten working address list is not claimed as a saved input.

## Admissible construction budget for the next actual field

The [whole-shoulder result](../results/R940-a-new-entire-negative-shoulder-exhausts-the-protected-circular-characteristic-interval-and-retains-strict-normal-geometry.md), read at blob `2fe0aed878c1cda4802caf6eadc29d299a510faa`, gives the **fixed nominal waist** quarter-phase material half-chord difference greater than **.8591146804**. Hence an initial diameter bound 2.86 still leaves .0011146804 above .3 D0. Radius .286 pays D0/10 for that budget. This numerical budget cannot be applied to the larger eight-control waist class, whose weaker registered witness has a different permitted diameter.

The prepared nested scalar fields increase radial count 14 to 23 and angular frequency 11 to 19, with exactly nested spline knots and unchanged pole/protected two-jets. They give 1,180 genuine Cartesian coefficients. The streaming complete-metric derivative source a5b257e6 avoids allocating a full grid-by-variable tensor while retaining the entire angular mean derivative. The actual transfer must pass its six-jet identity check and then reprice all metric, focal, support and diameter quantities at the new radius. It does not transfer either a finite-grid price or an ideal-core certificate. The work continues on this actual endpoint.

## The actual nested 1180-field return: 23 new steps and a failed independent focal test

Native **48454583201/J148839167799**, trigger **0210d587b53605cdbc7ceb047f525c0b01ec4051**, source **35496bbdd01fd582bf6bef1e77294a3cc03c3e7e**, finished after **10542.353946508 seconds**. It restores the literal **2e7b42d1** parent, the 109 surviving contact addresses and 110 saved trial maxima. The 385-to-1180 exact knot-space inclusion changes the six actual position jets by at most **5.33e-15** in its separate transfer check. No old physical steps are rerun.

The subsequent optimization accepts **23 new work/guard steps** and then finds no accepted step 24. The actual saved endpoint is
`actual-final-dense-physical-spectral-cap.npz`, **7,243 bytes**,
SHA-256 **207113291072215507dd03c5efefb1d19b51cda6ce6df1e5550d29f3db23d356**.
This is a true new physical field, with 23 radial functions, degree five and frequency 19. It is a **repair input**, not a new geometry-approved parent.

| Price on the actual new field | Value |
| --- | ---: |
| Work full relative Gram peak | .2924933858580603 |
| Guard full relative Gram peak | .29259978408490706 |
| Independent full relative Gram peak | **.29282807645023956** |
| Independent generalized spectrum | [.7071719235497604, 1.2927113522957894] |
| Centered diameter price | 2.83913219929665 |
| Weighted support price | .01062874627914218 |
| Work located focal ratio at radius .286 | **.9900715226065758** |
| Independent located focal ratio at radius .286 | **1.0118952388417122** |
| Independent whole metric-grid focal ratio | **.9950160753066368** |

The terminal work scan contains **367,218** feet, including **17,112** retained contacts. It locates its largest focal ratio at
(t,u)=(.7733123067330713,2.2882237659825546),
or (y,u)=(.7156009221589251,2.2882237659825546).
The independent scan contains **594,431** feet, including **349** retained contacts, and locates the larger ratio at
(t,u)=(.8514779723669682,1.8552272337958136),
or (y,u)=(.6588720537763644,1.8552272337958136).
The complete independent metric grid also exposes
(y,u)=(.6591843818487306,4.996366062071731).
These actual newly discovered addresses belong to the next repair bank. The independent local search stopped with a remaining coordinate step .0039918585 after 43,928 evaluations; it is not a certified global maximum.

The independent focal value exceeds **1**, as well as the construction reserve .99. Therefore this run cannot supply the required radius-.286 tube. The retained last geometry-accepted finite baseline is still **2e7b42d1**; its old geometric observations are not transferred to 20711329. The new metric improvement is reported only with this failed geometric test. The successor restores 20711329 and every persisted work/independent contact and saved trial extremum, repairs geometry first and reprices both metric signs. It must not repeat these 23 steps or start from the older coefficients under a new name.

Artifact **16369415163**, **1,228,831 bytes**, ZIP SHA-256
`b931868684170011cabccf264e914bf88654faed4fc3857459284bc52e879e8d`,
preserves the actual final state, all new candidates, separate contact-bank files, report and source/runtime identities. The two banks now use their own grid identity, avoiding the previous overwritten-contact filename. No continuum reach, common-g cap, or complete time family follows from this finite return.


## 2026-12-10：恢复两套实存足后六步仅修好工作库，独立新足仍失败

本段接实际 `207113291072215507dd03c5efefb1d19b51cda6ce6df1e5550d29f3db23d356`，没有重跑其已登记的23步。源 `32f9950ab1a8744671c06e003181dc63861c13e2`、配置 `6ec602bee42985edf3002e2095112445a976f669`，触发 `eb239c3a447af057ac8fd0715b6a36a351aa3b30`，原生 [48481257437/J148929161823](https://github.com/Rogerhu12/math-research-public/actions/runs/48481257437)。已核工件 **16374376118**、ZIP SHA-256 **9b8baff315c9e5817e2771b4b8f84306f5c67ad8e388eb32365d607abf7c1794**，471760 B；包装实耗3698414175124 ns。运行完成不代表几何验收通过。

### 恢复身份、真实导数及逐步结果

同604共享位置硬区和2e7背景，1180个既有物理变量不改。实存工作足 `retained-extrema-193-1214.npz`（17112，SHA `d2ef2547c6b74ad479bdec51a3f3cfcdbe4d5cb768af494eaae775a6af369b58`）及独立足 `retained-extrema-281-1574.npz`（349，SHA `a7089b8495f61e0f062b731073f4ac02dfd2cea23b0faa2e491588053c4b4936`）均恢复，并核对保存系数与父场一致；旧报告 `e85a7b79ba6c24711bff2b72740cab27533c0426c963761bcc5eafaf7ee6e9e9` 的138个全部试项峰也进入库。三个新增已暴露坐标继续保留。初工作/稠密差分门分别为度量8.542e−9、几何1.058e−9/1.209e−9。新焦余量目标为.985，ρ=.286、D限2.86、正流限.005不放宽。

初次全工作库实价就恢复出旧独立反例 **1.0118952388532887**，因此所有六个新接受步属于“几何违约逐步减小”的内部修复步，不能称合格建设候选。工作焦依次为：

|新步|工作焦指标|工作/guard全谱峰|保存成员SHA-256|
|---|---:|---:|---|
|0|1.005487744251367|.2941179494 / .2941301523|`f2294e954b3acddcdda916cd1c10f46067e7b592fd04b9539c097d2f29152d58`|
|1|1.000711854267037|.2963617700 / .2964172189|`e6cf41c264a8fe13eaff4fc845f21c6d79701b178f24461f4e68cd9e005609af`|
|2|.9991000835409288|.2968691438 / .2969637044|`0c697b7e03626dd4f683c613a08aee3be6761f00c5ceabc2442aaa78260d5d83`|
|3|.9979367685181167|.2979859304 / .2979891771|`2d40da60863d8be0d4c3b765b62a28c11e1ff59b501b965520e285b162edc513`|
|4|.9859021594540082|.2995798529 / .2997991652|`977672ba6df85db3988fd6a15bb47be41899773a36653ef31009745b8c021d8a`|
|5|.9822323953102525|.2992546760 / .2994724214|`eaa3d60b12f8cfe84e64c2cdc6c5cd05d5e515838188d5ac8d5f7ac0f61d26dc`|

末次复价工作库615537足、21455保留足，焦 **.9822323953105749**，正流 **.010628743184629717**，径界代理 **2.8424666965621608**，面积尺度 **.2451718136819595**。工作最坏位置为 (t,u)=(.8487784323646578,4.771175405792449)。

### 独立检查给出的真实反例

独立库929091足、17433保留足，得 **ρ max|κ|=1.016645040467945>1**，位置
(t,u)=(.8858767332002687,1.855201831077923)，(y,u)=(.6326107412194495,1.855201831077923)。
其完整基础网格本身已得 **1.002751355135108>1**，在 (y,u)=(.629025802373596,4.996366062071731)，不依赖极值搜索的终止误差。独立搜索216个种子、48次迭代，仍有最大坐标步2.4086058e−5，因此这里只登记已发现的下界反例，不把当前峰当连续上界。独立谱为 **[.7012310079016216,1.2994290269891708]**，峰 **.29942902698917084**、RMS .10639928856523671；这是相对当前完整角均值的建设度量，尚未冻结成验收g。

实际末文件 `actual-final-dense-physical-spectral-cap.npz` **7528 B**，SHA **eaa3d60b12f8cfe84e64c2cdc6c5cd05d5e515838188d5ac8d5f7ac0f61d26dc**，与第六步保存状态相同。它只作为后继实际修复输入。原2e7基线不被取代，未迁任何全域reach价。

新的具体缺口不是“旧足没有恢复”：17112/349足与138试峰确已恢复。问题是当前运行仍只在末尾调用独立几何oracle，新的最坏径向位置可以在六个工作步中出现。下一修复须从eaa3d60b接续，在每个候选接受前对两套实际网格/极值库共同实价，把所有新失败足送回后续线性约束；不得重复这六步，也不得只把工作余量再调紧后宣称消除此缺口。


## 2026-12-10 08:16 UTC：双完整格每候选实价后的六个新物理步

源 `14c07cb2178c99113cf38a1bb1be82891d7d9738`，触发 `2cfccf8d93e0f6cc647ce32a3069a2847a2b1735`，[运行48491184885](https://github.com/Rogerhu12/math-research-public/actions/runs/48491184885) / J148962191451 / art16381295027，ZIP 606948 B，SHA256 `6007b973fa87bf23ec41449c2c68394190250130475d0b02325f191abc742cbe`，实算4455.358799157 s。只从上节 eaa3d60b 恢复：两实际库21455/17433地址、21个试峰和三处暴露点；不重算其前六步。仍是604硬片及1180外物理方向。两主格281×1574和353×2038及接缝加密同时进入每次实价，每格与旧足各有单独选种额，拒步也保留新增足。

|新步|阶段|信赖/折半次|焦|工作/守卫峰|实际场SHA256|
|---|---|---|---|---|---|
|0|geometry|0.7/0|0.9973424142812939|0.2994542984 / 0.2996161609|`366762c38516013eea3f2fc8e4a415499db99051589a3469a7f09aaa8aa99b55`|
|1|geometry|0.7/1|0.9828954601244679|0.2995427885 / 0.2997124005|`45d24912dc3022fd22ada1339b358246d299ec98d12eefe595d5141d81b57e56`|
|2|metric|0.7/2|0.9832205122594211|0.2966437258 / 0.2968746943|`eb43a57d74c212aa6815eb2673a2f34db31612cc4626aec7fea43f2778f003df`|
|3|metric|0.7/2|0.9835948335786077|0.2944695419 / 0.2947622622|`0bee462732144622f3ef81f9b3f9200d39d4f7ca57b89acca300c9508a585578`|
|4|metric|0.7/2|0.9838978791522588|0.2928123884 / 0.2931266363|`a2c79f45bce26f0e4920640d19064c0e95acf33fcc53183287e198e84dd75f56`|
|5|metric|0.7/2|0.9841818011839935|0.2914994650 / 0.2917641128|`51d4a966af9d138f48db009e819f846a7874d901a3005bba877ca1cee0af81e3`|

末场 `actual-final-dense-physical-spectral-cap.npz`，7643 B，SHA256与末步相同。工作两格连同边界加点为346×1717和418×2181，末价1533292足，保留27552；第三格461×2598加密后526×2741，继承全部工作足再增161，合1469479足、留27713。第三格单独基础焦.9829498552628927；含足两次均得焦 **.9841818011839935**，最坏 (y,u)=(.6116358158609584,4.087010694698478)，正流.01062874309251265，径界代理2.8428967830383924，面积尺度.2458005722111114。旧独格焦>1的实际问题在本轮三个有限格上已修复；两库有共用足，不能把同峰当成两份独立连续上界。56次极值迭代后最大未消坐标步仍.00399186/.00241847，未得全域管证。

独立谱 **[.7082513112220797,1.2917313175058167]**，峰 **.29174868877792026**，RMS .10602503160725853。这里仍价随形变化的完整均值，不是冻结的f349。后续纯物理父认51d4a966及上述两库，另线defda联合父与之不同，绝不移植前者的几何价或后者的材图谱。
