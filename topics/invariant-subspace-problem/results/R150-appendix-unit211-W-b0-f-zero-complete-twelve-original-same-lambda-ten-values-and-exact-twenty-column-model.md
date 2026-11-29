# 完整 f0 N/P 的同 λ 原模型：十个必要原值、首一二次环境与全部二十列

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** 本篇把原 Pjet 和完整二、三矩的一次恢复，与新的 $C_{NP},U_e$ 精确替代合成一个完整同 $\lambda$ 模型。原子系统保留三条真均值、原二三矩、真 N1、完整 NV 和四条完整 singleton N/P，共十二条原条件。

在旧物理 $\lambda,D$ 单位图中，先用 Pjet 恢复同一点 $t$，再用原 $H_+$ 恢复同一点 $\sigma$。剩余十个必要原值均是纯 $\lambda$ 多项式，并有完整普通原来源。旧真均值给首一 $\lambda$ 二次，故这十条余式及其 $\lambda$ 倍给全部二十列的精确模呈示。原几何单位的像单独、完整保留；不把局部化后的物理商冒称为全权自由或全权有限。

$R_6$、weighted N 和 Low-N 型原身份在此仅作为已有定义的代数运输，不计新计算。新增的实质是把完整四 N/P 按已付行列式准确纳入这个共同模型，而不是只取 CNP/C7 两个相关投影，也不是续接其已冻结的联合 gcd 后尾。

## 1. 原环、坐标及十二个原条件

系数域为 $\mathbb Q$ 或 $\mathbb F_{1009}$。$\mathcal A$ 是当前正确 W/b0 原权环，只局部化已付纯权元素，包括
$$
u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,\,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P.
\tag{1}
$$
参数约定为
$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
\ell=\frac{u((k+2)^2-2ek)}{kV_b},\quad
m=u-\ell,\quad\delta=1-Q,
$$
$$
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),\quad
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
\kappa=uQ\ell/A_*,\quad
P=(2-3u)V_2-Qu+2u^3,\quad
\Phi=T_0+4u-4+Q.
\tag{2}
$$
继续保持
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
w=\lambda-1-T,\quad W=T_0/2,\quad
S=\frac{(1-u)T_0-\lambda P}{Q},
$$
$$
V=S+bct,\quad
x=\frac{(u-\ell Q)V-mW}{M},\quad
y=\frac{\ell W-uV}{M},\quad A_1=-2S.
\tag{3}
$$

所有原式都在这个同点、同 Gram 中定义。$E_1$ 始终是真 dual 交叉式，不是单独第 1 行的平方均值。$N_1$ 是完整原极化 jet，$NV$ 是谱方向 $v=(1,w,h_B,h_C)$ 的完整 N4；保留
$$
P_{\rm err}=3L_P,\qquad
L_P=P(T+\ell)+T_0S+bc\Phi t.
\tag{4}
$$
采用已刊[完整 singleton N/P 五原消去稿](R150-appendix-unit211-W-b0-f-zero-full-singleton-NP-five-original-sigma-elimination-and-quartic.md)中的同一方向
$$
a_0=(T+\ell)/\ell,\quad\gamma=m/\ell,\quad
\alpha=a_0+\gamma\sigma,\quad
h_B=\alpha-\rho\sigma,\quad h_C=\alpha+\rho\sigma,\quad
\rho^2=\delta.
$$
不选一个 $\rho$ 根。裸完整值 $N_e,N_o,P_e,P_o$ 不含 $\sigma$，四个完整误差是
$$
\begin{aligned}
F_{Ne}&=N_e-2\lambda P(\alpha^2+\delta\sigma^2),\\
F_{No}&=N_o+4\lambda P\alpha\sigma,\\
F_{Pe}&=P_e-P(\alpha^3+3\alpha\delta\sigma^2),\\
F_{Po}&=P_o+P(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}
\tag{5}
$$
令
$$
A_2=2\lambda^2-2\lambda+1,\quad
B_3=4\lambda^3-6\lambda^2+3\lambda-1,\quad D=\ell A_2-T^2,
$$
$$
E_2=(M\sigma^2-D)/\ell,\qquad
E_{3,c}=(T^3+3TM\sigma^2+2mM\sigma^3)/\ell^2-B_3.
\tag{6}
$$
固定十二条件原理想
$$
\boxed{
I_{12}=(P_{\rm err},E_1,E_{B,e},E_{B,o},E_2,E_{3,c},
N_1,NV,F_{Ne},F_{No},F_{Pe},F_{Po}).}
\tag{7}
$$
这是全部列明条件的精确子系统；若原物理问题还有其它条件，须按下文同一运输继续加入，本文不宣称 (7) 已是整个原问题的充分系统。

