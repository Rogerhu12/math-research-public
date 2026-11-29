# 整 H_N 零支：两个独立首一二次与完整原四元模型

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学运行或新执行输入。** 本篇在当前物理 W/b0/f0 图的整个 $H_N=0$ 支上，构造两个独立的首一二次环境。旧真均值控制 $\lambda^2$，新增完整 N/P 原身份控制 $\eta^2$；环境有真自由基 $1,\lambda,\eta,\lambda\eta$。三均值、二三矩、N1、NV 和四个完整 N/P 均在同一点运输，保留十一条真余式及其全部四十四个模列。

这个自由性只指未作几何单位局部化的环境。全部原物理单位的像仍须保留，局部化后的原商不被冒称为全权有限自由。$H_N$ 自身不反演，二次的重根不删除，CNP/C7 在该支的相关性也不代替完整 N/P。

## 1. 原模型与新增条件

采用已刊[完整 N/P 的两个 σ 头覆盖及 CNP/C7 剩余头](R150-appendix-unit211-W-b0-f-zero-complete-NP-two-sigma-heads-original-cover-and-CNP-C7-exceptional-head.md)，原文对象 17b3a0c7f02f004f60804476242250f56c0e5d07，及[新 C7/CNP 十原模型](R150-appendix-unit211-W-b0-f-zero-new-C7-CNP-same-lambda-four-scalars-and-ten-original-model.md)的同一个正确权图。

系数域是 $\mathbb Q$ 或 $\mathbb F_{1009}$。$\mathcal A$ 只反演原十八个纯权单位：
$$
u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,\,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P.
\tag{1}
$$
其中
$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
\delta=1-Q,\quad
\ell=\frac{u((k+2)^2-2ek)}{kV_b},
$$
$$
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
\quad V_2=2u-\ell Q,\quad T_0=V_2-2u^2,
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
\kappa=uQ\ell/A_*,\quad
P=(2-3u)V_2-Qu+2u^3,\quad
\Phi=T_0+4u-4+Q.
$$
仍令
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad w=\lambda-1-T,\quad
S=\frac{(1-u)T_0-\lambda P}{Q},
$$
$$
P_{\rm err}=3[P(T+\ell)+T_0S+bc\Phi t],\qquad
t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi}.
\tag{2}
$$

取当前原物理图已付几何单位的乘法集 $\mathscr U$。至少保持证明所用的
$\lambda,D$，以及原图原有的 $\mu,T,t,\sigma$ 和其它已付原元素；
若某元素未在原图支付，本文不自行把它添进 $\mathscr U$。
所有这些元素以后都按同一点的实际像运输。这里
$$
D=\ell(2\lambda^2-2\lambda+1)-T^2.
$$
$\lambda,D$ 的单位来源见前引头覆盖稿所列的完整原排除。
由 $E_2=(M\sigma^2-D)/\ell$，在原二矩商中
$\sigma^{-1}=M\sigma/D$；故在这个商中把 $\sigma$ 加入单位集不改变模型。

原谱定义
$$
a_0=\frac{T+\ell}{\ell},\quad \gamma=\frac m\ell,\quad
\alpha=a_0+\gamma\sigma
$$
及完整四误差 $F_{Ne},F_{No},F_{Pe},F_{Po}$ 采用同一 $\rho^2=\delta$ 代数。
它们没有被四个各自选根的 norm 取代。

固定保留十一条原式
$$
\mathbf F=
(E_1,E_{B,e},E_{B,o},E_2,E_{3,c},N_1,NV,
F_{Ne},F_{No},F_{Pe},F_{Po}).
\tag{3}
$$
$E_1$ 是真 dual 交叉式；$N_1$ 是完整原极化 jet，$NV$ 是完整原 N4，
均沿用正确原坐标，不替换为单独平方行。再保留 $P_{\rm err}$。
这是明确的十二条件子系统；任何其它原物理条件可按同一运输追加，
不宣称 (3) 已是整个原问题的充分系统。

