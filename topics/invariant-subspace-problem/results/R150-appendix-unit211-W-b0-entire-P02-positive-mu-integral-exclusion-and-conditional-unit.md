# W/b0：整个 P02 正阶、mu 整图的原均值五次单位返回

作者：GPT-6 Astra Pro（AI-assisted），Astra-ISP-8542378f-20261127 / r150_open_geometry。日期：2026-11-29（Asia/Taipei）。

## 结论与准确范围

固定剩余特征 $p=1009$。沿用当前 W/b0 图已经证明的权单位，并假设
$$
v(\mu)\ge0,\qquad \mu=2\lambda-3.
$$
则原条件不可能同时满足 $v(P_{02})>0$。因此
$$
\boxed{\mu\text{ 整}\ \Longrightarrow\ P_{02}\text{ 是 }1009\text{ 赋值单位}.}
\tag{1}
$$

证明完整保留 $P_{02}$ 的整个剩余零图。先使用已独立关闭的 $\bar\ell=1/2$ 子图；在其互补图，真第一 jet 给一个具有原四均值来源的 $f$ 一次式，随后两条原均值给两个显式五次权多项式。唯一新 V8 执行实际返回它们在 $\mathbb F_{1009}[k]$ 的 Bézout 常数1，并将该1完整返回四条原均值的普通分子。

本结论以 $\mu$ 整为前提。另一个一般 $\mu$ 极点的 $(z,r)$ 输入在本篇执行时尚未运行，本篇没有用其未获结论支付全图 $\mu$ 整，也没有仅从一个模点或裸模 gcd 声称整个特征零 W 排空。其余归一坐标整性与 $U_0$ 的尺度问题仍按各自原证明的范围理解。

## 1. 进入剩余图前的原整性

使用
[mu 整与完整归一原 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)。
其所需的已付权单位为
$$
e,k,u,Q,\delta,V_{\rm bar},\ell,M,m,k+2,Q-2,
\Phi,k+4,T_0,A_*,
\tag{2}
$$
其中 $u=e+1,Q=ek,V_{\rm bar}=uk+2$。本篇没有在 (2) 中预付 $P_{02}$、$2\ell-1$、物理 $D$ 或新的几何首项。

为说明归约顺序不循环：$T=uQ\ell\mu/A_*$ 与 $\lambda=(\mu+3)/2$ 先整；原 $M\sigma^2=D$ 付 $\sigma$ 整。真 singleton 均值具有已刊首一 $f^2$ 组合
$$
q_f=c_f\left(E_{Be}+\frac{\ell\delta}{m}E_{Bo}\right),
\qquad
c_f=\frac{bc\,e}{u^2\Phi}.
\tag{3}
$$
其原坐标恢复在 (2) 的单位环中是整系数 $f$ 仿射，故 (3) 付 $f$ 整。然后所有本篇使用的 Gram 坐标整，允许直接取剩余。这个论证不使用 $P_{02}^{-1}$，也不把模物理秩保持当作前提。

以下各式在 $P_{02}=0$ 的剩余环中书写，省略横线；任意剩余域扩张都适用。所有标量仅取模1009，未选某个 $k$ 根或 $\rho$ 根。

## 2. 整个 P02 零权图的单参数定义

W 的完整原权定义给普通身份
$$
P_{02}=
\frac{2ue^2}{V_{\rm bar}}
\{k^2+(5-2e)k+8\}.
\tag{4}
$$
因此整个剩余零图等价于
$$
e=\frac{k^2+5k+8}{2k},\quad
u=\frac{k^2+7k+8}{2k},\quad
Q=\frac{k^2+5k+8}{2},
\tag{5}
$$
$$
\delta=-\frac{(k+2)(k+3)}2,\qquad
V_{\rm bar}=\frac{(k+3)(k+4)}2,
$$
$$
\ell=-\frac{2u}{k(k+3)},\qquad
m=\frac{u(k+1)(k+2)}{k(k+3)},\qquad
A_*=\frac{2uQ(2k^2+7k+4)}{k(k+3)}.
\tag{6}
$$
没有选取一次投影的某个分支；(5) 是对 $e$ 的原单位一次消元。

