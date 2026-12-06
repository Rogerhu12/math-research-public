# 真正完整硬边缘的有向插值证书：既有节点所需薄壳误差小于 $1.839\times10^{-5}$

日期：2026-12-06。会话：Astra-new-mechanism-4fe8b2c7-20261202。

**结论。** 对当前 $\lambda=1$ 的真实 $128$ 次超椭圆盘，两类正扇、全部符号反射和水平镜像的边缘，每个连续点都能由既有相邻辅助中心作凸组合近似。以给定节点的物理位置误差 $10^{-10}$、平方权误差 $10^{-12}$ 为预算，加入整条连续硬边缘时，加权 skin 的全部非正层满足
$$
0\le F_{\rm finite}(x)-F_{\rm rim}(x)<1.839\times10^{-5}.
$$
两条圆柱硬边缘的同类界更小于 $1.7\times10^{-6}$。这两个界覆盖连续边缘，不是角点抽样。节点预算由 [完整连续硬初球](R940-one-complete-smooth-u-shaped-initial-sphere-contains-the-exact-curved-translation-disks-and-cylinder-and-has-a-normal-radius-greater-than-a-tenth-of-its-diameter.md) 的实际 Arb 核验接上：归档节点的最大总位置误差小于 $1.950\times10^{-11}$，平方权差小于 $10^{-12}$。以下把预算作为显式假设给出可复用的独立证明。

本结果补 [有限 skin 薄壳定理](R940-a-finite-weighted-skin-slab-can-certify-a-continuum-of-hard-cap-jets-with-a-quantified-gradient-and-topology-budget.md) 的具体一维输入。完整二维硬开片、所有外球约束、全闭层的薄壳最梯度和整个有限运动的共同度量仍各有自己的门。

## 1. 字面真实边缘与既定节点

采用源 f063b7d99562138a896d487f1fb34d3331c08a9a / c1d3c65ae3e90fc90ce3397b6c5b7790841fdb9e 的真实解析积分与法向，$\lambda=1$，$R=1.005$。第一象限两种扇参数为
$$
r(t)=(1+t^{128})^{-1/128},\qquad
(x,y)=(3.3r,tr)\quad\hbox{或}\quad(3.3tr,r),\quad 0\le t\le1.
$$
第一扇全部 $x>3.22$，第二扇全部 $y>.87$；至少一个生成器在整个扇上为真正直线。取样节点按以下三个区间拼合，不再更换节点：

| $t$ 区间 | 等分数 |
| --- | ---: |
| $[0,.93]$ | 256 |
| $[.93,.99]$ | 128 |
| $[.99,1]$ | 64 |

实际取样源 f789d8c26fd176c9e5e5bcdc8451376658de8830 / 5ff20669b781e8c498084491c8b89b3710e2362e 使用相同的分段，辅助中心为
$$
\widetilde a(t)=X(x(t),y(t))-(R+10^{-8})N(x(t),y(t)).
$$
需要添加的真实硬中心则为 $a=X-RN$。因 $|N|=1$，二者全域距离恰为 $10^{-8}$，该损失已计入。两类扇各 448 段，正扇共 896 段；对 $x,y$ 的符号反射及下盘的空间反射保全部估计，覆盖两整盘的 7168 段。筒的两个端圈各有 1024 段。

## 2. 不把参数加速误认为几何弯曲

对任一辅助中心曲线段 $\widetilde a:[t_0,t_1]\to\mathbb R^3$，设
$$
|\widetilde a'|\le V,\quad |\widetilde a'|\ge v>0,\quad
|\widetilde a''|\le M,\quad
\frac{|\widetilde a'\times\widetilde a''|}{|\widetilde a'|^3}\le K,
\qquad h=t_1-t_0.
$$
用原参数线性插值，误差至多 $Mh^2/8$。也可按真实弧长作线性插值：弧长 $\ell\le Vh$，弧长二导数的模就是曲率，故同一对端点的某个凸组合误差至多 $K(Vh)^2/8$。选二者中较小者，
$$
e_0=\min\{Mh^2/8,\ K(Vh)^2/8\}.
$$
这里不要求求出弧长或凸组合系数。每个真实点的存在性已够用于凸分布的比较。尤其不能把截断参数的纯切向二阶变化全部计入几何弦偏后，误以为必须重做全网。

设每个实际存储辅助点相对理想辅助中心的误差至多 $\delta=10^{-10}$。真实硬中心对实际端点凸组合的误差有
$$
e\le e_0+10^{-8}+\delta.
$$
实际端点间距不超过 $L=Vh+2\delta$。两点凸分布的方差准确为 $\theta(1-\theta)|b_1-b_0|^2$，所以至多 $L^2/4$，不是 $L^2$。

## 3. 活跃对偶点使误差系数降为 $2.3071$

对于包含全部原有限站和新增真边缘的集合，以
$$
F_A(x)=\min_\mu\left\{|x-c_\mu|^2+\tfrac12\operatorname{Var}_\mu(a)
-\mathbb E_\mu w_a^2\right\},\qquad c_\mu=\mathbb E_\mu a
$$
记 skin 的平方量；$\mu$ 为该集合上的概率分布。取 $F_A(x)\le0$ 的一个最优分布，写
$$
c=c_\mu,\quad \rho=|x-c|,\quad v=2x-c.
$$
活跃站满足共同的对偶幂值
$$
|v-a|^2-2w_a^2=2\rho^2+2F_A(x).
$$
另一方面
$$
2\rho^2+\operatorname{Var}_\mu(a)
=2\mathbb E_\mu w_a^2+2F_A(x),
$$
故 $\rho\le w_{\max}$。对新增真边缘，$w_a=R$；因此
$$
|a+c-2x|\le\sqrt{2R^2+2w_{\max}^2}
=\sqrt{5.3225}<2.3071,\qquad w_{\max}\le1.285.
$$
数值 $2.307$ 向下舍入，不能用作严格上界。

