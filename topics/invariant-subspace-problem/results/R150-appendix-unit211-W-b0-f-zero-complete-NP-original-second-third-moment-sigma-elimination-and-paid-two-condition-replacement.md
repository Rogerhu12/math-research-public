# 完整 f0 N/P：二三矩线性恢复给两条 σ-free 原式与已付行列式的精确替代

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯代数证明，没有数学执行。** 本篇在当前 W/b0/f0 原图中，把完整二、三矩与两条完整 N/P 的 $\sigma$ 一次式合并，得到新的 $\sigma$-free 条件 $U_e,U_o$。每条均有五个明确原来源，清除显示谱分母后是普通多项式身份。

新的关键是：在同时保留 $F_{Ne},F_{No},E_2,E_{3,c}$ 时，从原两条一次式 $(R_e,R_o)$ 到 $(C_{NP},U_e)$ 的行列式为 $2m^2MD$。这些因子在当前物理图都已有准确原单位来源；不需要反演尚未支付的 $H_N=3\ell B_e+mB_o$。因此这对新条件给全四个 singleton N/P 的精确原理想替代，包含整个 $H_N=0$ 和所有非约化厚度。它们本身不被宣称为完整物理系统的充分条件。

这与另行登记的 CNP/C7 首次输入不同。后者的两行变换行列式为 $MH_N$；本篇加入完整原二、三矩的一次恢复，以新的五原式 $U_e$ 消除这一个未付组合头。没有运行、修改、续接或重包装任何既成计算。

## 1. 同点原定义、来源与单位范围

采用已刊：

- [完整 singleton N/P 的五原 σ 消去与四次](R150-appendix-unit211-W-b0-f-zero-full-singleton-NP-five-original-sigma-elimination-and-quartic.md)，原正文 blob ad34be89e02a220e0e20a0a1595dbce7826a238b；
- [两个 N/P 一次头的原覆盖与 CNP/C7 剩余头](R150-appendix-unit211-W-b0-f-zero-complete-NP-two-sigma-heads-original-cover-and-CNP-C7-exceptional-head.md)，原正文 blob 17b3a0c7f02f004f60804476242250f56c0e5d07；
- [整 HN 零支的独立二次与完整四元模型](R150-appendix-unit211-W-b0-f-zero-entire-HN-zero-independent-monic-quadratics-and-complete-four-generator-original-model.md)，原稿 blob 44fb757a1fe5ebfb0a2a645cb4238dbabd351671。

先在只局部化原纯权分母的交换系数环 $\mathcal A$ 上工作；特征可以是零或 $1009$。原定义包括
$$
\delta=1-Q,\qquad m=u-\ell,\qquad
M=\delta\ell^2-m^2=4bc\delta,\qquad P=P_{02},
$$
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
w=\lambda-1-T,\quad
a_0=\frac{T+\ell}{\ell},\quad
\gamma=\frac m\ell,\quad \alpha=a_0+\gamma\sigma .
\tag{1}
$$
$\ell,m,M$ 及 Gram 定义中的其它原纯权分母已经在当前图内支付。以下普通恒等式不反演 $\lambda,D,\sigma,B_e,B_o,H_N$ 或 $\mu$。理想的双向替代只在第 5 节使用旧物理 $\lambda,D$ 单位，其来源是：

- [整 λ 正阶排除与原 dZ 的 1009 单位](R150-appendix-unit211-W-b0-entire-lambda-positive-exclusion-and-original-dZ-1009-unit.md)，blob 929b7bdf583ec518de7d41c96693c97cbfccd39c；
- [整 D 正阶排除与三个原 1009 单位](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)，blob be7b4ae8ae02db27b26f613bbc27bd3c1d688127。

不把这些物理单位扩大为未局部化自由系数环上的恒等单位。特征零原物理图与相应的 $1009$ 原剩余图分别沿用其已刊单位来源。

