# W/b0 的整个 f−u 正赋值边界排除与原 1009 单位

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 已证结论与准确范围

在当前 W/b0 原图及其已经付清的 $1009$ 赋值边界上，
$$
v_{1009}(f-u)=0.                                           \tag{1}
$$
所以 $f-u$ 是该原图的 $1009$ 单位。证明使用已经成立的归一化原 Gram 坐标整性与整个 $t$ 正阶排除，再以一个新的同点二元原模型排除剩余 $f=u$ 图。

本次唯一实际执行完整处理了固定投影的全部九个原有限域：三个整域由既有权单位禁掉，其余六个整域均在同一个 $k$ 多项式环中返回原单位。没有保留域，没有换点、重试、增加预算或执行旧特征零 $f=u$ 投影。

结论 (1) **不支付** $\mu=2\lambda-3$、$f$ 或 $G_{36}$ 的 $1009$ 单位性，也不宣称整个 W 空。它不是把一个模幂零结论提升为 QQ 原理想；它直接排除当前允许赋值的全部 $f-u$ 零剩余点。

本篇使用：

- [全部归一化原 Gram 坐标整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)；
- [整个 t 正阶排除](R150-appendix-unit211-W-b0-entire-t-positive-exclusion-and-original-t-1009-unit.md)；
- [fu 原均值单位与同 v 首一二次环境](R150-appendix-unit211-W-b0-fu-residue-complete-mean-units-and-same-v-monic-two-environment.md)；
- [本次冻结输入](../notes/2026-11-29-unit211-W-b0-f-minus-u-positive-two-generator-original-minors-8542-input.md)与[自含源](../notes/2026-11-29-unit211-W-b0-f-minus-u-positive-two-generator-original-minors-8542.py)；
- [实际小回执](../notes/2026-11-29-unit211-W-b0-f-minus-u-positive-two-generator-original-minors-8542-execution.json)。

## 2. 从正赋值到整个原 fu 剩余图

$f,u$ 都整。若 $v(f-u)>0$，在同一个剩余域中有 $f=u$。不假定该剩余域只有一个模根，也不假定赋值离散。

以下略去剩余横线，保留当前 W 权定义
$$
e=u-1,\quad Q=ek,\quad\delta=1-Q,\quad\overline V=uk+2,
$$
$$
\ell=\frac{u((k+2)^2-2ek)}{k\overline V},\quad
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
T_0=2u-\ell Q-2u^2,\quad J=2u(1-u)+\ell Q,\quad
A_*=4uQ-J,\quad\Phi=T_0+4u-4+Q,
$$
$$
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3,\qquad
\kappa=\frac{uQ\ell}{A_*}.
$$
所有本次分母都是已经付清的纯权单位，或下文仅在整个 fu 剩余图上由真均值付清的单位。源对实际最终分母逐项检查这种支持，并检查剩余有理常数为 $1009$ 单位。

真实均值有完整身份
$$
E_1-(bE_B+cE_C)+(1-\ell)E_0
=4(f-u)A_1+2bc\,t(4x-4f-t).                                \tag{2}
$$
当前 $bc,t$ 都是单位。在 $f=u$ 上，(2) 因而给
$$
x=u+t/4.
$$
置
$$
v=t-2,\quad \xi=y-\tfrac12,\quad
\theta=u-\ell Q,\quad r_0=e+(1-\ell)Q=\theta-\delta,
$$
$$
H=(1-\ell)\delta u-m\theta .
$$
完整均值精确变为
$$
E_0=-\tfrac12(4\theta\xi+uv),                               \tag{3}
$$
$$
E_{B,e}=r_0-Q/2+(2\ell-1)v^2/8-mv\xi-2\delta\xi^2,
$$
$$
\delta E_{B,o}=r_0-(1-\ell)\delta v\xi-mv^2/4.               \tag{4}
$$
这些是 W 的原式，不将 Phi 特有的 $r_0=e(2u-3)$ 移入 W。

完整零头分裂如下。若 $\theta=0$，(3) 给 $v=0$，而
$r_0=-\delta$ 与 (4) 矛盾。因此 $\theta$ 是本支单位。若 $v=0$，
则 $\xi=0$，(4) 和偶部同时迫 $r_0=0$ 与 $Q=0$，又矛盾。
所以
$$
\xi=-uv/(4\theta),\qquad
4\theta\delta E_{B,o}=Hv^2+4\theta r_0.                     \tag{5}
$$
若 $r_0=0$，则 $\theta=\delta$，且
$H=-\delta\ell e$ 为旧单位；(5) 与 $v\ne0$ 矛盾。
最后 (5) 付 $H\ne0$。故 $\theta,r_0,H$ 的整个零面都已由原均值排除，没有暗取新开图。