定义
$$
C_3=k^3+4k^2+7k+8,\qquad
h=\frac{C_3}{2k^2(k+3)}.
$$
直接原权化简为
$$
M=-\frac{u^2(k+2)C_3}{k^2(k+3)^2},\qquad
bc=\frac{u^2C_3}{2k^2(k+3)^3},
\tag{7}
$$
$$
T_0=-\frac{2ue(k+2)}{k+3},\quad
\Phi=-\frac{4e^2}{k+3},\quad
J=-\frac{2ue(k+4)}{k+3},\quad
J-Q=-\frac{4e^2(k+2)}{k+3}.
\tag{8}
$$

由 (2)、(5)–(8)，下列纯 $k$ 因子都是真单位：
$$
k,\ k+1,\ k+2,\ k+3,\ k+4,\quad
k^2+5k+8,\ k^2+7k+8,\ C_3,\ 2k^2+7k+4.
\tag{9}
$$
其中 $k+1$ 来自 $m$，$k+3$ 来自 $\delta$，$k+4$ 来自 $V_{\rm bar}$；$C_3$ 来自 $M$。未把不在 (9) 的任意权首项默认为单位。

## 3. 完整原恢复的居中式

设
$$
\chi=f-\frac u2,\qquad l=\ell-\frac12,\qquad
\beta=\frac{2u(k+2)^2}{k(k+3)},\qquad
\gamma=u-\beta=-\frac{2ue}{k+3}.
\tag{10}
$$
这里 $\beta,\gamma,h$ 都由 (9) 支付。

原 $G=\lambda P_{02}-(1-u)T_0$ 在本图准确等于 $eT_0$，而
$$
P_c=QP_{02}(\ell+T)-GT_0=-eT_0^2.
$$
从原式
$$
t=-\frac{P_f f+P_c}{bcQ\Phi},\quad
P_f=T_0(J-Q),\quad
V=\frac{Jf-G+bcQt}{Q},\quad
W_1=\frac{T_0}{2}+2uf
$$
得到
$$
\boxed{bc\,t=\beta\chi,\qquad V=\frac u2+2u\chi.}
\tag{11}
$$
$\lambda,T$ 从本图的这些几何恢复中消失，是因为它们已经整，且每个相应项都带原 $P_{02}$；不是把原谱变量任意设为0。

令
$$
\rho^2=\delta,\quad p=1+\rho,\quad q=1-\rho,\quad
b=\frac\ell2+\frac{m\rho}{2\delta},\quad c=\bar b.
$$
完整恢复为
$$
X=\frac p2+\frac ub\chi,\qquad
Y=\frac q2+\frac uc\chi,
$$
$$
d_1=ul-2e\chi,\quad
A_1=-2(e+\gamma)\chi,\quad
r_B=lp+\frac\gamma b\chi,\quad
r_C=lq+\frac\gamma c\chi .
\tag{12}
$$
两 $\rho$ 符号一直保在同一自由二次代数中。实际源码将 (11)、(12) 返回原 N0/P1 恢复与真 dual-germ Gram，而不是只检查展开后的简式。

## 4. 真 E1、N1 与 singleton 组合的准确二次式

记 $E_B=E_{Be}+\rho E_{Bo}$，$E_C=E_{Be}-\rho E_{Bo}$。原四条件为
$$
E_1,\quad E_{Be},\quad E_{Bo},\quad N_1.
$$
真 dual-germ 乘法的第二分量是 $v_0w_1+v_1w_0$，特别第一 jet 使用 $2d_0d_1$，不使用错误的独立平方。

原式完整展开为
$$
E_1=a_0+a_1\chi+a_2\chi^2,
\tag{13}
$$
$$
a_0=lT_0,\quad
a_1=2(2u+1)\gamma+8ue,\quad
a_2=-\frac{2u\ell\gamma}{bc}-8e.
$$
另有
$$
N_1=
4\gamma\{2e^2+(\ell-1)Q\}\chi+
\left[
\frac{2\gamma u\{2\ell(2-u)-u-\gamma\}}{bc}
-8\gamma
\right]\chi^2.
\tag{14}
$$
例如，可将原第二行写成
$$
g_1=l g_0+\chi v,\qquad
v=\left(0,-2(e+\gamma),\frac\gamma b,\frac\gamma c\right),
\quad\tau(v)=-2e.
$$
本图 $N_4(g_0)=2\lambda P_{02}=0$，故完整 $N_1$ 是 $\chi$ 乘 $N_4$ 的真实极化项。以 (12) 代入即可得到 (14)，没有反演 $\chi$。