保持同一个二次代数 $\rho^2=\delta$，谱方向为
$$
h_B=\alpha-\rho\sigma,\qquad h_C=\alpha+\rho\sigma .
$$
用真实 Gram 的完整 N4 和中心 P2 定义
$$
\mathscr N(g_B)=N_e+\rho N_o,\qquad
\mathscr P(g_B)=P_e+\rho P_o.
$$
这里 $N_e,N_o,P_e,P_o$ 均为未减谱目标的原值，在正确 f0 坐标中不含 $\sigma$。共轭行保留相同偶部及相反奇部。具体的完整原函数是
$$
\mathscr N(z)=2\tau(dz^2)-F_2\tau(z^2)
-4\tau(z)\tau(dz)+2F_2\tau(z)^2+\tau(z\mathcal Dz),
$$
$$
\mathscr P(z)=\tau(z^3)-3\tau(z)\tau(z^2)+2\tau(z)^3.
\tag{2}
$$
f0 才令 $F_2=0$，其余原项均保留。四个完整 singleton 误差为
$$
\begin{aligned}
F_{Ne}&=N_e-2\lambda P(\alpha^2+\delta\sigma^2),\\
F_{No}&=N_o+4\lambda P\alpha\sigma,\\
F_{Pe}&=P_e-P(\alpha^3+3\alpha\delta\sigma^2),\\
F_{Po}&=P_o+P(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}
\tag{3}
$$
这四个原式保留两个 singleton 各自的完整 N/P，未以独立范数替换同一个 $\sigma$ 根。

## 2. 原二三矩给普通一次恢复 H+

令
$$
A_2=2\lambda^2-2\lambda+1,\qquad
B_3=4\lambda^3-6\lambda^2+3\lambda-1,\qquad
D=\ell A_2-T^2,
$$
$$
E_2=\frac{M\sigma^2-D}{\ell},\qquad
E_{3,c}=\frac{T^3+3TM\sigma^2+2mM\sigma^3}{\ell^2}-B_3.
\tag{4}
$$
本篇的三矩始终是这个中心化 $E_{3,c}$，不是加上 $3E_2$ 的另一代表。定义
$$
K=\ell^2B_3+2T^3-3\ell T A_2 .
$$
则完整普通原身份为
$$
\boxed{
H_+:=\ell^2E_{3,c}-\ell(3T+2m\sigma)E_2
=2mD\sigma-K .}
\tag{5}
$$

为固定符号，直接展开左边：
$$
\begin{aligned}
& T^3+3TM\sigma^2+2mM\sigma^3-\ell^2B_3
 -(3T+2m\sigma)(M\sigma^2-D)\\
&\qquad=T^3-\ell^2B_3+3TD+2mD\sigma
=2mD\sigma-K.
\end{aligned}
$$
此处既没有使用 $E_2=0$ 后选择一个平方根，也没有除以 $D$。恒等式在 $D=0$ 的自由模型中仍然成立；在已付 $2mD$ 的物理图上才可把它用作 $\sigma$ 的准确一次恢复。

## 3. 两条新的 σ-free 五原条件

完整目标相消给
$$
\begin{aligned}
R_e&=\alpha F_{Ne}-\delta\sigma F_{No}-2\lambda F_{Pe}
=A_e+B_e\sigma,\\
R_o&=\alpha F_{No}-\sigma F_{Ne}-2\lambda F_{Po}
=A_o+B_o\sigma,
\end{aligned}
$$
$$
\begin{aligned}
A_e&=a_0N_e-2\lambda P_e,&
B_e&=\gamma N_e-\delta N_o,\\
A_o&=a_0N_o-2\lambda P_o,&
B_o&=\gamma N_o-N_e .
\end{aligned}
\tag{6}
$$
$A_e,A_o,B_e,B_o$ 不含 $\sigma$。定义新的两个原式
$$
\boxed{
\begin{aligned}
U_e&=2mD R_e-B_eH_+=2mD A_e+B_eK,\\
U_o&=2mD R_o-B_oH_+=2mD A_o+B_oK.
\end{aligned}}
\tag{7}
$$
最右边表明它们完全不含 $\sigma$。该消去是普通乘法和减法，不是对未知 $B_e,B_o$ 作除法。

