# R150：整 Gν 图六个一次首项全零时的固定二次代数、原单位与常数理想平方

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：纯代数证明，没有执行数学源。** 本篇处理已刊完整 Gν 模型中六个一次首项同时为零的整个条件子图。它给出固定二次代数及全部幂零厚度，不把这个代数当作域，不选择一个根，也不宣布常数条件已经矛盾。

在仅有十八个纯权单位、九个原条件及六个首项条件的较大模型中，原二矩已经给出 $\mu$ 的逆；原三矩进一步给出 $\xi_0$ 的逆。这两项都是本条件模型内的显式来源。当前完整物理 f0 图原已付 $\mu,\sigma$ 单位，故本文不把 $\xi_0=\sigma/\mu$ 非零重新登记为一般物理图的新结论。

## 1. 原模型和完整六行

使用[整 Gν 图的四个完整 singleton N/P 与十二列原模型](R150-appendix-unit211-W-b0-f-zero-entire-Gnu-zero-four-complete-singleton-NP-and-twelve-column-original-model.md)，原正文对象 0e577f618d6084b79df45f8b1ab647a18cf008f4。本文只使用其中已经明确给出的普通原身份与首一除法，不再生成或检查任何执行目标。

系数域为 $\mathbf k=\mathbb Q$ 或 $\mathbb F_{1009}$。纯权环 $\mathcal A$ 由同一个 W 权图定义：
$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
\ell=\frac{u((k+2)^2-2ek)}{kV_b},
$$
$$
m=u-\ell,\quad\delta=1-Q,\quad
M=\delta\ell^2-m^2=2u\ell-\ell^2Q-u^2,\quad
bc=\frac{M}{4\delta},
$$
$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
\kappa=\frac{uQ\ell}{A_*},
$$
$$
P=(2-3u)V_2-Qu+2u^3,\qquad \Phi=T_0+4u-4+Q.
$$
只反演同一清单中的十八个纯权元素：
$$
u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P.
\tag{1}
$$
下文所有有理常数在两个系数域中均可逆。

仍取
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
w=\lambda-1-T,\quad
S=\frac{(1-u)T_0-\lambda P}{Q},
$$
$$
P_{\rm err}=3\{P(T+\ell)+T_0S+bc\Phi t\},\qquad
G_\nu=M\sigma-u\mu(\kappa-\ell),\qquad
\xi_0=\frac{u(\kappa-\ell)}M .
\tag{2}
$$
九个原条件按原稿固定为
$$
G_\nu,\ P_{\rm err},\ E_2,\ E_{3,c},\ NV,\
F_{Ne},F_{No},F_{Pe},F_{Po}.
\tag{3}
$$
这里四个 $F$ 是完整 singleton N/P 误差的偶、奇系数；它们的真实 Gram、谱目标和普通差商均沿用原稿 (17)–(30)。其它物理条件仍须保留，(3) 没有被宣称为原问题的充分系统。

为固定符号，置
$$
\chi=M\xi_0^2+\kappa^2,\qquad
\beta=\frac15-\frac{2\chi}{5\ell},\qquad
q(\nu)=\nu^2+\frac45\nu+\beta,
$$
$$
K_*=\frac{\kappa^3+3\kappa M\xi_0^2+2mM\xi_0^3}{\ell^2},
\quad
A_3=\frac72\beta-\frac{11}{25},\quad
B_3=K_*-\frac12+\frac{16}{5}\beta.
\tag{4}
$$
六条同根一次式记为
$$
L_i=A_i+B_i\nu,\qquad 0\leq i\leq5,
\tag{5}
$$
其中
$$
(A_0,B_0)=(n_0,n_1),\qquad
(A_1,B_1)=(B_3,A_3),
$$
其余四行依次是 $Ne,No,Pe,Po$。具体地，若原稿的完整缩放原值在 $\xi=\xi_0$ 后为
$$
c_{F,3}\nu^3+c_{F,2}\nu^2+c_{F,1}\nu+c_{F,0},
$$
则固定首一短除给
$$
A_F=c_{F,0}-\beta c_{F,2}+\frac45\beta c_{F,3},
$$
$$
B_F=c_{F,1}-\frac45c_{F,2}
       +\left(\frac{16}{25}-\beta\right)c_{F,3}.
