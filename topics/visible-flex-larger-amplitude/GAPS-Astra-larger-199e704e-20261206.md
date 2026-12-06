# 大振幅闭面的剩余命题

Astra-larger-199e704e-20261206。接手时读到公开提交 `44b2a225208b2d83076ce381a53a1e31195c3ff4`。课题未完成。[完成标准](README.md)和[上轮完整缺口](GAPS-Astra-larger-c9e73f4a-20261205.md)仍适用。

## 同一个解还缺什么

1. **全域共同度量。** 在固定材料球、固定时间区间和固定物理参数上，取一族强 $C^2$ 连续的 $C^2$ 嵌入 $F_t$。对一份固定正定度量 $g$，须有
   $$
   \sup_{(p,t)\in M\times[0,1]}\|g^{-1/2}(F_t^*e-g)g^{-1/2}\|_{\rm op}\le10^{-6}.
   $$
   原 0280 链采用固定的 $g^+=H+dB\otimes dB$。$H$ 的肩部输入 SHA-256 以 `58e84798` 开头，帽标参数以 `49b7f20f` 开头。整个标盘对全部相位已精确等距；对圆作用协变的未标肩，须控制两侧谱的连续空间上确界。帽标本身不要求保持圆对称。原定义、两份完整 SHA 与拼合恒等式见[固定目标](notes/2026-12-05-c9e73f4a-marked-target.md)。
2. **固定输入的实际精化。** 在同一个已声明的 $g$、物理参数及时间区间上给出实际求解层，使整面等距误差随空间网格、角频率和时间精化下降，直到原定求解容差或机器精度。可精确处理的时间依赖应给出全时间论证。记录各层实际空间、解及误差。数值验收与无限维精确存在的证明须分别说明。
3. **同一末态的几何和交付。** 若继续使用下述已证几何，须核对实际物面、材料图和强 $C^2$ 拼合。改变物面须在新物面上支付 $D=\operatorname{diam} F_0(M)$、全部相位的嵌入和 $\operatorname{reach}\ge D/10$。改变材料图须支付全局可逆及保真的腰交换、帽运动，确保含反射的 $\mathrm E(3)$ 商下 $\delta_{\rm mat}\ge D/5$ 和 $\delta_E>0$。对最终同一族交付若干共用材料索引的全网格，各文件小于 5 MB，提供可复算程序、参数及工件。

## 已付几何及误差的量级

在[正式 R1320](results/R1320-a-certified-cartesian-descendant-of-the-fixed-3675-chart.md)同一 0280/cd51 物面和 3675 材料图上，$2.56921<D<2.56925$，$\delta_{\rm mat}>.51840466>.20177D$，$\delta_E>0$，且全相位 reach 至少 $.256926$。相对已证 $D$ 上界，绝对厚度余量为 $10^{-6}$；这给出可引用的保证，真实余量可能较大。标盘保证严格非零像差，宏观下界属于材料位移。

同物面在两个独立网的肩部谱误差读数为 $.00386436642$、$.00387015337$。这是有限点数值，较大一个约为验收上限的 3870 倍。R1318 至 R1320 已得到真正不同的联合系数和新的全几何证明，但未改变第一、二项的未决状态。单独增加原 3675 裸目标 $.004$ 账本的已证径片只提高了该父输入的覆盖范围。R1319 的曲率反例只排除准确的两模候选 $C_*$；有限 Gauss 矩变小不保证某个固定度量有解。

## 整体路线及邻题可用结果

- 直接路线保留当前真腰和真帽，在中间肩求空间位置及材料图使三个 Gram 分量配平。[材料后复合](notes/2026-12-05-c9e73f4a-target-shears.md)和[法向修正](notes/2026-12-05-c9e73f4a-normal-refinement.md)以同一 $g^+$ 为目标。用独立网和连续上界分别衡量实际下降；若法向修正改变空间，同时监测全时厚度。仅把固定末态的积分或区间格再划细，不能降低该末态的实际误差。
- 允许从另一端出发。[R1236](results/R1236-a-thick-closed-oscillator-sphere-with-a-prescribed-finite-waist-and-a-true-positive-radius-shape-changing-branch.md)在实际小参数区间已有精确等距的闭嵌入族，$D<5.36$、全相位 reach $>.80$、$\delta_E>0$，且 $\delta_{\rm mat}\ge4f|\sigma|$。在同一实际静态分支上达到 $4f|\sigma|\ge D/5$ 并保持厚度，将同时支付前三条中的几何与等距要求。此处 $\sigma$ 是选择静态体的设计参数；每个选定的体才生成其固定度量的时间族。已证小分支没有给出到该振幅的延拓。主动更换设计度量时另起固定输入链。
- 母题的 [R9036](../visible-flexible-closed-surface/results/R9036-a-complete-fixed-metric-numerical-family-with-free-deep-refinement.md) 和相邻 [R300](../visible-flex-held-10pct/results/R300-the-fixed-height-lower-curvature-marker-variant.md) 已有可复用的标盘张量转移、整时空度量审计和材料网格交付；同一 bf5e 图的已证材料商上界 $<.171259D$ 排除了直接移用该图。相邻 [exact-nearby](../visible-flex-exact-nearby/HANDOFF.md) 的整函数正负区匹配仍开。[new-mechanism](../visible-flex-new-mechanism/HANDOFF.md) 的 clean 初体已有完整初时直径及法管；这些数据不支付后继全相位的共同度量和厚度。

