# W / b0 / f0 / Bv0：新完整 N1 三阶原范数及新支持的全部整域

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**这是一个尚未执行的新输入。** 唯一泛型目标是此前 Bv 输入未使用的完整原 N1：在已刊首一 $\xi$ 三次环境中，固定其三个基倍、三阶范数和首伴随。若新范数非零，则第一次分解本次新纯 $\mu$ 支持，并在每个完整常数域加入包含 N1 的六个原种子及全部三个基倍。没有恢复含错误 E1 的旧泛覆盖、旧五种子十五列或旧十四域尾。

## 1. 冻结源、唯一预算与未执行状态

- basename：2026-11-29-unit211-W-b0-f-positive-Bv-zero-new-true-N1-threefold-norm-full-fields-mod1009-8542.py
- Git blob：f007df943c40b1f5ace1f2536bf32f644c3c5c22
- 字节数：33213
- SHA256：dccbc7b16f8652f2388090fe4704381d35b234424305c1b4afed12da7cfb2268
- 数学依赖源：零。完整原坐标、正确 dual Gram、原 N4、系数运算和全部普通返回均自含。
- 唯一预算：内层绝对 120 秒、地址空间 1 GiB，外层 135 秒。截止在导入 flint 前设置，源中只有一次 timer 设置。
- 静态准备仅作源码字符串、AST 语法读取、统计键检查和 create/fetch 字节匹配；没有导入或执行数学源，执行次数为 0。

源由主线程发布后唯一执行。若任何步骤触界，所有未返回尾冻结；不改变次序、种子、目标、算法或预算继续。

## 2. 原图与此前撤回内容的边界

工作于已刊特征 $1009$ 的 W/b0 原单位图，另加

$$
f=0,\qquad
B_v=2T+2m\sigma-\ell\mu=0,\qquad
\mu=2\lambda-3.
\tag{1}
$$

约定 $\sigma=(h_C-h_B)/(2\rho)$，$\rho^2=\delta$。当前图中

$$
u,e=u-1,Q,\delta,\ell,m,M,P_{02},T_0,\Phi,A_*,J-Q,2u-1
$$

以及已刊全部 W 权分母和 $D,\sigma,K_3,\lambda,t$ 均有原单位来源。
Bv0 特有的 $\mu,\mathfrak b,\mathfrak y,c_J$ 单位只按下列原值证明使用：

- [Bv0 的 J 单位及完整 NV 首一二次](../results/R150-appendix-unit211-W-b0-Bv-zero-J-unit-and-f-zero-full-NV-monic-mu-two.md)；
- [Bv0 的显式 mu 与谱移位单位](../results/R150-appendix-unit211-W-b0-Bv-zero-explicit-mu-and-singleton-shift-units.md)。

新第一 NV 因子的真实排除见

- [特征 1009 原第一因子排除](../results/R150-appendix-unit211-W-b0-f-zero-entire-first-NV-factor-original-N1-norm-exclusion.md)；
- [赋值分离与准确补图单位](../results/R150-appendix-unit211-W-b0-first-NV-head-1009-valuation-separation-and-characteristic-zero-exclusion.md)。

只取其中当前 Fp 原商的单位后果：$A_{\rm NV}=T+u\sigma$ 在 f0 原商中为单位。恒等式

$$
2A_{\rm NV}-B_v=\ell(\mu+2\sigma)
\tag{2}
$$

故在本 Bv0 图中 $\mu+2\sigma$ 为单位。本源仅将其分子追加到最后的**正支持目标**，不对它求逆。

含错误普通 mean(row1) 的 e207 泛覆盖 C124 及整个 Bv 排除仍然撤回。本源不读取或再生 C124、其因子或旧十四域。Bv 自身从不作为单位；也不使用 G36 的模单位或整个 W 的全局 $\mu$ 单位。

## 3. 有效的 mu / xi 原参数图及首一三次

沿用已刊纯原接口

[mu 参数首一 xi 三次与 NV 原来源](../results/R150-appendix-unit211-W-b0-Bv-zero-mu-parameter-monic-xi-cubic-and-original-NV-interface.md)。

记

$$
\mathfrak b=2\mu^2+7\mu+7,\quad
\mathfrak y=2\mu+3,\quad
\mathfrak n=\mu^3-9\mu-14,
$$