旧物理 $\lambda,D$ 单位分别采用已刊[整 λ 正阶排除](R150-appendix-unit211-W-b0-entire-lambda-positive-exclusion-and-original-dZ-1009-unit.md)，blob 929b7bdf583ec518de7d41c96693c97cbfccd39c，及[整 D 正阶排除](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)，blob be7b4ae8ae02db27b26f613bbc27bd3c1d688127。本文的普通身份先不反演它们；双向模型才在其准确物理范围使用。

## 2. 同一个 H+ 及 R6 的普通二三矩来源

令
$$
K=\ell^2B_3+2T^3-3\ell T A_2,\qquad c=2mD.
$$
从 (6) 直接展开得到
$$
\boxed{
H_+=\ell^2E_{3,c}-\ell(3T+2m\sigma)E_2
=c\sigma-K.}
\tag{8}
$$
所有符号固定为这个正 $2mD\sigma$ 的 $H_+$。

定义已知的纯谱多项式
$$
R_6=MK^2-4m^2D^3.
$$
它有普通原身份
$$
\boxed{
R_6=4m^2D^2\ell E_2-M(c\sigma+K)H_+.}
\tag{9}
$$
证明只用 $(c\sigma)^2-K^2=(c\sigma+K)H_+$ 及 $M\sigma^2=D+\ell E_2$。
没有除 $D$、没有把第二矩先约化取根。

在旧 $m,D,\ell$ 单位图，反向为
$$
E_2=\frac{R_6+M(c\sigma+K)H_+}{4m^2D^2\ell},
\qquad
E_{3,c}=\frac{H_++\ell(3T+2m\sigma)E_2}{\ell^2}.
\tag{10}
$$
所以 $(E_2,E_{3,c})=(H_+,R_6)$ 于该图，保留完整重数。

## 3. 两条 σ-free N 原值及精确反向

定义
$$
\boxed{
S_N=\ell N_e+mN_o-2\lambda P(\ell+2T+A_2).}
\tag{11}
$$
由 $\gamma=m/\ell$，
$$
\ell\alpha^2-2m\alpha\sigma+\ell\delta\sigma^2
=\ell a_0^2+\frac{M}{\ell}\sigma^2.
$$
再用
$$
\ell a_0^2+\frac D\ell=\ell+2T+A_2
$$
得到完整普通原身份
$$
\boxed{S_N=\ell F_{Ne}+mF_{No}+2\lambda P E_2.}
\tag{12}
$$
这就是完整 weighted N 的相应原组合，本文不将它重计为新计算。

奇部还有准确线性化
$$
M\ell F_{No}-4\lambda Pm\ell E_2
=M\ell N_o+4\lambda PmD+4\lambda PM(T+\ell)\sigma.
$$
乘 $c=2mD$ 并减去相同 $\sigma$ 头乘 $H_+$，定义
$$
\boxed{
V_{No}=2mD(M\ell N_o+4\lambda PmD)
+4\lambda PM(T+\ell)K.}
\tag{13}
$$
完整原来源为
$$
\boxed{
V_{No}=2mD(M\ell F_{No}-4\lambda Pm\ell E_2)
-4\lambda PM(T+\ell)H_+.}
\tag{14}
$$
$V_{No}$ 不含 $\sigma$，且不反演未知 $T+\ell$。式 (14) 是 Low-N 型普通原关系的准确运输，不续任何旧 Low-N 执行目标。

反向精确为
$$
2mDM\ell F_{No}
=V_{No}+8\lambda Pm^2D\ell E_2
+4\lambda PM(T+\ell)H_+,
$$
$$
\ell F_{Ne}=S_N-mF_{No}-2\lambda P E_2.
\tag{15}
$$
左边系数只有旧单位。因此同时保留二、三矩时，
两条完整 N 误差与 $S_N,V_{No}$ 可以双向交换。

## 4. 两条完整 P 条件的新增精确替代

