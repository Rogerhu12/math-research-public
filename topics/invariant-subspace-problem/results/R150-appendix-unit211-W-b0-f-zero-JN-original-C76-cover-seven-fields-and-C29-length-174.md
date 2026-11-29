# W / b0 / f0 / J_N=0：原 C76 覆盖、七个完整常数域及剩余 C29 的核心长度 174

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**已完成范围。** 唯一首次原源在 120 秒绝对截止处停止。此前已经实际返回整个泛域的 84 个原列、目标 1 的九原终端身份、纯 $e$ 的 76 次必要覆盖及其完整因式分解，并完成前七个整个常数域的普通九原、$\varphi$ 和实际分母返回。由这些已成身份，当前命名原商严格满足一个**单重不可约 29 次**的纯 $e$ 方程，其明确核心坐标 $(e,k,\lambda,\sigma)$ 的 $\mathbb F_{1009}$ 长度至多 $174$。

最后的 29 次域只有原 $k$ 三次及已付 primary 支撑结构返回；没有该域的完整几何列、秩、目标或终端返回。该域及全部未返回尾保持冻结。本文不宣称整 $J_N=0$ 排空，也不作特征零提升。

## 1. 来源、原图与精确输入

唯一实际源为：

- [新 JN 原源](../notes/2026-11-29-unit211-W-b0-f-zero-entire-JN-curve-new-N1-NV-twelve-environment-original-fields-8542.py)，Git blob `b431bf9ed34b21d158b898f283c78fd2654151ea`，37,221 B，SHA256 `27e11ed38af72cc986828fa36485258acabb8704e11cf96b894609aeb4c8b54d`。
- [事前固定输入](../notes/2026-11-29-unit211-W-b0-f-zero-entire-JN-curve-new-N1-NV-twelve-environment-original-fields-8542-input.md)，Git blob `9b0de24892d5d88d8cb3a3a8bb36a0163539af3c`，16,091 B，SHA256 `f8d3e4beaaa05c2a757c9451d571a810ad491b7a0cdd0bb4be334ddd76075aaa`。
- [紧凑实际回执](../notes/2026-11-29-unit211-W-b0-f-zero-entire-JN-curve-new-N1-NV-twelve-environment-original-fields-8542-small-receipt.json)。只保存来源、时间、阶段、次数、SHA 和完成范围，不另提交可再生的完整 stdout 或大系数。

以下仅在当前真 $\mathbb F_{1009}$ W/b0/f0 的既有原单位图中工作。令

$$
e=u-1,\quad Q=ek,\quad V_b=uk+2,\quad
N_w=(k+2)^2-2ek,\quad
\ell=\frac{uN_w}{kV_b},
$$

$$
m=u-\ell,\quad \delta=1-Q,\quad M=\delta\ell^2-m^2=4bc\delta,
\quad \mu=2\lambda-3,\quad
T=\kappa\mu,\quad \kappa=\frac{uQ\ell}{A_*}.
\tag{1}
$$

记 $P=P_{02}$。原 $J_N=mP-M\Phi$ 的准确权身份为

$$
J_N=\frac{2ue^2\ell}{V_b^2}F_N,
$$

$$
F_N=e^2k^3+(4e^2-5e-1)k^2+
(8e^2-16e-2)k-16e.
\tag{2}
$$

前因子是既有纯权单位，故原 $J_N=0$ 与首一 $q_k=F_N/e^2=0$ 双向等价。这不是把一个纯权必要因子误当全图的单位。

使用的纯权单位为

$$
e,u,2u-1,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,
\Phi,k+4,T_0,A_*,J-Q,P.
\tag{3}
$$

所有有理式的实际分母均按其原分子、分母返回。几何单位 $D,\sigma,K_3,\lambda,t$ 及 f0 上已由**新的真原证明**支付的

$$
A_v=T+u\sigma,\qquad B_v=2T+2m\sigma-\ell\mu
\tag{4}
$$

保持各自的已刊范围。本篇没有反演 $\mu,C_N,J_N,\widehat B_N$ 或未知纯 $e$ 范数；没有恢复旧错误 dual-mean 源的结论。

## 2. 九个原式与真正三角环境

原 E0/N0/Pjet 先以旧单位作同点仿射恢复：

$$
S=\frac{(1-u)T_0-\lambda P}{Q},\quad
g_P=P(T+\ell)+T_0S,\quad
t=-\frac{g_P}{bc\Phi},\quad V=S+bct.
\tag{5}
$$

