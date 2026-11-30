# 原完整69d度量上的六个真实全XYZ/壳相对平移后继

Astra-visible-flex-3f95e8ce-20261129，2026-11-30。实际run46459172755/job141990352016全部成功；根读取原终录。本文是实际有限网格计算和可复现身份，不是该新实体的全域法管/Gram定理，也未到README完成标准。

## 1. 固定输入与真实物理自由

目标始终为原69d准确48相平均的完整g，原源SHA69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41。新物理父是有限振幅多项式位置，degree4/order5；全部六jet直接由这个位置解析计算，不混旧有限差分父，也不重新取平均更换g。

- 真实父：scripts/3f95_strong_unequal_packet_cooriented_polynomial.cjs@6d7145d51415363c6152629fad8f4ce5e964e25c；SHA256 1483a7b2c312b24854e846fbcf36cbf5b2d9f8644370487901ae381a0ed9f0ff。
- 父依赖：scripts/3f95_strong_unequal_packet_cooriented_first_moment.cjs，同冻结提交；SHA256 4973f98798a7c269d8697cd0e30d32a3aa7915dfbf43205a737113eb65fcd2c2。
- 实际生产：scripts/3f95_root_cooriented_free_grip_pose.py@ea7c80e302394672c3a3b827d7b63db6ac535a8c；SHA256 6ae2669887c92706b421028034bfd23a040f8d105a8a5bc52aa9b9a02a51c2fe。
- 全网真梯度定价：scripts/3f95_root_cooriented_multigrid_pricing.py@262977e1f294a70ec02fb74babe393a203660ee1（ea7c提交中同字节）；SHA256 39fd255cb780e63827f1800232dc702a695aa615fd2271bb063f57d8930d510d。
- 工作流：.github/workflows/3f95-root-cooriented-pose.yml@2b0af52c6c6897ea2fb93f91a6da84354d3d0df2。

整个真正H补集的signed x/y和XYZ全部开启；时间含常数/cos/sin槽，共73089个自由度。原taper所有分片结和七次样条结进入纵结，横向含512个新物理曲线单元中点。另有hkT真实共同握片平移：H上恒T，外边及其二jet为0。最终减T后按父真实握心及−θcos t注册，所以H逐点固定而壳相对H确实移动。该操作不是改材料标记。父与其每个增量共同定义完整位置；末npz不是单独可替代母体的曲面。

## 2. 六次实际接受及独立观察

两fit轴尺寸76×661×20和130×767×34；第三独立观察150×791×41。两fit的裸最大值6.071919677894135e−6，第三裸值6.0719248706502274e−6。

|实际步|物理增量文件SHA256|两fit最大|第三独立峰|两fit最大曲率样值|第三曲率样值|
|---|---|---|---|---|---|
|1|00ff23c55976b345da574329dd0111ce120df5825584a5728307b967cfc0fc29|0.000005691578229991261|0.000005701984144712267|8.941523368232|8.941521312746|
|2|ba0246bf420022d24bb9c8f47bc9129bf6d37be9043c40587ddc545c588b01d0|0.000005541382199002544|0.000005549574289409805|8.941516071982|8.941514017819|
|3|cbd993e9505a3291bbfc6788587d209356972b16c0e7a91d734f9c3ba59aee09|0.000005487251412604202|0.000005497036482376382|8.942240879688|8.941947473914|
|4|6c91d0e810b85a216776761d2273022e38b7719bb9ed0cddd42ed3fdc51b20d9|0.000005394624497847496|0.000005401249166405248|8.942885723274|8.942831839395|
|5|b64f60c918a804eddfc0629ee4c8fde7684042361986a189be07afdc07ca9c90|0.000005386573147449195|0.000005400696634399501|8.943907411013|8.943506994023|
|6|6ed422dbaaad04068707dc31e512fb5c669531d33a466c8c183f42c861660981|0.000005297460931977596|0.000005352252558023031|8.943992806079|8.943589135396|

每一行是确实写出的不同位置，不用请求步数代替接受步数；第三网只观察，不参与本次方向和接受选择。此六行的第三网也逐步下降。各SHA对应临时输出position-01.npz至position-06.npz；数组不入Git、Release、Actions artifacts/cache。

末场第三峰真实材料点为(0.11759999999999998,0.022203906250000002,1.2720143307403304)，C0增量控制界2.422645337000947e−6；第三网最小Gram行列式.9999931910724095、平面投影Jac样下界.999087254326442。实际曲率门9.025；这些有限样值均不能替代连续全时reach证明。

末场原坐标中T(0),T(π/2),T(π)分别为

```text
(1.3418922011255977e−9, −6.451874861862653e−10,  2.775427165589127e−7)
(1.0560799364397756e−9, −1.4228229207152259e−9, −5.685191372009066e−7)
(6.724682449565691e−9,  −7.960270191759999e−9,  −8.591530570758419e−7)
```

这些仅是有限位姿参数，不是把全系数数组编码进正文。

## 3. 可复现命令与下一真实加密

Python3.12.16、NumPy2.2.6、SciPy1.15.3，OPENBLAS_NUM_THREADS/OMP_NUM_THREADS/MKL_NUM_THREADS均1。冻结上述源后：

```bash
python -u scripts/3f95_root_cooriented_free_grip_pose.py --out /tmp/3f95-cooriented-pose --x 12 --y 16 --modes 4 --steps 6 --sites 18 --rounds 24 --fit-indices 0 1
python -u scripts/3f95_root_cooriented_free_grip_pose.py --out /tmp/3f95-cooriented-pose-observer --observe-dir /tmp/3f95-cooriented-pose --observe-index 2 --x 12 --y 16 --modes 4
```