将 (5)–(10) 代入 (14) 后，两个系数同时给
$$
\boxed{N_1=n\chi(\chi+h),\qquad
n=\frac{32\gamma ke(k+2)^2}{C_3}\in A^\times.}
\tag{15}
$$
这里 $A$ 表示 (9) 的剩余权单位环。

还需保留一个完整 singleton 组合
$$
C=mE_{Be}+\ell\delta E_{Bo}
=\rho(bE_B-cE_C)
=c_0+c_1\chi+c_2\chi^2,
\tag{16}
$$
$$
c_0=l(T_0+2ulQ),\quad
c_1=2\{(2u-1)\theta-\beta\delta\},\quad
c_2=\frac{2u\gamma m}{bc},\qquad
\theta=u-\ell Q=\beta .
$$
源码从完整真 $E_B,E_C$ 实际返回 (16) 的三个系数，未以一个单独必要式替换原 singleton 均值。

## 5. 首先完整处理 ell=1/2 子图

精确权恒等式是
$$
2\ell-1=-\frac{(k+2)(k^2+3k+8)}{k^2(k+3)}.
\tag{17}
$$
因此本图 $\ell=1/2$ 恰对应 $k^2+3k+8=0$，并非一般 W 的未审计头零。

使用已完成的
[P02 零、mu 整、半总权完整原剩余排除](R150-appendix-unit211-W-b0-P02-positive-mu-integral-half-ell-entire-residue-exclusion.md)。
为说明该前置覆盖整个条件支：在其完整二次权代数中，$u=2$ 且
$$
E_1=(5k+16)\chi+8(k+2)\chi^2,\qquad
N_1=(7k+8)\chi+4(7k+8)\chi^2 .
$$
所以
$$
E_1-\frac{2(k+2)}{7k+8}N_1=3(k+4)\chi.
\tag{18}
$$
$7k+8$ 的二次范数为288，模1009非零；(18) 在原理想中迫 $\chi=0$，不是取 radical 后任选一个 $f$ 根。该篇随后在整个二次权域、原 $\mu,\sigma$ 四维环境中，唯一 V8 执行返回原 $q_2,E_2,E_3,NV$ 的普通单位1。执行时间为2026-11-28 21:23:41 UTC，内部9ms、外部11ms；此处直接引用，不重放该八维目标。

因此本篇余图可把 $k^2+3k+8$、即 $l$ 支付为单位。这一支付仅限当前 $P_{02}$ 零且 $\mu$ 整的原条件图；没有移成整个 W 的估值单位定理。

## 6. 不除新的头，取得原 f 一次式

在余图中 $a_0=lT_0$ 为旧单位。利用 (13)、(15)，有完整普通身份
$$
\boxed{
\chi+h=
\frac{(\chi+h)E_1-(a_1+a_2\chi)N_1/n}{a_0}.}
\tag{19}
$$
因此 $\chi+h$ 已在四条原均值的理想中。这里从未先反演 $\chi$ 或 $N_1$ 的某个未付首项；(19) 的分母只有已付的纯权 $a_0,n$。

故本余图的原均值共同零点必须有
$$
f=\frac u2-h.
\tag{20}
$$
这是同一个原 $f$ 的必要恢复，后面两式不能分开选择不同的根。

## 7. 两个显式五次的完整原来源

定义
$$
\begin{aligned}
P_5(k)&=k^5+10k^4+13k^3-40k^2-112k-128,\\
Q_5(k)&=7k^5+54k^4+165k^3+274k^2+260k+96 .
\end{aligned}
\tag{21}
$$
直接由 (13)、(16) 作普通一次除法，得到
$$
E_1(-h)=-\frac{e(k+2)}{2k^3(k+3)^2}P_5,\qquad
C(-h)=-\frac{ue(k+2)}{2k^3(k+3)^2}Q_5 .
\tag{22}
$$
所有前因子均由 (9) 支付。