沿用[完整 N/P 二三矩消去与已付两条件替代](R150-appendix-unit211-W-b0-f-zero-complete-NP-original-second-third-moment-sigma-elimination-and-paid-two-condition-replacement.md)，原正文 blob 92a3e96dcc3b98fbdd121f3084f463263b1da70d。为使本篇的两向完整，重列必要定义：
$$
R_e=\alpha F_{Ne}-\delta\sigma F_{No}-2\lambda F_{Pe}
=A_e+B_e\sigma,
$$
$$
R_o=\alpha F_{No}-\sigma F_{Ne}-2\lambda F_{Po}
=A_o+B_o\sigma,
$$
$$
A_e=a_0N_e-2\lambda P_e,\quad B_e=\gamma N_e-\delta N_o,
\quad
A_o=a_0N_o-2\lambda P_o,\quad B_o=\gamma N_o-N_e.
$$
新的 $\sigma$-free 原值是
$$
\boxed{U_e=2mD R_e-B_eH_+=2mD A_e+B_eK.}
\tag{16}
$$
它的五原来源为
$$
\begin{aligned}
U_e={}&2mD\alpha F_{Ne}-2mD\delta\sigma F_{No}
-4m\lambda D F_{Pe}\\
&-\ell^2B_eE_{3,c}+\ell B_e(3T+2m\sigma)E_2.
\end{aligned}
\tag{17}
$$
另一条使用已刊五原 $\sigma$-free 关系
$$
\begin{aligned}
C_{NP}={}&6\lambda\ell M F_{Pe}+2\lambda mM F_{Po}
+3mMa_0F_{No}\\
&-6\lambda\ell P U_TE_2+8\lambda P\delta\ell^2E_{3,c},
\qquad U_T=(T+\ell)\gamma^2+\delta(T-3\ell).
\end{aligned}
\tag{18}
$$
它确实不含 $\sigma$，完整裸值表达和普通清分母证明见前引原稿。

置
$$
\begin{aligned}
\mathcal C_0={}&M(3\ell\alpha-m\sigma)F_{Ne}
+M(-3\ell\delta\sigma+m\alpha+3ma_0)F_{No}\\
&-6\lambda\ell P U_TE_2+8\lambda P\delta\ell^2E_{3,c}.
\end{aligned}
$$
则
$$
C_{NP}=\mathcal C_0-M(3\ell R_e+mR_o),
$$
$$
2mD R_e=U_e+B_eH_+,
$$
$$
2m^2MD R_o=-2mD C_{NP}-3\ell M U_e
+2mD\mathcal C_0-3\ell M B_eH_+.
\tag{19}
$$
模保留的 $(F_{Ne},F_{No},E_2,E_{3,c})$，变换行列式为 $2m^2MD$。
再用 $2\lambda$ 的旧物理单位解回 $F_{Pe},F_{Po}$，结合 (10)、(15)，得到
$$
\boxed{
(E_2,E_{3,c},F_{Ne},F_{No},F_{Pe},F_{Po})
=(H_+,R_6,S_N,V_{No},C_{NP},U_e).}
\tag{20}
$$
这是当前旧 $\lambda,D$ 单位图中的完整原理想等式。右边绝不是只保两个 scalar：
原二三矩及两条 N 都有相应的完整条件，且反向 (10)、(15)、(19) 每步均明确。

不反演 $H_N=3\ell B_e+mB_o$、$B_e$、$B_o$ 或新首项。
特别是整个 $H_N=0$、共同头零和所有幂零厚度仍在 (20) 内。

## 5. 原 Pjet 的同点运输及完整 NV 的正幂清分母

Pjet 给
$$
t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi},
\qquad
P_{\rm err}=3bc\Phi(t-t_P).
\tag{21}
$$
对任意普通原式 $F$，定义普通幂差商
$$
F(\lambda,t,\sigma)-F(\lambda,t_P,\sigma)=(t-t_P)Q_{t,F}.
$$
所以
$$
F(\lambda,t_P,\sigma)
=F-\frac{Q_{t,F}}{3bc\Phi}P_{\rm err}.
\tag{22}
$$
差商没有反演 $t-t_P$；全部分母仅为旧纯权元素。

