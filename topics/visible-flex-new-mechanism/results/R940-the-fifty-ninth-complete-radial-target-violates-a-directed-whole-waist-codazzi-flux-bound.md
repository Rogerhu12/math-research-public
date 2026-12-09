# 第59物的完整比较靶违反严格腰通量：不能作为厚度达标的精确目标

**已证明。** 本结论只排除[真实59物／92层比较束](../notes/2026-12-09-the-actual-fifty-ninth-world-and-ninety-two-comparison-layers.md)所保存的这个径向度量与指定平面腰部的精确厚实现。它不排除其他度量、其他构造，也不把精确矛盾冒充有限Gram误差下界。

## 一条适用于空间C²的完整纬圈必要式

把完整径向SPD度量的径向交项用角扭转消去，并以向内子午弧长写成
$$
g=d\ell^2+C(\ell)^2d\theta^2,\qquad \theta\in\mathbb R/(2\pi\mathbb Z).
$$
腰是指定简单闭平面曲线的直积圆柱迹。设一个空间C²等距浸入的两个主曲率均满足绝对值不超过$1/r$。在经纬正交架中把形算子的纬向、混合、经向分量记为$k,m,n$。弱Codazzi给
$$
\partial_\ell(Ck)=\partial_\theta m+C'n.
$$
连续形算子已足够：由C¹物理架交换分布导数，再对完整周期测试，得
$$
Q=C\,\frac1{2\pi}\int_0^{2\pi}k\,d\theta
\quad\hbox{为C¹，且}\quad
Q'=C'\,\frac1{2\pi}\int_0^{2\pi}n\,d\theta .
$$
选择法向使腰的总转角为$2\pi$，则$Q(0)=1$；反向选择只改变符号。故
$$
|Q(\ell)|\le1+\frac{\operatorname{TV}_{[0,\ell]}C}{r}.
$$
在任一个$K(\ell)>0$的完整纬圈，Gauss方程和主曲率界给每个主曲率绝对值至少$rK$。连续性和该纬圈的连通性保证其定号一致，所以
$$
|Q(\ell)|\ge rC(\ell)K(\ell).
$$
合并即得必要条件
$$
r^2 C(\ell)K(\ell)\le r+\operatorname{TV}_{[0,\ell]}C. \tag{1}
$$
不要求从腰到该纬线处处正曲率，不用正曲率起始唯一性，也不需要假设整个帽的旋转对称嵌入。

## 只对新的短区间作有向包络

对所保存完整张量$H(s)$，$s=\rho^2$，记其极坐标正交阵为
$$
H=\begin{pmatrix}a&b\\b&c\end{pmatrix},\quad
\Delta=ac-b^2,\quad C=\sqrt{sc}.
$$
完整径向几何为
$$
K=-\frac{2(2c_s+sc_{ss})}{\Delta}
+\frac{\Delta_s(c+sc_s)}{\Delta^2},
\qquad
\frac{dC}{ds}=\frac{c+sc_s}{2\sqrt{sc}}.
$$
取新的有理纬线
$$
\rho_*=\frac{3873}{4096},\qquad
s_*=\frac{15000129}{16777216}.
$$

[先前已经证明的真面积积分](R940-a-positive-curvature-entrance-over-a-weak-circular-seat-has-a-C2-curvature-mass-bound-without-a-uniqueness-assumption.md)48140806819及[其对本负尾的适用性](R940-the-quartic-area-tail-keeps-a-continuous-weak-circle-focal-reserve-before-characteristics-exit.md)直接复用；没有重算那16896胞。这里扩大为有理端点
$$
75.81400120\le A_f\le75.81400227,\qquad
3.0050127524116\le R\le3.0050127524137.
$$
仅在新短段$[s_*,1]$求正密度尾积分。896个有理胞上的224-bit Arb二阶jet使用精确binary节点、控制和de Boor公式；以中点加$h^3\sup|f''|/24$控制局部积分。外平圆柱的面积尾$2\pi Re$解析扣除，$A_f-A(s)$由这个短积分取得。完整段的最小归一化面积下界大于$.9626314$，仍在已证的四次负尾中。

