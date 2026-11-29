# R150：W/b0 的 f–mu 1009 赋值分离与剩余 f0 的 mu、T 单位

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明。** 本篇使用刚完成的真八原模1009排除与已刊的同点整模型，不执行新计算。对任意当前特征零 W/b0 原点及其任一1009延拓赋值 $\nu$，证明
$$
\boxed{\min\{\nu(f),\nu(\mu)\}=0,\qquad \mu=2\lambda-3.}
\tag{1}
$$
约定 $\nu(0)=+\infty$。因此只要 $\nu(f)>0$，就有 $\nu(\mu)=\nu(T)=0$；在当前完整特征1009的 $f=0$ 原商中
$$
\boxed{\mu,\quad T=\frac{uQ\ell}{A_*}\mu
\quad\text{都是单位}.}
\tag{2}
$$
这里的 $T$ 是谱坐标，绝不是权量 $T_0$。特征零整个 W 中的 $\mu\ne0$ 已由旧文证明，本篇不重证该结论；新增的 (1) 与剩余单位 (2) 不外推到自由 f 的整个1009剩余图。整个 f0、W 和普通 Hilbert ISP 都仍未完成。

## 1. 原点、方向与已有整性

继续同一 $p+q=2$ 规范。令
$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad \delta=1-Q,\quad
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
T_0=2u-\ell Q-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$
$$
P=P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3,\qquad
\Phi=T_0+4u-4+Q,\qquad \kappa=uQ\ell/A_* .
\tag{3}
$$
在 b0 原支上 $T=\kappa\mu$，且
$$
\ell=\frac{u((k+2)^2-2ek)}{kV_b}.
\tag{4}
$$

固定 $\rho^2=\delta$，值方向始终取
$$
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\qquad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma.
\tag{5}
$$
若旧整性稿取相反的中心方向，将其坐标换为 $-\sigma$；整性不变。本篇三矩与新八原排除一律使用 (5)。

已有[整一般 mu 极点排除](R150-appendix-unit211-W-b0-entire-general-mu-pole-exclusion-and-1009-integrality.md)给
$\nu(\mu)\ge0$；[完整归一 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)随后给同一点的
$$
f,\lambda,T,\sigma,w,t,A_1,r_B,r_C,x,y,X,Y,d_1,h_B,h_C
\quad\text{全在 }\mathcal O_\nu .
\tag{6}
$$
这是真 dual 和 singleton 首一关系所付，未用已撤回的错误 mean(row1)。

[整个 D 边界稿](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)汇总的十八个旧纯权单位为
$$
\mathcal S=\{u,e,k,Q,V_b,\delta,\ell,m,M,\Phi,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P\}.
\tag{7}
$$
它们在任一这样的 $\nu$ 下都满足 $\nu(s)=0$。因此 $\kappa$ 及其逆也整。$\rho$ 为单位；
由 $pq=Q$ 与 $bc=M/(4\delta)$，原 $p,q,b,c$ 均为单位。于是完整原 Gram、dual 代数、所有均值和 N/P 必要式都能在同一个剩余域中取值。

这里只需 (6) 与 (7)。虽然已有原 $t,D,\sigma$ 的更强单位结论，本篇的新模矛盾不依赖它们；也没有预先反演 $\mu$。

## 2. 新模排除的准确较大作用域

[整 mu0 的真八原排除](R150-appendix-unit211-W-b0-f-zero-entire-mu-zero-true-eight-original-exclusion.md)的唯一数学源为
d27458c58d0818dabab1097d9ec920783d5a8e44，
SHA256 为 5c5f0d484ad131a412d2df63f783b279f595b108d0ecba88418ba8663637c51a。
首次已发布提交为71095b8570023d0ed322dc6c5f5c39519e115c45；
实际执行2026-11-29 05:29:48.928327—05:29:52.622272 UTC，
3.693898823999916秒、exit0。新输入未读取旧自由 f/mu0 失败目标、旧 u/y 投影或冻结尾。