把 (5)–(6) 代入，得到两条完整五原身份：
$$
\boxed{
\begin{aligned}
U_e={}&2mD\alpha F_{Ne}
-2mD\delta\sigma F_{No}-4m\lambda D F_{Pe}\\
&-\ell^2B_eE_{3,c}
+\ell B_e(3T+2m\sigma)E_2,
\end{aligned}}
\tag{8}
$$
$$
\boxed{
\begin{aligned}
U_o={}&-2mD\sigma F_{Ne}
+2mD\alpha F_{No}-4m\lambda D F_{Po}\\
&-\ell^2B_oE_{3,c}
+\ell B_o(3T+2m\sigma)E_2.
\end{aligned}}
\tag{9}
$$
两式分别真正包含完整 P 偶部或完整 P 奇部、两个完整 N 误差，以及完整二、三矩。右边含 $\sigma$ 的各项在普通环中精确相消；不是只在一个矩商中比较后给出的未提升式。

尤其 $B_e=0$、$B_o=0$、$H_N=0$、$D=0$ 或任何几何降头都没有被 (7)–(9) 删除。它们的必要性不要求任何新增单位。

## 4. 清谱分母后的完整五原分子身份

令
$$
U=T+\ell+m\sigma,\quad
\widehat B_e=mN_e-\ell\delta N_o,\quad
\widehat B_o=mN_o-\ell N_e,
$$
$$
\begin{gathered}
G_{Ne}=\ell^2F_{Ne},\qquad G_{No}=\ell F_{No},\\
G_{Pe}=\ell^3F_{Pe},\qquad G_{Po}=\ell^2F_{Po},\\
G_2=\ell E_2=M\sigma^2-D,\qquad
G_3=\ell^2E_{3,c}.
\end{gathered}
\tag{10}
$$
所有显示的谱分母现在均已清除。身份 (8)–(9) 分别变成
$$
\boxed{
\begin{aligned}
\ell^3U_e={}&2mD U G_{Ne}
-2mD\delta\ell^2\sigma G_{No}
-4m\lambda D G_{Pe}\\
&-\ell^2\widehat B_e G_3
+\ell^2\widehat B_e(3T+2m\sigma)G_2,
\end{aligned}}
\tag{11}
$$
$$
\boxed{
\begin{aligned}
\ell^2U_o={}&-2mD\sigma G_{Ne}
+2mD U G_{No}-4m\lambda D G_{Po}\\
&-\ell\widehat B_o G_3
+\ell\widehat B_o(3T+2m\sigma)G_2.
\end{aligned}}
\tag{12}
$$
左边同样有直接不含 $\sigma$ 的普通表达：
$$
\begin{aligned}
\ell U_e&=2mD[(T+\ell)N_e-2\lambda\ell P_e]
+\widehat B_eK,\\
\ell U_o&=2mD[(T+\ell)N_o-2\lambda\ell P_o]
+\widehat B_oK.
\end{aligned}
\tag{13}
$$
真实 Gram 本身的旧纯权分母再统一乘回，(11)–(12) 就成为普通原分子环中的五源身份。没有把多项式的未知内容或首项分母当成单位。清分母不会改成只对约化点成立的关系。

## 5. CNP 与 Ue 的已付行列式及完整原理想替代

保持既刊的
$$
U_T=(T+\ell)\gamma^2+\delta(T-3\ell)
$$
及五原关系
$$
\begin{aligned}
C_{NP}={}&6\lambda\ell M F_{Pe}
+2\lambda mM F_{Po}+3mMa_0F_{No}\\
&-6\lambda\ell P U_TE_2+8\lambda P\delta\ell^2E_{3,c}.
\end{aligned}
\tag{14}
$$
其完全不含 $\sigma$ 的定义与同点四次上界采用第 1 节所引原稿。为展示两方向，置
$$
\begin{aligned}
\mathcal C_0={}&M(3\ell\alpha-m\sigma)F_{Ne}\\
&+M(-3\ell\delta\sigma+m\alpha+3ma_0)F_{No}\\
&-6\lambda\ell P U_TE_2+8\lambda P\delta\ell^2E_{3,c}.
\end{aligned}
$$
直接把 (6) 的两条 P 组合代入 (14)，得到完整恒等式
$$
C_{NP}=\mathcal C_0-M(3\ell R_e+mR_o).
\tag{15}
$$

设
$$
J_0=(F_{Ne},F_{No},E_2,E_{3,c}).
$$
$\mathcal C_0,H_+\in J_0$。模这个**同时保留的原理想**，
$$
\begin{pmatrix}C_{NP}\\ U_e\end{pmatrix}
=
\begin{pmatrix}-3\ell M&-mM\\2mD&0\end{pmatrix}
\begin{pmatrix}R_e\\R_o\end{pmatrix},
\qquad
\boxed{\det=2m^2MD.}
\tag{16}
$$
行列式只涉及旧纯权单位和旧物理 $D$，没有 $H_N,B_e,B_o$。

