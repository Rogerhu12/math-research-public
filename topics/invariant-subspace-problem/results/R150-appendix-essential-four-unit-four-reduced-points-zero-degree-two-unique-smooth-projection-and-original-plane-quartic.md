# R150：零点 degree2 的唯一光滑原像及真实平面四次模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

## 1. 原范围和结论

保留四约化活动单位点 $A,B,C,D$ 与零点 $w$ 的同一原物理曲线代表，五点不同、五列独立。零点恰邻 $A,B$；当前已付剩余图为

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\quad c+d=1,
$$

$$
K(u_A,w)=K(u_B,w)=g\ne0,\quad
K(u_C,w)=K(u_D,w)=0.
\tag{1}
$$

邻边 $G_{AB}$、非邻边 $G_{CD}$、$d-c$ 均为单位。引用
[无活动叶](R150-appendix-essential-four-unit-four-reduced-points-no-active-leaves-and-connected-Gram.md)、
[degree2 权分量](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md)、
[原物理三阶接触](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-triple-contact-polar.md)、
[非邻边单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-nonneighbor-edge-nonzero.md)。
第 5 节另使用新[原 $T=0$ 整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-difference-mean-T-nonzero.md)。

本篇给出新的完整物理结论：

1. 四个活动极式没有公共基点，给 $\mathbb P^1$ 到 $\mathbb P^3$ 的非退化有理五次曲线 $\mathcal C$ 的正规化映射。
2. $w$ 的像 $p_*=[1:1:0:0]$ 同时是该曲线和原二次曲面的光滑点。它的完整原像除子恰为 $[w]$，没有第二个原像或重数。
3. 从 $p_*$ 投影后，三个真实四次二元式无基点，并双有理地给出一条平面四次曲线。新线性恢复头的整零面完整保留。
4. 原 $H$ 恒等给出此四次模型在 $w$ 的准确一阶、二阶式；新二阶头未付单位，保留其零面。

下文关于次数、正规化、像的光滑性和双有理性的结论，逐个在原参数方案的几何剩余域上理解；不预设像曲线族相对平坦。原多项式恒等、除以一次基点因子以及无公共基点的结论则在原局部图的完整商环中成立，保留全部幂零厚度。

不由此声称 degree2 整图排空，也不以一般完整交集背景代替原全部偏导。

## 2. 原极式、无基点与五次像

令 $v_{\rm hom}(z)$ 为原六模式有理正规五次曲线的齐次列。使用原实际代表定义二元五次式

$$
q_i(z)=K(u_i,v_{\rm hom}(z)),\qquad
R(z)=K(w,v_{\rm hom}(z)).
\tag{2}
$

在 $w$ 的任一标准齐次坐标图和所选局部帧中，写原实际向量
$w=\gamma_w v_{\rm hom}(w)$，其中 $\gamma_w$ 是已有的代表单位，并记
$g_0=g/\gamma_w$。因此 $q_A(w)=q_B(w)=g_0$；这里记录实际代表与齐次列的尺度关系，不替换 (2) 的极式，也不加入开方或新的缩放参数。

假设四个 $q_i$ 在一点 $z$ 同时为零。若 $z$ 不在四活动点中，则 $z$ 的非零自极式
$K(v_{\rm hom}(z),v_{\rm hom}(t))$
在四活动点各至少一重，在 $t=z$ 至少二重，总次数至少六，与它是非零五次式矛盾。非零性来自原 $K$ 非退化和物理曲线张成六维。

若 $z$ 是活动点 $i$，则它与另外三个活动点全部正交，完整五点图中该活动点只能孤立或只邻 $w$，与已证明的无活动叶结论矛盾。因此四极式无公共基点。这个零除子计数是齐次计数，包含无穷远点和任意较高自接触重数。

四个 $q_i$ 线性独立，因为四活动列独立且 $K$ 非退化。因此它们定义的像不在一个平面内，且拉回 $\mathcal O(1)$ 为 $\mathcal O_{\mathbb P^1}(5)$。映射次数与像次数之积为五；若映射次数为五，像只能是直线，矛盾。故映射双有理，像 $\mathcal C$ 为非退化有理五次曲线。