在 $f=0,\mu=0$ 上，八个真实原式按次序为
$$
E_2,\quad E_{3,c},\quad NV,\quad N_1,\quad
\mathcal P_{\rm err},\quad E_1,\quad E_{B,e},\quad E_{B,o}.
\tag{8}
$$
其中 $NV$ 是完整 $N_4$，$N_1$ 是完整 dual 交叉，
$\mathcal P_{\rm err}=P_{\rm jet}-3P/2$；$E_1$ 含两个真 dual 交叉项。
正号 $H_+=\ell^2E_{3,c}-2m\ell\sigma E_2$ 已运输回 (8)，
$L_P=\mathcal P_{\rm err}/3$ 的尺度也保留。

该次实际终端有以下充分信息。全部六同点种子先各自返回八原标签；generic 完整八原普通身份给新的40次纯 e 覆盖；
它的完整因子次数与原重数为
$$
1^2,\quad1,\quad3,\quad6,\quad9,\quad19.
\tag{9}
$$
全部六个整域都以目标 $1$ 返回八原加该域 $\phi$ 的普通身份，且共同左边是旧权分母 $D_*$。
没有缺失域，没有更改种子顺序或续跑。

更精确地，此次 **所有** generic 和整域目标的旧支持指数均为零。
generic 最终剥除的支持只来自
$$
u,\ e,\ V_b,\ \delta,\ \ell,\ J-Q.
$$
$D_*$ 只含 (7) 的旧纯权支持。没有使用 $t_*$ 分子、旧物理 $t$、
$D$、$\sigma$ 或任何未知新头作为最终目标单位；
源中已返回的 $t_*$ 单位像并未参与本次排空付费。
所以实际普通身份已经证明
$$
\boxed{I_8=(1)\quad
\text{在仅把 (7) 局部化的 }\mathbb F_{1009}[e,k,\sigma,t]\text{ 原环中}.}
\tag{10}
$$
(10) 包括全部 $t,\sigma$ 值。它比只在 $t\sigma\ne0$ 物理开图上的排除更宽。

(10) 是理想身份，不只是约化点集结论：每个整域返回给 $(I_8,\phi_i)=(1)$；
在 $R/I_8$ 中，每个 $\phi_i$ 都是单位。
generic 原身份给 $\prod_i\phi_i^{a_i}=0$；
完整 (9) 的乘积同时为单位，故 $1=0$。
这个论证保留双重线性因子，未将其先取平方自由部分。
相同身份可基变换到任意特征1009域。

## 3. 同点剩余恢复没有漏掉边界

反设存在原点与 $\nu$，使
$$
\nu(f)>0,\qquad \nu(\mu)>0.
\tag{11}
$$
令横线表示在 $\mathbf k_\nu=\mathcal O_\nu/\mathfrak m_\nu$ 中的剩余。
由 (6)、(7)，所有原坐标整，所有 (7) 的剩余非零，且
$$
\bar f=0,\qquad \bar\mu=0,\qquad
\bar\lambda=3/2,\qquad \bar T=0,\qquad \bar w=1/2.
\tag{12}
$$
最后两式分别用 $\kappa$ 单位和 $w=\lambda-1-T$；没有令 $\bar T_0=0$。

原 E0/N0 使同一点的
$$
S=\frac{(1-\bar u)\bar T_0-\frac32\bar P}{\bar Q},\qquad
W_1=\bar T_0/2,\qquad V=S+\overline{bc}\,\bar t.
\tag{13}
$$
权量 $\theta=\bar u-\bar\ell\bar Q$ 给
$$
\bar x=\frac{\theta V-\bar m W_1}{\bar M},\qquad
\bar y=\frac{\bar\ell W_1-\bar u V}{\bar M},\qquad
\bar A_1=-2S.
\tag{14}
$$
这些分母全由 (7) 支付；(13) 仍把 $\bar t$ 当原坐标，没有先用一个新非零头选取它。
原 P-jet 在同一点化为
$$
\overline{\mathcal P}_{\rm err}
=3\bigl(\bar P\bar\ell+\bar T_0S+\overline{bc}\,\bar\Phi\,\bar t\bigr)=0.
\tag{15}
$$

