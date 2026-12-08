# 第十九真实外环的严格焦点与题目半径门之间仍有一个可检验窗口

## 已返回的确切点

原生 [48121924645](https://github.com/Rogerhu12/math-research-public/actions/runs/48121924645)，job 147674539840，触发074287b79fcb4a185ac5da17697f8c1f82e43881。脚本 scripts/r940_quantify_the_actual_annulus_focal_witness_and_its_real_diameter_threshold.py，实际源码blob 13e01759b99b8a2e362a885e8a7afd9f93878fa4，配置SHA256 368a6e71b693172391ecc81434c1241330bacd9f6e71b9c55f91fc7ef50f1f45。

在原精确物形的二进制有理点

\[
(x,y)=(.9736328125,.16015625)
\]

有保守外包后的区间

\[
86.73757997268<\det G<86.73757997272,
\]
\[
-1.04867743244<\kappa_1<-1.04867743040,\qquad
-1.02263483866<\kappa_2<-1.02263483662.
\]

因此此点的局部焦半径属于
\[
[.95358207306449,\ .95358207491559].
\]
它严格小于原工作半径 .953904083207455，故原工作半径的全域证书确实不能成立。该点正流支撑仍>.13813876270，位置范数<4.20670293239；失败来自焦距，并非正流或直径。首次有限1437590足的检查没有覆盖这一真实区间点。

这里最大绝对曲率的倒数只是全曲面 reach 的一个上界；不能由这个单点反推出其余区域的厚度。两主曲率通过真实二喷的 \(\det G,\operatorname{tr}(G^{-1}II),\det(G^{-1}II)\) 及有向根区间计算，未用中心浮点特征值替代区间。

## 保持题目要求的半径调整

保存的 D=9.52904083207455 是该实际物形的待完成全点球上界，不是额外锁死的初径值。题目要求 \(r\ge D_0/10\)，没有要求优化工作时额外添加的 .001。此点仍允许一个严格大于 D/10 的半径。本次接续取

\[
r_{\rm new}=\operatorname{round}_{+\infty}
\left(D/10+1/20000\right).
\]

D按原binary输入视为精确实数，先用有理数形成右式，再向上取binary端点。因此一旦完整点球证明给出 \(D_0\le D\)，所得半径超过题门至少 .00005。这里没有改变原世界系数、精确Γ、材料图、D或十分之一系数。

原151813个已过叶可以严格继承，原因是对 \(0<r\le r_0\)，

\[
G\pm rII=(r/r_0)(G\pm r_0II)+(1-r/r_0)G,
\]
\[
N\cdot A(F-rN)=N\cdot A(F-r_0N)+(r_0-r)N\cdot AN.
\]

G正定且A正定，所以两号焦与正流门在降低r时均保持，位置门完全不变。用于报告的旧焦下界只按保守因子r/r0继承，不冒同一粗数值余量不变。原中央核和完整腰面的旧证书也同样适用。

新脚本 scripts/r940_resume_every_remaining_annulus_box_above_the_true_tenth_diameter_radius.py 恢复48119695941留下的全部844盒，逐字比较旧/新二进制输入，唯一允许变化是头部的半径字段。原失败点所在矩形包含在本次未决集内。若新的全域检查仍找到越过题目半径门的点，就修复真实物形；不能以这一个点的合法窗口冒充全曲面已通过。

## 可复现回执与范围

本次单点工件16194423907，68970字节，SHA256 89469bd847e0c9ddd2dcc853cb3200b48ce7dddb1afe584b16eb12b8a8c985c8。原完整二进制输入SHA256仍为1f4712691c6fff554a57234fe040c75e1e9d5eb8e80fade53c0560fe640a5c95。单点计算连编译5.200秒；没有重跑任何旧覆盖、世界优化、PDE或最近足搜索。

本结果精确量化一次真实失败并保留合法的继续方向。新半径的完整外环、完整共同固定g、同相位双宏量和冻结后精化均尚未由本结果完成。

## The second retained point still leaves the mandatory radius open

The continuation at $D/10+1/20000$ found another genuine focal failure at
$$
q=(.9870271682739258,\ .0625152587890625).
$$
Native **48125023044/J147685583055**, trigger **7122631a903c992c560f68005392e20f9dbb4c0d**, evaluated this exact point once, without repeating the previous cover. Its directed principal-curvature intervals are
$$
[-1.0493704858366448,-1.0493704852928893],\qquad
[-.938094670900891,-.9380946703571362].
$$
The corresponding limiting focal radius belongs to
$$
[.9529522828181289,\ .9529522833119236].
$$
This is below the supplied working radius $.952954083207455$, but is still strictly above the exact retained diameter bound divided by ten, approximately $.952904083207455$. It therefore does not yet require changing the physical field, nor does it certify any other point. The next complete residual cover uses the upward-rounded exact $D/10+1/10000000$ and retains all strict failures without stopping at the first one, so any real physical repair uses every newly exposed bad region.

At the same point $\det G\in[85.30193683952622,85.30193683954322]$ and the positive-flow support is in $[.10455199190702534,.10455199190715166]$. The obstruction is focal. Source **c3814afcbbe0a8ae7e05befe29fa9ea6ebb84907**, configuration SHA-256 **3860a5ec3d227f4762747a1159b5adc901074bed133f2505ab4c1318d207d2d5**; artifact **16196772063**, **69000 B**, SHA-256 **c93be15b40e8be28acb62abdabafdbd476e50e80e32e2b21096496d0d7f9eef1**. The unchanged directed physical input is **fce328d31fc6f81e63c0981df1dc8638cf301d0f3d6d6d4decde9f18e5006474**.