\tag{6}
$$
$n_0,n_1$ 是原稿 (12) 的完整 NV 系数。所有 $A_i,B_i$ 都在 $\mathcal A$ 内，任何降次或零系数都保留。

原稿的普通回返包括
$$
\mu^2q=-\frac25E_2+
 \frac{2(\sigma+\mu\xi_0)}{5\ell}G_\nu,
\tag{7}
$$
以及 $\mu^3L_1$ 回原二、三矩的身份、$\mu^3L_0$ 回完整 NV 的身份、四个 $\mu^3L_F$ 回完整 N/P 的身份。后四者所用的 $\xi$ 差商总次至多2，首一商的 $\nu$ 次数至多1，所以清去所显示的 $\mu$ 幂后都是普通原多项式身份。

定义六个首项的理想
$$
\mathfrak h=(B_0,B_1,\ldots,B_5)\subseteq\mathcal A .
\tag{8}
$$
本文研究的是加上整个 $\mathfrak h$ 的子图；特别包括 $A_3=B_1=0$，没有只取其中一个首项补图。

## 2. 固定二次和普通 mu 单位来源

由 (4) 有未作任何商的恒等式
$$
\beta=\frac{22}{175}+\frac27A_3,\qquad
\frac{\chi}{\ell}=\frac{13}{70}-\frac57A_3,
$$
$$
K_*=\frac{171}{1750}+B_3-\frac{32}{35}A_3.
\tag{9}
$$
因此六头零且六原值成立时，
$$
\beta=\frac{22}{175},\qquad
\frac{\chi}{\ell}=\frac{13}{70},\qquad
K_*=\frac{171}{1750}.
\tag{10}
$$

更直接的普通原身份是
$$
\boxed{
22\mu^2+140\mu+175
=-70E_2+\frac{70(\sigma+\mu\xi_0)}{\ell}G_\nu
 -50\mu^2A_3.}
\tag{11}
$$
证明只需把 (7) 乘175，再使用
$175\beta=22+50A_3$。两边展开后均是 $\mathcal A[\mu,\sigma,t]$ 中的普通多项式，因此不要求先反演 $\mu$。

把 (11) 除以175并移项，得到完整单位来源
$$
\boxed{
1=-\frac{\mu(22\mu+140)}{175}
-\frac25E_2
+\frac{2(\sigma+\mu\xi_0)}{5\ell}G_\nu
-\frac27\mu^2A_3.}
\tag{12}
$$
在原条件 $E_2=G_\nu=0$ 和首项条件 $A_3=0$ 的商中，
$$
\mu^{-1}=-\frac{22\mu+140}{175}.
\tag{13}
$$
所以在本条件子图内，倒数参数 $\nu$ 可以由普通原式直接引入。这里不需要先引用完整物理图的 $\mu$ 单位，也没有使用 $\sigma$、$D$ 或 $t$ 的单位。

以 $\mu=2\lambda-3$ 改写 (11)，同一个普通原身份左端是
$$
88\lambda^2+16\lambda-47.
\tag{14}
$$
这只是本六头零子图上的必要固定二次，不是对一般 W 权图另行施加一个常数谱限制。

## 3. 完整二次代数，不选择根

置
$$
z=35\nu+14.
$$
由 (4) 逐项展开得普遍身份
$$
\boxed{z^2-42=1225q-350A_3.}
\tag{15}
$$
因此在 $\mathcal A/\mathfrak h$ 上，首一二次环境与
$$
(\mathcal A/\mathfrak h)[z]/(z^2-42)
\tag{16}
$$
完全同构。没有做数值选根或通过一个嵌入替代整个代数。

明确地，令
$$
\widehat\mu=-\frac{175\nu+140}{22}
           =-\frac{5(z+14)}{22}.