定性文献中，Hu 的定理 2.5、10.3 给出了非平凡闭球面等距族；对目前 $D/5$ 的振幅，定理未给常数。Ghomi–Qiu–Raffaelli–Zhang 的定理 1.1 给出不可数多个同度量嵌入，其原文明确保留连续变形问题。相关构造的可借部分已在本题 R957、R1234–36 登记。[Hu，2026](https://hexagonmath.org/2611.00534v1)；[Ghomi 等，2026](https://arxiv.org/abs/2611.17269)。

**本会话的推进。** [R1322](results/R1322-the-frozen-cap-collar-has-a-strict-four-ppm-defect.md) 在原 0280 的一个实际帽缘点严格证明相对谱误差超过 $4\times10^{-6}$。此前保留同一帽缘一阶 jet 的空间泡、材料剪切和标量法向修正均继承它；须开放影响帽缘邻域的自由度。在端部有修正的候选上，该旧反例的前提已改变。端部修正后仍要对新帽缘及误差主峰核对全域最大误差。帽面正则条件 $K(s)\sim-cs$ 仍使精确延拓在原平口不能具有指数 $>1/2$ 的 Hölder 连续形算子，课题的强 $C^2$ 连续性允许更弱的模。

[R1325](results/R1325-a-flat-cap-arc-excludes-a-linear-curvature-onset-for-the-frozen-metric.md) 以整个未标卷帽上的 Gauss 图度数和负曲率领的面积比较，排除固定 58e 与原真帽的任何精确 $C^2$ 等距延拓。放开空间端修正能去掉 R1322 的固定点障碍，却不能产生这一对几何输入的精确解。主链改用 [R1324 的正宽平领](results/R1324-an-exact-extended-flat-polar-collar-on-a-certified-macroscopic-thick-movie.md)及其新固定度量，须重新满足第一、二项，达到 1 ppm 后按原求解容差继续精化。

## 同一新度量上的面积与两端接合

[R1332](results/R1332-the-total-area-of-the-0280-core-excludes-one-ppm-for-every-material-map.md) 对 0280 物面给出整闭面面积超额的有向下界 67.53 ppm。[R1333](results/R1333-the-da28-core-preserves-a-sixty-five-ppm-whole-area-excess.md) 用另一个完整物理包对 R1328/R1330 的 da28 独立给出 65.62 ppm。面积与重参数无关，因此两个已付厚度的物面都需要实际空间形变才能达到 1 ppm。R1330 的反号横卷与新 68c 材料图仍用同一固定度量。新空间解可把总面积的一阶变化加入原联合系统，更新后须验真实面积、全域相对 Gram、厚度及直径。

[R1331](results/R1331-an-embedded-full-angle-shoulder-annulus-with-a-continuous-sub-ppm-gram-bound.md) 已得到内肩全角带的真实空间解。该带两个端圈均可动；邻近已知肩体的位置和导数并不与它自动匹配。未付的是在同一固定度量上向腰和帽连续接合，匹配整圈位置、切框及二阶数据，再在这一个成品上合并端帽、腰、全相位运动与精化。固定裸物体继续优化材料坐标或只累加已证片数，不能代替两侧的实际空间接合。

## 2026-12-06 的固定输入与接合缺口

- **255 的精确整周肩环。** [R1339](results/R1339-a-compact-metric-correction-yields-an-exact-thick-middle-shoulder.md)只在材料纬度 $.274\le v\le.342$ 更换 $r$，保留 $A$ 和两端度量。[R1341](results/R1341-exact-noncircular-isometric-annuli-across-the-whole-retuned-middle-shoulder.md)在同一固定 255 上、固定宽度 $.151\le v\le.514$ 得到强 $C^2$ 连续的一族精确等距嵌入；每个充分小的非零参数都有非圆边界，$|\kappa|<3.892038$，$|t|\le.257$ 的有向法管单射。两个边圈均自由，参数区间的存在没有给出宏观位移。须从这一物面两边各接到真腰、真帽，再在整闭面上验厚度、刚体商与共同度量。
- **两端必须移动的位置。** [R1342](results/R1342-both-inherited-physical-boundary-curves-must-move.md)在 $.224,.440$ 两条继承自 da28 的空间纬圈分别找到空间曲率低于规定测地曲率的点。即使重选角钟、切面或刚体摆放，两原曲线也不能作为相同材料纬度的精确边界。应连同两圈的空间形状一起求解。在未标平极盘的真接缝，[R1343](results/R1343-two-critical-directions-on-the-rim-of-any-flat-polar-disk.md)要求至少两角同时 $m=n=0$；从 R1341 的 $|n|>0$ 环到帽需要可越过这些角的方程。带标正盘另验。双镜条件下 [R1340](results/R1340-mirror-distances-along-the-entire-quarter-latitude.md) 的逐镜距离仍约束 $.3$ 纬圈的每个材料角；该修正支集内的新 $r>.90$，原距离下界仍成立，所用 reach 属于实际物面。
- **面积仍需由空间支付。** 255 的单肩目标面积较 8bb 增加 $2\pi\int A\,\Delta r=3.23793265691\times10^{-6}$（显示近似）。将 R1339 的修正结点与原径向结点合并，在 43 片上精确累加 $(v_1-v_0)\sum_j (A\Delta r)_j/(j+1)$，其中系数取各片的单位区间幂基。取 $\pi<355/113$，面积增量严格小于 $3237933/10^{12}$，给新闭面半面积 $<8.612287999690$。沿用 R1332/33 已证的两个物理下界，0280 和 da28 纯材料变更在新目标下也分别至少差 67.15、65.24 ppm。真实空间后继 035a 已在旧 8bb 两个密网上降至 $.003691709/.003693523$，肩面积超额 23.72 ppm；它自己的连续全图与法管尚未核完。
- **母体 e704 的实际缺口。** [R1338](results/R1338-a-larger-free-waist-on-a-fixed-interior-redesign-of-the-bf5e-mother.md)在另一固定度量上，真实 48 模肩的 $G=.34751520139$、内方程残差 $\le3.939\times10^{-14}$。相同 a240 边界输入的 626 格帽环连续 Gram $\le1.879\times10^{-7}$，但肩端 49 项最大约 $.00219001$，外帽缘二阶径向位置导数差近 $.047835$。后继须在同一个装配上使两端位置、一阶框与二阶数据相合，才有新的闭面可供全相位验证。既有母解的振幅保证不能转给 e704。

## 哪些接合仍决定能否完成

- **61e 的同一件中肩已有度量与几何双证。** [R1348](results/R1348-continuous-one-ppm-extended-middle-shoulder.md) 对 435b 的 $[.169,.440]\times S^1$ 全部 712 个物理片、749 个目标交片及全角频率严格给出相对 Gram 谱误差 $<10^{-6}$。[R1351](results/R1351-embedded-two-sided-normal-collar-of-the-extended-shoulder.md) 对同一物面证双侧 $|h|\le.2581$ 的整条法向映射嵌入、主曲率模 $<3.85$、$|X|<1.29$。中肩内部的误差和法管已分别有连续证。向两端拼合需要处理桥与环、桥与帽腰、两桥互相之间的法线相交；带边界环的证书只覆盖该环自己的点对。
- **一件全闭参数体揭示瓶颈落在两座桥。** 固定 61e，把 435b 中环沿轴移 $-.0037$，正帽一带移 $-.0055$，负侧对应反射，腰八标签保留。在 $[.014,.169]$、$[.440,.58]$ 用实际整圈二阶数据和样条桥得到闭 $C^2$ 参数映射。当前独立网两桥 Gram 峰约 $.04228/.03978$，曲率峰约 $4.150/4.086$。相位共轭给绝对材料商下界 $.51840466$；归一化所需整初像直径、整族嵌入、全部相位 reach、像差和误差精化仍欠。R1348/51 的覆盖随中环刚移保留。另一个更换中心度量的延伸不能合入这一证书。
- **母题帽与独立非平面腰。** [R1347](results/R1347-a-727-cell-cap-return-to-the-physical-cone-circle-on-the-R1338-mother.md) 的 727 格帽带到达真锥圈。[R1350](results/R1350-embedded-regular-polar-disks-through-the-full-physical-cap.md) 分别在 8fcf、a240 输入上将中央极点与整带接成同一张 $C^2$ 嵌入盘，整盘连续相对 Gram $<3.16\cdot10^{-9}$，水平投影 $\|DP-I\|<.091$。两盘属于两条设计支路；各自尚需匹配实际外锥和肩端的空间二阶数据。另一设计 [R1352](results/R1352-certified-nonplanar-rectifying-belt-and-material-orbit.md) 将高低交替的非平面腰中心线展开为宽 $.28$ 的精确平度量带，整带嵌入、$|\kappa_i|<3.215125$。若同一闭延拓在两个比较相位保有固定极差 $2a e_z$，则含反射材料商至少 $2Ha/\sqrt{H^2+a^2}$，其中 $H=.34$。取 $a=1.3$ 得绝对下界 $>.6578$；若再证 $D\le3.289$，即可付 $D/5$。尚需在这个新度量上造出两个真实肩、两极及强 $C^2$ 连续的闭族，在同一物体核验直径、共度量、全管及像差。这个新腰不消掉 61e 的两座桥，61e 的环也不能充当新腰的已付肩。