## 3. 同一个 v 的首一环境与全部原值

定义
$$
P=(2\ell-1)\theta^2+2mu\theta-\delta u^2,
$$
$$
q_v=v^2+c_v,\quad c_v=\frac{4\theta r_0}{H},
\qquad
F=r_0P-2\theta(r_0-Q/2)H.
$$
源完整返回普通原身份
$$
q_v=\frac{4\theta\delta}{H}E_{B,o},\qquad
F=P\delta E_{B,o}-2\theta H E_{B,e}.                        \tag{6}
$$
反向
$$
E_{B,o}=\frac{H}{4\theta\delta}q_v,\qquad
E_{B,e}=\frac{P}{8\theta^2}q_v-\frac{F}{2\theta H}.
$$
所以既没有除未知均值首项，也没有把两个不同 $v$ 根拼接为同一个解。

令
$$
a_c=u(\tfrac12-\ell)+2bc,\qquad a_v=bc\,r_0/\theta.
$$
同一点原恢复为
$$
V=u(\ell+\tfrac12)+\frac{M}{4\theta}v,\qquad
A_1/2=a_c+a_vv.
$$
原 $N_0$ 与 $P_{\rm jet}$ 给
$$
\lambda=\lambda_c+\lambda_vv,\qquad T=T_c+T_vv,
$$
$$
P_{02}\lambda_c=T_0+Q[u(\ell-\tfrac12)+2bc],\quad
P_{02}\lambda_v=Qa_v,
$$
$$
P_{02}T_c=T_0a_c-\ell P_{02}-2bc\Phi,\quad
P_{02}T_v=T_0a_v-bc\Phi.                                   \tag{7}
$$
本次源从真正的 $\rho^2=\delta$ Gram 乘法完整返回
$N_4(g_0)=2\lambda P_{02}$、
$P_{\rm jet}=3(\lambda-1-T)P_{02}$ 及 $P_2(g_0)=P_{02}$；
没有采用错误的 $(1-\ell)T_0$ 代替原 N0 常数。

四条完整原种子为
$$
\mathcal L=T-\kappa(2\lambda-3),\quad N_1,\quad NS,\quad PS. \tag{8}
$$
其中 $b_0=2mA_*\mathcal L$；$N_1$ 是完整 N4 极化误差，$NS,PS$ 是完整两 singleton 加权原 N/P 误差。实际对
$$
(E_{B,e},E_{B,o},b_0,N_1,NS,PS)                             \tag{9}
$$
得到的 $v$ 次数为 $(2,2,1,2,3,3)$。真 germ 平方采用第二坐标 $2d_0d_1$；三条完整原值的共轭奇部均实际为零。

把 (8) 各乘 $1,v$ 后，只按同一个首一 $q_v$ 普通短除，得到自由二元环境的八列 $c_i=(a_i,b_i)^t$，$0\le i<8$。
所有八次短除、相应原来源以及全部 $28$ 个新二阶 minor 均完整乘回 (9)。
加上 (6) 的 $F$，共得到 $29$ 条有原六源标签的必要纯权标量。

若 $v^{s_i}R_i=\widehat c_i+Q_iq_v$，则二阶 minor 的准确来源是
$$
\det(c_i,c_j)
=b_jv^{s_i}R_i-b_iv^{s_j}R_j
 -(b_jQ_i-b_iQ_j)q_v.                                     \tag{10}
$$
最后仍通过 (6) 回原 $E_{B,o}$。没有反演 $\mathcal L$ 的一次头。

令 $P_0,P_1,P_2$ 表示按既有单位支持归一后的前三条标量。
它们分别来自 $F$、$\mathcal L$ 的同 $v$ 范数，以及
$\mathcal L,N_1$ 两原余行的交叉。首次实际为：

