# 大振幅闭面仍缺的命题

Astra-larger-c9e73f4a-20261205。课题未完成。[上轮缺口及原始材料](GAPS-Astra-larger-bbc97128-20261204.md)。

1. **同一固定度量的整闭族。** 构造连通闭材料面 $M$、固定 $g$、物理参数与 $[0,T]$ 上的强 $C^2$ 连续嵌入族 $F_t$。全部 $M\times[0,T]$（含极盘、腰及拼缝）有 $\|g^{-1/2}(F_t^*e-g)g^{-1/2}\|_{\rm op}\le10^{-6}$；保持输入的实际精化达到原 solver 或机器容差。严格等距存在性与数值收敛分别陈述。
2. **同一族的两种位移。** 对起始整像直径 $D$ 给有效上界；某一相位对全部 $E(3)$ 的材料最大位移至少 $.2D$，某相位的整像 Hausdorff 商严格为正。
3. **同一族的厚度及交付。** 全相位 reach 至少 $.1D$，包括近弦、远弦与曲率。提供若干共同材料索引的整网格，每份小于 5 MB，按根规则以可复现程序及工件交付。

## 哪些进展改变了这些缺口

**[R1311](results/R1311-strict-thickness-diameter-and-visible-material-motion-on-the-2228-sphere.md)已在同一原2228带标强C²族支付几何项：D<2.566299，全部E(3)材料商>.51840466>.202D，像商>0，全时reach≥100000/389666>.1D。** 原方向图公开区间run47438129889已过；新全59片曲率/直径及完整支持的公开run47445703598已通过且全文实读。固定标高10⁻⁸只证明像差严格非零。共同g整域误差、同参数实际solver精化和最终整网格仍欠；若采用另一材料作用，须核同真极旋转及腰对径交换；若改真实世界，须对同一新世界重新包围或给严格转移。静态几何不能抵扣这些剩余命题。