$$
c_J=2-\xi,\quad C_\kappa=\mathfrak n-\xi\mathfrak b,\quad
\kappa=\frac{C_\kappa}{2\mu^3},\quad
u=\frac{C_\kappa\mathfrak y}{\mu^2c_J\mathfrak b},\quad
\ell=\kappa(\xi+2).
\tag{3}
$$

再令

$$
e=u-1,\quad s=2u-1,\quad B_w=s-\xi,\quad C_w=u\xi-s,\quad
N_w=(2-\xi)B_w+C_w,
$$

$$
k=\frac{2B_w}{C_w},\quad Q=ek,\quad
V_{\rm bar}=uk+2,\quad \delta=1-Q,\quad m=u-\ell,
$$

$$
M=\delta\ell^2-m^2,\quad bc=\frac M{4\delta},\quad a=1-\ell,
$$

$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$

$$
P=P_{02}=(2-3u)V_2-Qu+2u^3,\quad
\Phi=T_0+4u-4+Q,\quad\theta=u-\ell Q.
\tag{4}
$$

这里

$$
E_W=(\ell/u-2+\xi)B_w-C_w
$$

与原权条件等价。显示普通身份是

$$
\begin{aligned}
W_3={}&2\mathfrak y C_\kappa[(\xi+2)\mathfrak b-\mu\mathfrak y]\\
&-\mu^2(\xi+1)(4-\xi^2)\mathfrak b^2
-2\mu^3\mathfrak b\mathfrak y(\xi^2-\xi-1)\\
={}&2\mu^3\mathfrak b\mathfrak y E_W.
\end{aligned}
\tag{5}
$$

因此

$$
q_\xi=\frac{W_3}{\mu^2\mathfrak b^2}
=\xi^3+a_2(\mu)\xi^2+a_1(\mu)\xi+a_0(\mu)
\tag{6}
$$

在 $\mathbb F_{1009}[\mu,(\mu\mathfrak b\mathfrak y)^{-1}]$ 上首一。

原 W 权式和 $\kappa A_*=uQ\ell$ 在新恢复中是模 $W_3$ 的关系。源保留其完整 ordinary $W_3$ 乘子，不把它们当作自由有理函数环中恒为零。所有会用到这些关系的剩余原种子也保留这一乘子。

原 $F_3,R_H$ 恰由 (3) 恒等消去；完整 $E_2$ 未消去，仍作为后面的原种子。所有 $\xi$ 根和三次商的幂零结构保留，$\xi$ 依赖旧单位的范数从不求逆。

## 4. 同点原恢复、正确 E1 与完整新 N1

设

$$
\lambda=\frac{\mu+3}{2},\quad
T=\kappa\mu,\quad \sigma=\frac{\kappa\xi\mu}{2m},\quad
w=\lambda-1-T,
$$

$$
S=\frac{(1-u)T_0-\lambda P}{Q},\quad
H_0=T_0-2\kappa Q,\quad
L_0=P\ell+\kappa[2(1-u)T_0-3P],
$$

$$
t=-\frac{H_0S+L_0}{bc\Phi},\qquad
V=S+bct,\quad W_1=T_0/2,
$$

$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M}.
\tag{7}
$$

原 N0 的常数是 $(1-u)T_0$。全部分母按原单位清单逐项返回。

在 $\rho^2=\delta$ 的完整二坐标代数取

$$
b=\ell/2+m\rho/(2\delta),\quad c=\ell/2-m\rho/(2\delta),\quad
p=1+\rho,\ q=1-\rho,\ X=x+\rho y,\ Y=x-\rho y.
$$

真 Gram 行

$$
g_0=(0,0,p,q),\quad g_1=(0,-2S,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0),
$$

$$
r_B=X-ap-ct,\qquad r_C=Y-aq-bt
$$

始终用 dual 乘法 $(vz)_1=v_0z_1+v_1z_0$。
令 $d=DK\mathbf1$、$F_2=\tau(d)$，源码返回 $F_2=0$。
**真正 E1 是**

$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
\tag{8}
$$

普通 singleton 均值函数只允许第 2、3 行，不能被第 1 行调用。

完整

$$
N_4(z)=2\tau(dz^2)-F_2\tau(z^2)
-4\tau(z)\tau(dz)+2F_2\tau(z)^2+\tau(zDK(z))
$$

给新原条件

$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP.
\tag{9}
$$

源另外独立返回整个 f0 的紧凑极化和线性组合，避免靠变量命名推断真原来源：

