# OPEN：完整共同度量闭族仍未完成

## 必须完成的整体命题

构造连通闭材料面 M、一个固定 g 与 C² 连续嵌入族 F_t：整个 M×[0,1] 相对 Gram 谱误≤1e−6，且在 g/参数/时段不变时继续空间、频率、时间精化到求解容差；全 t reach≥.1D(F0)，同一个 t 满足 δmat≥.3D(F0)、δE>0；给可复现脚本及若干<5MB 真网。**初始厚闭体、局部共同 g、宏门和有限材料路径分别通过，不代替这个命题。**

最近真正进展：精确全物理矩形微分核已经实际验证；P4 新不等径体有全空间严格 reach≥.84；两个更小 Enneper 初体有正厚度/直径余量。最近实际失败：原带小下盘的完整共同 g 解仍不合格；P4 首个整 Cartesian 坐标拟合严重失真；小 Enneper 体虽支付两弱轴，额外角仍有材料短路。全局量词和存在性替换由 GAPS 持续维护。

## 1. 采用真实完整厚初体，避免把坏参数图当几何

P4 不等径新体 Ri=.905/Ro=.995，26,904 sites。**47768623093** 对全部空间的整数立方体认证给原连续隐式边界 reach≥.84、D<8.133239（原中心取整误差已计）；不是网格抽查。正式 [全空间厚体](results/R940-the-asymmetric-long-cap-has-whole-space-reach-at-least-084-and-its-registered-free-disk-has-no-detected-terminal-shortcut.md)。

真实完整网格的路径搜索 **47767509814** 尚未发现已采终端短路；它不证明所有材料对。原硬盘内的 [全相位短弦和球门](results/R940-the-entire-nonreal-donor-disk-separates-both-signed-balls-and-satisfies-the-full-phase-short-chord-test.md) 独立有效。

**撤回47768498666/f06c4218的“全 rim 双测地追逐零剩余”数值认证**：1024 真 world 角列覆盖了 256 路径图角键，后续角差模数错误可能低估初路上界。原两个数学引理、原盘 BLW、全空间厚体均不涉此字段。exact 正从全部原始 rim/disk 域用两个不同角键修正，不能把旧零余作新 seed 或继续引用为已过门。

### 连续硬源及相对 C² 光顺

有限 sites 隐式边界通常只有 C1,1，也不自动精确包含整片真实 donor。新唯一 **7ebd0253** 直接以整解析 P≤4 的连续内心族替换旧离散 hard/两圈肩；仅保全真实外心窗通过的旧 free centers，再在全部空间实际证明 r=.817/.815 和 D。此计算不是把旧点集证书转贴过来。

若成功，可内裁 P≤3.999，以 P≤4 为真 C∞ 开领，八标宏下界仅损 .002。已证明的相对光顺结论 **95324ef4/c7b461ac** 在有真实开领时保留全部硬片和二阶迹，并把任 r<ρ 的 reach 余量保留下来；稀 finite sites 没有开领时不可直接套用。

### 首个整 Cartesian fit 已失败

**47769019944** 恢复原全部 26,500 点整帽和九时真硬两圈，用一个固定材料图拟合 degree16/28/40。只85个点恢复的近边径向速度跨 .173–4.80，二阶图系数约500；虽然硬六迹误1.02e−8，最终内部 κ≈96389、D≈46.818。见 [实际失败与完整回执](notes/2026-12-07-the-first-whole-cartesian-fit-of-the-actual-asymmetric-cap-fails-its-interior-geometry.md)。

不重复坏 Tutte 图加阶/增权。下一表示使用真实曲面局部坐标、受控隐式平滑和局部位移场，直接以物理切面求共同度量。有限 Wells 的熵平滑可保持 Hessian 的相同两侧谱界，正写完整证明及实际核；它不精确保原硬片，必须另付相对光顺。任何实际表示先检查整帽几何，再推进全时求解。

## 2. 精确全物理微分工具已可用；停止原小下盘输入

[当前均值共同度量矩形微分](results/R940-the-entire-current-mean-common-metric-residual-has-an-exact-rectangular-jacobian-and-adjoint-with-free-initial-metric.md) 同时对所有时刻的真实 G 和其均值求导，不冻结初 g。

**47764472814** 的新完整核包含曲率、切面 pencil、全普通/异号法球、初点径/内球径、同材料跨时弦；移动硬块位置及法向导数全部回传。原非零代价及梯度差约2e−14、3.5e−16，矩形伴随约1e−14。五个新方向、四次接受后仍有 held g峰 .989733、κ11.7387、内球D5.11868、时弦缺 .144421。见 [完整失败记录](notes/2026-12-07-the-full-physical-constraint-jacobian-is-verified-but-the-complete-moving-disk-family-remains-infeasible.md)。