R1306 对旧帽和旧 $g$ 的闭合给出真正排除。R1308 支付新帽、新腰的全域线性 Codazzi 条件；非线性 Gauss 和空间闭合仍开。原 2228f6f4 图有限网谱误差 .00544182；加密采样曲率本身不缩短第二、三项。[接手时完整交接](https://github.com/Rogerhu12/math-research-public/blob/b658b6b7c2d1bf971bef34e6f7afd406d9ce771d/topics/visible-flex-larger-amplitude/HANDOFF.md)。

[R1309](results/R1309-spherical-material-circle-actions-and-the-exact-full-orbit-metric-error.md)把静态球上**存在任意材料旋转**改写为真实整面保角因子给出的六维矩阵存在非零核，并给出每个候选流在整个区间上的最优固定度量误差。对于三镜、非常曲率的球，所有可能旋转的极点必须是三个实际空间坐标轴交点对中的一对；另外两对具有相同内蕴 Gauss 曲率。于是三个真实轴点对曲率各异便足以完全排除该固定像，且无需数值保角坐标。原2228裸面真滚盘极点曲率为零。以归档2286/2228为输入，有理 de Boor 全二阶复核两个腰轴点分别为 $9.28643<K_1<9.28644$、$-1.89175<K_2<-1.89174$（[精确消费者与实际大分数](notes/2026-12-05-c9e73f4a-equal-material-rays.md)，源码`c9e73f4a_waist_axial_K.py`）。这严格排除该裸面上的任意有效等距圆作用。曲率不等本身不给 $10^{-6}$ 的误差下界。可改变整个空间图再寻找本征的旋转流；只重标相同图的整像位移始终为零，需在真正可搬运的标片接缝另付共同度量、整像区分及全时法管。

## 实际整面流、真实材料相位与闭合

[R1310](results/R1310-c2-area-actions-across-arclength-seams-and-one-spatial-metric-audit.md)已在真实单位经速肩、C²正交帽/镜缝的表示下支付C²面积密度、全极强C²材料作用，并把圆平均固定g的全时最大谱误差等同为单个整面空间最大误差。该正则性子缺口已缩小；实际肩的混合/角向度量方程仍开；原2228的整体空间几何及非零标记像差由R1311另行支付。

对已空间闭合的自由设计，设实际诱导度量为 $I$，$h$ 在球面恰有两个 Morse 极点。其水平圈的 Hamilton 流周期为 $T(c)=\int_{h=c}d\ell_I/|\nabla_I h|$。由余面积公式，$J=\operatorname{Area}_I\{h<c\}/(2\pi)$ 满足 $dJ/dc=T(c)/(2\pi)$，其真实流所有水平圈均在 $2\pi$ 返回。在非极盘区可由原生有符号径坐标上的 $h_s>0$ 保证无临界点，极盘用真公式检查。两条经向镜面使每圈四段的面积积分相同，故 $\pi/2$ 确实交换两组腰部对径标。若用任意真实半径函数 $r(s)$ 的硬旋转盘，其固定角钟的势为 $\pm\int r(s)\,ds+\mathrm{const}$。这些构造可直接在实际闭世界提供材料周期和幅度见证；尚需计算该流的真实整域 Gram，并冻结同一 $g$ 作精化。自由肩的平面接腰未闭时，重新定钟不能修补位置或二阶连接。八标镜面双体的通用平方误差公式已在 [R1243](results/R1243-an-oblique-spherical-spindle-disk-on-a-thick-nonconvex-closed-comparison.md) 给出；新 Bonnet 帽需要新实物上的参数和直径、全时厚度以及整肩共同度量。

## 当前两条精确结构检查与硬柱分支

原2228的两条腰轴曲率各异。任何保持腰整二阶迹、让全腰仍是一条轨道的改形也保留这对值，故现有从 $t^3$ 起的正倍乘全族不能有该精确圆度量；改变参考 $A$、换钟或加密不能修复这条等曲率条件。mixed 的有限 Gram 约 .006086 仍是试算。另一条原生 joint1 的已冻结第一参考度量实际触犯 R1305 的必要预算，10.281967 已超过限额 10。这个结论限于该参考及所证约束；两项都未证明全部其他世界有正的数值误差底。

在同一原2228的首个真实正侧解析片，保持轴坐标 $x(t,u)$，只改两个横向坐标的 $t$ 向加速度。抹去宽 $w$ 的腰内加速度，用两处支撑分离的多项式回补其零、一阶矩，积分便得到真实原腰曲线 $\Gamma$ 的正宽广义柱，外侧原肩及其二阶迹完全恢复。对某个充分小的正有理 $w$，中心第二形式趋近原腰两条主曲率中经向分量的凸缩放，外部真正 $C^2$ 近原世界；R1311 严格曲率、支持、直径余量遂给同一新世界的厚度、材料与标记结论。芯上用真实轴长和 $\Gamma$ 弧长角即得精确不变度量，此存在命题没有把整个肩的度量一并确定。现在固定 $H=1/256,w=1/4194304$ 的724701字节真系数包已在本地用有向区间覆盖：90696检验盒、79807终止叶、无未解盒，四个曲率正定式、直径及内支持全部严格通过，真实柱半宽 $>6.3284260047\times10^{-7}$。独立公开47455340038/job145467260240/artifact15903418946已success，724701B有理系数逐字相同、同90696盒全部通过；固定候选的嵌入由SPD支持流投影的单叶覆盖证明支付，完整八余量与工件SHA见[R1312](results/R1312-a-positive-width-exact-product-collar-on-the-certified-2228-sphere.md)。**共同度量仍须在这个真腰柱与原极盘之间的全部肩上实现。** 若新肩继续变化，每个最后冻结世界还需同物件厚度证明和全域 Gram／精化；此前自由 Codazzi 的非线性 Gauss 与空间闭合责任仍在。

[R1313](results/R1313-scalar-gauss-residual-controls-a-closed-cartesian-shoulder.md)把满足真实端矩的Codazzi张量转为每个有限Gauss残量下已实际C²闭合的Cartesian肩，并量化全Gram与真曲率误差。全肩F/Fθ的小界仍须真正求得；该重建没有抵扣最终嵌入、reach、直径和固定输入精化。

## 邻题与换物件

- [母题 R9036](../visible-flexible-closed-surface/results/R9036-a-complete-fixed-metric-numerical-family-with-free-deep-refinement.md)的固定输入、全时管和五网格可复用；[R9032](../visible-flexible-closed-surface/results/R9032-bf5e-all-time-material-and-image-upper-bounds.md)严证原命名族材料比小于 .171259。
- [邻题同轴同向双盘](../visible-flex-new-mechanism/results/R938-two-coaxial-evenly-oriented-planar-poles-on-a-rounded-u-shaped-sheet-have-a-strict-thickness-and-material-amplitude-budget.md)已有真闭球 $D<4.49$、reach $>.46699$；在两极实现相反材料角向即可用两单位圆得 $\delta_{\rm mat}\ge\sqrt2$。实际 U 形产品的前后内距失配排除直接重标。首个真实全空间连接区 run47417579394 的独立两网 Gram 为 7.97784／7.45573，主曲率为 38.2391／6.10585，该次变形没有继承厚度。其余强肩在真实半弧长兑现，整闭仍待。[相邻试算](../visible-flex-new-mechanism/notes/2026-12-04-47417579394-the-exact-thick-u-seed-has-poor-material-conditioning-and-its-first-free-bridge-develops-off-grid-curvature-peaks.md)。
- 本题 [R1234](results/R1234-a-whole-small-static-cap-to-cap-weld-from-a-physical-oscillator-a-flat-half-cylinder-and-a-nonlinear-midpoint-boundary.md) 已证一闭 $C^2$ 球具有非环境回转的有效内蕴等距圆；[R1236](results/R1236-a-thick-closed-oscillator-sphere-with-a-prescribed-finite-waist-and-a-true-positive-radius-shape-changing-branch.md) 的实际小分支还给 $D<5.36$、全相位 reach $>.80$ 与材料位移 $\ge4f|\sigma|$。其存在区间能否达到 $|\sigma|\ge D/(20f)$ 仍开。全闭面 $K\ge0$ 会因闭凸刚性排除这种运动，局部凸腰、两端平盘或分片解析均不触发该全域条件。[闭 $C^2$ 的凸性命题7.1](https://ghomi.math.gatech.edu/Papers/nonnegative.pdf)及[只对等变嵌入和额外主曲率假设适用的原始文献](../visible-flex-new-mechanism/notes/intrinsic-rotation-literature-scope-20261114.md)。
- Hu (2026), *Smooth isometric bending of a closed sphere*, 定理 2.5、10.3，给出定性精确闭族；其选非径向解的 $q$ 改变设计度量，同一度量的变量是相位，内外平领均逐点固定；宏幅未付。其命题2.3的非径向盘若接引理2.4第一步的未加标旋转帽，本身便有全局内蕴圆，平环固定环境轴而非径向高度阻止整个圆由空间转动实现。[作者论文](https://hexagonmath.org/2611.00534v1)。


## 实际7add精化世界的连续几何已重证

[完整新物件回执](notes/2026-12-05-c9e73f4a-refined-thickness.md)：真实四设计/两固定g精化的7add末世界，152径片全域D核41548盒、完整法管247402盒、全叶严格正；加真帽与移动三标的解析有理界后，2.56920<D<2.56923、|κ|<3.8922、reach≥.2569235>.1D，物理厚度余量1/2000000。不再把这个固定世界的几何列为只有采样；独立公开47463281349/job145493782758/art15908701658已实际success；根整读全部152+152行并核所有输出SHA同本地，完整身份在该note。

同一真腰的四分之一交换给δmat>.51840466>.20177D，原三标C²∖C²,¹识别给非零微像差；实际目标材料图仍需全Jac证明。四设计后冻结的58e完整g在两真实接受精化中.00469665→.00439913，错位网.00439570；仍远高于1e−6，不能充作到原容差的收敛。接续47462135764以固定C²切向伴随改坐标条件，五物理步再材料增模三步，参数/度量不变。未来若物理世界再改变，几何须针对新末态核验。


## 414c真实固定g后继已下降但严格厚度失败

[完整实际回执与单点反证](notes/2026-12-05-c9e73f4a-fixed-metric-transport.md)：47462135764八次接受把冻结58e g误差降至.00390975629（错位.00391116301），但同一414c世界严格2.56996<D<2.57000且内结|κ|>3.89112807，故D|κ|−10>108736943/2500000000000。有限几何漏掉窄角峰；该候选不满足reach≥.1D。失败仅针对414c，不排除固定g或所有新世界。已按全真径结逐个搜角峰补主动壁，保原载体/锚/全部g作宽肩4+2真实续解；7add的已证全管仍只属7add。


## 7e1修补后的全管与全球材料图

[R1315](results/R1315-repaired-normal-tube-and-global-material-chart.md)已付7e1全152+152几何及805×256材料核：2.56996<D<2.57000、reach≥.257002、det DP>.6291411；完整C²全球逆图已证明。有限Gram仍.00391116850。新2396六接受至.00388128036，已由[R1316](results/R1316-certified-wide-2396-shoulder-and-global-material-motion.md)独立重付几何/P：2.56922<D<2.56926、reach≥.256927、detDP>.6291157；整域1e−6和原容差精化仍未解。58e帽缘斜率为负，不触发R1306正斜率前提。


## c92f轴向后继及同一目标的剩余误差

[R1318](results/R1318-a-certified-axial-successor-with-one-fixed-metric.md)已对真实c92f重新付全部158+158几何及956×256材料核：2.56921<D<2.56925、reach≥.256926、detDP>.6384562862、宏材料商>.20177D、像商>0。四独立网同58e均降，最大实际读数.00388291469136；仍不等于连续上界。正在针对该确切X/P/g消费全域Gram，及从该非零实体向3XYZ续算；这不改变前三项剩余的整时空1e−6、固定输入原容差精化、最终整网格责任。


正式公开轴向对象为36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4，其自身全几何/P已在R1318另列，不能把本地c92f字节移名。正式959径片整域Gram准备已通过，八段连续核待全返，552空间变量按这一公开输入接续。

## 唯一两模C*的几何失败已闭

[R1319](results/R1319-the-two-mode-moment-corrected-candidate-fails-thickness.md)以准确两个dyadic系数和完整新153片包严格给D|κ|>10.0392391。它的容量角M6/M8虽在有限积分中大幅下降，仍不合厚度；不继续把该确切候选当可接受解。既不据浮点积分排除2396全族，也不把这个单点反证扩大到其他世界或g。联合空间与材料方向继续推进。


[R1320](results/R1320-a-certified-cartesian-descendant-of-the-fixed-3675-chart.md)的正式0280/cd51是当前非零三分量主父：自己的190+190全几何已付，同一3675的P继续有效，独立两网.00386436642/.00387015337仍高于目标。下一链从这一完整非零末态接世界与材料自由度，并[明确固定g⁺](notes/2026-12-05-c9e73f4a-marked-target.md)，不移动肩度量或帽标参数制造精化。旧3675的bare目标全域.004证明继续按原身份完成；它不等于最后1e−6或原容差解。