三条均值 $E_1,E_{B,e},E_{B,o}$ 和完整 $N_1$ 在 (3) 中都不含 $\sigma$。
对它们直接以 (22) 定义纯 $\lambda$ 值
$$
\overline E_1,\quad\overline E_{B,e},\quad
\overline E_{B,o},\quad\overline N_1.
$$
同样置
$$
\overline S_N=S_N(\lambda,t_P),\quad
\overline V_{No}=V_{No}(\lambda,t_P),\quad
\Pi_C=C_{NP}(\lambda,t_P),\quad
\Pi_e=U_e(\lambda,t_P).
\tag{23}
$$
它们均有各自原身份 (12)、(14)、(17)、(18) 再减去
$Q_{t,F}P_{\rm err}/(3bc\Phi)$ 的完整原来源。

完整 NV 则必须运输同一个 $\sigma$。在 f0 中，N4 对它的输入向量是二次函数：
$d$、Gram 和 $\mathcal D$ 不含 $\sigma$，而 $v=(1,w,h_B,h_C)$ 对 $\sigma$ 仿射。
因此直接保留全部三个系数
$$
NV(\lambda,t_P,\sigma)=n_0(\lambda)+n_1(\lambda)\sigma+n_2(\lambda)\sigma^2.
$$
不需要任何系数为单位。以 $c=2mD$ 定义普通多项式
$$
\boxed{
\overline{NV}=c^2n_0+cK n_1+K^2n_2
=c^2NV(\lambda,t_P,K/c).}
\tag{24}
$$
最右边只是说明同点意义；左边是在 $\mathcal A[\lambda]$ 中的定义，
不反演 $c$。其完整普通来源为
$$
\boxed{
\begin{aligned}
\overline{NV}={}&c^2NV
-\frac{c^2Q_{t,NV}}{3bc\Phi}P_{\rm err}\\
&-H_+\,[c\,n_1+(c\sigma+K)n_2].
\end{aligned}}
\tag{25}
$$
证明是
$$
c^2NV(\lambda,t_P,\sigma)-\overline{NV}
=(c\sigma-K)[c\,n_1+(c\sigma+K)n_2].
$$
这同时覆盖 $n_2=0$、$n_1=0$ 乃至整个 NV 余式降次，不倒任何 NV 头。

在物理 $c$ 单位图中，(25) 反向准确给 $NV$；若不反演 $D$，
它仍只是完整正幂必要身份，不宣称其单式与原 NV 双向等价。

## 6. 十二原条件与十个纯 λ 原值的双向模型

固定十个纯 $\lambda$ 多项式
$$
\boxed{
\mathcal F_\lambda=
(\overline E_1,\overline E_{B,e},\overline E_{B,o},
\overline N_1,\overline{NV},
R_6,\overline S_N,\overline V_{No},\Pi_C,\Pi_e).}
\tag{26}
$$
不把 $R_6$、weighted N 或 Low-N 身份计作新数学执行。
新点是这十条共同保持完整四个 N/P 的原条件，而非选取两条投影。

其中五条 $\sigma$-free 谱/NP 条件的固定上界为
$
\deg_\lambda R_6\le6,\quad
\deg_\lambda\overline S_N\le3,\quad
\deg_\lambda\overline V_{No}\le5,\quad
\deg_\lambda\Pi_C\le4,\quad
\deg_\lambda\Pi_e\le6.
$
这些界来自 $T,t_P$ 仿射、$D$ 二次、$K$ 三次，以及裸完整 N/P 值的总
$(\lambda,t)$ 次数至多三。只列上界，不预报实际达到次数或实际非零。

令 $\mathscr U$ 为当前原物理图中已经支付的单位乘法集，至少保留
本证明使用的 $\lambda,D$。其它已付 $\mu,T,t,\sigma$、两 NV 头等
按其真实原范围加入；未付元素不由本篇擅自加入。
在 $\mathcal A[\lambda,t,\sigma]_{\mathscr U}$ 中，
$$
\boxed{
I_{12}
=(P_{\rm err},H_+,\mathcal F_\lambda).}
\tag{27}
$$
一个方向由 (8)–(9)、(12)、(14)、(17)–(18)、(22)、(25)。
反向先用 (21) 恢复 $t$，用 (10) 恢复原二三矩，
再用 (15) 恢复两条 N，用 (19) 恢复两条 P，
最后由 (22)、(25) 恢复三均值、N1、NV。没有省去任何一条 (7) 中的原条件。