$$
\begin{aligned}
N_1=4\{&
S_2-uU_2+aQV-\tfrac12VT_0+aeT_0\\
&+bct[T_0+(2u-1)x-3\delta y-aQ-ut/2]\}
-4\lambda wP,
\end{aligned}
\tag{10}
$$

$$
N_1-2eE_1=A_N+B_Nt,\qquad
B_N=4bc[W_1-x_0-\delta y_0-2e^2-\lambda\Phi].
\tag{11}
$$

$U_2=bX^2+cY^2$、$S_2=bpX^2+cqY^2$；$x_0,y_0,A_N$ 按

[全 f0 真 N1−2eE1 一次式](../results/R150-appendix-unit211-W-b0-f-zero-true-N1-minus-two-e-E1-linear-t-and-original-transport.md)。

W 的 $-\lambda\Phi$ 项不丢，$B_N$ 的所有零点保留。

固定八原顺序为

$$
(q_2,E_2,H,NV,E_1,E_{B,e},E_{B,o},N_1).
\tag{12}
$$

其中 $NV=N_4(1,w,h_B,h_C)$ 保完整 F2 两项，
$H=K_3-2mD\sigma$、$E_2=(M\sigma^2-D)/\ell$，与真实二、三矩的普通关系全返回。$q_2$ 从完整原值定义构造，不借旧 F104。

## 5. 唯一泛型新目标：N1 的三阶范数

写 $N_1=n_N/d_N$，$d_N$ 为原已付分母。
在真正自由三元环境

$$
\mathcal B=
\mathbb F_{1009}[\mu,(\mu\mathfrak b\mathfrak y)^{-1}]
[\xi]/(q_\xi)
\tag{13}
$$

中，仅取 $n_N,\xi n_N,\xi^2n_N$。每列短除完整返回

$$
\xi^j n_N=\sum_{i=0}^2 M_{ij}\xi^i+Q_jq_\xi,\qquad j=0,1,2.
$$

固定

$$
\Delta_N=\det M,\qquad
c=\operatorname{adj}(M)e_0,\qquad C=\sum_{j=0}^2c_j\xi^j.
$$

直接三阶 determinant 和首伴随返回全部三坐标，不用高斯主元决定原单位。
若 $\Delta_N=0$，源立即保留整个本图并结束，不切换泛型目标。

若非零，普通短除返回

$$
n_NC-\Delta_N=Q_Nq_\xi,
$$

所以完整普通原身份为

$$
\boxed{
\Delta_N=d_NC\,N_1-\frac{Q_N}{\mu^2\mathfrak b^2}W_3.
}
\tag{14}
$$

两个实际 raw 乘子合并后，才清其全部纯 $\mu$ 分母。
只同时约去目标与**全部实际原乘子**的共同纯 $\mu$ 内容，并重新普通回乘；不把共同因子的零面当单位删除。

随后乘回所有非零 raw 乘子实际使用的原分母，回到普通
$\mathbb F_{1009}[\mu,\xi]$ 的八原分子及 $W_3$。
泛型其它七原乘子允许为零，源码明确记录其实际非零指标。

仅剥离已付纯参数 $\mu,\mathfrak b,\mathfrak y$ 的支持，得到本次新纯 $\mu$ 必要式 $C_N(\mu)$。这里没有未付 $\xi$ 头逆或旧支持范数逆；没有预报其次数、非零性、因子或空性。

## 6. 只在新 C_N 的完整常数域构造六种子十八列

若新支持为非零常数，由 (14) 的完整原返回结束当前命名图。
否则第一次完整分解 $C_N$，全因子与重数乘回，再按次数及完整系数固定排序处理全部整域

$$
K_\phi=\mathbb F_{1009}[\mu]/(\phi).
$$

这些是本次新范数的因子，不是旧 C124 或旧十四域。

每域先用普通多项式测试原旧单位是否恒零；若恒零，实际返回
$S_{\rm atom}=\phi U$，从而排整个 $\xi$ 纤维。
否则保留完整首一三次 $K_\phi[\xi]/(q_\xi)$，不取某个根、不取 radical、不反演任意 $\xi$ 多项式。

新六个固定种子为

$$
(N_1,E_*,\widehat N,E_1,E_{B,e},E_{B,o}),
\tag{15}
$$

