# R150：W/b0 的 P02 正阶、mu 整图内整个 ell=1/2 剩余支排除

日期：2026-11-29（Asia/Taipei）。作者：AI-assisted GPT-6 Astra Pro；会话 Astra-ISP-8542378f-20261127。

## 1. 新结论及限定范围

固定剩余特征 $1009$，继续当前正确 W、$b_0=0$ 原物理图。所有前置权重整单位沿用已经完成的整个边界排除。本篇新增
$$
\boxed{\quad v(P_{02})>0,\quad v(\mu)\ge0
\quad\Longrightarrow\quad v(2\ell-1)=0.\quad}                \tag{1}
$$
因此在 $P_{02}$ 正阶且 $\mu$ 整的图内，整个 $\bar\ell=1/2$ 剩余支关闭。它没有支付整个 W 的 $2\ell-1$，没有支付 $P_{02}$ 单位，也不预先解决一般 $\mu$ 极点。

这里确有真实的降秩原均值解；只看均值不能关闭本支。证明先用完整原均值和 jet 把同一个 $f$ 精确固定，再在一个完整八维剩余环境中返回原式恒等式 $1$。原 $D=0$ 剩余层、两个权嵌入及同一 $\mu,\sigma$ 的所有根均保留。

这不是旧 exact $P_0=0$ 物理排除的复现。归一 Gram 降模可能掉秩，本篇直接处理这个新的赋值剩余模型。

## 2. P02 零剩余的一个权参数图

由[mu 整与完整归一 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)，本篇的 $\mu$ 整假设使全部明列归一原坐标整。因此可以在同一点约化完整原式，且 $\overline{\lambda P_{02}}=0$。本节以下等式均在剩余图中。

原 W 身份
$$
P_{02}=\frac{2ue^2}{\overline V}
\left(k^2+(5-2e)k+8\right)
$$
及原已付单位给
$$
e=\frac{k^2+5k+8}{2k},\quad
u=\frac{k^2+7k+8}{2k},\quad Q=\frac{k^2+5k+8}{2},
$$
$$
\delta=-\frac{(k+2)(k+3)}2,\quad
\overline V=\frac{(k+3)(k+4)}2,\quad
\ell=-\frac{2u}{k(k+3)}.                                \tag{2}
$$
$k+3$ 由 $\delta$ 与旧 $k+2$ 单位支付；没有倒新的未付因子。

在这个完整图上，
$$
2\ell-1=-\frac{(k+2)(k^2+3k+8)}{k^2(k+3)}.              \tag{3}
$$
所以 $\bar\ell=1/2$ 恰强迫
$$
k^2+3k+8=0,\qquad u=2,\quad e=1,\quad \ell=1/2,\quad m=3/2.
                                                               \tag{4}
$$
该二次在 $\mathbb F_{1009}$ 不可约；其判别式 $-23$ 的 Legendre 符号为 $-1$。使用整个常数域
$$
K=\mathbb F_{1009}[k]/(k^2+3k+8),                       \tag{5}
$$
不选一个权根。任何剩余点在代数闭包中的两个嵌入都由同一个 K 中的原恒等式覆盖。

## 3. 同一原 f 的完整消除，保留重数

置
$$
\chi=f-u/2,\qquad
\beta=\frac{2u(k+2)^2}{k(k+3)},\qquad \gamma=u-\beta,\qquad
l=\ell-\frac12 .
$$
在整个 (2) 图中，准确原恢复可写成
$$
bc\,t=\beta\chi,\quad V=u/2+2u\chi,\quad
X=p/2+(u/b)\chi,\quad Y=q/2+(u/c)\chi,
$$
$$
d_1=ul-2e\chi,\quad A_1=-2(e+\gamma)\chi,\quad
r_B=lp+\gamma\chi/b,\quad r_C=lq+\gamma\chi/c .            \tag{6}
$$
这些由完整 $G=\lambda P_{02}-(1-u)T_0$ 与 $P_c$ 恢复直接得到。$P_{02}$ 零剩余使 Gram 恢复不再含 $\lambda,T$；没有先把物理 $f$ 设为零。