在 (1) 上 $m=0$，完整原十一 $H$ 梯度给

$$
N_B(q_A,q_B,q_C,q_D)=0.
\tag{3}
$$

第 3 节将直接显示这个二次式非零。非退化不可约曲线不能包含在一个平面或两个平面的并中，所以该原二次式的秩至少三；秩三锥面和秩四光滑面均保留。

## 3. 同一原二次式的完整坐标展开

仅为写系数，以 $s=G_{AB}$ 归一化活动 Gram 矩阵。极式 (2) 本身仍为原极式，不作另一次位置或代表替换。原 $N_B$ 对 Gram 系数线性，因此下式的 $N$ 是原二次式除以旧单位 $s$。

沿用

$$
\alpha=a^2,\quad \pi=cd,\quad \delta=d-c,\quad
n=\delta^2,\quad Z=G_{CD}/s,
$$

$$
M=\frac{c(G_{AC}+G_{BC})+d(G_{AD}+G_{BD})}{2s},
$$

$$
T=\frac{a(G_{AC}-G_{BC}-G_{AD}+G_{BD})}{s},
$$

$$
\mathscr L=\frac{G_{AC}+G_{BC}-G_{AD}-G_{BD}}{2s}-T-\delta Z,
$$

$$
F=2\alpha+\pi Z,\qquad
\mathscr K=M-3\alpha-2\pi Z.
\tag{4}
$$

在四个极式坐标上作原可逆线性换元

$$
\mathcal D=q_A-q_B,\quad U=\frac{q_A+q_B}{2},
\quad W=cq_C+dq_D,\quad V=q_C-q_D.
\tag{5}
$$

反向是 $q_A=U+\mathcal D/2,q_B=U-\mathcal D/2$、
$q_C=W+dV,q_D=W-cV$。只用常数 $2$ 和 $c+d=1$。

将 (5) 代入真原式

$$
N(X)=\frac12\tau((d-F)X^2)
-\tau X\,\tau(dX)+F(\tau X)^2
+\frac14\tau(X\mathsf DX),
\tag{6}
$$

其中 $\mathsf D$ 为归一化活动 Gram 乘权矩阵，逐项得到

$$
\begin{aligned}
N={}&U\left[
a(\mathscr K+\pi Z)\mathcal D+\frac\alpha2W+\frac{\pi T}{2}V\right]\\
&+\alpha(\tfrac14-M+F)\mathcal D^2
+a(\alpha-M/2)\mathcal DW
+\frac{a\pi}{2}(\mathscr L-T-\delta Z)\mathcal DV\\
&-\frac\alpha2W^2+\frac{\pi\delta Z}{2}WV
+\frac\pi2(\alpha+\delta T+nZ)V^2.
\end{aligned}
\tag{7}
$$

可直接核对所用的原迹：

$$
\tau X=a\mathcal D+W,\quad
\tau X^2=2aU\mathcal D+W^2+\pi V^2,
$$

$$
\tau(dX)=\alpha U+aM\mathcal D+
(3\alpha+2\pi Z)W+\pi(T+\delta Z)V,
$$

$$
\begin{aligned}
\tau(dX^2)={}&
\alpha U^2+\frac{\alpha}{4}\mathcal D^2+2aMU\mathcal D\\
&+(3\alpha+2\pi Z)W^2+2\pi(T+\delta Z)WV\\
&+\pi[3\alpha+\delta T+(1-2\pi)Z]V^2,
\end{aligned}
$$

$$
\begin{aligned}
\frac12\tau(X\mathsf DX)={}&
-\alpha U^2+\frac{\alpha}{4}\mathcal D^2
+\pi ZW^2+\pi\delta ZWV-\pi^2ZV^2\\
&+3\alpha UW+\pi TUV+aM\mathcal DW
+a\pi(\mathscr L+T+\delta Z)\mathcal DV.
\end{aligned}
\tag{8}
$$

所以 (7) 是完整原二次式，不是只保一阶必要式。

在 $w$，$(U,\mathcal D,W,V)=(g_0,0,0,0)$。原二次式沿 $q_C,q_D$ 的两个偏导为

$$
\frac{g_0c}{2}(\alpha+dT),\qquad
\frac{g_0d}{2}(\alpha-cT).
\tag{9}
$$