完整反向身份，不仅是模理想的矩阵，分别为
$$
2mD R_e=U_e+B_eH_+,
$$
$$
2m^2MD R_o
=-2mD C_{NP}-3\ell M U_e
+2mD\mathcal C_0-3\ell M B_eH_+.
\tag{17}
$$
因此在旧 $2mMD$ 单位图，对任意其它保留原理想 $J$，
$$
J+J_0+(R_e,R_o)=J+J_0+(C_{NP},U_e).
\tag{18}
$$
再用 (6) 中
$$
2\lambda F_{Pe}=\alpha F_{Ne}-\delta\sigma F_{No}-R_e,
\qquad
2\lambda F_{Po}=\alpha F_{No}-\sigma F_{Ne}-R_o,
$$
在当前已付 $\lambda$ 的物理图，得到全四个 singleton 原误差的精确替代：
$$
\boxed{
\begin{aligned}
J+(E_2,E_{3,c},F_{Ne},F_{No},F_{Pe},F_{Po})\\
=J+(E_2,E_{3,c},F_{Ne},F_{No},C_{NP},U_e).
\end{aligned}}
\tag{19}
$$
这里不能删除右侧的 $F_{Ne},F_{No},E_2,E_{3,c}$。特别是只令 $C_{NP}=U_e=0$，并不宣称其它四个条件自动成立；真均值、N1、NV、Pjet 等其它原式也必须继续保留。

所有等式均为普通理想包含和已付单位的双向组合，所以在非约化基环、重根、厚度以及完整共同零支上成立。不使用稠密点延拓、不选一个谱根，也不把 Fitting 支持等同消去理想。

如果暂不反演 $D$ 或 $\lambda$，仍然保有 (8)–(17) 的普通必要身份；此时不使用 (19) 的双向结论，也不抹去这些因子的零面。

## 6. Uo 冗余的完整原来源与 HN 零支

定义
$$
H_N=3\ell B_e+mB_o .
$$
由 (7)、(15) 直接有
$$
\boxed{
M(3\ell U_e+mU_o)+2mD C_{NP}
=2mD\mathcal C_0-MH_NH_+.
}
\tag{20}
$$
所以模 $J_0$，
$$
U_o=-\frac{2D}{M}C_{NP}-\frac{3\ell}{m}U_e.
\tag{21}
$$
这里的 $m,M$ 都是旧纯权单位。$U_o$ 不需要作为这组精确替代的第三条独立条件；它的冗余有 (20) 的完整原标签，而非因两条必要投影碰巧共有根。

此前的 $C_7=B_oR_e-B_eR_o$ 与 $C_{NP}$ 对 $(R_e,R_o)$ 的行列式是 $MH_N$。在 $H_N=0$ 中，二者确有相关性；本篇没有因此删除某一完整 P 原条件。

相反，(16)–(19) 在整个 $H_N=0$ 支上原样成立，因为新的行列式 $2m^2MD$ 仍是旧单位。它也覆盖 $H_N$ 的任意幂零厚度。新模型不必进入 $B_e$ 或 $B_o$ 的单独开图，更不需要证明 $H_N$ 本身是单位。已有 HN 四元环境及四十四列完整原模型仍正确，本篇提供的是另一条完整 N/P 条件运输。

## 7. 真 f0 的次数界与 Pjet 普通差商

先保留自由 $t$，使用相同正确原恢复
$$
W=T_0/2,\qquad
S=\frac{(1-u)T_0-\lambda P}{Q},\qquad
V=S+bct,
$$
$$
x=\frac{(u-\ell Q)V-mW}{M},\qquad
y=\frac{\ell W-uV}{M},\qquad A_1=-2S.
\tag{22}
$$
真实 Gram 的各原行和权向量对 $(\lambda,t)$ 都至多仿射。由完整 N4 和中心 P2，$N_e,N_o,P_e,P_o$ 的总 $(\lambda,t)$ 次数至多三。因此
$$
\deg A_e,\deg A_o\le4,\qquad
\deg B_e,\deg B_o\le3,\qquad
\deg D\le2,\quad \deg K\le3.
$$
(7) 的 $\sigma$-free 代表给出
$$
\boxed{
\deg_{(\lambda,t)}U_e\le6,\qquad
\deg_{(\lambda,t)}U_o\le6.
}
\tag{23}
$$
与旧 $\deg_{(\lambda,t)}C_{NP}\le4$ 一起，这只是固定上界；未声称任一式的实际次数恰好达到上界、实际非零或首项已付。