这证明了实际算子的实现，不证明可解。原小下盘输入不再重复；把核用于整个自由补帽与自由初 g。若采用新局部曲面基，须支付真实链式微分，不沿用不匹配坐标的 Gram 或法向。

[规则整盘参数空间稠密](results/R940-a-regular-whole-cartesian-closing-disk-preserves-every-hard-two-jet-and-is-dense-in-the-complete-clamped-C2-class.md) 仍正确；它不保证低次数足够，也不消除初图条件问题。

## 3. Enneper 自由整帽：全周路径仍须改变

只保上硬盘，删除所有下硬盘。真实 Fτ=Rz(−τ)F(p,u+τ)，τ∈[0,.70]。两实体障碍给 [两弱材料距离](results/R940-one-signed-pair-of-solid-obstacles-forces-both-weak-material-distances-on-the-free-cap-of-the-large-Enneper-disk.md)，但不能由轴向两对推出全体。

唯一新实际 **47768874840**：

| 真上盘 q | 整体有限胞厚度 | 实际初径 | 两弱初距离下界 | 对应末弦 | 八标宏下界 |
|---:|---:|---:|---:|---:|---:|
| 1.075 | .4795120 | 4.2657086 | 2.94900444 | 2.943453 | 1.330886 |
| 1.10 | .4782832 | 4.4161920 | 3.05336318 | 3.050584 | 1.405567 |

然而 **47769332293** 的真实完整世界路径已在 q1.075 的角对 (13π/32,51π/32) 找到初路2.53415476，而末弦2.85433953，缺 .32018；q1.10有 .364225 缺口。**这些初 g 不可冻结**。cap 正针对全周额外角设计真实物形障碍/改变初形，不重复两轴检查。

完整 UV/world/真边六迹已交 root（工件与 SHA 见 HANDOFF），但只是新的完整初体输入，不是同 g 延拓证。全初端自由求解仍需把这些路径真实修长。

## 4. 新变 H donor 与整体弯曲兼容

global 的新 C=.31,d=.27,P≈1.57940 不同于已排的旧 P2.05。其局部宏和球预算仍有余；四新盘追逐搜索长弦域已支付，短弦域未完。

**47768960556** 三真相完整自由帽，g峰1.681/.995/1.669、κ55/5.99/19.53，失败。**47769826108** 从其真几何求初形及一、二时间 jet，几何阶段接近 κ门，但联合求应变后近退化，held初κ669.7、|g′|110、|g″/2|13060；停止这条联合非线性权重支。

下一准确命题：在一个实际完整几何上，求解带真实上圈 Dirichlet 数据的线性应变算子，精确消去首速和加速；判定真首、二阶兼容及其对初形的变化，而不把残差失真当弯曲。CMC 互反平行片仅 d=0 的另一候选；当前 d=.27 的 H 不恒定，裸双片内蕴径向导数不镜合，不能当已闭解。

global 继续整体 GAPS、邻题/其他会话/文献；新局部结果需说明如何进入完整同 g 闭族。

## 5. 已严格退休的输入

[C=.20,d=.17,c0=2,P2.05 上盘的两种法向均无合格闭补](results/R940-two-unprescribed-geodesics-rule-out-every-closed-completion-of-the-large-side-positive-exit-disk-in-either-normal-orientation.md)：两条长度 .21 的未指定真测地，初弦≤.652258<2·.32932，而末距离≥2.249385>π·.32932。无指定 receiver、初 g、径向 g、平尾或桥假设。全部旧 P2.05 Wells/四硬块路线停止，原局部球正门不能复活它。

旧 C=.25/d=.13/P2.23 盘本身已排；旧 Enneper 指定下轨/.90带、径 joint、compact/force/Γ/strongcut/fixedwall 等保原量词。旧 P4 17,507 站厚初体的固定 g 被实际初路3.09891对末弦5.15575排。历史索引已分卷，先读 [入口](results/archive-20261207-index/INDEX.md)，不重复登记科学。

## 6. 全时精化与执行

完整族实际可用后，固定一个 g、全部参数和实际时段再空间/频率/时间精化到 solver/机器；不能只报告不断变更初 g 的代价下降。全时 C² 嵌入、全球 reach、完整初径、同一时刻 δmat 和 δE、真小网全部必须支付。

native47751626644 每20min真双部分pull/README/QUEUE；**09:50 UTC前续接**，新双pull成功再退旧。#32 App限流06:18:01–06:30:02已恢复；下一403全员App停12min、root单probe，native与数学继续。每结论即推，NFF实拉/rebase，禁force。完成前继续推进。