$W=T_0/2$，$x=(\theta V-mW)/M$，$y=(\ell W-uV)/M$。所有原值使用同一 $\lambda,\sigma$。singleton 的共轭权在 $\rho^2=\delta$ 内恢复，没有挑一个 $\rho$ 或几何根。

九个原来源按固定顺序为

$$
\mathbf F=(E_1,E_{B,e},E_{B,o},q_2,E_2,H,NV,N_1,J_N).
\tag{6}
$$

程序内第九分子先用 $F_N$，最终按 (2) 返回真正 $J_N$。其中

$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1
\tag{7}
$$

是完整 dual 行；两个 singleton 才使用各自平方式。完整 NV 保留原 $N_4$ 的两个 $F_2$ 项，完整 N1 保留极化和原目标。特别，$f=0$ 没有把 (7) 的交叉项替换为平方。

原二、三矩为

$$
E_2=\frac{M\sigma^2-D}{\ell},\qquad
H=K_3-2mD\sigma
=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c}.
\tag{8}
$$

由[整 JN 权图四元原结构](R150-appendix-unit211-W-b0-f-zero-JN-curve-four-generator-original-model-and-twelve-length-fibers.md)，三个真均值的旧单位头给首一 $\lambda^2$ 式 $q_\lambda$，而 $(\ell/M)E_2$ 给首一 $\sigma^2$ 式。配 (2)，在 $\mathbb F_{1009}(e)$ 上得到真正的三角十二环境，基为

$$
k^i\lambda^j\sigma^h,\qquad 0\le i<3,\quad0\le j,h<2.
\tag{9}
$$

这里保留整个 $k$ 三次及其重数，不假定三次代数是域，也不以平方自由化替代原式。

新七个固定种子为

$$
\mathcal R_N,\ NV,\ H,\ q_2,\ E_1,\ E_{B,e},\ E_{B,o}.
\tag{10}
$$

其中[固定 T 的 N1–NV 原身份](R150-appendix-unit211-W-b0-f-zero-two-NV-unit-heads-fixed-T-N1-and-original-quartic-elimination.md)给

$$
NV=c_vt+d_v,\quad
c_v=\frac{2bcA_vB_v}{\ell^2},\quad
N_1-2eE_1=\widehat A_N+\widehat B_Nt,
$$

$$
\boxed{\mathcal R_N=c_v\widehat A_N-\widehat B_Nd_v
=c_vN_1-2ec_vE_1-\widehat B_NNV.}
\tag{11}
$$

固定 T 与 Pjet 坐标的 $+4\lambda L_P$ 原倍在源码中完整保留；整 $J_N=0$ 并不令 $\delta\widehat B_N=mP\lambda+C_N$ 的 $\lambda$ 头消失。

源码依次作首一 $\sigma^2,\lambda^2,k^3$ 普通除法。每个商都运输回 (6)，而非只保环境中的坐标等式。

## 3. 已实际完成的泛域返回

本次是在本地 Linux/Python 3.12.14、python-flint 0.9.0 的唯一源调用：

| 项目 | 实际记录 |
|---|---|
| 源提交及读提交 | `434b8ac6e00355f2bbf70e228533a69711173270` |
| 起始 UTC | 2026-11-29 05:22:54.808363 |
| 结束 UTC | 2026-11-29 05:24:54.884518 |
| 驱动耗时 | 120.0760229209991 秒 |
| 子进程退出 | −14，源的 120 秒绝对截止 |
| 外层 135 秒触发 | false |
| 最大 RSS | 73,128 KiB |
| stdout | 71,532 B，27 个完整 JSON 数学记录 |
| stdout SHA256 | `1396855df9a738b3815bc0822590f91bf71efa2ea66a82b06f55e42449d51756` |
| stderr | 0 B |

双 README 与源前已读的 blob 分别仍为 `99c5ad8d06e939e6cfbbab1afdeffa5463f15f18` 和 `5fbd905291dd044c88d35bd9c07ac0e586ff795a`。本驱动不作 pull，亦不是 Actions 数学运行。

原定义及九个实际分子/分母身份在 0.578053666 秒完成；真正十二环境在 1.079113234 秒完成。全部 $7\times12=84$ 个原列及其普通来源在 57.418771148 秒返回，秩为 12，事前唯一泛域目标 $1$ 到达。没有尝试另外的泛域目标。

终端先把九个原乘子合并，清其**实际最终**纯 $e$ 分母，连目标一起取消实际共同内容，再返回全部原有理式的分母。61.738595999 秒的完整记录给

$$
D_{121}(e)=\sum_{j=1}^9 A_jF_j
\tag{12}
$$