(5)、(12) 给
$$
\bar h_B=1+(\bar m/\bar\ell-\bar\rho)\bar\sigma,\qquad
\bar h_C=1+(\bar m/\bar\ell+\bar\rho)\bar\sigma.
\tag{16}
$$
所以该同一点的二、三中心矩为
$$
\bar E_2=\frac{\bar M\bar\sigma^2}{\bar\ell}-\frac52,\qquad
\bar E_{3,c}=\frac{2\bar m\bar M\bar\sigma^3}{\bar\ell^2}-\frac72,
\tag{17}
$$
正是 (8) 的原输入。完整 N1、NV 和三均值也都由同一原 Gram 与 (16) 取剩余而为零。
因为原 N4 与 dual 运算的全部系数整，这里不产生不同方程选不同根的可能。

故 (12)–(17) 给出了 (10) 在 $\mathbf k_\nu$ 中的一个解。
代入 (10) 的普通身份即得 $1=0$，矛盾。
已知 $\nu(f),\nu(\mu)\ge0$，因此 (1) 成立。
证明同时涵盖 $f$ 或 $\mu$ 本身等于零的情形。

## 4. 新剩余原商单位与旧特征零结论分清

特征零整个当前 W 的 $\lambda=3/2$ 整支已经在2026-11-27由
[完整一元 Bézout 与 Gauss 排除](R150-appendix-unit211-W-lambda-three-halves-complete-original-exclusion.md)
证明，正文 blob df6e590338d43e6fe2dd41023c5dbd3d8e474864。
本篇已全文读这条旧来源，不重算其 F18、372/403 覆盖、模 Bézout 或失败 QQ 尾，
也不将其已付的特征零 $\mu$ 非零再次计作新成果。

旧特征零非零并不保证任一1009赋值为零；非零坐标仍可能有正赋值。
本篇新增的是 (1)，它恰排同一个原点的 $f,\mu$ 同时正阶，
并由完整模身份 (10) 给
$$
\boxed{(I_{\rm phys,1009},f,\mu)=(1)
\quad\text{在明列的1009原单位图中}.}
\tag{18}
$$
因此 $\mu$ 在**完整的** $R_{\rm phys,1009}/(f)$ 中是单位，
而不只在约化点集上非零。$\kappa$ 是旧权单位，所以 $T=\kappa\mu$ 也成为单位。
这证明新增的 (2)，包括所有幂零结构。

这里没有把旧自由 f 的 $\mu$ 正阶失败输入修好重跑。
对可能满足 $\nu(f)=0,\nu(\mu)>0$ 的点，(1) 没有排除；
原自由 f 的正阶边界仍保留。因此1009剩余整个 W 的 $\mu$ 单位尚不能从本篇得出。

## 5. 可直接使用的倒数坐标及其边界

在特征零使用第4节旧来源、在当前模1009 f0 原商使用新增 (18)，均可定义
$$
v=\mu^{-1},\qquad \xi=\sigma/\mu,\qquad
\lambda=\frac{1+3v}{2v},\qquad T=\frac{\kappa}{v}.
\tag{19}
$$
已有 $\sigma$ 单位使 $\xi$ 也为单位。在赋值原点上，只要 $\nu(f)>0$，
(1) 给 $\nu(\mu)=0$，从而
$$
\nu(v)=\nu(\xi)=\nu(T)=0.
\tag{20}
$$
所以 (19) 没有遗漏任何真 f0 剩余点，也没有把可能在剩余中消失的未知量当单位。

先前由真完整 NV 两头排除已支付
$$
A_v=T+u\sigma,\qquad B_v=2T+2m\sigma-\ell\mu
$$
在整个 f0 原商中的单位性。结合本篇得
$$
\boxed{
\kappa+u\xi=A_v/\mu,\qquad
2\kappa+2m\xi-\ell=B_v/\mu
\quad\text{均为单位}.}
\tag{21}
$$
这两式的1009剩余单位只在当前 f0 图使用，不是一般自由 f 剩余图的单位结论。
它们保留原方向 (5)，不会恢复 e207 的错误 dual 排除。

后继可以在这个完整倒数坐标图使用原二、三矩与完整 NV；
但不能以 (18) 支付自由 f 的整个1009剩余 W 图上的 $\mu$ 单位，也不能恢复已冻结的旧自由 f/mu0 计算。
本篇没有重执行任何数学源，新增内容是 (1)、(18)、(20)–(21) 的同点整性连接及原厚度结论。