对基础$W$同时包络保存的binary样条和其依赖同一个真$R,A_f$的确切四次尾，再与保存的完整SPD矩阵样条相乘。平方根矩阵和全部一、二阶乘积也在同一jet运算中；第三槽一直是半二阶导数。完整段的行列式下界大于$65.0801$。各胞以$\sup|C_s|$乘胞长累加，圆柱尾严格置零，得到
$$
3.00587654<C(s_*)<3.00588582,
$$
$$
1.04197344<K(s_*)<1.04217291,\qquad
\operatorname{TV}_{[s_*,1]}C<.086888167. \tag{2}
$$
这是真实完整区间的上界，和此前约$.001864$的采样折线变差是不同对象。粗得多的严格上界已经足够。

## 已经排除远低于任务所需的半径

把(2)的有理数代入$r=2/5$：
$$
\frac4{25}(3.00587654)(1.04197344)-\frac25-.086888167
=.014238795975855616>0.
$$
而$r^2CK-r$的导数在$r=2/5$已经大于$1.5056$，以后递增。因此**任何$r\ge.4$都违反(1)**。指定腰的原弱圆弧两端弦长$600\sin(6.20/600)>6.1998$，已见上述既有座证明；只这个不变弦就迫使任务要求的reach大于$.61998$。故无须把搜索中的D上界或人为的$D\ge8.9$当作实际直径下界，本靶已不能有该腰的厚度达标精确实现。

原生直接检查的两个搜索半径也各自严格失败：$r=.89$的(1)违反下界为$1.5040035171$；保存的$r=.9354166767359016$为$1.7182469023$。前一段$.4$结论只是由同一已证有理界作代数推论，没有重复任何科学计算。

## 可复现身份和后继范围

新源 [r940_enclose_the_new_short_radial_waist_flux_of_the_actual_returned_complete_target.py](../scripts/r940_enclose_the_new_short_radial_waist_flux_of_the_actual_returned_complete_target.py)，blob **32abb9a54d4f1c292471738b332c5b01dd462b5b**；参数 [20261209-enclose-the-new-short-waist-flux-of-the-real-fifty-ninth-target.json](../computations/20261209-enclose-the-new-short-waist-flux-of-the-real-fifty-ninth-target.json)。[运行48263111864](https://github.com/Rogerhu12/math-research-public/actions/runs/48263111864)，job148161678198，触发 **d4692ae9691583196701feb3abf8e8fbdb2a343b**。科学1.457512395秒，含导入外壳2.008343345秒。

- 比较束 **46c24ea688eff3f7bdc9d8111578083062f09f0d7c96c90fd99a43a2a644c395**，配对物 **353577d92c1a2566099afe191a7f4dd3862b75c8e68d9f4316161b44adf1bacd**；状态d1dfe96bb663cc8a9a2efb2787aa0ffcf14bc74aa704d2a63d5b7ba4573a7d6c。
- 工件 **16263666506**，52815字节，SHA-256 **6ac880f49e8f4358888c83453e9105ed24bb98e28302bafb38f63872e1af0f4d**。
- 新胞包络输出SHA-256 **25b942545602aa2b312da508f3785e93e76d4b3e1d3bca551fcb0442e31264a9**，摘要 **2b09996765aa4e5422a062b5e0e16790b69ff0b92bdf78e43d8f67988345b426**；原始可重算输出仅留原生工件。
- 有效配置 **d03b4030da979f1036bda1ba7093ac7dc6b993a9b6b0bd9c9fc06b37434eb955**，原配置 **365937b1f1f3d5414065e718d1e36475717817d594332a9c300f7f560af1ad54**。
- 旧真面积工件16202489431的完整成员SHA-256 **641cf26a72971b37735b26930a671ca8d6bf355224e77fbeee2580cc69a42de6**，其已付积分未重跑。

真实世界系数本身未被这条结论否定，可以作为更换完整靶后的初值。正在运行的粗方向仍可产生另一个不同靶；任何这种新靶必须按自己的完整定义判断，不能继承本排除，也不能把本靶的有限Gram下降当作精确收敛。后继优先选择带真实完整参考帽的g，并保留足够长的已证负肩；指定非圆腰的第二实现仍须实际求出。
