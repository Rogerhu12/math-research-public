# R940：原解析硬度量延成一个固定C²初球，完整法管已付

## 结论与边界

存在一个由本条规范数据明确指定的闭C²旋转初球 \(F_0:S^2\to\mathbb R^3\)。
它在整个硬带严格诱导原来的
\[
g=d\ell^2+J(\ell)^2du^2,\qquad
J''=\frac{49}{100}(1-e^{-125\ell})^2J,\quad J(0)=1,\ J'(0)=0,
\quad 0\le\ell\le\frac{141}{500}.
\]
令 \(\rho=143/500=.286\)、\(A=\operatorname{diag}(1,1,1/100)\)。
有向全胞检查和下述解析硬带界共同给出
\[
\rho\|S\|<.799297210,\quad
N\cdot A(F_0-\rho N)>.0107196045,\quad
D_0<2.857591946.
\]
因此已证的[正线性流定理](R940-two-world-jets-and-a-single-positive-linear-flow-give-a-continuous-polynomial-test-for-the-reach-of-a-closed-sphere.md)
适用：这是嵌入闭球，完整双侧法映射在半径\(\rho\)内单射，
\(\operatorname{reach}(F_0)\ge.286>.1D_0\)。

这一次仅支付初物。其 \(g_0=F_0^*e\) 此后可固定用作完整目标，
但现有终帽尚不接近它：更密独立格谱峰 **.3210630295931729**。
全时间共同度量族、连续嵌入/管以及宏观两号仍欠。
[上一d780初球](R940-the-first-explicit-compressed-initial-sphere-has-a-complete-normal-tube-but-an-incompatible-waist-clock.md)
的几何结论保留；它的单位腰速55744/75625反例不被抹去，也未被送进后继物材修正。

## 1. 一个确定的物，而非积分中点或圆整接缝

