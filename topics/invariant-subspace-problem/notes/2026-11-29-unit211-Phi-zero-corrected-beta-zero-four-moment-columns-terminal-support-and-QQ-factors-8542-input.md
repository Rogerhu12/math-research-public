# 正确 Phi 整个 beta 零面：新四原列终端纯权支持、QQ 因子与整域首一参数输入

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 唯一新目标与执行边界

这是尚未执行的自含新输入。源建议叶名：

2026-11-29-unit211-Phi-zero-corrected-beta-zero-four-moment-columns-terminal-support-and-QQ-factors-8542.py

源 Git blob：

5d2a66bcf74b7ed877d30c51068e90c67265bc00

源 $14181$ B，SHA256：

15a97cb05be8b33eef279a109eced686a7bd2d613c52958b90e1a8a1a53f52c9

本次目标是固定四列 $(E_2,\lambda E_2,E_3,NV)$ 的**全部真实原乘子终端取消**、所得新纯权分子的完整 QQ 因子及重数；非恒定时，同时给下一整常数域所需的真正原首一 $\lambda^3$ 系数定义。不是重复某个点的非零验证，也不是旧均值两个投影的审计。

固定四列的原有理函数行列式非零已经在[新纯纸四列证明](../results/R150-appendix-unit211-Phi-zero-corrected-beta-zero-four-original-moment-columns-nonzero-weight-identity.md)给出：合法权点 $(2,2)$ 的完整原式手工行列式为 $21267$。本源**不执行该点值**。实际末乘子共同内容及剥旧单位后的纯权分子此前未计算；它可能仍有未知因子，不预报单位或整个支排空。

资源从源开始一次设置：Python 3.12 / python-flint 0.9.0，绝对 $120$ 秒、RLIMIT_AS $1$ GiB、外层 $135$ 秒。无子源、阶段重置、加时、重试或失败后改序。若停止，只记录已经完整返回的阶段；没有返回的 QQ 因子或整域参数不预称完成。

环境当前 unavailable；编写者只在 V8 中进行字符串组装、SHA 计算、create_blob/fetch 的逐字核对，没有导入或运行该 Python 源，也没有声称本地 AST 解析已经完成。

## 2. 同一原权范围与实际定义

范围是正确 $\Phi=0$、物理 $D\ne0$ 的第二完整 NV 头内**整个 $\beta=b_N=0$ 支**。沿[实际有限权支持](../results/R150-appendix-unit211-Phi-zero-corrected-beta-zero-new-mean-pair-finite-weight-support-and-length-22260.md)和新四列纸证，令
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad\theta=u-\ell Q,
$$
$$
A=\mathbb Q[u,Q,U^{-1}],\qquad
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J.                            \tag{1}
$$
$3Q-2L$ 只用当前第二头已闭 $\ell=3/2$ 交集，$J$ 用正确整个 A0 排除。没有新增 $u,\lambda,t,\beta,D,C_{37}$ 或任一未知头的逆。

完整同点恢复：
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\quad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},\quad
T=T_0E/P_{02}-\ell,
$$
$$
\sigma=\{\ell(\lambda-\tfrac32)-T\}/m,\quad
w=\lambda-1-T,\quad V=f-E+bc\,t,\quad A_1=2E,
$$
$$
W_1=T_0/2+2uf,\quad
x=(\theta V-mW_1)/M,\quad y=(\ell W_1-uV)/M.                    \tag{2}
$$
源以 $\rho^2=\delta$ 的完整二次代数重建四个原 Gram 行及真正 dual germ 乘法，使用真正 $d\cdot d$ 的第二坐标。七式固定为
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}).                       \tag{3}
$$
两矩、完整 N1 极化与完整 $N_4(1,w,h,k)$ 都是同一个恢复点的原式，不使用旧错误 compact 式。

源把前次 6fe681 的**原定义部分**复制到一个零依赖文件；没有调用前次源、其 main 或输出。原定义的均值共轭/偶性检查是新完整原构造的一部分，不再生成前次任何目标。

## 3. 固定新普通四列与伴随

写 $F_i=n_i/d_i$ 为各自已约分的有理多项式。分母均为原纯权单位。固定普通多项式列
$$
P=(n_0,\lambda n_0,n_3,n_4)
$$
及坐标 $(1,\lambda,\lambda^2,\lambda^3)$，形成 $4\times4$ 矩阵
$$
B_{ij}=[\lambda^i]P_j.                                       \tag{4}
$$
不取未知 primitive content，不按实际降次改容量，不选择主元开图。源逐列重新合成为 $P_j$。

四个 $3\times3$ 小余子式只用六项普通行列式公式，定义
$$
\omega_j=(-1)^j\det B_{\widehat0,\widehat j},\qquad
F_{\rm raw}=\sum_jB_{0j}\omega_j.
$$
完整四坐标返回
$$
B\omega=F_{\rm raw}e_0.                                      \tag{5}
$$
随后合回普通 $\lambda$ 恒等式
$$
F_{\rm raw}=(\omega_0+\lambda\omega_1)n_0+\omega_2n_3+\omega_3n_4.
\tag{6}
$$
对七条有理原式的标签是
$$
((\omega_0+\lambda\omega_1)d_0,\ 0,\ 0,\ \omega_2d_3,\ \omega_3d_4,\ 0,\ 0).
\tag{7}
$$
全部七原式完整乘回；未涉及其余四式的乘子明确为零。