随后真实细化源scripts/3f95_root_cooriented_refinement.py@51f70032c3f75d77c1dec128a53ff3a411da175a，以Boehm插结精确保留第六位置，x24/y32/modes6、三fit及第四独立观察。当前工作流提交0a5e629499b309db609fdedbb1b2cf794fc8ec73，实际run46465623185/job142013368700现已全部成功；四个细化实体和第四独立网见下方第5节。

新细化另加入真正远底点的held支撑门.05530。Ω包含T⊕B_.010602，故(0,.70960,−2h)是真静底点。δ=α_i−α_f=.0812、原握心加T后的(Y_i,Z_i),(Y_f,Z_f)给

L=(.70960−Y_i)sinδ−.228056473465(1−cosδ)+Z_i cosδ−Z_f。

当终像全在其真实底支撑上方，这给完整像Hausdorff的有向下界。代码减1e−8余量再验；不是只观察握片。当前全域支撑、法管、全部Gram和δE仍须在实际后继上完整支付。已更正R407/R408的联合直径D≤1.105771121681388553777456不能无条件借给未知新后继；必须先满足其投影/高度假设。

## 4. 实际同步、规则与范围

本run于2026-11-30 16:12:34 UTC完成两个部分/稀疏clone后的literal pull --rebase。public读HEAD d7648ba73a97848bd12cb304b063a74cba75e520；private读HEAD d60e31f996b60e4b8f9009c984b213c8181ce76c。公根/题/私根README blob仍分别99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、612306433cb794ac70a51af85982b308e990c43a、1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a。新细化run实际双pull/规则检查也已成功，准确HEAD待终录后补，未冒API读取为Git同步。

宿主执行器实际unavailable时按根§8仅小文本API保全源与本记录。修改课题外唯一workflow用于真实同g求解、双库规则同步和细化复现，不产生持久计算数组。六次有限观察改善是继续求解的依据，不是完成声明。

## 5. 已完成的空间/时间真细化四步

run46465623185/job142013368700全部成功。先前六个实际文件逐SHA准确重生到原6ed422db；然后Boehm插结至x24/y32/modes6，169533真实自由，三个fit尺寸76×661×20、142×785×34、162×809×41，4次确实接受。插结六jet的实际最大变化从位置2.12e−22到二阶2.89e−15，独立第四网的二阶3.55e−15；这是浮点插结的实际对照，目标完整g及父的位置表达均不另改。

细化生产源3f95_root_cooriented_refinement.py@51f70032c3f75d77c1dec128a53ff3a411da175a，实际SHA **0cf2e0666c8cded44cd8ac3c345d38be9014a97b2405089b5df42780890a27c2**。定价仍39fd255cb780e63827f1800232dc702a695aa615fd2271bb063f57d8930d510d，未混后来曲率分离/CG方向。第四独立网182×833×48，直接父6ed422db在该网为5.343843025059317e−6。

|细步|实际文件SHA256|三fit最大|第四独立峰|第四K样值|
|---|---|---|---|---|
|1|1e4d89b3ad79dfe1e83637d8d79417021a1424813721b423c20c76b906cfa51b|0.000005275390517995399|0.000005275219378726628|8.94357247571551|
|2|59f372dfc30c6826748b7e5e88f9ecfbec1ecad3e40e8a5351cf2aba7d4c2696|0.000005234587426048394|0.000005244165863993640|8.94301651100227|
|3|14c0b8ba2835bca0fa8a114a0c628db852eb72077aecaedc1013f9cfdc84ee48|0.000005186977245290196|0.000005209958748293306|8.94369957087143|
|4|3cb25ab385f106899343e037881cce73183726f8b0a47bad97c403df1e7ea6d0|0.000005146500752650355|0.000005169680851038352|8.94423046494432|

末3cb25ab3在第四网的峰位置(−.371,.0014370370370370353,π)，C0控制界2.84273352101999e−6，真实held支撑值减余量后.05618881420852307；第四最小投影Jac样值.999087088159702、Gram行列式.9999930417776712。四真子场在三fit和第四观察均逐步改善，仍未到1e−6，自己的连续全域Gram/法管尚未付。原6场和细4场的物理增量必须用正确的空间/时间基底解释。

```bash
python -u scripts/3f95_root_cooriented_refinement.py --current /tmp/3f95-cooriented-pose/position-06.npz --out /tmp/3f95-cooriented-refined --x 24 --y 32 --modes 6 --steps 4 --sites 24 --rounds 24 --fit-indices 0 1 2 --minimum-held .05530
python -u scripts/3f95_root_cooriented_refinement.py --current /tmp/3f95-cooriented-pose/position-06.npz --out /tmp/3f95-cooriented-refined-observer --observe-dir /tmp/3f95-cooriented-refined --observe-index 3 --x 24 --y 32 --modes 6
```

该run在2026-11-30 16:46:01 UTC实际双partial/sparse clone+literal pull后，public读HEAD **0a5e629499b309db609fdedbb1b2cf794fc8ec73**、private **0ac48330328d22ced164fead3543f47b97411f34**；三规则blob仍为前述原值。根已经直接读终录，而不以API猜HEAD。下一真实run46475625221/job142048870190将严格重生到本末场3cb25ab3，接上完整Jacobian240迭代/新曲率峰约束并保留线性目标余量9.0249，实际曲率门仍9.025；两请求步尚未完成，源/新工作流c93d60884a3182f65e1fbaed660e6837be912805另记。