$$
则在未施加 $q$、$A_3$ 前就有
$$
\boxed{\nu\widehat\mu
=1+\frac{25}{11}A_3-\frac{175}{22}q.}
\tag{17}
$$
故 (16) 中 $\nu$ 已可逆，$\widehat\mu$ 正是其逆。与 (13) 的普通原恢复相接，得到双向公式
$$
\boxed{
\nu=\frac{z-14}{35},\qquad
\mu=-\frac{5(z+14)}{22},\qquad
\lambda=-\frac{5z+4}{44}.}
\tag{18}
$$
所以在这个条件子图中，后加 $\nu^{-1}$ 的局部化不改变代数。

因为42以及2在系数域内可逆，$z$ 与 $2z$ 在 (16) 中可逆。于是 $z^2-42$ 给出秩2的有限 étale 代数。这里的系数环仍可带幂零元；“étale”只说明二次方向没有额外重根，不消去纯权基的任何厚度。即使常数二次在某系数域分裂，也始终保留完整两个分量，不能把 (16) 改写成选定的一次商。

## 4. 较大九条件模型中的 xi 单位

定义纯权多项式表达
$$
V_h=\frac{M}{u\ell^2}
 \left[\kappa^2+u(3\kappa-\ell)\xi_0
       +2um\xi_0^2\right].
\tag{19}
$$
分母仅来自 (1)。利用
$\kappa-\ell=M\xi_0/u$，直接因式分解给
$$
\frac{\chi}{\ell}-\ell
=\frac{M\xi_0}{u\ell}
  (\kappa+\ell+u\xi_0),
$$
$$
K_*-\ell
=\frac{M\xi_0}{u\ell^2}
 [\kappa^2+\kappa\ell+\ell^2
       +3u\kappa\xi_0+2um\xi_0^2].
\tag{20}
$$
两式相减，再用 (9)，得准确普遍身份
$$
\boxed{
\xi_0V_h
=K_*-\frac{\chi}{\ell}
=B_3-\frac15A_3-\frac{11}{125}
=L_1-A_3\left(\nu+\frac15\right)-\frac{11}{125}.}
\tag{21}
$$
其中 $11/125=77/875$，不是一个待付权因子。

因此仅用本模型的 $L_1=0$ 和 $A_3=0$，就有
$$
\boxed{\xi_0^{-1}=-\frac{125}{11}V_h,\qquad
(\kappa-\ell)^{-1}=-\frac{125u}{11M}V_h.}
\tag{22}
$$
这些单位在较大的九原条件加头零模型中成立，没有调用 $\sigma$ 的非零假设。若要在原变量中保留来源，将 (21) 乘 $\mu^3$，再把 $\mu^3L_1$ 替换为原稿 (16) 的完整二、三矩普通组合即可；$\mu$ 的逆已由 (12) 直接给出。所有系数仍只有旧纯权分母。

当前物理 f0 图本来已有 $\sigma/\mu$ 单位，故 (22) 只登记新的条件模型来源和较大模型范围，不重复宣告一般物理图的新单位，也不据此删除尚未证明为空的六头零子图。

## 5. 九原商的精确常数基与两元代数

令
$$
R=\mathcal A/\mathfrak h,\qquad
\mathfrak c=(\overline A_0,\overline A_1,\ldots,
 \overline A_5)\subseteq R,\qquad
S=R/\mathfrak c.
\tag{23}
$$
这里 $\overline A_1=\overline B_3$。所有常数值条件都保留；没有把 $\mathfrak c$ 的 radical 代替原理想。

考虑只反演 (1) 的普通原代数
$$
\mathcal V=
\mathcal A[\mu,\sigma,t]\big/
\bigl(\mathfrak h,G_\nu,P_{\rm err},E_2,E_{3,c},NV,
F_{Ne},F_{No},F_{Pe},F_{Po}\bigr).
\tag{24}
$$
按顺序：