中央柱为半径1、半高1/40；上硬带用
\[
R(\ell)=J(\ell),\qquad
Z(\ell)=\frac1{40}+\int_0^\ell\sqrt{1-J'(s)^2}\,ds,\quad \alpha=0.
\]
下半部反射闭合。原材料坐标是
\(\ell=(141/500)y/(11/20)\)，\(0\le y\le11/20\)。
故原604硬带[全胞度量证书](R940-the-refined-angular-primitive-chiral-shoulder-has-a-continuous-one-ppm-gram-certificate-on-every-shared-position-cell.md)
针对的解析g在这里逐字保留。没有重新选择硬带时钟。

外帽令 \(b=11/20,\ c=1-b,\ x=(y-b)/c\)，
\(v=1-\sqrt{1-x}\in[0,1]\)。首点必须使用真实硬带末迹：
\[
\ell_v=2c(141/500)/b,\quad \ell_{vv}=-\ell_v,\quad
(R,R_v,R_{vv})=(J,J'\ell_v,J''\ell_v^2+J'\ell_{vv}),
\]
\[
(Z_v,Z_{vv})=
\left(\sqrt{1-J'^2}\,\ell_v,
-\frac{J'J''}{\sqrt{1-J'^2}}\ell_v^2+\sqrt{1-J'^2}\,\ell_{vv}\right).
\]
此处的J及导数在真实 \(\ell=141/500\) 求值，非binary64圆整参数。
\(\alpha_v=\alpha_{vv}=0\)。
规范NPZ首行明确是占位，加载器必须用上述解析表达式替换，不能将其0值当曲线数据。

其余实际节点由先前d780已保存外段按精确声明的binary64转换结果定义。
每胞R为共享两喷的五次Hermite；\(Z_v,\alpha_v\)为共享一喷的三次Hermite，
Z与α由这些三次多项式的真实积分连接。高度起点是上式的真实积分，
数值中点只供绘图/浮点求值，不定义几何。
极点条件 \(R=0,R_v<0,R_{vv}=0,Z_v=\alpha_v=0\)
使 \(r=1-v\) 的笛卡尔极图为C²。
以y/极笛卡尔图解释接缝后，全闭球C²且正则。

新的规范成员 **actual-protected-fixed-C2-initial-data.npz**，
32772 B，SHA-256
**f349f2186633e3baa2867b7517d235cbe0f41682da82b93a61ae1053fa0f2912**。
固定定义源
**f1687911f9c43422c9809a39b90e1bf8d99e8b60**；
[源文件](../scripts/r940_protect_the_exact_hard_metric_and_join_its_true_two_jet_to_the_saved_fixed_initial_cap.py)
和[参数](../computations/20261210-protect-the-exact-hard-metric-in-the-fixed-initial-reference.json)
共同指定该物。后继必须核成员、源和报告的哈希。

## 2. 解析硬带、真端迹和高度包络

由 \(0\le q(\ell)\le.49\) 的Volterra比较，
\[
1\le J\le\cosh(.7\ell),\qquad
0\le J'\le.7\sinh(.7\ell)<.139079155.
\]
故 \(Z_\ell>0\)，两主率绝对值分别为
\(\sqrt{1-J'^2}/J\) 和 \(J''/\sqrt{1-J'^2}\)。
解析硬带全域给
\(\rho|\kappa|\le.2860000001\)、\(P>.7038542944\)、\(D<2.129530027\)。
中央柱的对应界为.286、.714和2.000624903。

端J/J′用192段、每段24阶Arb Taylor。
在每个实中心的复圆 \(r=1/64\) 上，取
\(M=.49(1+e^{125r})^2\)。
沿复射线的Volterra/Picard比较给
\[
|J|\le B=
J_{\max}\cosh(\sqrt M r)+
\frac{P_{\max}}{\sqrt M}\sinh(\sqrt M r).
\]
设 \(h=(141/500)/192,\ \eta=h/r\)，保留至24阶的全阶尾分别不超过
\[
B\frac{\eta^{25}}{1-\eta},\qquad
\frac Br\eta^{24}\left(\frac{25}{1-\eta}+\frac{\eta}{(1-\eta)^2}\right).
\]
它们在每段真实传播，不能把有限Taylor当精确ODE解。
实际每段尾上界为2.410345e−26、4.119741e−22。
J′单调，\(\sqrt{1-J'^2}\)单调，因此左右矩形和包住真实高度积分。
实际端迹包络
\(1.0179336486155117<J<1.0179336486155122\)、
\(.13309153707792726<J'<.13309153707792730\)，
上接缝高度在[.30619795183362725,.3062110182012277]内。
这个可见宽度在后续全部位置/正流/直径运算中保留。

## 3. 全外帽有向证书及规范实件

192-bit Arb Bernstein运算检查全部496原胞；
**496访问、496接受、0分裂、0未决**。
极胞将可消的R、Z_v极因子先精确除出，再取有向区间。
全外帽与硬带/柱合并所得原始界为：

| 量 | 已核界 |
|---|---:|
| 最大 \(\rho|\kappa|\) | .7992972093378194 |
| 最小正流P | .010719604586427066 |
| 全径上界 | 2.8575919457071 |
| 外段速度平方下界 | .12896730784842866 |
| 极除因子R下界 | .0008713667164314162 |
| 极除因子Z_v下界 | .00227892284737398 |

正流以及正速度排除退化；极图、柱接缝和反射已包括在定义中。
因F0的拓扑域是连通S²，已有正流定理将逐点全域证书提升为嵌入和完整reach。
这里不以有限点对采样替代法管定理。

原生 **48497095494 / J148981955058**，
触发 **135703073739767009a374ac3d35a3339b41694e**，
工件 **16376464588**，861393 B，
ZIP SHA-256
**cc097b5cf92b3969f74d20ff8e916aad2f02e3bc7c79ec820b5d0a0b015c3736**。
报告 **actual-protected-fixed-C2-initial-result.json**，
5720 B，SHA-256
**2a9fe78985daee6c9c94a97333be17db922aea346ea9cdd9b648ec4e692809f7**。
科学172.680471749 s。
实际闭网格 **actual-fixed-C2-initial-closed-sphere-mesh.npz**，
1051837 B、74306顶点、148608面，SHA-256
**e220a0b7a3e2f79529a3560db7d18d9d28f0d100883eb619f4b975057fc9e8e7**，
每个实际网格小于5MB。

## 4. 固定g₀的真实终帽差距

原604、2e7和82e97三正材层均按原哈希恢复；没有重跑旧角均值/优化。
两套整域浮点评价格明确含腰和近腰点，也含硬/外接缝。

| 格 | 全相对谱范围 | 全峰 | 硬区有限峰 |
|---|---|---:|---:|
| 128×419 | [.8013068416628963,1.32280601607887] | .32280601607886994 | 2.466454e−8 |
| 274×1023 | [.8014475903646865,1.321063029593173] | .3210630295931729 | 2.959212e−8 |

原d780漏掉的精确腰反例已由新解析定义消除；这些更密格不再漏腰，
但外帽巨大误差仍明确未付。表是终物对当前固定g0的实际数值检查，
不是外域谱上界，也没有宣称1e−6。
后继[真实物/正材联合微分](R940-a-single-frozen-initial-metric-has-a-local-exact-coupled-physical-and-positive-material-differential.md)
使用 \(\delta g_0=0\)，先接仍在运行的实际joint返回再做新步。
不得把这次公开改变初输入称为冻结参数下的精化。