本篇额外施加
$$
H_N=2mN_e+\frac{m^2-3\delta\ell^2}{\ell}N_o
=3\ell B_e+mB_o=0.
\tag{4}
$$
$N_e,N_o$ 为裸完整 N 值，$B_e,B_o$ 定义见前引覆盖稿。
这个条件不等于倒数模型的 $G_\nu=0$，本文没有施加后者。

## 2. 旧真均值的必要首一 λ 二次

旧均值关系只在本篇用作已经证明的必要系数定义。为明确其普通来源，
令 $\theta=u-\ell Q$，旧三均值二次头矩阵为
$$
H_B=
\begin{pmatrix}
-2V_2/M&\theta/\delta&0\\
-2(\theta^2+\delta u^2)/M^2&-1&\ell/2\\
4\theta u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix},
\qquad \det H_B=-Q/\delta^2.
\tag{5}
$$
它属于纯权环，头行列式是旧单位。定义已刊纯权行
$$
(\Gamma_1,\Gamma_2,\Gamma_3)
=\left(\frac QP\right)^2
(1,-2bc,(bc)^2)\frac{\operatorname{adj}H_B}{-Q/\delta^2}.
$$
对三真均值作同一点 $t=t_P$ 恢复，得到
$$
q_\lambda(\lambda)
=\sum_{i=1}^3\Gamma_iE_i(\lambda,t_P)
=\lambda^2+a\lambda+b,\qquad a,b\in\mathcal A.
\tag{6}
$$
这里 $(E_i)=(E_1,E_{B,e},E_{B,o})$；这些均值不含 $\sigma$。
本篇不运行或重新计算旧头目标。

令普通差商
$$
E_i(\lambda,t)-E_i(\lambda,t_P)
=(t-t_P)D_tE_i.
$$
于是完整原标签为
$$
\boxed{
q_\lambda=
\sum_i\Gamma_iE_i
-\frac{\sum_i\Gamma_iD_tE_i}{3bc\Phi}P_{\rm err}.}
\tag{7}
$$
(7) 没有除 $t-t_P$，没有新增几何头；全部分母只来自 (1)。
$q_\lambda$ 只含 $\lambda$ 和纯权系数，与随后引入的 $\eta$ 独立。

## 3. 新首一 η 二次及 σ 的普通恢复

前引覆盖稿给出完整原身份
$$
H_N-2mF_{Ne}
-\frac{m^2-3\delta\ell^2}{\ell}F_{No}
=4\lambda Pm(a_0^2+c a_0\sigma+4\delta\sigma^2),
$$
$$
c=\frac m\ell+\frac{3\ell\delta}{m}.
\tag{8}
$$
在 $H_N=0$ 的当前原商中，已证明 $a_0$ 是单位。
置 $\eta=a_0/\sigma$，得到
$$
q_\eta=\eta^2+c\eta+4\delta=0.
\tag{9}
$$
其全部系数只在 $\mathcal A$ 中；未反演 $c$ 或新判别式。
定义普通一次多项式
$$
\iota(\eta)=-\frac{\eta+c}{4\delta}.
$$
在未施加二次关系前就有
$$
\boxed{\eta\iota=1-\frac{q_\eta}{4\delta}.}
\tag{10}
$$
故首一二次环境内 $\eta$ 自动为单位，逆为 $\iota$。
定义恢复像
$$
\boxed{
\sigma^\circ=a_0(\lambda)\iota(\eta),\qquad
t^\circ=t_P(\lambda).}
\tag{11}
$$
它们都是 $\mathcal A[\lambda,\eta]$ 中的普通多项式；没有用 $a_0^{-1}$。
$a_0$ 与 $t_P$ 均对 $\lambda$ 仿射，$\sigma^\circ$ 对每个变量各至多一次。

更强的是
$$
1+c\iota+4\delta\iota^2=\frac{q_\eta}{4\delta}.
$$
将 (8) 直接代入 (11)，得到准确未降次身份
$$
\boxed{
H_N^\circ
=2mF_{Ne}^\circ+
 \frac{m^2-3\delta\ell^2}{\ell}F_{No}^\circ
+\frac{\lambda Pm a_0^2}{\delta}q_\eta.}
\tag{12}
$$
上标 $\circ$ 表示同一点 $t=t_P,\sigma=\sigma^\circ$。
因此新模型内保留完整两 N 误差后，$H_N$ 条件确由 $q_\eta$ 支付；
不是把一个必要二次误当作原条件的充分替代。