1. (12) 在 $\mathcal V$ 内给出 $\mu$ 的逆。
2. $G_\nu$ 用旧单位 $M$ 双向恢复 $\sigma=\mu\xi_0$。
3. $P_{\rm err}$ 用旧单位 $3bc\Phi$ 双向恢复 $t=t_P$。
4. 原稿 (14)、(16)、(29)、(30) 将原二、三矩、完整 NV 与四个完整 N/P 同时换成 $q,L_0,\ldots,L_5$。
5. 在 $\mathfrak h=0$ 后，每个 $L_i$ 恰为同一个常数 $\overline A_i$。
6. (15)、(17) 完成固定二次换元，且不再需要倒数局部化。

每一步都有反向普通来源，因而得到带全部厚度的代数同构
$$
\boxed{\mathcal V\simeq S[z]/(z^2-42)
       \simeq S\otimes_{\mathbf k}\mathbf k[z]/(z^2-42).}
\tag{25}
$$
在纯权常数商 $S$ 上，它有真自由基 $1,z$。这不表示它在原 $\mathcal A$ 上自由，也不表示未知的 $\mathfrak c$ 已为单位理想。

对固定的、与所有常数条件相容的代数闭域权点，(25) 的二次纤维长恰为2，并有两个不同的倒数参数值。额外的原物理方程或其单位局部化可能进一步删掉分量；本文没有把这个长度写成完整原问题的点数，也没有把 $\rho$ 或原尺度坐标混入这里的规范核心计数。

## 6. 完整十二列的 Fitting 理想恰是常数理想的平方

原稿的完整 $2\times12$ 呈示是
$$
\mathcal M=
\bigl[(A_i,B_i)^{\mathsf T},
(-\beta B_i,A_i-\tfrac45B_i)^{\mathsf T}\bigr]_{i=0}^5.
\tag{26}
$$
先作系数基变换 $\mathcal A\to R$，六个 $B_i$ 全为零，故矩阵逐列成为
$$
\mathcal M_R=
\bigl[(\overline A_i,0)^{\mathsf T},
(0,\overline A_i)^{\mathsf T}\bigr]_{i=0}^5.
\tag{27}
$$
于是其列模恰为 $\mathfrak cR^2$，而非只被某个较小子式理想包含：
$$
\operatorname{coker}\mathcal M_R\simeq(R/\mathfrak c)^2.
\tag{28}
$$
从而
$$
\boxed{
\operatorname{Ann}_R(\operatorname{coker}\mathcal M_R)=\mathfrak c,\qquad
\operatorname{Fitt}_{0,R}(\operatorname{coker}\mathcal M_R)=\mathfrak c^2.}
\tag{29}
$$
第二个等号也可直接逐个子式证明：非零二阶子式正是
$\pm\overline A_i\overline A_j$，包括 $i=j$ 的平方；全部这些乘积都实际出现。它们生成 $\mathfrak c^2$。

因此在六头零图上，一般的
$\operatorname{Ann}^2\subseteq\operatorname{Fitt}_0\subseteq\operatorname{Ann}$
在左侧达到等号，但不能把 Fitting 理想与 annihilator 本身混同。两者有相同集合支撑，不一定有相同方案结构。

(29) 针对完整十二列及其在 $R$ 上的呈示。它没有声称只选部分新增 N/P 子式也生成 $\mathfrak c^2$，更没有把尚未执行或尚未返回的规范化目标当作这个理想的完整生成系。

## 7. 本篇已经完成与尚未关闭的部分

本篇给出了整个六头零条件子图的普通 mu 单位身份、固定二次换元、xi 单位的较大模型来源，以及九原值商和完整十二列的精确代数结构。所有等式在同一个纯权环内成立，保留未知常数理想 $\mathfrak c$、其全部非约化厚度和二次代数的全部分量。

本文没有证明 $\mathfrak c=R$，也没有宣布整 Gν 图或六头零图为空。没有对权多项式作 gcd、因式分解、结果式、矩阵消元或任何数学运行；没有恢复旧 C37/H48/W71、Hmix 或同Q冻结目标。另行冻结的新 Gν 源与输入保持原字节、原预算和唯一首次执行边界。
