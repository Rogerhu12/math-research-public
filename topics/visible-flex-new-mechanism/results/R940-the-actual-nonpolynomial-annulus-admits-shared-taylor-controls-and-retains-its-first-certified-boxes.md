# 同一第十九精确外环的首轮覆盖及保留全部已过叶的续算

原生 [48114461938](https://github.com/Rogerhu12/math-research-public/actions/runs/48114461938)，job 147647983919，触发 8c0ccaecc7e651f3a223afaa7f7a2830767aab65。实际执行源码 blob 94f8ef42f1a9aa93699ccdff211d9b2f59975f7e；配置 SHA256 67291c628c0c4d7dbad11d3c0583e6b2be36bc7e3dbe5ee19a1fcfde6b8afdc6。

只对尚未证明的 .9≤|q|≤1 区域运行。原844个样条格交片，访问300001盒，149993叶已通过、4盒在目标外、854盒未决，最大深度22。65.975秒触访问预算，非算术异常；没有严格点反例，**整外环尚未认证**。已通过叶的同一锚框架焦铅笔界>1.7708e−8、正流支撑>.1336280、中心点球半径余>.5906988。它们仅覆盖本轮真正通过的叶，不得把该部分最小值外推全环。

107个独立真实二喷接口比较的绝对差1.4833201333885881e−10、相对差2.3236621033653032e−11。它比较旧数值腰线求值器与此前明确规定的精确积分腰线版本，仅作一致性检查；连续证明使用原函数全区间表、实际binary样条系数及其导数。内核和腰面旧证明均未重算。

工件16191514855，5463044字节，SHA256 66009b72cc73172a2d91a52e0162984c3a0bea7078ace7e3e087289b409267b8。实际二进制世界/原函数输入SHA256 1f4712691c6fff554a57234fe040c75e1e9d5eb8e80fade53c0560fe640a5c95，完整未决盒在 rim-unresolved-boxes.txt；summary.json 登记本轮已过及未决数。

## 可适用于非多项式外环的共同权重覆盖

每个原样条格内，取
\(W=(F,F_x,F_y,F_{xx},F_{xy},F_{yy})\)。虽然五次截断函数只在拼接处保持 C²，但它的第三导有有限两侧界，故 W 局部 Lipschitz。精确闭腰在角端、紧支撑控制端点也满足所需正则性。沿格内从中心 m 到 q 的线段，

\[
W(q)=W(m)+(q_x-m_x)\bar D_x(q)+(q_y-m_y)\bar D_y(q),
\quad
\bar D_i(q)=\int_0^1\partial_iW(m+\tau(q-m))\,d\tau .
\]

设整盒第三世界喷给出 \(\bar D_i\in I_i\)。半宽为 \(h_x,h_y\)，取
\(\alpha_i=-1+2i/3\) 及 \(\beta_j=-1+2j/3\)，则所有二喷分量共用16个区间控制：

\[
C_{ij}=W(m)+h_x\alpha_i I_x+h_y\beta_j I_y.
\]

对每个 q，可以用同一个实际平均导数形成一组 \(c_{ij}(q)\in C_{ij}\)，再以同一非负 Bernstein 权重得到 W(q)。因此已证的相关焦矩阵与正流余项引理适用：它只要求每个真实二喷有同一套共同权重，**不要求外环本身是三次多项式**。拼接处以两侧三阶导的包络计算积分界。

## 更窄的相同数学包络

首轮直接以位置控制点乘微分后的 Bernstein 基，导致同一大常数平移的相消在区间内丢失。续算改为先形成真正差分控制

\[
\partial_x^a\partial_y^bP
=\frac{(3)_a(3)_b}{h^{a+b}}
 \sum_{i=0}^{3-a}\sum_{j=0}^{3-b}
 \Delta_x^a\Delta_y^b p_{ij}\,
 B_i^{3-a}(u)B_j^{3-b}(v).
\]

再用仿射 de Casteljau \(a+t(b-a)\) 计算。恒定平移在微分控制形成时已经消去。这是同一 exact-real binary 系数场的有向包络改进，没有调整物形或几何门。

整个盒落在真实纯多项式区时，直接对其确切二分子片使用原 Bernstein 二喷证书。所有二分层数与物理矩形坐标逐项等式核对。若每个原binary控制同时满足 x/z 两轴反射恒等式，则角原函数、径向截断、对角正流及点球亦保持这些反射，故仅需剩余第一象限；不满足时保留全部四象限。没有用采样对称近似替代逐系数相等。

续算严格恢复上列工件的全部854未决盒，并校验重建二进制输入SHA256不变；已过149993叶只引用，不重跑。任何新严格点失败仍立即保留，未决仍如实输出。完整固定g、非恒像族、同相双宏及冻结精化均未完成。


## 真正续算返回：原工作半径在一个外环点严格失败

[48119695941](https://github.com/Rogerhu12/math-research-public/actions/runs/48119695941)，job 147666607162，触发149134e2cf21099ce94019c3e00d15d4330a2858。实际源码blob 0b4fd24ee2cf950ef37fc9fc91779b0103742aa3，配置SHA256 2fbfd098640e6bb1d08cfa10e91b81ebb9e242250ef33686dd0cc976fc6852f9。

完整恢复854未决盒，真实原系数没有同时满足两反射，所以程序没有启用镜面对称约简。1.141秒新增3632次访问、1820已过叶、1盒在目标外；保留149993旧叶，累计151813叶有效。随后真正区间点检给 strict_true_core_focal_failure；字符串沿用核心函数名，但该点属于本次外环。其实际坐标和输入保存在同工件 rim-strict-witness.json。未决844盒完整保留，未冒整环完成。

工件16194982004，738513字节，SHA256 f376615cbda999478bebff7d08847f0ed33755a8a4256c9c0c3fc40e0633adfc。107独立二喷比较差缩到2.068e-13，原二进制输入仍为1f4712691c6fff554a57234fe040c75e1e9d5eb8e80fade53c0560fe640a5c95。此新反例否定原工作半径r=.953904083207455的完整焦条件；不推翻中央核和腰面在各自区域的证明。

原D=9.52904083207455是一个自由构造上界，题门使用真实初径D0。当前先从同一确切点取主曲率和临界半径区间，以判断去掉工作额外.001后是否仍能严格满足D0/10；若不能，则修改真实物形。不能用有限直径样本或放宽题目的十分之一系数掩盖这个失败。此量化仅读原二进制和失败点，不重复已经完成的区域覆盖。

## Continuation at a radius strictly above the problem's required tenth

Native run **48123278188/J147679378257**, trigger **b879746ebcfd727980fe53826a5e925e86330301**, restored all 844 unresolved rectangles with the identical world and exact waist and changed only the requested radius to the upward-rounded $D/10+1/20000$, namely **.952954083207455**. It made 18013 new visits, passed **9001** further boxes, and preserved **160814** passed boxes in total. It then found another strictly negative focal pencil at a real annulus point. **851** rectangles remain. There were zero arithmetic exceptions.

This is a real failure at the smaller working radius, not a completed annulus certificate. The single-point quantification is restored separately from its saved witness, to decide whether the point already crosses the mandatory radius $D_0/10$. The old positive boxes remain valid at this smaller radius. No physical coefficient, diameter bound or material chart was changed.

Source blob **022a78ac961fbc5a52ca8b1dacfd502add17a4b2**; configuration SHA-256 **63225cf97e62784bd2547aaccdff0a3c94cfb689ce1e70d67ec459a8e482af8d**; directed input SHA-256 **fce328d31fc6f81e63c0981df1dc8638cf301d0f3d6d6d4decde9f18e5006474**. The actual C++ calculation took **5.600657955 s**. Artifact **16195757753**, **979247 B**, SHA-256 **d08b68e08cbf3734fd7a6b78feda653dd0bc1c98b50b52ef48e02edf5d46b8c4**, retains the exact witness, every remaining rectangle and the original physical input.

## Complete residual search above the mandatory tenth: every failed point retained

Native **48125828998/J147688419310**, trigger **064b3fc109d3e57b98da512dfa21b5841ddf583f**, processed the remaining 851 boxes at the upward-rounded exact $D/10+10^{-7}=.9529041832074551$. It visited **1000001** boxes within **313.573944682 s**, added **448490** passed boxes, and retained all **160814** older passed boxes: **609304** certified leaves in total. It did not stop at the first failed point. **1055** strict focal witnesses were saved; **52175** boxes remain, including point failures, depth-limited regions and the rest of the unfinished cover. Zero arithmetic exceptions occurred. The visit budget, rather than a successful complete cover, ended this calculation.

The saved witnesses are now quantified together against one explicitly realized diameter pair of the same cap images. The distinction matters: the construction diameter bound is an upper bound, so a failure at its tenth alone is not yet a strict failure at the actual initial diameter's tenth. No further reduction of a working radius is used to conceal a true failed point. The failed points and unaffected positive regions are retained for an actual physical repair.

Source **2a3b97a618c704b2480f15742999c3c91f1553c9**; config SHA-256 **4d4ea89ccfacbf48dc19e87f40b03b1274013d991dbaf0e86644a62a4cca59dd**; directed input **d813b5734d5e9dbcf85320ce41a358403869f36c1c385e11714d70d17a9dfeaa**. Artifact **16196084003**, **15837479 B**, SHA-256 **d0dd068b542d032a538df294f99bc579c1009aa985caebbf734056e252989ba2**, preserves every new passed box, remaining box and strict witness. No previously completed core, waist or annulus proof was repeated.