这两个偏导的和恰为 $g_0\alpha/2$，是完整原商环中的单位。因此 $p_*$ 是原二次曲面的光滑点；这一步不需 $T$ 单位，亦不以几何非零替代普通单位证书。

## 4. 原像恰一重：排除第二原像

已证物理三阶接触给

$$
\operatorname{ord}_w\mathcal D=3,\qquad
\operatorname{ord}_wV=1.
\tag{10}
$$

由于 $U(w)=g_0\ne0$，$V/U$ 的一阶项非零，活动五次映射在 $w$ 浸入。

若另一个点 $z\ne w$ 映到同一 $p_*=[1:1:0:0]$，则

$$
q_A(z)=q_B(z)\ne0,\qquad q_C(z)=q_D(z)=0.
$$

令 $X=(q_A(z),q_B(z),0,0)$。因权为 $(a,-a,c,d)$，$\tau X=\tau X^3=0$，故原
$P(X)=\tfrac12\tau((X-\tau X)^3)=0$。
完整原最高恒等

$$
P(q(z))+R(z)^3=0
$$

便给 $R(z)=0$。此 $z$ 不能是 $A,B$，因为原邻边非零；也不能是 $C,D$，因为 $G_{CD}$ 为单位。

于是 $\{w,z,C\}$ 与 $\{w,z,D\}$ 是两个不同的原三点全等向支撑，而且共享 $w,z$。这与
[完整长度三全等向分类](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)
矛盾：所有三点支撑恰是

$$
P_+(t)=t^3-5t^2+\frac{32}{5}t-\frac85,\quad
P_-(t)=t^3+27t^2+\frac{864}{5}t+\frac{864}{5}
\tag{11}
$$

之一的全部根。两个根集不相交。为明确最后一点，$5P_+$ 模 $3$ 为
$2t^3+2t^2+2t+1$，在 $0,1,2$ 的值分别为 $1,1,2$，所以该三次在 $\mathbb Q$ 上不可约；它不等于 $P_-$，因此两多项式互素。同一三根集也不可能在固定两个根后有两个不同第三根。既刊分类已经保全无穷远及合流例外。

所以在每个几何剩余域上，$p_*$ 只有一个原像 $w$。非恒定的射影曲线映射是有限映射，第 2 节已证它双有理；源 $\mathbb P^1$ 正规，故它是像曲线的正规化。又 $V/U$ 在唯一原像的一阶系数非零，其像生成正规化局部环的极大理想；在完成局部环中逆代入该参数给全体幂级数。因此该像点的完成局部环正规，$p_*$ 是几何像曲线的光滑点，纤维长度为一且无第二分支。下一节另外给出在完整原参数商环中的基点除法，不从此几何光滑性推断像族平坦。

## 5. 三个真实四次式，无新增逆头

从 $p_*$ 投影可取三个坐标
$\mathcal D,q_C,q_D$，等价于 $\mathcal D,W,V$。
原方程已在完整商环中给 $\mathcal D(w)=q_C(w)=q_D(w)=0$。在任一标准坐标图，将在 $w$ 消失的一次式 $\ell_w$ 写为首一式；一次多项式的普通除法表明这三个二元五次式都被 $\ell_w$ 整除，无须取根式或求 gcd。由原三阶接触来源，$V=\ell_w V_4$ 且 $V_4(w)$ 为原单位。因此在 $w$ 附近，完整基点理想准确为 $(\ell_w)$，没有沿参数方向隐藏的额外厚度。令

$$
D_4=\mathcal D/\ell_w,\qquad
W_4=W/\ell_w,\qquad V_4=V/\ell_w
\tag{12}
$$

是三个真实二元四次式。在 $w$ 上，$V_4(w)$ 的原单位保证无公共零点；在 $w$ 之外，第 4 节在每个几何剩余域上排除了全部公共零点。原参数图及其射影直线都是有限型方案，若三式的公共零子方案非空，便有这样的几何点。因此其公共零子方案为空，三式在完整原商环上无公共基点，包括幂零厚度。不同标准坐标图之间只改变旧单位帧，这一结论与坐标无关；没有假设像曲线族平坦。