因为各列分母是旧权单位，$F_{\rm raw}$ 与已纸证非零的有理 $F_{\rm mom}$ 只差 $d_0^2d_3d_4$。源不再执行纸面点检。若实现意外给零，仍准确保留原零身份与整个分支，不另换矩阵或来源。

## 4. 只有最终全七乘子共同取消

对 (7) 先运输到普通原分子：$\Omega_i=\Theta_i/d_i$。仅取这些实际最终分母 LCM $D_{\rm den}$，完整返回
$$
D_{\rm den}F_{\rm raw}=\sum_iP_in_i.                          \tag{8}
$$
再计算左边与**全部七个**实际 $P_i$ 的共同因子 $g$，逐项精除并完整返回。未知 $g=0$ 全面保留，因为这是多项式整环中整个恒等式的公共约除，并非把 $g$ 反演成物理单位。

最后仅剥 (1) 中已付因子，运输到全部末乘子并再次完整返回
$$
H(u,Q)=\sum_i\Gamma_in_i,\qquad\Gamma_i\in A[\lambda,t].        \tag{9}
$$
$H$ 的次数、项数、共同因子及实际末分母全部由这次返回决定，不预报。

若 $H$ 是非零常数，源另返回
$$
1=\sum_i(\Gamma_i/H)n_i,
$$
才称整个所述 $\beta=0$ 七原必要商为零。此时立刻停止，不计算不再需要的后继参数。若 $H$ 非恒定，整个 $H=0$ 必须保留。

## 5. 非恒定时的新整域首一参数

为了下一次完整常数域输入只需参数定义而不用另开旧四头门，本源在 $H$ 非恒定时构造必要的原首一 $\lambda^3$。

沿[已刊四原头五生成证明](../results/R150-appendix-unit211-Phi-zero-corrected-second-NV-head-global-four-head-unit-and-five-generator-algebra.md)，令
$$
c=\frac{2P_{02}}{T_0(J-Q)},
$$
$$
\mathcal H=
\begin{pmatrix}
\ell-2&0&\ell-4&c(J\ell-T_0)\\
-2m&\ell-2&-3m&-cJm\\
\ell\delta&-2m&3\ell\delta&-c\delta(J\ell-T_0)\\
0&\ell\delta&-m\delta&cJm\delta
\end{pmatrix}.
$$
已付纯权行列式为
$$
\Delta_H=2P_{02}m\delta(3-2\ell)\in A^\times.                  \tag{10}
$$
本源不重算其 determinant/rank 门；直接以 $\operatorname{adj}(\mathcal H)e_0/\Delta_H$ 定义 $v$，只对这项新参数返回所需四坐标 $\mathcal Hv=e_0$，分母逐个属于旧单位。

$N^\sharp=NV+2fE_2$ 是完整原身份，因此
$$
q_\lambda=
(v_0\lambda+v_1\sigma+2v_3f)E_2+v_2E_3+v_3NV.                \tag{11}
$$
源完整返回此三原标签及单首一 $\lambda^3$。首项 $1$ 的原理是：代入 $\beta=0$ 前，高三次恰为 $\lambda^3$；其余总 $(\lambda,\sigma)$ 次数至多二，而 (2) 的 $\sigma,f$ 都仿射于 $\lambda$。

这只是下一整域需要的系数与原来源，不把三元余商假定自由。与已经实际成立的 $q_t=E_1/a_E$ 单首一二次顺次结合，才给完整 $K[Q]/g$ 上真实自由六元环境。$g$ 可以非约化，未付任何 $Q$ 或 $\lambda$ 主元。

## 6. 完整 QQ 因子与后继范围

非恒定 $H$ 最后作一次完整 QQ 多项式因式分解
$$
H=c_0\prod_iH_i^{e_i}.
$$
源逐项乘回完整 $H$，保全部 $e_i$，输出每个因子的规范 profile；不保存可重算的大系数载荷。这里只称 QQ 不可约因子，不声称绝对不可约，也不从某个数值点选择复根。

本次不计算任何新的两纯权支持 gcd 或结果式。得到实际 $H_i$ 后，下一真正原输入将保完整常数域和所有重数，将已成纯权支持仅用作必要系数定义，进入同 $Q,\lambda,t$ 的完整原商；只有全坐标原单位或合法正幂目标返回才可关闭整域。本次非恒定分支的结束记录必须继续保所有 $H_i=0$ 纤维。

明确未执行、未重建：旧十二列证明、旧均值 $K,N_B$ 标量、两个固定 $5/6$ 阶投影、二者 gcd、$C_{37}$、旧三规则、旧 $E_2/a_N$ 同 $f$ gcd、任何失败 Q 主分量门。新源没有数值取点或数学重试。

## 7. 预定记录与停止规则

预定顺序固定：

1. 新四普通列、四伴随坐标、完整七原身份；
2. 最终实际七乘子分母、共同取消、旧单位剥离及新 $H$；
3. 若 $H$ 为非零常数，返回真正原单位并结束；
4. 若 $H$ 非恒定，返回 (11) 的原首一参数，再返回完整 QQ 因子与全部重数。

任何资源或实现边界均准确记最后完整阶段；不更改本次列序、目标、算法、预算以续跑。旧成功结果和失联原日志绝不因本源需要而再次运行。