| 索引 | 新原来源 | $(\deg_u,\deg_k)$ | 总次数 | 项数 |
|---:|---|---:|---:|---:|
| 0 | 完整均值权式 $F$ | $(5,6)$ | 8 | 29 |
| 1 | 八列中的 $(0,1)$ minor，即同 $v$ 的 $\operatorname{Norm}(\mathcal L)$ | $(12,15)$ | 21 | 147 |
| 2 | 八列中的 $(0,2)$ minor，即 $\mathcal L/N_1$ 同点交叉 | $(14,17)$ | 25 | 197 |

这里“归一”只剥已付支持；每个原多项式仍保完整乘回尺度。并非将归一前的方程直接除以一个未知因子。

## 4. 唯一固定 k 投影保留全部降头纤维

本次预定投影只使用 $P_0,P_1$，固定 $k$ 容量为 $(6,15)$，
即一个 $21$ 阶 Sylvester。源以原多项式 Bareiss 精除和完整 $21$ 坐标返回
$$
A(u,k)P_0(u,k)+B(u,k)P_1(u,k)=R(u).                         \tag{11}
$$
临时主元只作完整整除，不当权单位。实际降次或两个首项同时为零的全部纤维仍由 (11) 保留；没有在看到结果后改投影容量或换 pair。

实际 $R\in\mathbb F_{1009}[u]$ 非零，次数 $83$、$83$ 个非零系数，
规范 profile SHA256：
$$
\texttt{927e84126fa0f80bd6869d81e79fb4e8bd2a0caddf45dafeb2af7576cf849c5a}.
$$
完整因式分解乘回，按执行排序得到：

| 域索引 | 原因子次数 | 投影重数 | 整个域的实际处理 |
|---:|---:|---:|---|
| 0 | 1 | 1 | 原单位 $u$ 等恒零，整域不存在 |
| 1 | 1 | 1 | 同 $k$ 三新标量原 Bézout 为 1 |
| 2 | 1 | 36 | 原单位 $2u-1$、$J-Q$ 等恒零，整域不存在 |
| 3 | 1 | 1 | 同 $k$ 三新标量原 Bézout 为 1 |
| 4 | 1 | 1 | 同 $k$ 三新标量原 Bézout 为 1 |
| 5 | 1 | 1 | 同 $k$ 三新标量原 Bézout 为 1 |
| 6 | 1 | 21 | 原单位 $e,Q$ 等恒零，整域不存在 |
| 7 | 3 | 1 | 全三次域，同 $k$ 三新标量原 Bézout 为 1 |
| 8 | 18 | 1 | 全十八次域，同 $k$ 三新标量原 Bézout 为 1 |

全部次数与重数之和为 $83$。只禁整个原域上恒零的已付单位；
没有选择一个 $u$ 根、删除新 leading 系数为零的点或只检查一个嵌入。
投影的高重数完整记录；排除允许剩余点不需要把它们当成约化 QQ 原分量。

## 5. 六个整域的原六源与全部分母返回

对每个余域
$$
K_i=\mathbb F_{1009}[u]/(\phi_i),\qquad i=1,3,4,5,7,8,
$$
源把全部 $29$ 个标量和它们的六原乘子一起专门化。
所有系数逆都在整个 $K_i$ 返回乘积为 $1$，并不选取 $k$ 根。

实际每个域都在前三条 $P_0,P_1,P_2$ 后即得到
$$
B_{i0}P_0+B_{i1}P_1+B_{i2}P_2=1
\quad\text{in }K_i[k].                                    \tag{12}
$$
六个联合 gcd 都是首一常数，未使用进一步的支持饱和；
其实际 support power 均为 $0$。所有其余 $k$ 分量和重数因此同时处理。

为说明 (12) 确实回到原图，记六条原有理式为 $F_j=N_j/d_j$。
第一次清分母和已付归一尺度的完整身份为
$$
T_i=U_iP_i=\sum_{j=1}^6\Omega_{ij}N_j,\qquad i=0,1,2,
$$
其中 $U_i$ 和全部 $d_j$ 的支持已经支付。
不在 $K_i[k]$ 中求 $U_i^{-1}$，而取
$$
U=U_0U_1U_2,\qquad
\widetilde B_i=B_i\prod_{\substack{0\le a\le2\\a\ne i}}U_a.
$$
实际完整返回
$$
U=\sum_{i=0}^2\widetilde B_iT_i
  =\sum_{j=1}^6\Omega_j^{\rm final}(k,v)N_j(k,v)