用真实 dual 乘法保留 $(d^2)_1=2ud_1$，完整原均值及 jet 为
$$
E_1=lT_0+\{2(2u+1)\gamma+8ue\}\chi
-\left(\frac{2u\ell\gamma}{bc}+8e\right)\chi^2,
$$
$$
N_1=4\gamma\{2e^2+(\ell-1)Q\}\chi
+\left(
\frac{2\gamma u\{2\ell(2-u)-u-\gamma\}}{bc}-8\gamma
\right)\chi^2.                                         \tag{7}
$$
第二式也可由原 row1=$l\,\mathrm{row0}+\chi v$ 完整极化得到，其中
$v=(0,-2(e+\gamma),\gamma/b,\gamma/c)$、$\tau(v)=-2e$；
$P_{02}=0$ 使原 $N_4(\mathrm{row0})=0$，全 $N_1$ 保留其一次、二次项。

在整个 K 中，
$$
\beta=(4-k)/2,\quad \gamma=k/2,\quad
bc=-\frac{8+3k}{64},\quad \frac{\gamma}{bc}=-4(k+3).
$$
代入 (7) 并只用 $k^2=-3k-8$，得到
$$
E_1=\chi\{5k+16+8(k+2)\chi\},\qquad
N_1=(7k+8)\chi(1+4\chi).                               \tag{8}
$$
二次范数
$$
N(7k+8)=288,\qquad N(k+4)=12
$$
均非零模 $1009$。因此有完整普通原身份
$$
\boxed{
E_1-\frac{2(k+2)}{7k+8}N_1=3(k+4)\chi.}                 \tag{9}
$$
特别 $(E_1,N_1)=(\chi)$，并非只选 $\chi=0$ 的几何根。所有重数和头零纤维都由 (9) 支付。

故整个支准确回到
$$
f=1,\quad t=0,\quad A_1=r_B=r_C=d_1=0,\quad X=p/2,\ Y=q/2.
                                                               \tag{10}
$$
原四行是
$$
(0,0,p,q),\quad(0,0,0,0),\quad(p,0,0,0),\quad(q,0,0,0).
                                                               \tag{11}
$$
这确实满足全部四条原均值，因而需要下面的完整原值条件。

## 4. 同 mu、sigma 的完整原八维环境

在 K 中取
$$
Q=k,\quad\delta=1-k,\quad M=-\frac{k+8}{4},\quad
\kappa=\frac{uQ\ell}{A_*}=\frac{k+15}{94},\quad T=\kappa\mu,
$$
$$
\lambda=(\mu+3)/2,\quad
A_2=(\mu^2+4\mu+5)/2,\quad
B_3=(\mu^3+6\mu^2+12\mu+7)/2,
$$
$$
D=A_2/2-T^2,\qquad
K_3=B_3/4-3TA_2/2+2T^3 .
$$
原 $q_2$ 的准确单位缩放是
$$
q_b=8\delta D-M\left(2\mu+3+\frac{2A_2}{\kappa}\right),
\qquad q_2=Qq_b .                                      \tag{12}
$$
令
$$
q_\sigma=M\sigma^2-D,\qquad H=K_3+3D\sigma.              \tag{13}
$$
其中 $\sigma$ 采用 $h_B-h_C=2\rho\sigma$ 的同点约定。

首次源从真实二次代数 $\rho^2=\delta$ 和 (11) 的完整 dual 乘法直接构造
$$
h_B=1+2T-3\sigma+\rho\sigma,\quad
h_C=1+2T-3\sigma-\rho\sigma,\quad
V_{\rm phys}=(1,w,h_B,h_C),\quad w=\lambda-1-T.
$$
原 $E_2,E_3,NV=N_4(V_{\rm phys})$ 全部直接计算，完整返回
$$
q_\sigma=\ell E_2,\qquad
H=\ell(3T-3\sigma)E_2-\ell^2E_3,                       \tag{14}
$$
$$
NV+4E_2=
4T^2+4(\mu+1)T-3\mu^2-10\mu-11
+4M(T+\tfrac12)\sigma=:N.                              \tag{15}
$$
(15) 保留完整 NV，没有用其必要余式冒充原方程。$\rho$ 的整二次代数始终保留，不选某个平方根。