Pjet 与 $H_+=c\sigma-K$ 的两个首项均已支付，所以它们给同点恢复
$$
\boxed{t=t_P(\lambda),\qquad \sigma=K(\lambda)/(2mD(\lambda)).}
\tag{28}
$$
因此原十二条件商同构于
$$
\left(\mathcal A[\lambda]/(\mathcal F_\lambda)\right)_{\widehat{\mathscr U}},
\tag{29}
$$
其中原单位的全部实际像 $\widehat{\mathscr U}$ 必须保留，具体见第 9 节。
这里的 $\lambda$ 是同一个原谱参数，不是为每条必要式独立选择的根。
同构是环同构，保留所有基环幂零及原重数。

## 7. 真三均值给首一 λ 二次，全部余式有原标签

这里只调用已刊真均值的必要定义，不执行旧头门。令
$\theta=u-\ell Q$。三均值二次头的纯权矩阵为
$$
H_B=
\begin{pmatrix}
-2V_2/M&\theta/\delta&0\\
-2(\theta^2+\delta u^2)/M^2&-1&\ell/2\\
4\theta u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix},
\qquad\det H_B=-Q/\delta^2.
$$
定义纯权行
$$
(\Gamma_1,\Gamma_2,\Gamma_3)=
\left(\frac QP\right)^2(1,-2bc,(bc)^2)
\frac{\operatorname{adj}H_B}{-Q/\delta^2}.
$$
则原必要首一二次及其完整标签为
$$
\boxed{
q_\lambda(\lambda)=
\sum_i\Gamma_i\overline E_i=\lambda^2+a\lambda+b,}
$$
$$
\boxed{
q_\lambda=
\sum_i\Gamma_iE_i-
\frac{\sum_i\Gamma_iQ_{t,E_i}}{3bc\Phi}P_{\rm err},
\qquad (E_i)=(E_1,E_{B,e},E_{B,o}).}
\tag{30}
$$
只用了原纯权单位 $\det H_B$，未反演几何未知首项。
$q_\lambda$ 属于 (26) 的原理想；加入它不改变 (29)。

对每一个 $F_j\in\mathcal F_\lambda$ 作首一普通除法：
$$
\boxed{
F_j=Q_jq_\lambda+r_j,\qquad
r_j=a_j+b_j\lambda,\qquad a_j,b_j\in\mathcal A.}
\tag{31}
$$
它不需要基环为域、不除任何 $b_j$。把 (30) 代入，
再把第 2–5 节的普通来源合并，就得到每个 $r_j$ 对原十二条件的完整标签。
所有中间分母只来自原纯权环；(24) 已用正幂清除 $\sigma$ 运输产生的 $D$ 分母。

该证明没有实际展开任何 $Q_j,r_j$ 系数，没有预报实际次数、非零性或共同内容。
式 (31) 是首一除法的完整存在与原来源，后续实际展开仍是独立工作。

## 8. 真自由二元环境与完整二十列

定义
$$
\mathcal B=\mathcal A[\lambda]/(q_\lambda).
$$
$q_\lambda$ 首一二次，故对任意纯权基环，
$$
\mathcal B=\mathcal A\cdot1\oplus\mathcal A\cdot\lambda
$$
是真自由秩2。相对基 $(1,\lambda)$，真实乘法矩阵为
$$
M_\lambda=
\begin{pmatrix}0&-b\\1&-a\end{pmatrix}.
\tag{32}
$$
令 $\mathfrak J\subset\mathcal B$ 为 (31) 中全部十条 $r_j$ 生成的理想。
因为每个环境元素均为 $x+y\lambda$，它作为 $\mathcal A$ 模由完整二十列生成：
$$
\boxed{\{r_j,\lambda r_j:1\le j\le10\}.}
\tag{33}
$$
对应每一对的两个完整坐标是
$$
\boxed{
\begin{pmatrix}a_j\\b_j\end{pmatrix},
\qquad
\begin{pmatrix}-b\,b_j\\a_j-a\,b_j\end{pmatrix}.}
\tag{34}
$$
于是有精确呈示
$$
\boxed{\mathcal A^{20}\longrightarrow\mathcal A^2
\longrightarrow\mathcal B/\mathfrak J\longrightarrow0.}
\tag{35}
$$
不是只取一组预定子式的必要覆盖；所有十个原值及其全部基倍均保留。
每个第二列的普通来源可由
$$
\lambda r_j-[-b\,b_j+(a_j-a\,b_j)\lambda]=b_jq_\lambda
$$
接 (30) 得到，所以闭合不是未经证明的乘法表假设。