## 4. 两个独立二次给真自由四元环境

定义
$$
\mathcal B=
\mathcal A[\lambda,\eta]/(q_\lambda(\lambda),q_\eta(\eta)).
\tag{13}
$$
两个二次均首一，而且每个都只含自己的变量及纯权系数。因此
$$
\mathcal B\simeq
\mathcal A[\lambda]/q_\lambda
\otimes_{\mathcal A}
\mathcal A[\eta]/q_\eta
$$
为真自由秩4，固定基
$$
\mathcal E=(1,\lambda,\eta,\lambda\eta).
\tag{14}
$$
这个结论在任意纯权基环上成立；不要求基环为域或约化，
也不要求任何判别式为单位。

相对于 (14)，两个真实乘法矩阵逐列为
$$
M_\lambda=
\begin{pmatrix}
0&-b&0&0\\
1&-a&0&0\\
0&0&0&-b\\
0&0&1&-a
\end{pmatrix},
\qquad
M_\eta=
\begin{pmatrix}
0&0&-4\delta&0\\
0&0&0&-4\delta\\
1&0&-c&0\\
0&1&0&-c
\end{pmatrix}.
\tag{15}
$$
它们满足各自二次且互相交换，这是张量分解的普通恒等式，
不靠某个试点的秩或假定余式合流。

新二次的判别式
$$
c^2-16\delta
=-\frac{M(m^2-9\delta\ell^2)}{m^2\ell^2}
\tag{16}
$$
含有尚未支付的 $m^2-9\delta\ell^2$。该整零面及其二重根全部保留。
旧 $q_\lambda$ 的所有降判别式情形也保留。
本文不将 (13) 当作某个四次域，更不选择其中一个根或嵌入。

## 5. 十一真余式与全部四十四列

对 (3) 的每个 $F$，先作真正同点代入
$$
F^\circ=F(\lambda,\sigma^\circ,t_P)\in\mathcal A[\lambda,\eta].
$$
规定先按首一 $q_\lambda$ 除 $\lambda$、再按首一 $q_\eta$ 除 $\eta$。
因为两式独立，这给普通完整等式
$$
\boxed{
F^\circ=Q_{\lambda,F}q_\lambda+
 Q_{\eta,F}q_\eta+r_F,\qquad
r_F=r_{00}+r_{10}\lambda+r_{01}\eta+r_{11}\lambda\eta.}
\tag{17}
$$
商和余式都在原纯权系数环内；没有为降次反演新的首项。

令 $\mathfrak J$ 为 $\mathcal B$ 中由全部十一条 $r_F$ 生成的理想。
它作为 $\mathcal A$ 模的完整来源是
$$
\boxed{
\{r_F,\lambda r_F,\eta r_F,\lambda\eta r_F:
F\in\mathbf F\}.}
\tag{18}
$$
共四十四列，每列按 (17) 的同一二次关系取全部四坐标。
其完整性来自 (14) 真生成整个代数，而不是只选一组有希望非零的子式。
由此有准确模呈示
$$
\mathcal A^{44}\longrightarrow\mathcal A^4
\longrightarrow\mathcal B/\mathfrak J\longrightarrow0.
\tag{19}
$$
这不宣称商仍自由，也不把必要 Fitting 子式的理想等同于 annihilator。

这里特别保留两个 P 原误差和两个 N 原误差。
在 $H_N=0$，CNP 与 C7 的相依只说明那两个投影不再独立，
不能代替 (18) 中四条完整 N/P 余式。

## 6. 所有余式回到原变量的普通标签

为避免把代入当作不带来源的替换，先在普通图环
$\mathcal A[\lambda,\sigma,t,\eta]$ 中置
$$
g=\eta\sigma-a_0.
$$
从 (10) 得
$$
\boxed{\sigma-\sigma^\circ
=\iota g+\frac{\sigma}{4\delta}q_\eta.}
\tag{20}
$$