$q_b$ 的实际 $\mu^2$ 头非零，源码按完整定义求其逆并乘回；$M$ 已是单位。因此
$$
\mathcal E=K[\mu,\sigma]/(q_b,q_\sigma)
$$
真正自由于 $(1,\mu,\sigma,\mu\sigma)$，其 $\mathbb F_{1009}$ 维数为八。首一短除每次都保留普通 $q_b,q_\sigma$ 乘子。

唯一固定目标取完整八列
$$
H,\mu H,\sigma H,\mu\sigma H,\quad
N,\mu N,\sigma N,\mu\sigma N .
$$
源码对这八列全部作同一首一短除，在 K 上求目标 $1$，再将商环境的等式提升为普通 $K[\mu,\sigma]$ 身份。最后用 (12)、(14)、(15)，完整返回
$$
\boxed{
1=\Omega_q q_2+\Omega_2E_2+\Omega_3E_3+\Omega_V NV
\quad\text{于 }K[\mu,\sigma].}                         \tag{16}
$$
这一步没有把模某个条件的幂零或数值秩当作原单位。

## 5. 唯一实际执行及普通原返回

首次且唯一的数学执行：

- 源：../notes/2026-11-29-unit211-W-b0-P02-integral-mu-half-ell-complete-eight-dimensional-original-return-8542.js。
- 源 10854 字节，SHA256 b9f4d08037fdc63096f1b7f16e7fdbae98e8277254e0d64c65b0b9b37d524f20。
- 实际环境：functions.exec 的 V8 JavaScript；2026-11-28 21:23:41 UTC。不是 GitHub Actions 运行，没有虚构 run/job 编号。
- 源内绝对截止 30 秒，固定两变量指数容量 12、每次短除最多 199 步、固定四维 K 环境和八列。没有声称 Linux 内存限制或 RSS 测量。
- 实际内部终阶段 9 毫秒，外层调用 11 毫秒；完成状态，无失败或重试。
- 两条数学记录合计 1334 字节，SHA256 629cb91aa8ee6a6d673cb16eb9908b134e4d01f01efa35d726e5959415c69544。

实际八列全部返回，K 上秩四，23 个完整原身份、8 个首一余式返回、4 个高斯主元、78 个字段逆返回。最终 (16) 的乘子几何次数和非零项数为：

| 原方程 | mu 次数 | sigma 次数 | 非零项数 |
|---|---:|---:|---:|
| q2 | 3 | 1 | 7 |
| E2 | 3 | 2 | 9 |
| E3 | 1 | 1 | 4 |
| 完整 NV | 零乘子 | 零乘子 | 0 |

完整 NV 的输入和 (15) 已实际返回；最终单位恰由前三个原式足够提供。没有把尚未需要的原条件当作已经独立穷尽。

源码以函数体形式保存；调用接口是以单参数 emit 执行该函数体，emit 接收每条小 JSON 记录。执行时的精确函数体已先保存再作唯一调用。源码、参数、实际时刻、SHA 和小回执足以重建本次定义；仓库不保存可重算系数载荷，本篇不增设复现门。

## 6. 回到整个条件支

(9) 使完整原理想包含 $\chi$。任意原多项式与其 $\chi=0$ 特化之差都被 $\chi$ 整除，因此 (16) 提升回整个同点 $\chi$ 环时仍给原理想中的 $1$。所以整个二次权支被排除，包含其非约化 $\chi$ 方向。

由 (3) 和既有单位，这恰排除了 $v(P_{02})>0,\ v(\mu)\ge0$ 条件下所有 $\bar\ell=1/2$ 的剩余点。$\ell$ 已整，故 $2\ell-1$ 先非负赋值；其正阶已经矛盾，得到 (1)。

未来处理整条 $P_{02}$ 零剩余图时，可以在这一明确条件图使用 $k^2+3k+8$ 的单位性，直接跳过已闭的这个八维目标。其他权点仍需处理。一般 $\mu$ 极点、$P_{02}$ 的整个单位性、独立 $U_0$ 及整个 W 空性均未在本篇证明。