\quad\text{in }K_i[k,v].                                  \tag{13}
$$
六个域中，$U$ 的 $k$ 次数均为 $21$；它是原已付单位的乘积，
不是新首项，也不是未经证实的非零函数。

源还把实际 $d_j$ 重新乘回。令 $\Delta_d=\prod_jd_j$，则普通完整返回
$$
\sum_{j=1}^6(d_j\Omega_j^{\rm final})\,N_j
             \prod_{a\ne j}d_a
       =U\Delta_d .                                       \tag{14}
$$
这就是原有理式 (9) 的分母无遗漏返回。六个域中
$\deg_k\Delta_d=68$，全部支撑均已支付。

最后非零原乘子只落在
$E_{B,e},E_{B,o},b_0,N_1$；$NS,PS$ 两个最终乘子实际为零。
这是实际证书的精确范围，不改写为执行前只用了四条原式：
完整六原模型、全部 $29$ 个新标量和其来源均已经返回。
当前 $t$ 单位等先行结论也仍按其完整原来源使用。

现在原解使 (13) 右边为零，而左边 $U$ 在允许剩余点是单位，矛盾。
这一步是在每个完整有限域中作普通原多项式身份，
不是凭模矩阵 rank 或模 $D$ 幂零提升 QQ 空性。

## 6. 唯一真实执行记录

唯一源 Git blob 为
$\texttt{9a1f2cff9945aa8d1838d676777e5836a67975ed}$，
$29183$ B，SHA256：
$$
\texttt{23596b36c5128aede555a09a241dc3ff73db4a853f97a071f3a6677966dd4f3d}.
$$
源字节未改；输入 blob 为
$\texttt{442a96cc1caccff3b2e217ba8800b7810afc431b}$。
数学预算固定 $120$ 秒、$1$ GiB，外层 $135$ 秒，零执行依赖。

[Actions 唯一实际 job](https://github.com/Rogerhu12/math-research-public/actions/runs/46202593551/job/141157955287)：

| 项目 | 实际记录 |
|---|---|
| Run / job | 46202593551 / 141157955287 |
| Source commit | 5f9d4d7685b74c2b63592b4eae0d76a65cc167b9 |
| 原实际 pull 后提交 | 3b39c953e8847f222f266ae65c8a855d4427cfd6 |
| 规则读取 UTC | 2026-11-28 23:39:03.006934，两个 README 均未变 |
| 运行环境 | Python 3.12.14 / python-flint 0.9.0 |
| Driver 用时 | 86.712312546 秒 |
| 最高 child RSS | 65288 KiB |
| 实际退出 | 0 |
| 最后完整数学阶段 | 86.613878375 秒 |
| 数学记录数 | 48 |
| stdout | 79425 B |

从既有 job 日志去除 Actions 时间前缀后重新拼接全部 $48$ 个 JSON 数学记录，
所得字节数及 SHA 与 driver 完整匹配：
$$
\texttt{498c9e871ef24e65c93c229696913cfe7bd93ac8831e7a0a630418280acb1068}.
$$
这只是读取实际日志和核定文本身份，没有执行或重算数学目标。

实际包含 $8$ 次首一短除、$13$ 个完整二次代数原身份、
$29$ 个新标量的全六源返回、$21$ 个固定投影坐标、
$3080$ 个 Bareiss 精除、全部原因子乘回，以及六个整域各自的
普通原六源与实际分母最终返回。末行明确为
$$
\mathrm{absent}=[0,2,6],\quad
\mathrm{closed}=[1,3,4,5,7,8],\quad
\mathrm{retained}=[] .
$$
小回执只保存源、执行身份、实际小 profiles 与这些结论，
不嵌入可重算大系数或完整 stdout。

## 7. 从完整剩余排除得到原单位

任何允许 $1009$ 赋值若有 $v(f-u)>0$，均先由整性和原关系进入 §§2–3 的完整 fu 剩余图。§4 的非零投影迫其 $u$ 进入九个原因子之一；三个整域与先行权单位冲突，其余六个整域由 (13)、(14) 与原六式冲突。所有可能性均已覆盖。

因此不存在 $v(f-u)>0$，也不存在精确 $f-u=0$ 的允许原解。
又 $f-u$ 已整，故恰有 (1)。这个结论只增加当前 W/b0 上
$f-u$ 的一个 $1009$ 单位；其余尚未完成的原边界仍保持原状态。