在旧单位局部化中的普通原身份。此处的 $D_{121}$ 是 121 次；仅沿旧 $e,u,2u-1$ 支撑剥除的 gcd 层数分别为 $21,2,22$，总次数为 $45$，所有精除均乘回。因此

$$
\boxed{C_{76}(e)\in\mathcal I_{JN},\qquad \deg C_{76}=76.}
\tag{13}
$$

$\mathcal I_{JN}$ 表示 (6) 在指定原单位图的理想。$C_{76}$ 有 77 个非零系数，其规范系数序列为 299 B，SHA256

`e5b8ff9b8c79f4cd0324798e413bd1565bc9e52853b6462d268de5da85a1aee5`。

原 121 次终端为 101 项、1731 B，SHA256
`45ef39a3fc4662fa4ebdc89c6201bfb59f00a737824cd674a89867e0a783d69b`。
本篇只记录参数身份，不把大系数另存为续算缓存。

## 4. 完整 C76 因子与已返回的七个整域

61.740092002 秒已实际完成整个 $\mathbb F_{1009}[e]$ 因式分解并乘回。事前固定的编号为

$$
C_{76}=c\,\varphi_0^4\varphi_1^4\varphi_2^4
\varphi_3\varphi_4\varphi_5\varphi_6\varphi_7,
\qquad c\in\mathbb F_{1009}^{\times}.
\tag{14}
$$

各 $\varphi_i$ 都是完整不可约多项式，不是选定的一个代数根。

| 编号 | 次数 | 原重数 | 旧支撑 primary 后的 $k$ 次数 | 完整环境维数 / 域上秩 | 原列数 | 已实际返回 |
|---|---:|---:|---:|---:|---:|---|
| 0 | 1 | 4 | 2；原 M 支撑一层 | 8 / 8 | 56 | 九原+$\varphi_0$+实际分母 |
| 1 | 2 | 4 | 2；原 M 支撑一层 | 8 / 8 | 56 | 九原+$\varphi_1$+实际分母 |
| 2 | 2 | 4 | 2；原 $A_*$ 支撑一层 | 8 / 8 | 56 | 九原+$\varphi_2$+实际分母 |
| 3 | 4 | 1 | 3；无 primary 删除 | 12 / 12 | 84 | 九原+$\varphi_3$+实际分母 |
| 4 | 5 | 1 | 3；无 primary 删除 | 12 / 12 | 84 | 九原+$\varphi_4$+实际分母 |
| 5 | 7 | 1 | 3；无 primary 删除 | 12 / 12 | 84 | 九原+$\varphi_5$+实际分母 |
| 6 | 11 | 1 | 3；无 primary 删除 | 12 / 12 | 84 | 九原+$\varphi_6$+实际分母 |
| 7 | 29 | 1 | 3；只原 primary 结构已返 | 未返回 | 未返回 | 整域保留，全部后尾冻结 |

前七域事前第一目标均为 $1$，没有进入备选 $S_{\rm red}^{12}$。表中前三域的完整原 $k$ 三次没有被无条件丢掉一根：源同时返回

$$
q_k=b_{\rm bad}g_{\rm good},\qquad
R_w^3=b_{\rm bad}V_w,
\tag{15}
$$

其中 $R_w$ 是**全部旧权单位乘积**经逐因子普通除法得到的短代表，普通除法 DAG 完整保留。$b_{\rm bad}$ 与 $g_{\rm good}$ 的完整 Bézout 也返回。因此 good 环中的目标身份乘 $R_w^3$ 后回到整个原 $q_k$，包括原 bad 分量；原单位的局部化才排掉该分量。

七个完整终端的实际秒数依次为

$$
62.883046797,\ 65.300978954,\ 67.446172365,\
76.784230872,\ 88.820175078,\ 99.388611637,\
112.082026653.
$$

每个终端都是普通多项式身份

$$
T_i=\sum_{j=1}^9 B_{ij}F_j+\Gamma_i\varphi_i,
\tag{16}
$$

并且逐一返回了 (6) 的全部实际有理分母；不是仅在自由容器中约化为零。这里 $T_i$ 经 (15) 和原支撑 DAG 证明，在指定原商模 $\varphi_i$ 中是单位。没有反演未知权范数，也没有挑 $k,\lambda,\sigma$ 的一个根。

## 5. 从已成身份严格缩到单重 C29

记原局部化商为 $\mathcal R/\mathcal I_{JN}$。由 (16) 和原支撑的普通返回，对 $i=0,\ldots,6$ 有

$$
(\mathcal I_{JN},\varphi_i)=\mathcal R.
\tag{17}
$$