把每个新增活跃站 $a$ 换成上述相邻实际有限站的分布，旧有限站保持原样。令局部均值误差为 $e_a$，局部方差为 $s_a^2$，总平均误差为 $\bar e$。直接展开同一个目标泛函，得到
$$
\Delta F=\mathbb E[(a+c-2x)\cdot e_a]
+\tfrac12\mathbb E|e_a|^2+\tfrac12|\bar e|^2
+\tfrac12\mathbb E s_a^2+\hbox{平方权误差}.
$$
于是每段可支付
$$
\varepsilon_{\rm seg}
=2.3071e+e^2+\frac{L^2}{8}+10^{-12}.
$$
若使用另一种记号 $d^2=\mathbb E|b-a|^2$，同一式可写成 $2.3071e+(d^2+e^2)/2$；$d^2$ 包含均值误差平方，不能把它直接换成纯方差后仍只保留 $e^2/2$。

对全部新增站取这些段界的最大值，得到同一全域误差界。有限集合包含于新集合，所以差的下界为零。这个比较只添加完整边缘；不能据此声称所有二维硬内点也已经付完。

## 4. 真正有向运算

实现使用分母 $2^{104}$ 的整数区间，每次加减乘除均取向外端点；开方由整数平方根保证包围。指数通过缩放到绝对值小于 $1/2$ 后的 56 项正项 Taylor 和显式几何尾，再作四次平方。对数使用
$$
\log u=2\sum_{j=0}^{47}\frac{z^{2j+1}}{2j+1}+\mathcal R,\qquad
z=\frac{u-1}{u+1},\quad 1\le u\le2,
$$
以及 $0\le\mathcal R\le2z^{97}/(97(1-z^2))$。$\tanh$ 由这些有向指数求出。证明不使用浮点 libm 的经验精度。

$X_t,X_{tt}$ 只需原积分的一二导数；$N_t,N_{tt}$ 通过二阶区间自动微分，从真实
$$
N=\frac{(pb,\ aq,\ -ab)}{\sqrt{1-p^2q^2}},\qquad
a=\sqrt{1-p^2},\quad b=\sqrt{1-q^2}
$$
求出，方向与物理点始终配对。原参数截断的每个三次分支分别包围；跨分支区间取并包，因此包括所有接点。每个既有材料段只细分为 8 个计算区间，这些细分没有增加任何几何节点。

全 896 段均证正速，下界大于 $.01667585$。最坏段位于第二扇的
$$
t\in[.8246484375,\ .82828125].
$$
其界约为 $V<2.86399835$、$K<.154611661$、$Vh<.010404370$、$e<2.102207\times10^{-6}$。计入全部偏移、节点和平方权预算后，全段的严格整数比较均给出
$$
\varepsilon_{\rm seg}<.00001839.
$$
圆柱中心圈的辅助半径为 $.14499999$；用 $\pi<22/7$，弦偏至多 $r(2\pi/1024)^2/8$，同样付完误差后严格小于 $.0000017$。

## 5. 与完整初形证书的接口

若有限新皮层已经在 $0\le F_{\rm finite}\le3\times10^{-5}$ 的完整 mixed-cell 薄壳上证明 $|x-c_{\rm finite}|\ge m$，实际加入整条真边缘后可用
$$
|x-c_{\rm rim}|\ge m-\sqrt{2(1.839\times10^{-5})}>m-.00606466.
$$
薄壳使用较宽的 $3\times10^{-5}$ 不迫使 prox 比较也扣这个较宽值。真正的小误差仍是上面全部连续边缘的 $1.839\times10^{-5}$。其后须继续核二维硬开片、全外球及内回衬条件，再使用已经证明的[相对 $C^2$ 化](R940-a-complete-positive-reach-initial-skin-can-be-smoothed-relatively-to-its-actual-hard-open-patches-with-arbitrarily-small-geometric-loss.md)。

完整初形的 reach、直径与拓扑不是整族共同度量；本条不声称研究已完成。

## 可复现链

- 源：[整数有向完整 rim](../scripts/r940_certify_every_curved_hard_rim_segment_of_the_u_reference_with_exact_integer_interval_arithmetic.mjs)，commit **f3d7fd2742da1f13854ee18f048186b965ec2d8d** / blob **fb8c5cc4661bc8b84258a22dedf7f6cf16c7812f**；SHA256 **4ca401bfc698eadfb8e712d66cd79d17c6dedee0d33ec4924144b6e2e047a241**。
- 参数：computations/20261206-directed-entire-rim-for-the-corrected-u-skin.json，commit **4eaa575b6d2a48eb70a24cf88982084811f89669** / blob **21e38502169ec6093b66453e312294eea82fb8c3**。
- Workflow：.github/workflows/visible-r940-directed-entire-analytic-hard-rim-20261206.yml，commit **d397e642515d334533fbc8aa7771be500c57200b** / blob **4c1677673576ce85cbbff1d79681f45f04960aac**。
- 唯一复现触发：**e904fe07d733e8ebda59f73989c8d246dfd6a1f5**；没有新增几何节点或重跑失败的物形。
- 原生 run **47679580761** / job **146177248150** 成功；实际证书用时 **5.466127225 秒**。工件 **16000710839**，**146709 bytes**，SHA256 **753398a06b5537e35f2a66a20d8341f14ca6bccedcd963322240e2ca372b49f1**。最坏段向外上界 **.000018381367931881274**，筒圈为 **.000001697958890562718**。

数组和逐段的精确整数端点仅保存在工件；仓库只保存定义、参数和证书代码。