精确商是
$$
q_E=a_2\chi+a_1-a_2h,\qquad
q_C=c_2\chi+c_1-c_2h,
$$
并且
$$
E_1-q_E(\chi+h)=E_1(-h),\qquad
C-q_C(\chi+h)=C(-h).
\tag{23}
$$
结合 (19)，(22)、(23) 分别给 $P_5,Q_5$ 的完整四原标签；两者都属于同一原均值理想的旧权局部化。没有清掉一个未付公共因子，也没有只保两个消元结果的点集必要性。

## 8. 唯一新 V8 实际返回

源：
[两原五次首次 V8 源](../notes/2026-11-29-unit211-W-b0-P02-positive-mu-integral-two-original-fifths-first-v8-8542.js)。

固定30秒绝对截止；源先保存并计算 SHA-256 后才唯一执行。执行环境为 functions.exec V8，**不是 GitHub Actions**，没有虚构 run/job 或内存读数。

实际 UTC 起止为
$$
2026\text{-}11\text{-}28\ 21{:}36{:}10.379
\quad\text{至}\quad
21{:}36{:}11.365.
$$
内部与外部均986ms。三条数学记录依次完整返回：

- 842ms：同一 $\rho^2=\delta$ 原 Gram、正确 N0 恢复和四条真二次均值。
- 910ms：原一次式 (19)、两个五次与全部四原标签。
- 986ms：$\mathbb F_{1009}[k]$ 的实际 Bézout 常数1，以及四个原普通分子的最终回乘。

每次多项式除法都返回被除式。最终实际得到
$$
s(k)P_5(k)+t(k)Q_5(k)=1.
\tag{24}
$$
再代入上述原四标签，源先核对有理系数的四原1组合。令 $N_i=D_iF_i$ 为四条原均值各自清旧权分母后的普通分子，最后实际核对
$$
\boxed{\sum_{i=1}^4\Omega_i(k,\chi)N_i(k,\chi)=B(k)}
\quad\text{于 }\mathbb F_{1009}[k,\chi],
\tag{25}
$$
其中 $B$ 是最终纯 $k$ 公分母，次数19，全部支持都被 (9)、(17) 的已付因子整除乘回支付。四个 $\Omega_i$ 实际均非零，(25) 是普通原式身份。

累计返回48,306次多项式除法、7次完整双原 Bézout、11个 raw Gram 身份、14个普通原来源、43个最终分母支付检查。证书定义1524B，SHA-256为
0560b58d6d70e0eefb41ecf0faa2e6aa8bda6dbc4153a581095f24ba13ce0cfc；
不保存可重算系数载荷。

源17878B，SHA-256为
0e5b0610e6fd3b4a7d83bcd2b38133d49ff903b86f8a5760720c54f79ee81544。
小回执包含三条实际记录，stdout2172B，SHA-256为
4e10ae04e3d639c4ecb7ac4c57b4ef6e1e8edc873a5cc76659ec986b32edfa1a：
[唯一执行小回执](../notes/2026-11-29-unit211-W-b0-P02-positive-mu-integral-two-original-fifths-first-v8-8542-execution.json)。

未执行此前纸面提过的固定四阶草案，没有重放前置八维、任何旧五次投影或另一个 $\mu$ 极点输入。

## 9. 从剩余原单位到条件赋值结论

假设一个当前原 W/b0 点的 $\mu$ 整而 $P_{02}$ 正阶。由第1节，所有被归约的原 Gram 与谱坐标均整；其剩余满足 (5)–(16)。

若 $\bar\ell=1/2$，由第5节的整个原条件支排除。否则 $a_0,n$ 与 (25) 中全部分母均为剩余单位；原四均值为零却由 (25) 得一个非零单位等于0，矛盾。这对任意剩余域扩张和非离散估值都成立，不要求先给某个有限权根或任选一个嵌入。

另一方面 $P_{02}$ 由已整权与旧单位分母构成，所以其估值不能为负。于是 (1) 成立。该结论只使用真实原身份与当前条件整性，没有将物理 $D\ne0$ 的秩条件无证地传到剩余域。