(7) 关于 $U$ 线性。其线性系数为

$$
L_{\rm proj}
=a(\mathscr K+\pi Z)\mathcal D+\frac\alpha2W+\frac{\pi T}{2}V.
\tag{13}
$$

这个系数不是零线性式，因为 $\alpha$ 为单位；它也不能沿整条非退化五次像恒零。故在它的开图，由原 $N=0$ 唯一恢复 $U$。这只用于证明投影在曲线上双有理，**不将 $L_{\rm proj}$ 付为全局单位**。其整零面和 (7) 的原关系全部保留。

三四次式的像不在直线中，否则原三个线性无关极式 $\mathcal D,q_C,q_D$ 线性相关。拉回线束为 $\mathcal O(4)$，映射又双有理，故像准确是一条有理平面四次曲线。秩三原二次锥面也包含在这个证明中，不需要先付秩四。

原 $H$ 恒等在 $w$ 的一次项，由 (7) 和 (10)，给

$$
\alpha W'(w)+\pi T V'(w)=0.
\tag{14}
$$

引用完整原 $T=0$ 排除后，$T$ 为单位，而 $V'(w)\ne0$，故

$$
\operatorname{ord}_w W=1,\qquad
[D_4:W_4:V_4](w)=[0:-\pi T/\alpha:1].
\tag{15}
$$

所有导数可在 $w$ 的任意齐次局部参数和局部帧中理解；零阶项为零保证阶数和 (14) 的比例不依赖帧，包含 $w=\infty$。

## 6. 二阶原条件及未付头零

设局部坐标函数

$$
\omega=W/U,\qquad \upsilon=V/U.
$$

$U(w)$、$\upsilon'(w)$ 已付非零。令

$$
C_2=\pi^2T^2+\pi^2\delta ZT
-\pi\alpha(\alpha+\delta T+nZ).
\tag{16}
$$

原 (7) 的二阶展开精确给

$$
\omega=-\frac{\pi T}{\alpha}\upsilon
+\frac{C_2}{\alpha^2}\upsilon^2+O(\upsilon^3).
\tag{17}
$$

下面给普通身份，避免把局部参数变化当作新原偏导。写
$N=N_0+\mathcal D F_D$，其中 $N_0$ 是 (7) 令 $\mathcal D=0$ 的完整式，$F_D$ 是 (7) 其余项的普通商。则

$$
\begin{aligned}
&\alpha^2UW+\alpha\pi TUV-C_2V^2\\
&\qquad=2\alpha N-2\alpha\mathcal D F_D
+(\alpha W+\pi TV)
(\alpha W-\pi(T+\delta Z)V).
\end{aligned}
\tag{18}
$$

原 $N=0$，$\mathcal D$ 三重，且由 (14)
$\alpha W+\pi TV$ 至少二重，另一个线性因子至少一重。因此 (18) 的左端至少三重，正是 (17)。整个来源只用原 $H$ 和已证接触，不是对非原自由参数取偏导。

在投影四次的局部仿射坐标
$\mathcal D/V$、$W/V$ 中，前者在 $w$ 恰二重；后者为

$$
\frac WV=-\frac{\pi T}{\alpha}
+\frac{C_2}{\alpha^2}\upsilon+O(\upsilon^2).
$$

若 $C_2\ne0$，这个归一化分支浸入，直线 $D_4=0$ 与之二重接触。若 $C_2=0$，投影映射在 $w$ 的微分为零；更高接触、奇点及可能的其他原像均须保留。本篇不支付 $C_2$，不以一般位置删除这个条件面。

## 7. 新增内容和保留范围

本篇确实将原五次物理模型降到一个有准确基点除法、普通恢复关系和一二阶原标签的平面四次模型。没有重做有限域或 Gröbner 计算，也没有使用任意非物理 Gram 变形。

四个活动节点的所有普通偏导、原四 mean 和完整十一 $H$/十六最高系数仍须同时满足。特别 (12) 只是原几何重建，不能独立替代完整原临界理想；(13)、(16) 的未付零面也不删除。本篇不宣称 R150 或 ISP 完成。

本篇纯证明，无数学程序执行、无旧目标重放、无冻结尾续算。