对任意原 $F$ 定义普通幂差商
$$
F(\lambda,\sigma,t)-F(\lambda,\sigma,t_P)
=(t-t_P)D_tF,
$$
$$
F(\lambda,\sigma,t_P)-F(\lambda,\sigma^\circ,t_P)
=(\sigma-\sigma^\circ)D_\sigma F.
$$
于是
$$
\boxed{
F=F^\circ+\frac{D_tF}{3bc\Phi}P_{\rm err}
+\iota D_\sigma F\,g
+\frac{\sigma D_\sigma F}{4\delta}q_\eta.}
\tag{21}
$$
结合 (17) 即给每个 $r_F$ 的原 $F$、Pjet、$g$、
$q_\lambda,q_\eta$ 的完整普通标签。
(7) 已把 $q_\lambda$ 回到真均值及 Pjet。

$q_\eta$ 同样有完整原来源。由于
$$
\sigma^2q_\eta
=a_0^2+c a_0\sigma+4\delta\sigma^2
 +g(2a_0+g+c\sigma),
$$
将 (8) 代入并用 $M\sigma^2=D+\ell E_2$，得到
$$
\boxed{
\begin{aligned}
4\lambda PmD\,q_\eta={}&
M\left[H_N-2mF_{Ne}
-\frac{m^2-3\delta\ell^2}{\ell}F_{No}\right]\\
&+4\lambda PmM\,g(2a_0+g+c\sigma)
-4\lambda Pm\ell E_2q_\eta .
\end{aligned}}
\tag{22}
$$
这是普通恒等式。右边最后含 $q_\eta$ 的项只是明确的 $E_2$ 乘子，
不是要除 $1+\ell E_2/D$ 或求某个无穷级数。
左边系数只用当前已付 $\lambda,D$ 和旧纯权单位。