$$
E_*=4m^2\ell E_2
=\kappa^2\mu^2(4m^2+M\xi^2)-4m^2\ell A_2,
$$

$$
\widehat N=\mathfrak yS+u c_JwG_v,\quad
G_v=\frac{-uT-(u^2-\ell^2Q)\sigma}{\ell}.
$$

已刊完整来源为

$$
Q_B=-\frac{q_2}{uQM}-\frac{8m^2}{M}E_2,\qquad
\widehat N=
\frac{u c_J}{2}NV+\frac{uS}{2\ell}Q_B-\frac{u c_JS}{\ell}E_2.
\tag{16}
$$

由于原 W 在此坐标只模 $W_3$ 成立，源将每条 (15) 完整写成
“八原乘子加 $W_3$ 乘子”，再清所有实际分母得到普通多项式桥。
没有把 (16) 的商中成立偷换成裸自由环等式。

按 $\xi$ 次幂外层 $0,1,2$、种子内层 (15) 的固定顺序，构造全部 **18 列**。
每个原列与全部线性运算在三坐标逐项回乘，完整三次重数保留。

## 7. 固定正目标、全部 old-atom DAG 与普通十源返回

每域只按预定次序测试

$$
1,\qquad S_{\rm red}^3.
\tag{17}
$$

$S_{\rm red}$ 是所有当前已付原支持分子的乘积逐 atom 除 $q_\xi$ 所得余式。
每一步保留普通商并逐系数返回
$r_{\rm old}\cdot S_{\rm atom}=Qq_\xi+r_{\rm new}$。
故在原商中 $S_{\rm red}$ 与原支持乘积同余，不是某个支持范数，也不是任意选出的多项式。

支持包括原 W 权分母、$D,\sigma,K_3,\lambda,t$，以及 (2) 仅在当前 f0/Bv0 已付的新 $\mu+2\sigma$。
所有 $\xi$ 依赖支持都只用于正目标，不被求逆。
若 (17) 两者都未实际返回，整个该域及其所有重数保留，不能换目标或选择根。

若返回，按真实 18 列组合恢复种子乘子，重新做完整 ordinary $q_\xi$ 除法。
合并八个原分子乘子与 $W_3$ 乘子后，把全部 $K_\phi$ 系数提升为
$\deg_\mu<\deg\phi$ 的代表，差式准确除 $\phi$，最后返回

$$
\boxed{
T_{\rm target}
=\sum_{j=0}^7\Omega_j N_j+\Omega_WW_3+\Omega_\phi\phi
}
\quad\text{于 }\mathbb F_{1009}[\mu,\xi].
\tag{18}
$$

同时逐项乘回全部实际原分母，回到 (12) 的同点有理原式。
这才记录该整域原目标完成；三坐标秩或内部求逆本身不替代 (18)。

## 8. 全重数闭合的准确逻辑

当目标是 $S_{\rm red}^3$ 时，由上一节普通 atom DAG，在
$(\mathcal I,\phi,W_3)$ 商里 $S_{\rm red}$ 是旧原单位乘积，所以 (18) 给整个对应原商为零。
于是存在原来源的 $\phi$ 单位关系；不是只知道 reduced 点集空。

因此如果实际新覆盖为

$$
C_N=c\prod_\phi\phi^{e_\phi},
$$

每个完成域都使 $\phi$ 在原商中为单位，故可消去其**完整原幂** $\phi^{e_\phi}$。
等价地，可以先分 primary 后作有限几何级数提升。
只有所有新因子都有普通原单位返回时，才结合泛型 (14) 排整个命名 Bv0/f0 图。

任一个未返回域、非单位目标或资源停止都必须完整保留。
当前没有实际新覆盖、次数、秩、因子或空性结果。

## 9. 与旧目标严格分开

本源新增的是完整 N1 的三阶范数，以及该新支持上含 N1 的十八列。
不再生旧五种子泛矩阵、C124、旧十四域或三个 C14/C17/C20，不恢复已冻结的 f0/first-NV 任何投影或域尾。
旧错 E1 helper 完全不存在，普通 singleton 函数显式禁止第 1 行。

所有预算与次序在源冻结前固定。整个执行及发布仍由主线程统一办理。
输出只保留小 profile、计时、计数与完整返回是否到达；不把可重算的全部系数或 raw stdout 当作公开回执重新存储。
本输入不主张特征零空性、整个 W 空性或通常 Hilbert 不变子空间结论。