保留完整 Pjet
$$
P_{\rm err}=3L_P,\qquad
L_P=P(T+\ell)+T_0S+bc\Phi t=bc\Phi(t-t_P),
$$
$$
t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi}.
\tag{24}
$$
$bc,\Phi$ 是旧纯权单位，$t_P$ 对 $\lambda$ 仿射。定义
$$
\Pi_C=C_{NP}(\lambda,t_P),\qquad
\Pi_e=U_e(\lambda,t_P),\qquad
\Pi_o=U_o(\lambda,t_P).
$$
对 $F=C_{NP},U_e,U_o$，取真正普通幂差商
$$
F(\lambda,t)-F(\lambda,t_P)=(t-t_P)Q_{t,F}.
$$
于是
$$
\boxed{
\Pi_F=F-\frac{Q_{t,F}}{3bc\Phi}P_{\rm err}.
}
\tag{25}
$$
差商不反演 $t-t_P$；若该式的 $t$ 次数下降甚至为零，仍用同一身份。特别是
$$
\boxed{
\begin{aligned}
\Pi_e={}&2mD\alpha F_{Ne}
-2mD\delta\sigma F_{No}-4m\lambda D F_{Pe}\\
&-\ell^2B_eE_{3,c}
+\ell B_e(3T+2m\sigma)E_2
-\frac{Q_{t,U_e}}{3bc\Phi}P_{\rm err}.
\end{aligned}}
\tag{26}
$$
右边全部原式均在同一个自由 $(\lambda,t,\sigma)$ 点，故是六原普通差商来源，而不是只在代入后的商中未提升的等式。$\Pi_o$ 由 (9) 以同样的最后一项给出；$\Pi_C$ 由 (14) 给出。清显示谱分母与旧纯权分母后，三者均有普通原分子身份。

次数及精确替代为
$$
\deg_\lambda\Pi_C\le4,\qquad
\deg_\lambda\Pi_e,\deg_\lambda\Pi_o\le6,
\tag{27}
$$
$$
\boxed{
\begin{aligned}
J+(P_{\rm err},E_2,E_{3,c},F_{Ne},F_{No},F_{Pe},F_{Po})\\
=J+(P_{\rm err},E_2,E_{3,c},F_{Ne},F_{No},\Pi_C,\Pi_e)
\end{aligned}}
\tag{28}
$$
于第 5 节同一旧物理单位图。两方向由 (19)、(24)–(26) 给出。$\Pi_C,\Pi_e$ 的全部头零、共同因子及幂零纤维均保留，不能仅用这两个必要多项式的多变量 gcd 为 1 就宣布原理想为单位。

## 8. 本篇新增范围与后继边界

本篇的实质新增是完整五源 $U_e,U_o$、清谱分母身份 (11)–(12)，以及已付行列式 $2m^2MD$ 的全 N/P 理想替代。它真正解决了 CNP/C7 在 $H_N=0$ 只给相关投影的问题：仍保留原 N 与原矩条件，通过 $U_e$ 保住另一条完整 P 约束。

本文没有执行新的伴随、结式、gcd、因式分解、原目标返回或参数点检查；没有声称任何物理支已排空。$\lambda$ 四次/六次只作为具有普通原来源的候选输入上界，没有把高层必要式当充分物理模型。

另行准备或执行的 CNP/C7 首次源保持原字节和原目标。本篇不续 Gν 的三十二子式联合尾，不恢复 HN 其它冻结门，也不把已有消元的系数载荷作为新证明。若以后选用本篇作真正新输入，必须同时保留 (28) 列明的原 N、原二三矩与 Pjet，以及其余物理原条件；新的未知权支持和所有实际分母仍须由该次独立输入完整处理。