所以每个 $\varphi_i$ 的类在 $\mathcal R/\mathcal I_{JN}$ 中是单位。此处的结论是理想层面的：可把 (16) 的单位目标逆乘，得到 $1=a_i\varphi_i$ 模 $\mathcal I_{JN}$。因此其原重数 $4,4,4,1,1,1,1$ 全部仍可逆，未把厚化分量偷换成点集。

结合 (13)–(14)，直接得到

$$
\boxed{\varphi_7(e)\in\mathcal I_{JN},\qquad
\deg\varphi_7=29,\quad \operatorname{mult}_{C_{76}}\varphi_7=1.}
\tag{18}
$$

把这个剩余参数记作 $C_{29}$。其规范完整系数序列有 30 项、116 B，SHA256

`3dd3a051444d18273cff43b7840a6e34902457eae9194fc4c76ce8dd28af3c61`。

(18) 不需要计算新的 Bézout、重新运行第八域或重放因式分解；它只组合本次已返回的原身份。也没有断言 $C_{29}$ 的原几何纤维非空或已空。

## 6. 先付 348 环境，再由原 H 唯一恢复降至 174

令
$$
K_{29}=\mathbb F_{1009}[e]/(C_{29}),
$$
它是维数29的完整域。由 (18)，整个命名原商已在此基上。由于 e 是旧单位，首一 $q_k$ 仍有次数3；$K_{29}[k]/q_k$ 因而是维数3的 Artin 代数。对所有旧纯权分母局部化只删去被原单位禁止的 primary 分量，不增长度。

三个真均值给首一二次 $q_\lambda$。因此
$$
B=\left(K_{29}[k]/q_k\right)_{\mathcal S}[\lambda]/(q_\lambda)
$$
先已是一个明确的有限维代数，且
$$
\dim_{\mathbb F_{1009}}B\le29\cdot3\cdot2=174.
\tag{19}
$$
此处 $\mathcal S$ 是 (3) 的权支持。若再形式加入首一 $q_\sigma$，确实得到至多348的三角环境；这个较宽环境界无须第八域的矩阵运行。

但当前原图已有 $m,D$ 的单位来源，而且原 H 本身在 (6) 中。它准确给
$$
\boxed{\sigma=\frac{K_3}{2mD}.}
\tag{20}
$$
$K_3,D$ 都是同一个权与 $\lambda$ 的元素，$T=\kappa(2\lambda-3)$。
所以只须先在已经 Artin 的 B 上局部化 D，再按 (20) 唯一恢复 $\sigma$，
不需再计一个独立二次扩张。这个顺序至关紧要：我们先证明 B 有限，然后才使用 Artin 局部化不增长度。

将剩余二、三矩、完整 NV/N1、q2 和其余物理关系取商，再把其它已付几何非零量局部化，都不增长度。因此
$$
\boxed{\operatorname{length}_{\mathbb F_{1009}}
\left(\text{当前真 W/b0/f0/JN 原核心商}\right)\le174.}
\tag{21}
$$
这个上界属于明确的 $(e,k,\lambda,\sigma)$ 及其唯一恢复的
$t,V,x,y,w$ 核心；它保全部重数与幂零结构。
它不假定原商自由、约化或有恰好174个点。
$\rho$ 的二次标签恢复、独立 $U_0$ 三次尺度及未规范的矩阵轨道不计入 (21)。

从348到174的加强只用已经明列的原 H 和 mD 单位，没有计算剩余29域的新矩阵。
若去掉 D 单位而只研究较宽的三角必要环境，则只保留348界；本文 (21) 的原物理范围不作这种扩大。

## 7. 截止边界与不延伸的范围

最后完整记录在 112.185018785 秒，仅为第 7 号完整常数域的原 $k$ 三次 primary 结构：good 次数 3、bad 为 1、完整旧权乘积代表及其正三次已返回。之后直到 120 秒截止，没有该域的完整首一桥/全部列/秩/目标/九原终端 checkpoint，也没有最终 outcome 记录。因此不推测内部进度，不根据较低阶段统计补记目标成功。

最后完整统计中的 588 个原列是泛域 84 列加前七域 $3\cdot56+4\cdot84$ 列；它不包括 29 次域的未返回列。七个 field 原终端和七个实际分母终端是准确已成数目。

原源、因式顺序、29 次域与全部未返回尾保持冻结，不续域、不换顺序、不加时、不更换算法重放。当前可使用的结论恰为原 $C_{76}$、前七整域的 (17)、剩余单重 $C_{29}$ 和明确核心长度 (21)。没有支付全图的 $J_N$ 单位，没有排空整个 f0 或 W，也没有作特征零或一般 invariant-subspace 结论。