$\mathcal B$ 自由不意味着 $\mathcal B/\mathfrak J$ 自由。
也不把某个 Fitting 子式理想等同 annihilator 或原理想。
本文没有计算矩阵秩、Bézout、子式、factor 或单位目标。

## 9. 全部几何单位像与正确计数边界

所有原单位必须按 (28) 的同一点运输。典型像为
$$
\lambda\mapsto\lambda,\quad
\mu\mapsto2\lambda-3,\quad
T\mapsto\kappa(2\lambda-3),\quad
t\mapsto t_P,
$$
$$
\sigma\mapsto K/c,\qquad D\mapsto D,\qquad
w\mapsto\lambda-1-\kappa(2\lambda-3).
\tag{36}
$$
若当前原图保留已付的两 NV 头，则分别为
$$
T+u\sigma\mapsto\frac{cT+uK}{c},
$$
$$
2T+2m\sigma-\ell\mu
\mapsto\frac{c(2T-\ell\mu)+2mK}{c}.
\tag{37}
$$
这些分子只因相应原元素在该原图已有单位来源才被局部化，
不由某个未付 norm 或泛型非零性代替。

对任意其它原多项式单位 $g(\lambda,t,\sigma)$，若其 $\sigma$ 次数至多 $d_g$，
定义普通分子
$$
\widehat g=c^{d_g}g(\lambda,t_P,K/c)\in\mathcal A[\lambda].
\tag{38}
$$
因为 $c$ 已在物理图为单位，保留原 $g$ 单位恰等于保留 $\widehat g$ 单位。
旧纯权分母已包含在 $\mathcal A$。全部像最后可按同一个首一
$q_\lambda$ 取代表；不能为降低容量只保留一个根或丢掉整零纤维。

原 $\sigma$ 单位也有本模型自身的准确来源：$R_6=0$ 给
$MK^2=4m^2D^3$，在旧 $M,m,D$ 单位图中 $K$ 为单位，因此 $K/c$ 为单位。
这没有把未加 $R_6$ 的自由系数环中的 $K$ 当作单位。

结合 (29)–(35)，最终准确模型是
$$
\boxed{
\mathcal A[\lambda,t,\sigma]_{\mathscr U}/I_{12}
\simeq(\mathcal B/\mathfrak J)_{\widehat{\mathscr U}}.}
\tag{39}
$$
几何单位局部化可能改变它作为全 $\mathcal A$ 模的有限性，
所以不宣称右边在整个权环上仍二生成、有限或自由。

对每个固定的允许权域，未局部化环境 $\mathcal B$ 长度为2；
取原商再作几何单位局部化均不增长度，所以该同 $\lambda$ 规范核心纤维长至多2，
包括二重根和幂零情况。独立 $\rho$ 二次方向、原尺度及其它规范坐标
不混入这项计数。

## 10. 新旧范围与下一真正原输入

本篇给的是完整原十二条件的同点运输、十个纯 $\lambda$ 原值、
真首一二次环境及全部二十列，而非对某两个 scalar 的点集比较。
新增完整 N/P 的关键仍为 $C_{NP},U_e$ 的已付行列式；
$R_6,S_N,V_{No}$ 仅在这里承担准确的旧原条件运输。

CNP/C7 唯一首次输入已经另行记录其资源边界，未完成的联合尾继续冻结。
本篇没有读取、再生或继续该尾，也没有以改变次序、算法或预算恢复
Gν、旧 R6/NS/Nlow 或其它冻结目标。没有数学源执行，
也没有把完整呈示存在性冒充实际系数返回或排空结果。

若后续构造新的实际输入，必须真正包含新增完整 N/P 及 (26) 的全部原条件，
或者准确证明相应条件的替代；普通原标签和所有实际单位像仍须全返。
仅把旧必要投影重新排列、只比较 $\Pi_C,\Pi_e$，或仅凭多变量 gcd 为1，
均不能由本篇推出完整原系统排空。