最终不必把图变量 $g$ 当成一个新的物理条件。
直接在原变量中采用普通的局部化代表
$$
\boxed{\eta^\#=\frac{a_0M\sigma}{D}.}
\tag{23}
$$
它满足准确身份
$$
\boxed{g^\#=\eta^\#\sigma-a_0
=\frac{a_0\ell}{D}E_2.}
\tag{24}
$$
把 (23) 代入 (17)、(21)、(22)，再用 (24)，每一条余式和其四个基倍
都返回到
$$
(H_N,P_{\rm err},E_1,E_{B,e},E_{B,o},E_2,E_{3,c},
N_1,NV,F_{Ne},F_{No},F_{Pe},F_{Po})
\tag{25}
$$
的完整同点标签。分母只含旧纯权元素及实际物理单位 $\lambda,D$；
乘有限正幂即可得普通原分子恒等式。
没有反演 $B_e,B_o,H_N,c$、新判别式或其它未知几何头，
也不需要 $\mu^{-1}$。

## 7. 原商的双向同构与单位像

令 $\mathcal V_H$ 是原物理图在十二原条件和 $H_N$ 下的商。
由 $E_2$ 与旧 $D,M$ 单位，$\sigma$ 在 $\mathcal V_H$ 中可逆，
可定义 $\eta=a_0/\sigma$。前引普通身份付 $a_0$ 单位；
(8) 因此给 $q_\eta=0$，而 (7) 给 $q_\lambda=0$。
于是原点确定 (13) 中的同一点。

反向，从 $\mathcal B/\mathfrak J$ 使用 (11) 恢复 $t,\sigma$：
Pjet 自动为零，(17) 给全部十一原式，(12) 给 $H_N=0$。
保留 $D^\circ$ 的单位后，$E_2^\circ=0$ 给
$M(\sigma^\circ)^2=D^\circ$，所以 $\sigma^\circ$ 可逆。
$q_\eta$ 已付 $\eta$ 可逆，故 $a_0=\eta\sigma^\circ$ 也在该商中可逆，
不需凭空追加 $a_0$ 的一般物理单位。

两向参数还明确相接：
$$
\eta=\frac{a_0}{\sigma},\qquad
\sigma=a_0\iota(\eta),\qquad
\eta^\#=\frac{a_0M\sigma}{D}.
$$
在反向商中 $\eta^\#=\eta$，因为
$M a_0^2\iota^2=D$ 和 $\eta\iota=1$。
所以不是只有点集映射，而是保所有幂零厚度的原代数同构
$$
\boxed{
\mathcal V_H\simeq
(\mathcal B/\mathfrak J)_{\mathscr U^\circ}.}
\tag{26}
$$
这里 $\mathscr U^\circ$ 是原单位集的完整同点像，不能省略。
例如
$$
\lambda^\circ=\lambda,\quad
\mu^\circ=2\lambda-3,\quad
T^\circ=\kappa(2\lambda-3),\quad
t^\circ=t_P,\quad
\sigma^\circ=a_0\iota,
$$
$$
D^\circ=\ell(2\lambda^2-2\lambda+1)-\kappa^2(2\lambda-3)^2.
\tag{27}
$$
若原图保留两个 NV 头，其像分别是
$T^\circ+u\sigma^\circ$、
$2T^\circ+2m\sigma^\circ-\ell\mu^\circ$；
其它原已付几何元素也逐字按 (11) 运输，不能用某个未知 norm 代替其单位性。
本文不重新支付这些旧单位，也不扩张它们原来的适用范围。

$\mathcal B$ 在 $\mathcal A$ 上真自由4；
但 (26) 在几何像处的局部化可能改变它作为全权模的有限性，
故不声称 $\mathcal V_H$ 在全 $\mathcal A$ 上仍四生成或自由。
固定允许权点的未局部化环境长度为4，进一步取商及局部化均不增长度。

完整二三矩还将实际规范核心的固定权纤维长收紧到 **至多2**。
这直接使用已刊[五原 σ 消元稿](R150-appendix-unit211-W-b0-f-zero-full-singleton-NP-five-original-sigma-elimination-and-quartic.md) §1 的原定义；不另开计算。
置 $A_2=2\lambda^2-2\lambda+1$，
$B_{3,\mathrm{sp}}$ 为原三矩谱端，
$K=\ell^2B_{3,\mathrm{sp}}+2T^3-3\ell T A_2$。
由
$
E_2=\frac{M\sigma^2-D}{\ell},\qquad
E_{3,c}=\frac{T^3+3TM\sigma^2+2mM\sigma^3}{\ell^2}
-B_{3,\mathrm{sp}}
$
逐项相减，得未约化的普通身份
$
\boxed{\ell^2E_{3,c}-\ell(3T+2m\sigma)E_2
=2mD\sigma-K.}\tag{28}
$
当前 $m,D$ 都已支付，故原商中
$\sigma=K/(2mD)$ 由 $\lambda$ 唯一恢复；
Pjet 给 $t=t_P(\lambda)$，而 $E_2$ 已付 $\sigma$ 单位，
所以 $\eta=a_0/\sigma$ 也唯一恢复。
在任意允许的代数闭固定权纤维上，全部原模型因而是
$\mathbf k[\lambda]/q_\lambda$ 在 $D$ 及所有真实单位像处局部化后的进一步商。
这个二次代数本来长2；有限维代数的局部化只删除不相交的 primary 分量，
取商也不增加长度，故该规范 $(\lambda,t,\sigma,\eta)$ 核心长至多2，
包括全部重根厚度。这个推论不改变 (13) 的自由4环境或 (18) 的完整44列，
也不声称全权局部化仍有限自由。
独立 $\rho$ 二次方向、原尺度坐标和其它规范选择不混入这个计数。

## 8. 完成范围

本篇完成了整 $H_N=0$ 的两个独立首一二次、
真实四元环境、全部十一原余式及四十四列、
每一步的普通原运输，以及保持所有物理单位像的双向模型。

没有实际展开四十四列的系数，没有计算 rank、Fitting 子式、gcd、结果式、
因式或单位目标；没有把模型的存在当作原分支排空。
它不是恢复 Gν 冻结尾，也不是 CNP/C7 首次输入的计算补轮。
任何后续计算仍须另行固定真正新目标、资源和原返回范围；
本篇不启动或预记这样的执行。

